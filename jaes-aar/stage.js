// World coordinates: x points right, z points forward, y points up.
function drawStage(canvas, pose) {
  const ctx = canvas.getContext('2d');
  const {width:w, height:h} = canvas.getBoundingClientRect();
  const scale = Math.min(devicePixelRatio || 1, 2);
  canvas.width = Math.round(w * scale);
  canvas.height = Math.round(h * scale);
  ctx.scale(scale, scale);
  const unit = Math.min(w * .21, h * .43);
  function project([x,y,z]) {
    const k = unit / (1 + .12*z - .045*y);
    return [w*.5 + x*k, h*.62 - (.57*z + .83*y)*k];
  }
  function shape(vertices, fill, stroke, thickness=1) {
    ctx.beginPath();
    vertices.map(project).forEach(([x,y],i)=>i ? ctx.lineTo(x,y) : ctx.moveTo(x,y));
    if (fill) {ctx.closePath();ctx.fillStyle=fill;ctx.fill();}
    if (stroke) {ctx.strokeStyle=stroke;ctx.lineWidth=thickness;ctx.stroke();}
  }
  const rad=a=>a*Math.PI/180;
  const point=(a,r,y=0)=>[r*Math.sin(rad(a)),y,r*Math.cos(rad(a))];
  for (let i=-6;i<=6;i++) {
    const n=i*.48;
    shape([[n,0,-1.65],[n,0,3.2]],null,'#73959226');
    shape([[-3,0,n],[3,0,n]],null,'#73959226');
  }
  for (const r of [.66,1.32]) {
    shape(Array.from({length:181},(_,i)=>point(i*2,r,.014)),null,'#83b5a877');
  }
  const wedge=Array.from({length:33},(_,i)=>point(pose.head-18+i*36/32,1.63,.02));
  shape([[0,.02,0],...wedge,[0,.02,0]],'#91eabc1a','#9ce8c047');
  shape([[0,.04,0],point(pose.head,1.66,.04)],null,'#b9f6c8',1.6);
  function person(a,color,tag,side) {
    const [x,,z]=point(a,1.32);
    shape([[0,.014,0],[x,.014,z]],null,color+'80');
    shape([[x,0,z],[x,.56,z]],null,color,2);
    const [px,py]=project([x,.58,z]);
    const grad=ctx.createRadialGradient(px-2,py-3,1,px,py,9);
    grad.addColorStop(0,'#fffde8');grad.addColorStop(.4,color);grad.addColorStop(1,'#457069');
    ctx.fillStyle=grad;ctx.beginPath();ctx.arc(px,py,8,0,2*Math.PI);ctx.fill();
    const ty=py+(side?-15:22);
    ctx.font='bold 11px monospace';ctx.textAlign='center';ctx.fillStyle=color;
    ctx.fillText(tag, Math.max(45,Math.min(w-45,px)),ty);
  }
  // Draw a lit ellipsoid mesh for the head, ears, and nose, sorted by camera depth.
  function listener() {
    const polys=[], heading=rad(pose.head);
    function rot(x,y,z) {return [x*Math.cos(heading)+z*Math.sin(heading),y,-x*Math.sin(heading)+z*Math.cos(heading)];}
    function ellipsoid(center,size,base) {
      function vertex(lat,lon) {
        const a=rad(lat),b=rad(lon);
        return rot(center[0]+size[0]*Math.cos(a)*Math.sin(b),center[1]+size[1]*Math.sin(a),center[2]+size[2]*Math.cos(a)*Math.cos(b));
      }
      for(let lat=-90;lat<90;lat+=15) for(let lon=0;lon<360;lon+=15) {
        const v=[vertex(lat,lon),vertex(lat+15,lon),vertex(lat+15,lon+15),vertex(lat,lon+15)];
        const normal=rot(Math.cos(rad(lat+7.5))*Math.sin(rad(lon+7.5)),Math.sin(rad(lat+7.5)),Math.cos(rad(lat+7.5))*Math.cos(rad(lon+7.5)));
        const lum=.70+.26*(-.55*normal[0]+.75*normal[1]-.4*normal[2]);
        polys.push({v,depth:v.reduce((s,p)=>s+p[2]*.83-p[1]*.57,0),c:'rgb('+base.map(c=>Math.round(c*lum)).join(',')+')'});
      }
    }
    ellipsoid([0,.14,0],[.32,.13,.19],[86,126,122]);
    ellipsoid([0,.39,0],[.205,.255,.21],[211,227,215]);
    ellipsoid([-.2,.37,0],[.047,.077,.046],[172,199,184]);
    ellipsoid([.2,.37,0],[.047,.077,.046],[172,199,184]);
    ellipsoid([0,.39,.20],[.047,.061,.077],[216,227,205]);
    polys.sort((a,b)=>b.depth-a.depth).forEach(p=>shape(p.v,p.c,p.c,.65));
  }
  const close=Math.abs(((pose.target-pose.interferer+540)%360)-180)<35;
  [{z:0,f:listener},...[[pose.target,'#97f2bc','TARGET',true],[pose.interferer,'#ffc686','INTERFERER',!close]].map(([a,c,l,s])=>({z:Math.cos(rad(a)),f:()=>person(a,c,l,s)}))].sort((a,b)=>b.z-a.z).forEach(o=>o.f());
}
