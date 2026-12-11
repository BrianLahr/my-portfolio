'use strict';
const $=id=>document.getElementById(id);
const pose={head:0,target:0,interferer:60};
// head, Source A (target), Source B (interferer); the offset preset keeps Δ = 60°.
const scenes={front:[0,0,60],offset:[0,-10,50],left:[0,0,-60]};
const fs=44100, cache=new Map(), FADE=.045;
let ac, ir, clockStart=0, offset=0, running=false, wanted=false, enhanced=true;
let graph=null, revision=0, duration=0, savedModel='SMALL-RAW', refreshTimer=0;
const angle=a=>((a%360)+540)%360-180;
const signed=a=>a>0?'+'+a+'°':a+'°';
const positionAt=t=>duration?((offset+(running?t-clockStart:0)+duration)%duration):0;
const nowPosition=()=>positionAt(ac?ac.currentTime:0);
const announce=message=>{$('status').textContent=message;};
const sigmaFor=sep=>typeof attentionSigma==='function'
  ? attentionSigma(sep) : .39982029255546003*Math.abs(angle(sep));

async function get(url) {
  const base=location.hostname==='brianlahr.netlify.app'
    ? 'https://brianlahr.github.io/my-portfolio/jaes-aar/assets/' : 'assets/';
  const r=await fetch(base+url);
  if(!r.ok) throw Error(url+' ('+r.status+')');
  return r.arrayBuffer();
}
function cached(key,fn) {
  if(!cache.has(key)) cache.set(key,fn().catch(e=>{cache.delete(key);throw e;}));
  return cache.get(key);
}
function audio(name) {
  return cached(name,async()=>ac.decodeAudioData(await get(name+'.flac')));
}
function updateStageInfo() {
  const sep=Math.abs(angle(pose.target-pose.interferer));
  $('stageInfo').textContent='Δ '+sep.toFixed(0)+'° · σ '+(sep?sigmaFor(sep):0).toFixed(1)+'°';
}
function updateGeometry() {
  const free=$('scene').value==='free';
  for(const key of Object.keys(pose)){
    $(key).value=pose[key];$(key).disabled=!free;$(key+'Val').value=signed(pose[key]);
  }
  $('geoHelp').textContent=free
    ? 'Oracle only. Rotate the head or move either source in 5° steps. Positive angles point right.'
    : 'Pre-rendered network scenes keep the head and sources fixed. Choose free placement to rotate the listener; that mode uses the oracle.';
  $('modeNote').textContent=free
    ? 'Free placement · oracle only · isolated source images and the analytical attention law.'
    : 'Pre-rendered causal-separator scene · fixed look direction · no head-orientation input.';
  $('model').disabled=free;
  updateStageInfo();
  drawStage($('stage'),pose);
}
function delayMenu(reset) {
  const m=$('model').value, min=m==='oracle'?0:m.endsWith('L16')?24:96;
  const old=Number($('delay').value);
  $('delay').textContent='';
  $('delay').append(...[0,24,64,96,192,256,384,512,768].filter(d=>d>=min).map(d=>new Option(
    d+' samples · '+(1000*d/fs).toFixed(2)+' ms'+(d===min?' (native)':''),d)));
  $('delay').value=String(reset?min:Math.max(min,Number.isFinite(old)?old:min));
}
function gainFor(source) {
  const separation=Math.abs(angle(pose.target-pose.interferer));
  const sigma=sigmaFor(separation);
  const az=angle(source-pose.head);
  const a=sigma?Math.exp(-.5*(az/sigma)**2):Number(az===0);
  return 10**(Number($('gain').value)*a/20)-1;
}
function ramp(param,value,t) {
  if(param.cancelAndHoldAtTime) param.cancelAndHoldAtTime(t);
  else {param.cancelScheduledValues(t);param.setValueAtTime(param.value,t);}
  param.linearRampToValueAtTime(value,t+.04);
}
function params(g) {
  if(!g||!ac)return;
  const t=ac.currentTime, wet=enhanced?1:0, peak=10**(Number($('gain').value)/20)-1;
  if(g.estimate){
    ramp(g.estimateWet.gain,wet*peak,t);
    ramp(g.targetWet.gain,0,t);
    ramp(g.interfererWet.gain,0,t);
  }else{
    const free=$('scene').value==='free';
    ramp(g.targetWet.gain,wet*(free?gainFor(pose.target):peak),t);
    ramp(g.interfererWet.gain,wet*(free?gainFor(pose.interferer):0),t);
    ramp(g.estimateWet.gain,0,t);
  }
}
function stopGraph(g) {
  if(!g||g.stopped)return;
  g.stopped=true;
  for(const s of g.sources){try{s.stop();}catch{}}
  for(const n of g.nodes){try{n.disconnect();}catch{}}
}
function fadeOut(g,t) {
  if(!g||g.stopped)return;
  const out=g.out.gain;
  if(out.cancelAndHoldAtTime) out.cancelAndHoldAtTime(t);
  else {out.cancelScheduledValues(t);out.setValueAtTime(out.value,t);}
  out.linearRampToValueAtTime(0,t+FADE);
  setTimeout(()=>stopGraph(g),(FADE+.06)*1000);
}
function fadeIn(g,t) {
  g.out.gain.setValueAtTime(0,t);
  g.out.gain.linearRampToValueAtTime(1,t+FADE);
}
function graphFor(a,b,estimate,when,phase) {
  const nodes=[], sources=[];
  const node=n=>{nodes.push(n);return n;};
  const gain=()=>node(ac.createGain());
  function source(buffer) {
    const n=node(ac.createBufferSource());n.buffer=buffer;n.loop=true;sources.push(n);return n;
  }
  const bus=gain(), out=gain(), mix=gain(), limiter=node(ac.createDynamicsCompressor()), safety=node(ac.createWaveShaper());
  const targetWet=gain(), interfererWet=gain(), estimateWet=gain(), delay=node(ac.createDelay(.1));
  const clip=new Float32Array(1025);
  for(let i=0;i<clip.length;i++)clip[i]=Math.max(-.98,Math.min(.98,i/512-1));
  safety.curve=clip;
  // Fixed headroom for every model, pose and A/B setting. The direct mixture
  // remains on its own clock; only the wet branches pass through the delay.
  // The limiter is a safety net for extreme free placements; the fixed network
  // scenes at 20 dB stay below its threshold.
  bus.gain.value=.45;mix.connect(bus);limiter.threshold.value=-2;limiter.knee.value=0;
  limiter.ratio.value=20;limiter.attack.value=.002;limiter.release.value=.25;
  bus.connect(limiter);limiter.connect(safety);safety.connect(out);out.connect(ac.destination);
  targetWet.connect(delay);interfererWet.connect(delay);estimateWet.connect(delay);delay.connect(bus);
  delay.delayTime.setValueAtTime(Number($('delay').value)/fs,when);
  out.gain.value=0;
  function spatial(buffer,az) {
    const c=node(ac.createConvolver());c.normalize=false;
    const index=((az%360+360)%360)/5, h=ac.createBuffer(2,512,fs);
    for(let e=0;e<2;e++){const i=(index*2+e)*512;h.copyToChannel(ir.subarray(i,i+512),e);}
    c.buffer=h;source(buffer).connect(c);c.connect(mix);return c;
  }
  const target=spatial(a,pose.target-pose.head);
  const interferer=spatial(b,pose.interferer-pose.head);
  target.connect(targetWet);interferer.connect(interfererWet);
  if(estimate)source(estimate).connect(estimateWet);
  targetWet.gain.value=interfererWet.gain.value=estimateWet.gain.value=0;
  const g={nodes,sources,targetWet,interfererWet,estimateWet,delay,out,estimate:!!estimate,stopped:false};
  params(g);
  sources.forEach(s=>s.start(when,phase));
  return g;
}
function setPlayingUI() {
  $('playText').textContent=wanted?'Pause':'Play scene';
  $('playIcon').textContent=wanted?'Ⅱ':'▶';
}
function pause(){
  revision++;
  if(ac)offset=nowPosition();
  wanted=false;running=false;
  if(graph&&ac){fadeOut(graph,ac.currentTime);graph=null;}
  setPlayingUI();announce('Paused');
}
async function refresh() {
  if(!wanted)return;
  const id=++revision;
  announce('Loading listening condition…');
  try {
    if(!ac){ac=new AudioContext({sampleRate:fs});clockStart=ac.currentTime;running=true;}
    await ac.resume();
    if(!running){clockStart=ac.currentTime;running=true;}
    const m=$('model').value;
    const [h,a,b,z]=await Promise.all([cached('hrir',async()=>new Float32Array(await get('horizontal.f32'))),audio('target'),audio('interferer'),m==='oracle'?null:audio($('scene').value+'-'+m)]);
    if(id!==revision||!wanted)return;
    ir=h;
    if(ac.sampleRate!==fs||ir.length!==72*2*512||b.length!==a.length||(z&&(z.length!==a.length||z.numberOfChannels!==2)))throw Error('Incompatible audio format');
    const phase=duration?positionAt(ac.currentTime):0;
    duration=a.duration;
    const t=ac.currentTime, old=graph;
    graph=graphFor(a,b,z,t,phase);
    running=true;
    fadeIn(graph,t);
    if(old)fadeOut(old,t);
    announce('Playing in a loop · '+(m==='oracle'?'oracle sources':m));
  } catch(e) {
    if(id!==revision)return;
    pause();announce('Audio could not start. Press Play to retry. '+e.message);
  }
}
function queueRefresh(ms=0) {
  clearTimeout(refreshTimer);
  refreshTimer=setTimeout(refresh,ms);
}
$('play').onclick=()=>{
  if(wanted){pause();return;}
  wanted=true;
  if(ac){clockStart=ac.currentTime;running=true;}
  setPlayingUI();refresh();
};
for(const [id,on] of [['direct',false],['enhanced',true]])$(id).onclick=()=>{
  enhanced=on;$('direct').setAttribute('aria-pressed',String(!on));$('enhanced').setAttribute('aria-pressed',String(on));params(graph);
};
$('scene').onchange=()=>{
  const scene=$('scene').value;
  if(scene==='free'){savedModel=$('model').value;$('model').value='oracle';}
  else {['head','target','interferer'].forEach((key,i)=>pose[key]=scenes[scene][i]);if($('model').disabled)$('model').value=savedModel;}
  delayMenu(false);updateGeometry();queueRefresh();
};
$('model').onchange=()=>{delayMenu(false);updateGeometry();queueRefresh();};
for(const key of Object.keys(pose))$(key).oninput=()=>{
  pose[key]=Number($(key).value);updateGeometry();queueRefresh(70);
};
$('gain').oninput=()=>{$('gainVal').value=$('gain').value+' dB';params(graph);};
$('delay').onchange=()=>{if(graph)queueRefresh();};
$('seek').oninput=()=>{
  if(!duration||!ac)return;
  const next=Number($('seek').value)/1000*duration;
  offset=next%duration;clockStart=ac.currentTime;running=wanted;
  if(wanted)queueRefresh();
};
new ResizeObserver(()=>drawStage($('stage'),pose)).observe($('stage'));
function tick(){
  if(duration){
    const t=nowPosition(), secs=Math.floor(duration);
    $('seek').value=Math.floor(1000*t/duration);
    $('clock').textContent=Math.floor(t/60)+':'+String(Math.floor(t%60)).padStart(2,'0')+' / '+Math.floor(secs/60)+':'+String(secs%60).padStart(2,'0');
  }
  requestAnimationFrame(tick);
}
delayMenu(true);updateGeometry();tick();
