'use strict';
const $=id=>document.getElementById(id);
const pose={head:0,target:0,interferer:60};
const scenes={front:[0,0,60],offset:[10,0,60],left:[0,0,-60]};
const fs=44100, cache=new Map();
let ac, ir, clockStart=0, offset=0, running=false, wanted=false, enhanced=true;
let graph=null, revision=0, duration=0, savedModel='SMALL-RAW';
const angle=a=>((a%360)+540)%360-180;
const signed=a=>a>0?'+'+a+'°':a+'°';
const nowPosition=()=>duration ? (offset+(running?ac.currentTime-clockStart:0)+duration)%duration : 0;
const announce=message=>{$('status').textContent=message;};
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
function updateGeometry() {
  const free=$('scene').value==='free';
  for(const key of Object.keys(pose)){
    $(key).value=pose[key];$(key).disabled=!free;$(key+'Val').value=signed(pose[key]);
  }
  $('geoHelp').textContent=free?'Rotate or move in 5° steps. Positive angles point to your right.':'Choose free placement to rotate the listener and move either talker.';
  $('model').disabled=free;
  drawStage($('stage'),pose);
}
function delayMenu(reset) {
  const m=$('model').value, min=m==='oracle'?0:m.endsWith('L16')?24:96;
  const old=Number($('delay').value);
  $('delay').textContent='';
  $('delay').append(...[0,24,64,96,192,256,384,512,768].filter(d=>d>=min).map(d=>new Option(
    d+' samples · '+(1000*d/fs).toFixed(2)+' ms'+(d===min?' (native)':''),d)));
  $('delay').value=String(reset?min:Math.max(min,old));
}
function gainFor(source) {
  const sigma=.4*Math.abs(angle(pose.target-pose.interferer));
  const az=angle(source-pose.head);
  const a=sigma?Math.exp(-.5*(az/sigma)**2):Number(az===0);
  return 10**(Number($('gain').value)*a/20)-1;
}
function params(g) {
  if(!g)return;
  const t=ac.currentTime, wet=enhanced?1:0;
  const free=$('scene').value==='free';
  const gt=free?gainFor(pose.target):10**(Number($('gain').value)/20)-1;
  const gi=free?gainFor(pose.interferer):0;
  // g_i times the mixture plus (g_t - g_i) times z implements complementary estimates.
  g.mixWet.gain.setTargetAtTime(wet*gi,t,.006);
  g.estimateWet.gain.setTargetAtTime(wet*(gt-gi),t,.006);
  g.delay.delayTime.setValueAtTime(Number($('delay').value)/fs,t);
}
function stopGraph(g) {
  if(!g)return;
  for(const s of g.sources){try{s.stop();}catch{}}
  for(const n of g.nodes)n.disconnect();
}
function graphFor(a,b,estimate,when,phase) {
  const nodes=[], sources=[];
  const node=n=>{nodes.push(n);return n;};
  const gain=()=>node(ac.createGain());
  function source(buffer) {
    const n=node(ac.createBufferSource());n.buffer=buffer;n.loop=true;sources.push(n);return n;
  }
  const bus=gain(),mix=gain(),mixWet=gain(),estimateWet=gain(),delay=node(ac.createDelay(.1));
  // Fixed headroom for every model, pose and A/B setting.
  bus.gain.value=0.45;bus.connect(ac.destination);mix.connect(bus);
  mix.connect(mixWet).connect(delay);estimateWet.connect(delay);delay.connect(bus);
  function spatial(buffer,az) {
    const c=node(ac.createConvolver());c.normalize=false;
    const index=((az%360+360)%360)/5, h=ac.createBuffer(2,512,fs);
    for(let e=0;e<2;e++){const i=(index*2+e)*512;h.copyToChannel(ir.subarray(i,i+512),e);}
    c.buffer=h;source(buffer).connect(c);c.connect(mix);return c;
  }
  const target=spatial(a,pose.target-pose.head);
  spatial(b,pose.interferer-pose.head);
  (estimate?source(estimate):target).connect(estimateWet);
  mixWet.gain.value=0;estimateWet.gain.value=0;
  const g={nodes,sources,mixWet,estimateWet,delay};
  params(g);sources.forEach(s=>s.start(when,phase));return g;
}
function setPlayingUI() {
  $('playText').textContent=wanted?'Pause':'Play scene';
  $('playIcon').textContent=wanted?'Ⅱ':'▶';
}
function pause(){
  revision++;offset=nowPosition();wanted=false;running=false;
  stopGraph(graph);graph=null;setPlayingUI();announce('Paused');
}
async function refresh() {
  if(!wanted)return;
  const id=++revision;
  // Freeze the shared cursor until the requested scene is ready.
  offset=nowPosition();running=false;stopGraph(graph);graph=null;
  announce('Loading listening condition…');
  try {
    if(!ac)ac=new AudioContext({sampleRate:fs});
    await ac.resume();
    const m=$('model').value;
    const [h,a,b,z]=await Promise.all([cached('hrir',async()=>new Float32Array(await get('horizontal.f32'))),audio('target'),audio('interferer'),m==='oracle'?null:audio($('scene').value+'-'+m)]);
    if(id!==revision||!wanted)return;
    ir=h;duration=a.duration;
    if(ac.sampleRate!==fs||ir.length!==72*2*512||b.length!==a.length||(z&&(z.length!==a.length||z.numberOfChannels!==2)))throw Error('Incompatible audio format');
    offset=offset%duration;
    clockStart=ac.currentTime;graph=graphFor(a,b,z,clockStart,offset);running=true;
    announce('Playing in a loop · '+(m==='oracle'?'oracle sources':m));
  } catch(e) {
    if(id!==revision)return;
    pause();announce('Audio could not start. Press Play to retry. '+e.message);
  }
}
$('play').onclick=()=>{if(wanted){pause();return;}wanted=true;setPlayingUI();refresh();};
for(const [id,on] of [['direct',false],['enhanced',true]])$(id).onclick=()=>{
  enhanced=on;$('direct').setAttribute('aria-pressed',String(!on));$('enhanced').setAttribute('aria-pressed',String(on));params(graph);
};
$('scene').onchange=()=>{
  const scene=$('scene').value;
  if(scene==='free'){savedModel=$('model').value;$('model').value='oracle';}
  else {['head','target','interferer'].forEach((key,i)=>pose[key]=scenes[scene][i]);if($('model').disabled)$('model').value=savedModel;}
  delayMenu(true);updateGeometry();refresh();
};
$('model').onchange=()=>{delayMenu(true);refresh();};
for(const key of Object.keys(pose))$(key).oninput=()=>{
  pose[key]=Number($(key).value);updateGeometry();refresh();
};
$('gain').oninput=()=>{$('gainVal').value=$('gain').value+' dB';params(graph);};
$('delay').onchange=()=>params(graph);
$('seek').oninput=()=>{
  if(!duration)return;
  const next=Number($('seek').value)/1000*duration;
  offset=next%duration;clockStart=ac.currentTime;if(wanted)refresh();
};
new ResizeObserver(()=>drawStage($('stage'),pose)).observe($('stage'));
function tick(){
  if(duration){
    const t=nowPosition();$('seek').value=Math.floor(1000*t/duration);
    $('clock').textContent='0:0'+Math.floor(t)+' / 0:0'+Math.floor(duration);
  }
  requestAnimationFrame(tick);
}
delayMenu(true);updateGeometry();tick();
