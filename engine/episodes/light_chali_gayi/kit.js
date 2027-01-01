// लाइट चली गई: reusable toy-diorama world (Three.js). Every object is original and built from primitives.
import * as THREE from 'three';
export { THREE };
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const ease=x=>{x=clamp(x);return x*x*(3-2*x)};
export const ramp=(t,a,b)=>ease((t-a)/(b-a));
export const lerp=(a,b,k)=>a+(b-a)*k;
let seed=11; export const rnd=()=>{seed|=0;seed=seed+0x6D2B79F5|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
export const M=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.78,metalness:0,...o});
export function mesh(geo,m,x=0,y=0,z=0,p){const a=new THREE.Mesh(geo,m);a.position.set(x,y,z);a.castShadow=a.receiveShadow=true;if(p)p.add(a);return a}
export const box=(w,h,d,m,x,y,z,p)=>mesh(new THREE.BoxGeometry(w,h,d),m,x,y,z,p);
export const cyl=(r1,r2,h,m,x,y,z,p,s=24)=>mesh(new THREE.CylinderGeometry(r1,r2,h,s),m,x,y,z,p);
export const ball=(r,m,x,y,z,p,s=24)=>mesh(new THREE.SphereGeometry(r,s,Math.round(s*.7)),m,x,y,z,p);
export const cap=(r,l,m,x,y,z,p)=>mesh(new THREE.CapsuleGeometry(r,l,6,14),m,x,y,z,p);
export function tex(w,h,draw){const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;t.userData={c};return t}
const glowT=tex(256,256,g=>{const r=g.createRadialGradient(128,128,0,128,128,128);r.addColorStop(0,'rgba(255,255,255,1)');r.addColorStop(.25,'rgba(255,255,255,.35)');r.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=r;g.fillRect(0,0,256,256)});
export function glow(size,color,op=1,p){const s=new THREE.Sprite(new THREE.SpriteMaterial({map:glowT,color,opacity:op,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,toneMapped:false}));s.scale.setScalar(size);if(p)p.add(s);return s}

// ---------- characters ----------
// person({kind:'boy'|'girl'|'mummy'|'papa'|'dadi', skin, top, bottom, hair, s})
export function person(o){
  const g=new THREE.Group(),K=o.kind,lady=K==='mummy'||K==='dadi';
  const sk=M(o.skin||0xb9784a,{roughness:.62}),top=M(o.top||0xd9482b),bot=M(o.bottom||0x2f4a7a),hr=M(o.hair||(K==='dadi'?0xe9e4da:0x17110e),{roughness:.5}),blk=M(0x120c0a,{roughness:.25}),wh=M(0xffffff,{roughness:.3});
  const hipY=lady||K==='papa'?.62:.44, tl=lady||K==='papa'?.34:.24, r=lady||K==='papa'?.2:.165;
  const body=new THREE.Group();g.add(body);
  const torso=cap(r,tl,top,0,hipY+tl/2+.06,0,body);torso.scale.z=.82;
  const shY=hipY+tl+.12;
  const neck=cyl(.07,.08,.12,sk,0,shY+.1,0,body);
  const head=new THREE.Group();head.position.set(0,shY+.4,0);body.add(head);
  const skull=ball(.3,sk,0,0,0,head,32);skull.scale.set(1,.96,.94);
  for(const s of[-1,1]){const e=ball(.06,sk,s*.29,-.02,0,head);e.scale.z=.6}
  const eyes=[];for(const s of[-1,1]){const e=new THREE.Group();e.position.set(s*.108,.0,.262);head.add(e);const b=ball(.041,blk,0,0,0,e,16);b.scale.set(1,1.3,.6);ball(.013,wh,.013,.022,.022,e,8);eyes.push(e);
    const br=cap(.011,.065,hr,s*.112,.092,.267,head);br.rotation.set(0,0,Math.PI/2+s*-.12);}
  ball(.034,sk,0,-.055,.288,head,14);
  const smile=mesh(new THREE.TorusGeometry(.066,.011,8,20,Math.PI),M(0x5c1f17),0,-.105,.262,head);smile.rotation.set(-.25,0,Math.PI);
  const mouth=ball(.052,M(0x4a120e),0,-.135,.25,head,16);mouth.scale.set(1,.01,.4);
  for(const s of[-1,1]){const c=ball(.05,M(0xd8694c,{transparent:true,opacity:.45}),s*.175,-.075,.222,head,12);c.scale.z=.3;c.castShadow=false}
  // hair
  const cp=mesh(new THREE.SphereGeometry(.318,32,20,0,Math.PI*2,0,Math.PI*.52),hr,0,.012,-.015,head);cp.rotation.x=-.52;cp.scale.set(1.02,1,1);
  if(K==='boy'){for(let i=0;i<5;i++){const f=cap(.035,.06,hr,-.13+i*.065,.215-.012*Math.abs(i-2),.205,head);f.rotation.set(.9,0,(i-2)*-.25)}}
  if(K==='papa'){const mo=[-1,1].map(s=>{const m=cap(.022,.07,hr,s*.052,-.092,.275,head);m.rotation.z=Math.PI/2+s*.25;return m})}
  if(K==='girl'){for(const s of[-1,1]){for(let i=0;i<4;i++)ball(.062-.007*i,hr,s*(.3+.012*i),-.1-.085*i,-.03,head,14);ball(.045,M(0xe8332c),s*.335,-.42,-.03,head,12);const rb=ball(.05,M(0xe8332c),s*.3,-.045,.0,head,12);rb.scale.set(1.2,.6,1)}}
  if(lady){ball(.13,hr,0,.02,-.32,head,18);const b=ball(.022,M(0xc4161c),0,.095,.285,head,12);b.scale.z=.4}
  if(K==='dadi'){for(const s of[-1,1])mesh(new THREE.TorusGeometry(.082,.009,8,28),M(0x2a1c10,{roughness:.3}),s*.108,0,.292,head);const br=cyl(.007,.007,.055,M(0x2a1c10),0,.01,.303,head,8);br.rotation.z=Math.PI/2}
  // arms
  const arm=s=>{const sh=new THREE.Group();sh.position.set(s*(r+.035),shY,0);body.add(sh);const L=K==='boy'||K==='girl'?.15:.2;
    cap(.062,L*.75,top,0,-L*.55,0,sh);const el=new THREE.Group();el.position.y=-L-.05;sh.add(el);cap(.046,L*.85,sk,0,-L*.5,0,el);const h=ball(.068,sk,0,-L-.06,0,el,16);return{sh,el,h}};
  const L=arm(-1),R=arm(1);
  let legs=[],skirt=null;
  if(lady){ // saree: skirt + pallu + border
    const cb=M(o.border||0xf0b429);
    const pts=[[.21,0],[.25,-.12],[.27,-.3],[.3,-.5],[.33,-.62]].map(p=>new THREE.Vector2(p[0],p[1]));
    skirt=mesh(new THREE.LatheGeometry(pts,30),M(o.top2||o.bottom,{side:2}),0,hipY+.02,0,body);
    const rim=mesh(new THREE.TorusGeometry(.327,.022,8,36),cb,0,hipY-.59,0,body);rim.rotation.x=Math.PI/2;
    const pl=mesh(new THREE.TorusGeometry(.225,.05,8,30,Math.PI*1.15),M(o.top2||o.bottom),0,hipY+.3,.01,body);pl.rotation.set(0,0,.72);pl.scale.set(1,1.35,1.05);
    const back=box(.26,.52,.03,M(o.top2||o.bottom),-.1,hipY+.18,-.2,body);box(.26,.05,.034,cb,-.1,hipY-.07,-.2,body);
    if(K==='dadi'){const veil=mesh(new THREE.SphereGeometry(.345,30,18,0,Math.PI*2,0,Math.PI*.55),M(o.top2||o.bottom,{side:2}),0,.02,-.045,head);veil.rotation.x=-.85;}
  } else for(const s of[-1,1]){const h=new THREE.Group();h.position.set(s*.09,hipY+.02,0);h.rotation.order='YXZ';body.add(h);const T=hipY*.42;cap(.078,T*.8,bot,0,-T*.55,0,h);const kn=new THREE.Group();kn.position.y=-T-.03;h.add(kn);cap(.055,T*.8,K==='papa'?bot:sk,0,-T*.5,0,kn);const f=ball(.07,sk,0,-T-.02,.04,kn,14);f.scale.set(.9,.55,1.5);legs.push({h,kn})}
  g.scale.setScalar(o.s||1);
  const P={g,body,head,eyes,mouth,smile,L,R,legs,skirt,hipY,
    blink(t,ph=0){const k=((t+ph)%3.1);const c=k<.13?.1:1;eyes.forEach(e=>e.scale.y=c)},
    sleep(){eyes.forEach(e=>e.scale.y=.09)},
    talk(t,on=1){const a=on*(.35+.65*Math.abs(Math.sin(t*11)*Math.sin(t*4.3+1)));mouth.scale.y=.02+a*.95;smile.visible=a<.12},
    sit(){body.position.y=-hipY+.1;if(legs.length)legs.forEach((l,i)=>{const s=i?1:-1;l.h.rotation.set(-1.42,s*.62,0);l.kn.rotation.set(1.9,0,s*-.5)});else{skirt.scale.set(1.35,.42,1.35);const lap=ball(.3,skirt.material,0,hipY+.0,.02,body);lap.scale.set(1.05,.5,1.0);body.position.y=-hipY+.27;body.children.forEach(c=>{if(c.geometry&&c.geometry.type==='TorusGeometry'&&Math.abs(c.position.y-(hipY-.59))<.01){c.position.y=hipY-.235;c.scale.set(1.35,1.35,1)}})}return P},
    arms(la,ra){L.sh.rotation.set(la[0],la[1]||0,la[2]||0);L.el.rotation.set(la[3]||0,0,la[4]||0);R.sh.rotation.set(ra[0],ra[1]||0,ra[2]||0);R.el.rotation.set(ra[3]||0,0,ra[4]||0)}};
  P.arms([0,0,-.15,-.2],[0,0,.15,-.2]);
  return P}

// ---------- props ----------
export function lantern(){const g=new THREE.Group(),mt=M(0x9c3a1f,{roughness:.45,metalness:.2,emissive:0x3a1206});
  cyl(.13,.15,.09,mt,0,.045,0,g);cyl(.07,.12,.04,mt,0,.11,0,g);
  const gl=mesh(new THREE.SphereGeometry(.115,24,18),new THREE.MeshBasicMaterial({color:0xffa94a,transparent:true,opacity:.34,depthWrite:false,toneMapped:false}),0,.24,0,g);gl.scale.y=1.2;gl.castShadow=false;
  cyl(.05,.085,.06,mt,0,.4,0,g);cyl(.03,.05,.05,mt,0,.45,0,g);
  for(const s of[-1,1]){const w=cyl(.009,.009,.34,mt,s*.135,.26,0,g,8);w.castShadow=false}
  const h=mesh(new THREE.TorusGeometry(.14,.008,8,30,Math.PI),mt,0,.43,0,g);h.castShadow=false;
  const fl=mesh(new THREE.SphereGeometry(.035,14,12),new THREE.MeshBasicMaterial({color:0xfff0b8,toneMapped:false}),0,.22,0,g);fl.scale.y=2;fl.castShadow=false;
  const g1=glow(.6,0xff9a3c,.6,g),g2=glow(2.1,0xff6a14,.2,g);g1.position.y=g2.position.y=.24;
  const li=new THREE.PointLight(0xffa04a,0,14,1.5);li.position.set(0,.3,.0);li.castShadow=true;li.shadow.mapSize.set(512,512);li.shadow.bias=-.004;li.shadow.normalBias=.03;li.shadow.radius=4;g.add(li);
  // metal parts would swallow the light, so they cast nothing
  g.traverse(o=>{if(o.isMesh)o.castShadow=false});
  return{g,li,set(k,t){const f=k*(1+.05*Math.sin(t*9)+.035*Math.sin(t*23+1));li.intensity=6.5*f;li.castShadow=k>.02;fl.visible=k>.03;fl.scale.set(1,2*(.6+.4*k)*(1+.08*Math.sin(t*17)),1);g1.material.opacity=.6*f;g2.material.opacity=.2*f;gl.material.opacity=.08+.28*k}}}
export function charpai(){const g=new THREE.Group(),w=M(0x7a4522);for(const x of[-.55,.55])for(const z of[-1.05,1.05])cyl(.055,.045,.5,w,x,.25,z,g);
  for(const x of[-.55,.55]){const r=cyl(.04,.04,2.1,w,x,.42,0,g);r.rotation.x=Math.PI/2}for(const z of[-1.05,1.05]){const r=cyl(.04,.04,1.1,w,0,.42,z,g);r.rotation.z=Math.PI/2}
  const tx=tex(256,512,(c,W,H)=>{c.fillStyle='#d9bf8c';c.fillRect(0,0,W,H);c.lineWidth=7;for(const[a,b]of[['#8a6a3a',1],['#f1deb2',-1]]){c.strokeStyle=a;for(let i=-H;i<W+H;i+=22){c.beginPath();c.moveTo(i,0);c.lineTo(i+b*H,H);c.stroke()}}});
  box(1.06,.035,2.06,M(0xffffff,{map:tx}),0,.44,0,g);const pw=box(.62,.11,.34,M(0xf2ead8),0,.52,-.8,g);return g}
export function handfan(){const g=new THREE.Group();const st=cyl(.013,.016,.42,M(0x8a5a2b),0,-.2,0,g,8);const tx=tex(256,256,(c,W)=>{c.fillStyle='#e8b23a';c.fillRect(0,0,W,W);for(let r=120;r>10;r-=22){c.strokeStyle=(r/22|0)%2?'#c4281f':'#1f7a5c';c.lineWidth=9;c.beginPath();c.arc(128,128,r,0,7);c.stroke()}});
  const f=cyl(.2,.2,.014,[M(0xc4281f),M(0xffffff,{map:tx}),M(0xffffff,{map:tx})],0,.17,0,g,30);f.rotation.x=Math.PI/2;return g}
export function tv(){const g=new THREE.Group(),wd=M(0x6b3a1c,{roughness:.45});
  box(1.0,.5,.5,M(0x8a5228),0,.25,0,g);for(const s of[-1,1])box(.46,.4,.02,M(0x9c6233),s*.24,.25,.256,g);for(const s of[-1,1])ball(.02,M(0xe0b04a,{metalness:.6,roughness:.3}),s*.05,.25,.28,g,10);
  const cl=mesh(new THREE.CylinderGeometry(.52,.52,.012,40),M(0xf5efe2),0,.507,0,g);cl.scale.z=.55;for(let i=0;i<14;i++){const a=i/13*Math.PI;ball(.03,M(0xf5efe2),Math.cos(a)*.51,.495,.02+Math.sin(a)*.275,g,10)}
  box(.86,.64,.44,wd,0,.84,0,g);box(.62,.5,.02,M(0x191512),-.09,.84,.225,g);
  const T=tex(256,200,()=>{});const sm=new THREE.MeshBasicMaterial({map:T});const sc=mesh(new THREE.SphereGeometry(1,24,16,Math.PI/2-.28,.56,Math.PI/2-.23,.46),sm,0,0,0,g);sc.position.set(-.09,.84,-.74);sc.castShadow=sc.receiveShadow=false;
  for(let i=0;i<2;i++){const k=cyl(.045,.045,.04,M(0xc9b79a,{roughness:.3}),.32,.98-.14*i,.23,g);k.rotation.x=Math.PI/2}for(let i=0;i<5;i++)box(.12,.012,.01,M(0x2a1a10),.32,.68-.03*i,.226,g);
  for(const s of[-1,1]){const a=cyl(.006,.006,.6,M(0xbfc4c8,{metalness:.7,roughness:.3}),s*.17,1.4,-.05,g,6);a.rotation.z=-s*.55}
  const li=new THREE.PointLight(0x9fc4ff,0,4,1.8);li.position.set(-.1,.9,.6);g.add(li);
  return{g,li,draw(t,on){const c=T.userData.c.getContext('2d');c.fillStyle='#07090c';c.fillRect(0,0,256,200);
    if(on>=1){const s=c.createLinearGradient(0,0,0,200);s.addColorStop(0,'#5fb7e8');s.addColorStop(1,'#f3d9a0');c.fillStyle=s;c.fillRect(0,0,256,200);c.fillStyle='#ffdf57';c.beginPath();c.arc(200,48,22,0,7);c.fill();c.fillStyle='#3d9150';c.beginPath();c.ellipse(70,215,150,70,0,0,7);c.fill();const x=40+(t*70)%180,y=138-Math.abs(Math.sin(t*6))*22;c.fillStyle='#d8322c';c.beginPath();c.arc(x,y,24,0,7);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(x-7,y-5,6,0,7);c.arc(x+9,y-5,6,0,7);c.fill();c.fillStyle='#111';c.beginPath();c.arc(x-5,y-5,3,0,7);c.arc(x+11,y-5,3,0,7);c.fill()}
    else if(on>0){c.fillStyle='#e9f3ff';const w=256*on*on,h=Math.max(3,8*on);c.fillRect(128-w/2,100-h/2,w,h)}
    c.fillStyle='rgba(0,0,0,.13)';for(let y=0;y<200;y+=4)c.fillRect(0,y,256,1);T.needsUpdate=true;li.intensity=on>=1?1.6*(1+.15*Math.sin(t*13)):on*.8}}}

// ---------- sets ----------
export function room(){const S=new THREE.Scene();S.background=new THREE.Color(0x07060a);const g=new THREE.Group();S.add(g);
  const fl=tex(512,512,(c,W)=>{c.fillStyle='#7c2f22';c.fillRect(0,0,W,W);c.strokeStyle='#5f2118';c.lineWidth=4;for(let i=0;i<=4;i++){c.strokeRect(i*128,-5,128,W+10);c.strokeRect(-5,i*128,W+10,128)}});fl.wrapS=fl.wrapT=1000;fl.repeat.set(3,3);
  box(9,.1,7,M(0xffffff,{map:fl,roughness:.42}),0,-.05,0,g);
  const wall=tex(1024,1024,(c,W)=>{c.fillStyle='#e9dcb6';c.fillRect(0,0,W,W);c.fillStyle='#4f9a92';c.fillRect(0,640,W,384);c.fillStyle='#7a3b22';c.fillRect(0,630,W,14);for(let i=0;i<260;i++){c.fillStyle=`rgba(90,60,30,${rnd()*.05})`;c.beginPath();c.arc(rnd()*W,rnd()*W,10+rnd()*60,0,7);c.fill()}});
  const wm=M(0xffffff,{map:wall,roughness:.95});box(9,3.6,.1,wm,0,1.8,-2.2,g);const lw=box(7,3.6,.1,wm,-3.1,1.8,1.2,g);lw.rotation.y=Math.PI/2;const rw=box(7,3.6,.1,wm,3.1,1.8,1.2,g);rw.rotation.y=Math.PI/2;
  // rug
  const rg=tex(512,320,(c,W,H)=>{c.fillStyle='#a8241f';c.fillRect(0,0,W,H);['#f0b429','#1f5c7a','#f3e3c0'].forEach((k,i)=>{c.strokeStyle=k;c.lineWidth=12;c.strokeRect(16+i*24,16+i*24,W-32-i*48,H-32-i*48)});c.fillStyle='#f0b429';for(let i=0;i<5;i++){c.save();c.translate(136+i*60,160);c.rotate(.785);c.fillRect(-15,-15,30,30);c.restore()}});box(3,.02,1.9,M(0xffffff,{map:rg}),0,.012,.3,g);
  // calendar, clock, window
  const cal=tex(256,340,(c,W,H)=>{c.fillStyle='#fbf6e8';c.fillRect(0,0,W,H);const s=c.createLinearGradient(0,0,0,200);s.addColorStop(0,'#f08a2a');s.addColorStop(1,'#f8d36a');c.fillStyle=s;c.fillRect(10,10,236,190);c.fillStyle='#c4281f';c.beginPath();c.arc(128,120,46,0,7);c.fill();c.fillStyle='#2f6b4a';c.fillRect(10,150,236,50);c.fillStyle='#b3201a';c.font='bold 60px Hind';c.textAlign='center';c.fillText('1995',128,258);c.fillStyle='#555';for(let i=0;i<21;i++)c.fillRect(28+(i%7)*30,274+(i/7|0)*20,14,8)});
  box(.46,.62,.02,M(0xffffff,{map:cal}),1.12,2.05,-2.13,g);
  const ck=cyl(.21,.21,.05,M(0x7a3b22),-1.0,2.35,-2.12,g,32);ck.rotation.x=Math.PI/2;const cf=cyl(.175,.175,.06,M(0xfdf8ea),-1.0,2.35,-2.115,g,32);cf.rotation.x=Math.PI/2;for(const[a,l]of[[.5,.1],[2.6,.14]]){const h=box(.014,l,.01,M(0x1a1a1a),-1.0+Math.sin(a)*l/2,2.35+Math.cos(a)*l/2,-2.075,g);h.rotation.z=-a}
  const win=new THREE.Group();win.position.set(2.15,1.75,-2.13);g.add(win);box(1.0,1.1,.03,new THREE.MeshBasicMaterial({color:0x16264a}),0,0,0,win);for(const x of[-.5,.5])box(.07,1.2,.08,M(0x6b3a1c),x,0,.02,win);for(const y of[-.56,.56])box(1.07,.07,.08,M(0x6b3a1c),0,y,.02,win);for(let i=1;i<6;i++)box(.018,1.1,.03,M(0x2b2b2b),-.5+i*.167,0,.03,win);
  const moon=ball(.09,new THREE.MeshBasicMaterial({color:0xf4efd8}),.2,.28,.0,win,16);
  // shelf + tube light + fan
  box(1.1,.04,.24,M(0x7a4522),-2.1,1.7,-2.05,g);[0x2e7d6b,0xd98a2b,0xb5352c].forEach((c,i)=>cyl(.07,.08,.22,M(c,{roughness:.35}),-2.4+i*.28,1.83,-2.05,g));
  const tubeM=new THREE.MeshBasicMaterial({color:0xffffff});box(1.15,.07,.06,M(0xe8e8e2),0,2.95,-2.12,g);const tb=cyl(.025,.025,1.05,tubeM,0,2.9,-2.07,g);tb.rotation.z=Math.PI/2;tb.castShadow=false;const tg=glow(2.6,0xe8f4ff,.5,g);tg.position.set(0,2.9,-1.95);tg.scale.set(3.2,1.3,1);
  const fan=new THREE.Group();fan.position.set(0,3.05,.2);g.add(fan);cyl(.13,.13,.12,M(0x8a5a3a),0,0,0,fan);cyl(.02,.02,.6,M(0x8a5a3a),0,.3,0,fan);const bl=new THREE.Group();fan.add(bl);for(let i=0;i<3;i++){const b=new THREE.Group();b.rotation.y=i*2.094;bl.add(b);box(.9,.015,.16,M(0xa8704a),.58,-.02,0,b)}bl.traverse(o=>o.castShadow=false);
  const hemi=new THREE.HemisphereLight(0xffffff,0x9a7a60,1);S.add(hemi);const key=new THREE.SpotLight(0xf2f7ff,60,14,1.05,.7,1.6);key.position.set(1.2,3.3,3.2);key.target.position.set(0,.4,-.6);key.castShadow=true;key.shadow.mapSize.set(1024,1024);key.shadow.bias=-.0006;key.shadow.normalBias=.03;key.shadow.radius=5;S.add(key,key.target);
  const mn=new THREE.DirectionalLight(0x5f86d8,.3);mn.position.set(3,4,2);S.add(mn);const fil=new THREE.DirectionalLight(0xc4d2ff,0);fil.position.set(-.8,1.6,6);S.add(fil);
  const R_={dim:1};return Object.assign(R_,{S,g,fan:bl,win,
    power(k){hemi.intensity=lerp(.95,.8,k);hemi.color.set(k>.4?0xffffff:0x6f8fe0);key.intensity=42*k;key.castShadow=k>.02;key.visible=k>.005;tubeM.color.setScalar(lerp(.12,1,k));tg.material.opacity=.5*k;hemi.intensity*=k>.4?1:R_.dim;mn.intensity=1.25*(1-k)*R_.dim;fil.intensity=1.15*(1-k)*(R_.dim<1?.7:1)}})}

export function rooftop(){const S=new THREE.Scene();const sky=tex(16,512,(c,W,H)=>{const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#050a1e');g.addColorStop(.55,'#14265a');g.addColorStop(.8,'#3a4a86');g.addColorStop(1,'#6d6496');c.fillStyle=g;c.fillRect(0,0,W,H)});S.background=sky;S.fog=new THREE.Fog(0x2a3870,14,42);
  const g=new THREE.Group();S.add(g);
  const rf=tex(512,512,(c,W)=>{c.fillStyle='#8c6f5c';c.fillRect(0,0,W,W);for(let i=0;i<200;i++){c.fillStyle=`rgba(${rnd()>.5?40:220},${rnd()>.5?30:180},140,${rnd()*.05})`;c.beginPath();c.arc(rnd()*W,rnd()*W,8+rnd()*50,0,7);c.fill()}c.strokeStyle='rgba(60,40,30,.35)';c.lineWidth=3;for(let i=0;i<=4;i++){c.strokeRect(i*128,-5,128,W+9);c.strokeRect(-5,i*128,W+9,128)}});rf.wrapS=rf.wrapT=1000;rf.repeat.set(2,2);
  const floor=box(8,.2,7,M(0xffffff,{map:rf,roughness:.6}),0,-.1,0,g);const pm=M(0xc98f63);box(8,.75,.18,pm,0,.37,-3.4,g);box(8.1,.08,.26,M(0xe3b98a),0,.78,-3.4,g);for(const x of[-4,4]){box(.18,.75,7,pm,x,.37,0,g);box(.26,.08,7,M(0xe3b98a),x,.78,0,g)}
  // neighbourhood
  const wins=[];const cols=[0xb07a5a,0x8d8fa8,0xa86a55,0x7a8a92,0xc09a6a,0x9a6f86];
  for(let r=0;r<3;r++)for(let i=0;i<9;i++){const w=1.7+rnd()*1.4,h=2.2+rnd()*2.6+r*.9,x=-13+i*3.2+rnd()*.8+(r%2)*1.2,z=-8-r*4.2,y=-2.6;const b=box(w,h+3,2,M(cols[(i+r*2)%6]),x,y+h/2,z,g);b.castShadow=false;box(w+.1,.1,2.1,M(0xd8b48a),x,y+h+1.5,z,g).castShadow=false;
    for(let a=0;a<2;a++)for(let q=0;q<2;q++){const m=new THREE.MeshBasicMaterial({color:0x10131f});const wx=box(.32,.46,.04,m,x-w*.24+a*w*.48,y+h+.8-q*1.05,z+1.02,g);wx.castShadow=false;const gl=glow(1.1,0xffc46a,0,g);gl.position.set(wx.position.x,wx.position.y,z+1.1);wins.push({m,gl,d:rnd(),x})}
    if(rnd()>.45){const p=cyl(.015,.015,1.1,M(0xaab0b8),x+.4,y+h+2.05,z,g,6);for(let q=0;q<4;q++)box(.5-.08*q,.015,.015,M(0xaab0b8),x+.4,y+h+2.5-.12*q,z,g)}}
  // stars, moon
  const n=520,p=new Float32Array(n*3);for(let i=0;i<n;i++){const a=(rnd()-.5)*2.6-Math.PI/2,e=.12+rnd()*1.35,R=38;p[i*3]=Math.cos(a)*Math.cos(e)*R;p[i*3+1]=Math.sin(e)*R;p[i*3+2]=Math.sin(a)*Math.cos(e)*R}
  const sg=new THREE.BufferGeometry();sg.setAttribute('position',new THREE.BufferAttribute(p,3));const stm=new THREE.PointsMaterial({map:glowT,color:0xfff6dc,size:1.15,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,fog:false});const stars=new THREE.Points(sg,stm);S.add(stars);
  const mo=mesh(new THREE.SphereGeometry(1.25,30,20),new THREE.MeshBasicMaterial({color:0xfaf3da,fog:false}),6.5,13.5,-30,S);mo.castShadow=false;const mg=glow(9,0xaec4ff,.55,S);mg.position.copy(mo.position);mg.material.fog=false;
  // props: matka, clothesline
  const mk=ball(.2,M(0xa8502a),2.9,.24,-2.5,g);mk.scale.y=.95;cyl(.085,.11,.1,M(0xa8502a),2.9,.46,-2.5,g);
  for(const x of[-3.4,3.4])cyl(.03,.03,2.1,M(0x6b4a30),x,1.05,-2.9,g,8);const ln=cyl(.006,.006,6.8,M(0xdddddd),0,2.02,-2.9,g,6);ln.rotation.z=Math.PI/2;const cloth=[];[[0xd9482b,-2.4,.6],[0xf0e6d0,-1.5,.75],[0x2f7a6a,2.2,.62]].forEach(([c,x,w])=>{const m=mesh(new THREE.PlaneGeometry(w,.8,8,6),M(c,{side:2}),x,1.61,-2.9,g);cloth.push(m)});
  const hemi=new THREE.HemisphereLight(0x8aa6ff,0x4a3a4a,.85);S.add(hemi);const mn=new THREE.DirectionalLight(0xa9c0ff,1.5);mn.position.set(4,8,1.5);mn.castShadow=true;mn.shadow.mapSize.set(1024,1024);Object.assign(mn.shadow.camera,{left:-5,right:5,top:5,bottom:-5});mn.shadow.bias=-.0008;mn.shadow.normalBias=.03;mn.shadow.radius=5;S.add(mn);const fill=new THREE.DirectionalLight(0xffd9b8,1.05);fill.position.set(-1.5,2.2,6);S.add(fill);
  return{S,g,floor,stars,moon:mo,wins,
    tick(t){cloth.forEach((m,i)=>{m.rotation.x=.12*Math.sin(t*1.4+i);m.rotation.y=.08*Math.sin(t+i*2)});stm.opacity=.85+.15*Math.sin(t*3)},
    town(k){wins.forEach(w=>{const a=clamp((k-w.d*.75)*8);w.m.color.setRGB(lerp(.05,1,a),lerp(.06,.62,a),lerp(.1,.2,a));w.gl.material.opacity=.5*a});hemi.intensity=.85+.5*k}}}

// flat hand-shadow shapes for the wall: 'dog' (a = mouth open 0..1), 'bird' (a = flap -1..1)
export function handShadow(kind){const g=new THREE.Group(),m=new THREE.MeshBasicMaterial({color:0x140702,transparent:true,opacity:.8,depthWrite:false});const add=(pts,p=g)=>{const s=new THREE.Shape();s.moveTo(...pts[0]);s.splineThru(pts.slice(1).concat([pts[0]]).map(q=>new THREE.Vector2(...q)));const a=new THREE.Mesh(new THREE.ShapeGeometry(s,24),m);p.add(a);return a};
  if(kind==='dog'){add([[-.25,-.95],[-.32,-.2],[-.25,.18],[-.13,.42],[-.02,.72],[.1,.42],[.22,.34],[.55,.24],[.86,.14],[.9,.05],[.5,-.03],[.24,-.1],[.2,-.4],[.25,-.95]]);const j=new THREE.Group();j.position.set(.2,-.08,0);g.add(j);add([[0,-.02],[.25,0],[.5,.02],[.56,-.03],[.45,-.12],[.2,-.17],[0,-.12]],j);
    const eye=new THREE.Mesh(new THREE.CircleGeometry(.035,16),new THREE.MeshBasicMaterial({color:0xe9a55a}));eye.position.set(.28,.17,.003);g.add(eye);return{g,m,set(a){j.rotation.z=-.5*a}}}
  const w=[-1,1].map(s=>{const q=new THREE.Group();g.add(q);add([[0,-.08],[s*.2,.14],[s*.5,.34],[s*.86,.4],[s*.8,.3],[s*.74,.24],[s*.68,.17],[s*.56,.1],[s*.48,0],[s*.3,-.06],[s*.14,-.16]],q);return q});add([[-.09,-.16],[-.07,.12],[0,.27],[.07,.12],[.09,-.16],[0,-.36]]);return{g,m,set(a){w[0].rotation.z=-.55*a;w[1].rotation.z=.55*a}}}

export function cam(c,pos,look,fov=42){c.position.set(...pos);c.fov=fov;c.lookAt(...look);c.updateProjectionMatrix()}
export const path=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k));

// ---------- ep02 additions: antenna, snowy TV, owl, chai glass, night house (closed front or cutaway) ----------
// rooftop TV antenna on a pole; .set(a) turns the head, pole stands at the group origin
export function antenna(h=1.95){const g=new THREE.Group(),al=M(0xd3dae2,{metalness:.35,roughness:.35,emissive:0x2a313c}),hd=new THREE.Group();cyl(.03,.034,h,al,0,h/2,0,g,10);box(.3,.08,.3,M(0x8b7f78),0,.04,0,g);
  hd.position.y=h-.06;g.add(hd);const tl=new THREE.Group();tl.rotation.x=.62;hd.add(tl);const bm=cyl(.022,.022,1.3,al,0,0,0,tl,8);bm.rotation.z=Math.PI/2;
  [-.6,-.36,-.12,.12,.36,.6].forEach((x,i)=>{const e=cyl(.016,.016,1.05-.1*i,al,x,.025,0,tl,8);e.rotation.x=Math.PI/2});const fd=mesh(new THREE.TorusGeometry(.09,.014,8,20),al,-.36,.05,0,tl);fd.rotation.x=Math.PI/2;ball(.04,M(0xc4281f),0,0,0,hd,12);
  const w=cyl(.008,.008,h*.8,M(0x1a1a1a),.045,h*.42,.02,g,6);w.castShadow=false;return{g,hd,set(a){hd.rotation.y=a}}}
// tv() with a signal level: draw(t, 0 = only snow .. 1 = clear picture)
export function snowTV(){const v=tv();let T;v.g.traverse(o=>{if(!T&&o.material&&o.material.map&&o.material.map.userData.c&&o.geometry.type==='SphereGeometry'){T=o.material.map;o.position.z=-.69}});
  return{g:v.g,li:v.li,draw(t,sig){v.draw(t,1);if(sig>=.995)return;const c=T.userData.c.getContext('2d'),n=1-clamp(sig);let s=(Math.floor(t*15)*7919+13)|0;const r=()=>{s=(s*1103515245+12345)&0x7fffffff;return s/0x7fffffff};
    c.fillStyle=`rgba(70,76,88,${.93*n})`;c.fillRect(0,0,256,200);for(let y=0;y<200;y+=5)for(let x=0;x<256;x+=5){const q=r();if(q<n*.86){const b=r()*255|0;c.fillStyle=`rgb(${b},${b},${Math.min(255,b+12)})`;c.fillRect(x,y,5,4)}}
    c.fillStyle=`rgba(255,255,255,${.35*n})`;c.fillRect(0,(t*150)%240-30,256,18);T.needsUpdate=true;v.li.intensity=1.5*(.8+.35*Math.sin(t*37)*n)}}}
// a small round owl; .set(t, flap 0..1)
export function owl(){const g=new THREE.Group(),b=M(0x9a6a3e),l=M(0xe9cfa2),k=M(0x120c0a,{roughness:.25});const bd=ball(.13,b,0,.14,0,g);bd.scale.set(1,1.12,.95);const be=ball(.1,l,0,.11,.05,g);be.scale.set(.95,1.05,.9);const hd=new THREE.Group();hd.position.set(0,.3,0);g.add(hd);ball(.115,b,0,0,0,hd);const ey=[];
  for(const s of[-1,1]){const d=ball(.058,M(0xfff3cf),s*.048,.008,.078,hd,16);d.scale.z=.55;const p=ball(.03,k,s*.046,.008,.108,hd,12);p.scale.z=.5;ey.push(d,p);const t=mesh(new THREE.ConeGeometry(.032,.085,10),b,s*.075,.11,0,hd);t.rotation.z=-s*.35;const f=ball(.025,M(0xe39a2d),s*.05,.012,.06,g,8);f.scale.z=1.5}
  const bk=mesh(new THREE.ConeGeometry(.02,.05,8),M(0xe39a2d),0,-.03,.12,hd);bk.rotation.x=1.9;const W=[-1,1].map(s=>{const q=new THREE.Group();q.position.set(s*.11,.2,0);g.add(q);const w=ball(.09,M(0x7c5230),s*.02,-.07,-.01,q,14);w.scale.set(.4,1.15,.8);return q});
  return{g,hd,set(t,f=0){W[0].rotation.z=-f*(1.5+.8*Math.sin(t*26));W[1].rotation.z=-W[0].rotation.z;const c=(t%2.3)<.12?.12:1;ey.forEach(e=>e.scale.y=c)}}}
// steel tumbler of chai with steam; .set(t)
export function chai(){const g=new THREE.Group();cyl(.062,.048,.15,M(0xd9dee2,{metalness:.55,roughness:.25,emissive:0x30343a}),0,.075,0,g);cyl(.055,.055,.01,M(0xa8683a),0,.148,0,g);const st=[0,1,2].map(()=>glow(.16,0xffffff,.2,g));return{g,set(t){st.forEach((s,i)=>{const p=(t*.5+i/3)%1;s.position.set(.03*Math.sin(t*2+i*2),.18+p*.32,0);s.material.opacity=.26*Math.sin(p*Math.PI)})}}}
// one-storey house at night. open=true: dolls'-house cutaway (room below, roof with railing above). open=false: front wall with a big window. Roof floor is at y=H.RY
export function nightHouse(open=true){const S=new THREE.Scene();const g=new THREE.Group();S.add(g);const RH=1.8,RY=RH+.14,W=4.5,D=2.3;
  S.background=tex(16,512,(c,w,H)=>{const q=c.createLinearGradient(0,0,0,H);q.addColorStop(0,'#060b24');q.addColorStop(.5,'#1a2b66');q.addColorStop(.75,'#4a4b8c');q.addColorStop(1,'#7a5f92');c.fillStyle=q;c.fillRect(0,0,w,H)});
  const st=[];for(let i=0;i<150;i++){const s=glow(.1+rnd()*.17,0xfff4d8,.9,S);s.position.set((rnd()-.5)*22,1.5+rnd()*13,-9);st.push({s,p:rnd()*6})}const mo=mesh(new THREE.SphereGeometry(.5,26,18),new THREE.MeshBasicMaterial({color:0xfaf3da}),-2.3,6.4,-8,S);mo.castShadow=false;glow(3.4,0xaec4ff,.5,S).position.copy(mo.position);
  const cols=[0x6f5b7c,0x5b668c,0x7a5a62,0x55708a];for(let i=0;i<8;i++){const w=1.5+rnd()*.7,h=1.7+rnd()*1.3,x=-7+i*2;const b=box(w,h,1,M(cols[i%4]),x,h/2,-5.5,g);b.castShadow=false;for(let q=0;q<2;q++)box(.26,.36,.03,new THREE.MeshBasicMaterial({color:rnd()>.35?0xffc266:0x1a1d33}),x-w*.22+q*w*.44,h-.5,-4.98,g).castShadow=false}
  box(26,.1,34,M(0x57483f,{roughness:.95}),0,-.12,3,g);box(W+.5,.12,D+1.1,M(0xb98a63),0,-.05,.35,g);
  const wl=M(0x57a69a),cr=M(0xeed9a8),pk=M(0xd98a6a),rl=M(0xf0dcae);
  const side=tex(256,256,(c,w)=>{c.fillStyle='#efdfb4';c.fillRect(0,0,w,w);c.fillStyle='#5aa79b';c.fillRect(0,165,w,91);c.fillStyle='#8a4526';c.fillRect(0,160,w,7)}),im=M(0xffffff,{map:side,roughness:.95});
  box(W,RH,.1,im,0,RH/2,-D/2,g);for(const s of[-1,1])box(.12,RH,D,open?im:pk,s*W/2,RH/2,0,g);box(W,.04,D,M(0x8f3a2a),0,.0,0,g);box(W+.3,.14,D+.3,cr,0,RH+.07,0,g);
  const rail=(z)=>{box(W+.2,.05,.06,rl,0,RY+.46,z,g);for(let i=0;i<=16;i++)box(.035,.45,.035,rl,-W/2+i*W/16,RY+.23,z,g)};rail(-D/2);rail(D/2+.05);for(const s of[-1,1]){box(.05,.05,D,rl,s*(W/2+.05),RY+.46,0,g);for(let i=0;i<=7;i++)box(.035,.45,.035,rl,s*(W/2+.05),RY+.23,-D/2+i*D/7,g)}
  const lamp=new THREE.PointLight(0xffc98a,open?9:7,7,1.5);lamp.position.set(.3,RH-.25,.45);lamp.castShadow=true;lamp.shadow.mapSize.set(512,512);lamp.shadow.bias=-.004;lamp.shadow.normalBias=.03;g.add(lamp);
  if(open){ball(.06,new THREE.MeshBasicMaterial({color:0xfff0c0}),.3,RH-.16,0,g,14).castShadow=false;glow(.9,0xffc070,.6,g).position.set(.3,RH-.16,.05);box(.5,.36,.02,M(0xc4563a),.2,1.25,-D/2+.07,g);box(.42,.28,.022,M(0xf4d48a),.2,1.25,-D/2+.072,g)}
  else{const z=D/2,x0=-.72,x1=.72,y0=.62,y1=1.62;box(W/2+x0,RH,.12,pk,(-W/2+x0)/2,RH/2,z,g);box(W/2-x1,RH,.12,pk,(W/2+x1)/2,RH/2,z,g);box(x1-x0,y0,.12,pk,0,y0/2,z,g);box(x1-x0,RH-y1,.12,pk,0,(RH+y1)/2,z,g);
    const wd=M(0x2f7a6a);for(const x of[x0,x1])box(.08,y1-y0+.1,.18,cr,x,(y0+y1)/2,z+.02,g);box(x1-x0+.2,.08,.26,cr,0,y0-.02,z+.05,g);box(x1-x0+.2,.08,.2,cr,0,y1+.02,z+.03,g);
    for(const s of[-1,1]){const h=new THREE.Group();h.position.set(s*.76,(y0+y1)/2,z+.1);h.rotation.y=s*-.45;g.add(h);box(.52,.98,.04,wd,s*.28,0,0,h);for(let i=0;i<6;i++)box(.42,.03,.05,M(0x3f9a86),s*.28,-.36+i*.145,.01,h)}
    for(const s of[-1,1]){const p=cyl(.16,.11,.26,M(0xb0532e),s*1.62,.14,z+.42,g);for(let i=0;i<9;i++)ball(.1,M(0x3f8a4a),s*1.62+Math.cos(i*2.4)*.11,.36+.05*(i%4),z+.42+Math.sin(i*2.4)*.1,g,10)}}
  const he=new THREE.HemisphereLight(0x9ab0ff,0x6a5060,1.15);S.add(he);const mn=new THREE.DirectionalLight(0xb4c8ff,1.5);mn.position.set(-4,8,5);mn.castShadow=true;mn.shadow.mapSize.set(1024,1024);Object.assign(mn.shadow.camera,{left:-4,right:4,top:5,bottom:-4});mn.shadow.bias=-.0008;mn.shadow.normalBias=.03;S.add(mn);const f=new THREE.DirectionalLight(0xffdcb8,1.15);f.position.set(1.5,2.5,7);S.add(f);
  return{S,g,RY,W,D,lamp,tick(t){st.forEach(q=>q.s.material.opacity=.65+.35*Math.sin(t*2.2+q.p))}}}

// ---------- ep03 additions: cassettes, VCR, cycle rickshaw, mohalla hall (seen from the TV's side) ----------
// VHS-style cassette with our own label; txt = number or word
export function cassette(txt='१',col='#d8452e'){const g=new THREE.Group();box(.42,.075,.24,M(0x26221f,{roughness:.4}),0,.0375,0,g);const face=tex(256,48,(c,W,H)=>{c.fillStyle='#f7eed6';c.fillRect(0,0,W,H);c.fillStyle=col;c.fillRect(0,0,58,H);c.fillRect(W-58,0,58,H);c.fillStyle='#2a1a10';c.font='bold 40px Hind';c.textAlign='center';c.textBaseline='middle';c.fillText(txt,W/2,H/2+4)});
  box(.36,.055,.006,M(0xffffff,{map:face}),0,.0375,.122,g);box(.3,.004,.15,M(0xf7eed6),0,.077,0,g);for(const s of[-1,1])cyl(.035,.035,.004,M(0x5a5048),s*.08,.08,0,g,16);return g}
// VCR: .slot(k) opens the flap, .set(t) blinks the clock. Front faces +z, origin at the bottom centre
export function vcr(){const g=new THREE.Group(),b=M(0x4a4d55,{roughness:.4,metalness:.15}),si=M(0xb9bec6,{roughness:.35,metalness:.3});box(.8,.19,.5,b,0,.1,0,g);box(.8,.02,.5,si,0,.2,0,g);box(.78,.05,.012,si,0,.035,.252,g);
  box(.46,.085,.012,M(0x0c0c0e),-.12,.125,.25,g);const fp=new THREE.Group();fp.position.set(-.12,.168,.26);g.add(fp);box(.46,.085,.012,M(0x2c2e34,{roughness:.3}),0,-.043,0,fp);
  const ck=tex(128,56,(c)=>{c.fillStyle='#04140c';c.fillRect(0,0,128,56);c.fillStyle='#4dffa0';c.font='bold 44px Hind';c.textAlign='center';c.textBaseline='middle';c.fillText('12:00',64,32)}),cm=new THREE.MeshBasicMaterial({map:ck,toneMapped:false});const cd=mesh(new THREE.PlaneGeometry(.19,.083),cm,.255,.13,.258,g);cd.castShadow=false;
  for(let i=0;i<5;i++)box(.05,.022,.02,M(i===1?0xd8322c:0x2a2c32),-.24+i*.075,.037,.262,g);return{g,slot(k){fp.rotation.x=-1.25*k},set(t){cm.color.setScalar((t%1)<.62?1:.18)}}}
// ring of marigolds
export function garland(rx=.4,ry=.2,n=26){const g=new THREE.Group(),a=M(0xff8a1c,{roughness:.9}),b=M(0xffc22e,{roughness:.9});for(let i=0;i<n;i++){const q=i/n*Math.PI*2;ball(.042,i%3?a:b,Math.cos(q)*rx,Math.sin(q)*ry,0,g,8)}return g}
// cycle rickshaw driving towards +x; .roll(angle). Seat top y=.72 at x=-.42, saddle y=.8 at x=.42
export function rickshaw(){const g=new THREE.Group(),rd=M(0xc4322a,{roughness:.45}),ye=M(0xf2b632,{roughness:.5}),mt=M(0xc4ccd4,{metalness:.4,roughness:.35}),bk=M(0x1c1a1c),W=[];
  const wh=(x,z,r=.33)=>{const w=new THREE.Group();w.position.set(x,r,z);g.add(w);mesh(new THREE.TorusGeometry(r-.03,.028,8,30),bk,0,0,0,w);for(let i=0;i<6;i++){const s=cyl(.007,.007,(r-.03)*2,mt,0,0,0,w,5);s.rotation.z=i*Math.PI/6;s.castShadow=false}const h=cyl(.04,.04,.09,mt,0,0,0,w,12);h.rotation.x=Math.PI/2;W.push(w)};wh(-.5,-.46);wh(-.5,.46);wh(1.02,0);
  box(.72,.09,.8,rd,-.44,.5,0,g);box(.5,.13,.72,ye,-.44,.65,0,g);const bc=box(.1,.62,.74,ye,-.74,.92,0,g);bc.rotation.z=.12;box(.36,.05,.7,rd,.06,.36,0,g);for(const s of[-1,1]){const f=box(.7,.03,.14,ye,-.5,.72,s*.47,g);f.castShadow=false}
  for(let i=0;i<6;i++){const a=i/5*1.35+.05,m=mesh(new THREE.TorusGeometry(.43,.03,6,20,Math.PI),i%2?rd:ye,-.78+Math.sin(a)*.14*2-.12,1.18+i*.075,0,g);m.rotation.y=Math.PI/2;m.scale.set(1,.55+.09*i,3);m.castShadow=false}
  const bar=(x0,y0,x1,y1)=>{const l=Math.hypot(x1-x0,y1-y0),b=cyl(.026,.026,l,rd,(x0+x1)/2,(y0+y1)/2,0,g,8);b.rotation.z=Math.atan2(y1-y0,x1-x0)-Math.PI/2};bar(0,.42,.45,.4);bar(.45,.4,.9,.86);bar(.45,.4,.4,.74);bar(.4,.7,.88,.8);bar(.88,.92,1.02,.33);
  const sd=ball(.12,bk,.4,.78,0,g,14);sd.scale.set(1.2,.4,.8);const hb=cyl(.02,.02,.6,mt,.82,1.0,0,g,8);hb.rotation.x=Math.PI/2;ball(.05,mt,.86,1.03,.12,g,12);const la=ball(.06,new THREE.MeshBasicMaterial({color:0xffe2a0}),.98,.86,0,g,12);la.castShadow=false;const gl=glow(.7,0xffc060,.6,g);gl.position.set(1.02,.86,0);
  for(let i=0;i<8;i++)ball(.035,i%2?M(0xff8a1c):M(0xffd23e),-.36,1.98+.07*Math.sin(i/7*Math.PI),-.36+i*.103,g,8);return{g,roll(a){W.forEach(w=>{w.rotation.z=-a})}}}
// big room seen from the TV: audience faces +z, camera sits behind the set. .flick(t,k) screen light, .day(k) morning. Window opening x -.62...62, y 1.62..2.62 at z=H.BZ
export function hall(){const S=new THREE.Scene();S.background=new THREE.Color(0x101a3c);const g=new THREE.Group();S.add(g);const BZ=-2.1,W=5;
  const wt=tex(256,512,(c,w,H)=>{c.fillStyle='#e7c98f';c.fillRect(0,0,w,H);c.fillStyle='#3f7f8c';c.fillRect(0,330,w,182);c.fillStyle='#8a3f26';c.fillRect(0,322,w,10)}),wm=M(0xffffff,{map:wt,roughness:.95}),up=M(0xe7c98f,{roughness:.95}),lo=M(0x3f7f8c,{roughness:.95});
  const x0=-.72,x1=.72,y0=1.62,y1=2.68,HH=3.6;for(const s of[-1,1]){const w=(W/2-x1);box(w,HH,.12,wm,s*(x1+w/2),HH/2,BZ,g)}box(x1-x0,1.27,.12,lo,0,.635,BZ,g);box(x1-x0,.06,.125,M(0x8a3f26),0,1.3,BZ,g);box(x1-x0,y0-1.33,.12,up,0,(y0+1.33)/2,BZ,g);box(x1-x0,HH-y1,.12,up,0,(HH+y1)/2,BZ,g);
  const wd=M(0x7a3f1c,{roughness:.6});for(const x of[x0,x1])box(.09,y1-y0+.12,.2,wd,x,(y0+y1)/2,BZ+.02,g);for(const y of[y0,y1])box(x1-x0+.18,.09,.24,wd,0,y,BZ+.04,g);for(const s of[-1,1]){const h=new THREE.Group();h.position.set(s*.78,(y0+y1)/2,BZ+.1);h.rotation.y=s*-.3;g.add(h);box(.6,1.04,.04,M(0x2f8a74),s*.32,0,0,h);for(let i=0;i<6;i++)box(.5,.03,.05,M(0x48a88f),s*.32,-.38+i*.15,.01,h)}
  for(const s of[-1,1]){const w=box(6,HH,.1,wm,s*W/2,HH/2,.9,g);w.rotation.y=Math.PI/2}
  const fl=tex(256,256,(c,w)=>{c.fillStyle='#8a4a34';c.fillRect(0,0,w,w);c.strokeStyle='#6d3626';c.lineWidth=5;c.strokeRect(0,0,128,128);c.strokeRect(128,128,128,128)});fl.wrapS=fl.wrapT=1000;fl.repeat.set(4,5);box(W,.1,7,M(0xffffff,{map:fl,roughness:.6}),0,-.05,1.2,g);
  const dr=tex(512,512,(c,w)=>{['#b8322a','#f1c95a','#25607c','#f3e6c8','#b8322a','#2f7a5a'].forEach((k,i,a)=>{for(let q=0;q<3;q++){c.fillStyle=k;c.fillRect(0,(q*a.length+i)*w/18,w,w/18+1)}})});box(3.5,.025,3,M(0xffffff,{map:dr,roughness:.95}),0,.012,.4,g);
  box(3,.46,.75,M(0x7a4522),0,.23,-1.05,g);box(3.04,.07,.8,M(0xd9688a),0,.49,-1.05,g);
  // back of the TV on its table, along the bottom of the frame
  const bk=new THREE.Group();bk.position.set(0,0,3.1);g.add(bk);box(1.3,.3,.5,M(0x5a3018),0,.15,0,bk);box(.86,.5,.4,M(0x3a241a),0,.55,0,bk);const cn=box(.5,.32,.2,M(0x241712),0,.55,.26,bk);for(let i=0;i<6;i++)box(.34,.014,.02,M(0x0d0806),0,.45+i*.04,.37,bk);
  const he=new THREE.HemisphereLight(0xa9b8ff,0x7a5446,1.0);S.add(he);const tvL=new THREE.SpotLight(0x9fc8ff,30,12,1.1,.8,1.3);tvL.position.set(0,1.5,3.4);tvL.target.position.set(0,1.0,-1);tvL.castShadow=true;tvL.shadow.mapSize.set(1024,1024);tvL.shadow.bias=-.0008;tvL.shadow.normalBias=.03;tvL.shadow.radius=5;S.add(tvL,tvL.target);
  const wa=new THREE.PointLight(0xffb066,7,7,1.5);wa.position.set(-1.6,2.7,.2);S.add(wa);const wf=new THREE.PointLight(0xffd0a0,1.6,3,1.4);wf.position.set(0,2.5,BZ+.9);S.add(wf);const sun=new THREE.DirectionalLight(0xffe0b0,0);sun.position.set(2.5,4,5);S.add(sun);
  const mo=ball(.2,new THREE.MeshBasicMaterial({color:0xfaf3da}),.42,2.62,-5,S,18);mo.castShadow=false;const N=new THREE.Color(0x101a3c),D=new THREE.Color(0x9fd4f2),CA=new THREE.Color(0x8fbcff),CB=new THREE.Color(0xffc9a0),CD=new THREE.Color(0xffffff);
  const H={S,g,BZ,back:bk,moon:mo,_d:0,day(k){H._d=k;S.background.copy(N).lerp(D,k);sun.intensity=2.1*k;he.intensity=1+.9*k;he.color.set(k>.5?0xffffff:0xa9b8ff);wa.intensity=7*(1-k);mo.visible=k<.5},
    flick(t,k=1){const q=Math.floor(t*2.3),h=((q*7919+13)%97)/97;tvL.color.copy(CA).lerp(CB,h);if(H._d>.5)tvL.color.copy(CD);tvL.intensity=H._d>.5?14:(26+10*h+3*Math.sin(t*19))*k}};return H}
// bedsheet: .set(k) pulls it over a sleeper, hem to chest
export function chadar(w=1.5,col=0x3f8f86){const T=tex(256,256,(c,W)=>{c.fillStyle='#'+col.toString(16).padStart(6,'0');c.fillRect(0,0,W,W);c.fillStyle='#f6dfa0';for(let y=0;y<6;y++)for(let x=0;x<6;x++){c.beginPath();c.arc(22+x*42+(y%2)*10,22+y*42,8,0,7);c.fill()}c.strokeStyle='#d8452e';c.lineWidth=16;c.strokeRect(6,6,W-12,W-12)}),geo=new THREE.PlaneGeometry(w,1.25,28,24),m=mesh(geo,M(0xffffff,{map:T,side:2,roughness:.95}),0,0,0),b=geo.attributes.position.array.slice();
  return{g:m,set(k,t=0,lift=0){const p=geo.attributes.position;for(let i=0;i<p.count;i++){const x=b[i*3],v=(b[i*3+1]+.625)/1.25;/* v 0 = floor hem, 1 = chest edge */const u=v*k,edge=1-Math.pow(Math.abs(x)/(w/2),4)*.45;const y=.04+Math.sin(Math.min(1,u*1.05)*Math.PI/2)*.62*edge+.012*Math.sin(x*16+v*3)+lift*v*(.5+.05*Math.sin(t*9+x*5));const z=.62-u*.5+.05*Math.cos(x*9)*(1-v)+lift*v*.25;p.setXYZ(i,x,y,z)}p.needsUpdate=true;geo.computeVertexNormals()}}}
// floating letter for snoring
export function zed(s='Z'){const T=tex(128,128,c=>{c.font='bold 110px Hind';c.textAlign='center';c.textBaseline='middle';c.lineWidth=12;c.strokeStyle='rgba(20,10,30,.8)';c.strokeText(s,64,70);c.fillStyle='#ffe9b0';c.fillText(s,64,70)});const q=new THREE.Sprite(new THREE.SpriteMaterial({map:T,transparent:true,depthWrite:false,depthTest:false,toneMapped:false}));return q}

// ---------- ep04 additions: handmade cards, sketch pens, glitter, classroom, tin trunk, school bag, reach() ----------
// two-bone reach: puts the hand of person p (side 'L'|'R') at world point [x,y,z]; call after put() and arms()
export function reach(p,side,w){const A=p[side],a=-A.el.position.y,b=-A.h.position.y;p.g.updateMatrixWorld(true);const v=p.body.worldToLocal(new THREE.Vector3(...w)).sub(A.sh.position),d=clamp(v.length(),.06,a+b-.004),q=Math.PI-Math.acos(clamp((a*a+b*b-d*d)/(2*a*b),-1,1));A.el.rotation.set(-q,0,0);const h=new THREE.Vector3(0,-a-b*Math.cos(q),b*Math.sin(q)).normalize();A.sh.quaternion.setFromUnitVectors(h,v.normalize())}
const INK=['#e23b2e','#f39a1f','#1f9a56','#1f6fc4','#8a35b0','#e0459a'];
// felt-pen line: slightly shaky polyline
function felt(c,pts,col,w=7,close){c.strokeStyle=col;c.lineWidth=w;c.lineCap=c.lineJoin='round';c.beginPath();pts.forEach(([x,y],i)=>{const a=x+(rnd()-.5)*3,b=y+(rnd()-.5)*3;i?c.lineTo(a,b):c.moveTo(a,b)});if(close)c.closePath();c.stroke()}
const flower=(c,x,y,r,col)=>{for(let i=0;i<6;i++){const a=i*Math.PI/3;c.fillStyle=col;c.beginPath();c.arc(x+Math.cos(a)*r*.7,y+Math.sin(a)*r*.7,r*.48,0,7);c.fill()}c.fillStyle='#ffcf3a';c.beginPath();c.arc(x,y,r*.42,0,7);c.fill()};
const heart=(c,x,y,s,col)=>{c.fillStyle=col;c.beginPath();c.moveTo(x,y+s*.9);c.bezierCurveTo(x-s*1.5,y-s*.1,x-s*.7,y-s*1.05,x,y-s*.35);c.bezierCurveTo(x+s*.7,y-s*1.05,x+s*1.5,y-s*.1,x,y+s*.9);c.fill()};
// child's drawings, 496x400: 'saal' 'scene' 'madam' 'dost' 'dadi' 'blank'
export function cardArt(kind,paper='#fff8e6',v=0){return tex(496,400,(c,W,H)=>{c.fillStyle=paper;c.fillRect(0,0,W,H);const T=(s,x,y,z,col)=>{c.font=`bold ${z}px Hind`;c.textAlign='center';c.textBaseline='middle';c.lineWidth=z*.16;c.strokeStyle='#fff';c.lineJoin='round';c.strokeText(s,x,y);c.fillStyle=col;c.fillText(s,x,y)};
  const rim=()=>{for(let i=0;i<30;i++){const p=i/30*2*(W+H-60);let x,y;if(p<W-30)x=15+p,y=15;else if(p<W+H-60)x=W-15,y=15+p-(W-30);else if(p<2*W+H-90)x=W-15-(p-(W+H-60)),y=H-15;else x=15,y=H-15-(p-(2*W+H-90));c.fillStyle=INK[i%6];c.beginPath();c.arc(x,y,8,0,7);c.fill()}};
  if(kind==='scene'){c.fillStyle='#cfeaf7';c.fillRect(0,0,W,215);c.fillStyle='#ffd23c';c.beginPath();c.arc(248,178,52,0,7);c.fill();for(let i=0;i<9;i++){const a=Math.PI+i*Math.PI/8;felt(c,[[248+Math.cos(a)*66,178+Math.sin(a)*66],[248+Math.cos(a)*104,178+Math.sin(a)*104]],'#f3871f',8)}
    c.fillStyle='#8a6238';for(const[a,b,d]of[[-10,130,250],[246,372,506]]){c.beginPath();c.moveTo(a,222);c.lineTo(b,72);c.lineTo(d,222);c.fill();felt(c,[[a,222],[b,72],[d,222]],'#4a2f18',7)}c.fillStyle='#6cbf4d';c.fillRect(0,215,W,H);c.fillStyle='#3f9be0';c.beginPath();c.moveTo(232,218);c.lineTo(264,218);c.quadraticCurveTo(230,300,330,H);c.lineTo(170,H);c.quadraticCurveTo(200,300,232,218);c.fill();
    c.fillStyle='#e9a052';c.fillRect(52,268,92,76);c.fillStyle='#c8362a';c.beginPath();c.moveTo(36,272);c.lineTo(98,216);c.lineTo(160,272);c.fill();c.fillStyle='#5a3218';c.fillRect(84,300,28,44);c.fillStyle='#7a4a22';c.fillRect(402,282,20,72);c.fillStyle='#1f8a3f';for(const[x,y]of[[412,250],[384,272],[440,272]]){c.beginPath();c.arc(x,y,34,0,7);c.fill()}for(const[x,y]of[[60,60],[112,40],[440,48]])felt(c,[[x-18,y-8],[x,y+4],[x+18,y-8]],'#222',5);felt(c,[[4,4],[W-4,4],[W-4,H-4],[4,H-4]],INK[v%6],14,1)}
  if(kind==='saal'){for(let i=0;i<18;i++){const a=i*Math.PI/9;felt(c,[[248+Math.cos(a)*50,350+Math.sin(a)*50],[248+Math.cos(a)*600,350+Math.sin(a)*600]],i%2?'#ffe08a':'#ffd0c4',26)}c.fillStyle='#ffc21f';c.beginPath();c.arc(248,372,82,0,7);c.fill();T('नया साल',248,118,112,'#d8281f');T('मुबारक',248,232,84,'#1f6fc4');flower(c,70,322,36,'#e0459a');flower(c,426,322,36,'#8a35b0');rim()}
  if(kind==='madam'){T('मैडम',248,92,96,'#8a2f9a');for(const[x,y,q]of[[150,226,'#e23b2e'],[248,196,'#f39a1f'],[346,226,'#e0459a']]){felt(c,[[x,y],[248,366]],'#1f8a3f',9);flower(c,x,y,46,q)}rim()}
  if(kind==='dost'){T('पक्का दोस्त',248,72,72,'#d8281f');for(const[x,q,h]of[[172,'#e5532d',1],[324,'#1f9a56',1]]){c.fillStyle='#c98a56';c.beginPath();c.arc(x,186,38,0,7);c.fill();c.fillStyle='#1a120e';c.beginPath();c.arc(x,176,40,Math.PI,0);c.fill();for(const e of[-13,13]){c.beginPath();c.arc(x+e,190,5,0,7);c.fill()}felt(c,[[x-13,204],[x,212],[x+13,204]],'#7a1f14',5);c.fillStyle=q;c.fillRect(x-28,226,56,72);felt(c,[[x-14,298],[x-16,356]],'#2b4a86',13);felt(c,[[x+14,298],[x+16,356]],'#2b4a86',13)}felt(c,[[200,246],[296,246]],'#c98a56',13);felt(c,[[144,244],[96,206]],'#c98a56',12);felt(c,[[352,244],[400,206]],'#c98a56',12);heart(c,248,150,26,'#e23b2e');rim()}
  if(kind==='dadi'){heart(c,248,222,142,'#ee5a6a');heart(c,248,216,112,'#ffd9dc');T('दादी',248,208,104,'#b8231c');flower(c,62,70,34,'#f39a1f');flower(c,434,70,34,'#8a35b0');flower(c,62,336,34,'#1f6fc4');flower(c,434,336,34,'#e0459a')}
})}
// folding card, centre origin, faces +z. .open(k) swings the cover to the left; inside shows `ins` art
export function card(kind='saal',{w=.62,h=.5,paper,ins='dost',v=0}={}){const g=new THREE.Group(),bk=M(0xf6e7c4),e=(m)=>[bk,bk,bk,bk,m,bk],f=(k,p)=>M(0xffffff,{map:cardArt(k,p,v),roughness:.9,emissive:0xffffff,emissiveMap:null,emissiveIntensity:0});
  const mk=(k,p)=>{const m=f(k,p);m.emissive=new THREE.Color(0x2a2620);m.emissiveMap=m.map;m.emissive.set(0x555555);m.emissiveIntensity=.8;return m};box(w,h,.012,e(mk(ins,'#fff3d0')),0,0,0,g);const hg=new THREE.Group();hg.position.set(-w/2,0,.013);g.add(hg);box(w,h,.01,e(mk(kind,paper)),w/2,0,0,hg);return{g,open(k){hg.rotation.y=-2.7*k}}}
// live drawing paper: .draw(k) paints a rainbow and flowers up to progress k; k<=0 shows only dry scratches
export function paper(w=.72,h=.56){const T=tex(496,400,()=>{}),m=M(0xffffff,{map:T,roughness:.95,emissive:0x555555,emissiveIntensity:.7});m.emissiveMap=T;const g=new THREE.Group(),b=M(0xf6e7c4);box(w,h,.014,[b,b,b,b,m,b],0,0,0,g);let last=-9;
  const pos=k=>{const n=6*clamp(k,0,.9999),i=n|0,f=n-i,r=170-i*20,a=i%2?-Math.PI*f:-Math.PI*(1-f);return[248+Math.cos(a)*r,300+Math.sin(a)*r]};const W=q=>[(q[0]/496-.5)*w,(.5-q[1]/400)*h];
  return{g,tip:k=>W(pos(k)),draw(k,dry=1){const s=Math.round(k*200);if(s===last)return;last=s;const c=T.userData.c.getContext('2d');c.fillStyle='#fff8e6';c.fillRect(0,0,496,400);c.strokeStyle='rgba(120,100,80,.28)';c.lineWidth=5;c.beginPath();for(let i=0;i<30;i++)c.lineTo(110+i*9,160+(i%2?26:-26));if(dry)c.stroke();c.lineCap='butt';for(let i=0;i<6;i++){const f=clamp(k*6-i);if(f<=0)continue;c.strokeStyle=INK[i];c.lineWidth=21;c.beginPath();i%2?c.arc(248,300,170-i*20,0,-Math.PI*f,true):c.arc(248,300,170-i*20,-Math.PI,-Math.PI+Math.PI*f);c.stroke()}if(k>=1){flower(c,60,340,38,'#e0459a');flower(c,436,340,38,'#f39a1f')}T.needsUpdate=true}}}
// toy-size sketch pen; origin = tip, body points up (+y). capped=false hides the cap
export function sketchPen(col=0x1f6fc4,capped=false){const g=new THREE.Group(),m=M(col,{roughness:.4}),w=M(0xf7f3ea,{roughness:.35});const t=mesh(new THREE.ConeGeometry(.014,.05,12),m,0,.025,0,g);t.rotation.x=Math.PI;cyl(.03,.018,.05,w,0,.07,0,g,16);cyl(.032,.032,.3,w,0,.245,0,g,16);cyl(.033,.033,.05,m,0,.42,0,g,16);cyl(.0335,.0335,.03,m,0,.2,0,g,16);const cp=penCap(col);cp.position.y=.12;cp.rotation.x=Math.PI;cp.visible=capped;g.add(cp);return g}
// cap standing open end up, like a tiny cup
export function penCap(col=0x1f6fc4,s=1){const g=new THREE.Group(),m=M(col,{roughness:.4,side:2});mesh(new THREE.CylinderGeometry(.038,.034,.13,18,1,true),m,0,.065,0,g);cyl(.034,.034,.008,m,0,.004,0,g,18);box(.014,.1,.012,m,.044,.07,0,g);g.scale.setScalar(s);return g}
// glitter flakes: .shake(t,[x,y,z],drop,spread) continuous fall, .burst(q,[x,y,z],size) one puff at q seconds, .hide()
export function glitter(n=150,size=.02){const me=new THREE.InstancedMesh(new THREE.PlaneGeometry(size,size),new THREE.MeshBasicMaterial({side:2,toneMapped:false}),n),cs=[0xffd23c,0xff5a8a,0x5ad1ff,0x8dff8a,0xffffff,0xffa23a].map(c=>new THREE.Color(c)),S=[];me.frustumCulled=false;for(let i=0;i<n;i++){me.setColorAt(i,cs[i%6]);S.push([rnd(),rnd(),rnd(),rnd()])}const o=new THREE.Object3D(),put=(i,x,y,z,t,s)=>{o.position.set(x,y,z);o.rotation.set(t*7+i,t*5+i*2,i);o.scale.setScalar(s);o.updateMatrix();me.setMatrixAt(i,o.matrix)};
  return{m:me,hide(){me.visible=false},shake(t,[x,y,z],drop=.5,sp=.2){me.visible=true;S.forEach((r,i)=>{const u=(t*(1.1+r[3]*.5)+r[0])%1,a=r[1]*6.28,q=sp*Math.sqrt(r[2])*(.25+u);put(i,x+Math.cos(a)*q,y-drop*u*u,z+Math.sin(a)*q*.6,t,u>.97?.01:1)});me.instanceMatrix.needsUpdate=true},
    burst(q,[x,y,z],k=1){me.visible=q>0&&q<2.6;S.forEach((r,i)=>{const a=r[0]*6.28,e=(r[1]-.2)*1.5,v=(.5+r[2])*k,f=1-Math.exp(-q*3.2);put(i,x+Math.cos(a)*Math.cos(e)*v*f,y+Math.sin(e)*v*f+.25*k*f-.22*q*q,z+(.1+Math.abs(Math.sin(a))*.5)*v*f*.6,q,clamp((2.6-q)/.8))});me.instanceMatrix.needsUpdate=true}}}
// glitter stuck to a face; add once, toggle .visible, .twinkle(t)
export function faceGlitter(p,n=70){const g=new THREE.Group();p.head.add(g);const cs=[0xffd23c,0xff5a8a,0x5ad1ff,0xffffff,0x8dff8a];for(let i=0;i<n;i++){const a=(rnd()-.5)*2.3,e=(rnd()-.62)*1.7,r=.302,x=Math.sin(a)*Math.cos(e)*r,y=Math.sin(e)*r*.96,z=Math.cos(a)*Math.cos(e)*r*.95;if(Math.hypot(Math.abs(x)-.108,y)<.06)continue;const q=ball(.0125,new THREE.MeshBasicMaterial({color:cs[i%5],toneMapped:false}),x,y,z,g,6);q.castShadow=false}g.twinkle=t=>g.children.forEach((c,i)=>c.scale.setScalar(.7+.6*Math.abs(Math.sin(t*4+i*1.9))));return g}
export function glitterJar(){const g=new THREE.Group();cyl(.05,.05,.15,M(0xffd6ea,{roughness:.2,transparent:true,opacity:.55}),0,0,0,g,18);cyl(.046,.046,.09,M(0xff5a9a,{roughness:.3,metalness:.3,emissive:0x5a1030}),0,-.02,0,g,18);cyl(.053,.053,.035,M(0xe0a52a,{metalness:.4,roughness:.3}),0,.09,0,g,18);return g}
export function specs(p,col=0x2a1c10){for(const s of[-1,1])mesh(new THREE.TorusGeometry(.082,.009,8,28),M(col,{roughness:.3}),s*.108,0,.292,p.head);const b=cyl(.007,.007,.055,M(col),0,.01,.303,p.head,8);b.rotation.z=Math.PI/2}
// school desk: top at y=h
export function desk(w=1.9,h=.5){const g=new THREE.Group(),a=M(0xa8642f,{roughness:.6}),b=M(0x7a4420);box(w,.05,.42,a,0,h-.025,0,g);box(w-.1,h-.12,.04,b,0,(h-.05)/2+.03,.15,g);for(const s of[-1,1])box(.06,h-.04,.36,b,s*(w/2-.08),(h-.04)/2,0,g);return g}
// khaki school bag, open at the top; base at the origin, mouth at y=.42
export function schoolBag(){const g=new THREE.Group(),k=M(0x9a8a4a,{roughness:.95}),d=M(0x6b5c2c,{roughness:.95});const b=box(.62,.4,.03,k,0,.2,.14,g);box(.62,.4,.03,d,0,.21,-.12,g);for(const s of[-1,1])box(.03,.4,.27,k,s*.31,.2,.01,g);box(.62,.03,.28,d,0,.015,.01,g);box(.38,.2,.03,d,0,.15,.165,g);for(const s of[-1,1]){box(.05,.3,.012,M(0x5a2f16),s*.2,.24,.186,g);box(.07,.05,.014,M(0xe0b04a,{metalness:.5,roughness:.3}),s*.2,.16,.19,g)}return g}
// painted tin trunk, lid hinged at the back: .open(k). Base at the origin, rim at y=.36
export function trunk(){const g=new THREE.Group(),T=tex(256,128,(c,W,H)=>{c.fillStyle='#24766c';c.fillRect(0,0,W,H);c.strokeStyle='#f0c04a';c.lineWidth=7;c.strokeRect(9,9,W-18,H-18);flower(c,66,66,26,'#e8584a');flower(c,190,66,26,'#e8584a');for(const x of[38,94,162,218]){c.fillStyle='#8fd06a';c.beginPath();c.ellipse(x,70,10,5,.5,0,7);c.fill()}}),f=M(0xffffff,{map:T,roughness:.45,metalness:.1}),m=M(0x24766c,{roughness:.45}),i=M(0x8a6a4a);
  box(.86,.36,.03,[m,m,m,m,f,i],0,.18,.25,g);box(.86,.36,.03,m,0,.18,-.25,g);for(const s of[-1,1])box(.03,.36,.5,m,s*.43,.18,0,g);box(.86,.03,.5,i,0,.015,0,g);const h=new THREE.Group();h.position.set(0,.365,-.265);g.add(h);box(.9,.04,.55,[m,m,m,i,m,m],0,.02,.27,h);box(.9,.09,.02,m,0,-.005,.545,h);box(.1,.1,.03,M(0xe0b04a,{metalness:.5,roughness:.3}),0,-.02,.56,h);for(const s of[-1,1])box(.05,.11,.012,M(0xe0b04a,{metalness:.5,roughness:.3}),s*.38,.3,.268,g);
  const li=new THREE.PointLight(0xffc46a,0,3,1.4);li.position.set(0,.5,.05);g.add(li);const gl=glow(1.5,0xffb850,0,g);gl.position.set(0,.45,0);return{g,open(k){h.rotation.x=-1.95*k;li.intensity=1.5*k;gl.material.opacity=.22*k}}}
// bright winter-morning classroom: blackboard, paper flags, window, bench rows are added per episode with desk()
export function classroom(){const S=new THREE.Scene();S.background=new THREE.Color(0xbfe0ee);const g=new THREE.Group();S.add(g);const Z=-2;
  const wt=tex(512,512,(c,W)=>{c.fillStyle='#f3dfa6';c.fillRect(0,0,W,W);c.fillStyle='#c9683f';c.fillRect(0,372,W,140);c.fillStyle='#7a3b22';c.fillRect(0,364,W,9);for(let i=0;i<90;i++){c.fillStyle=`rgba(120,80,30,${rnd()*.05})`;c.beginPath();c.arc(rnd()*W,rnd()*W,8+rnd()*40,0,7);c.fill()}}),wm=M(0xffffff,{map:wt,roughness:.95});box(7,3.8,.1,wm,0,1.9,Z,g);for(const s of[-1,1]){const w=box(7,3.8,.1,wm,s*2.7,1.9,1.4,g);w.rotation.y=Math.PI/2}
  const ft=tex(256,256,(c,w)=>{c.fillStyle='#a39a8a';c.fillRect(0,0,w,w);c.strokeStyle='#857c6c';c.lineWidth=5;c.strokeRect(0,0,w,w)});ft.wrapS=ft.wrapT=1000;ft.repeat.set(7,7);box(7,.1,8,M(0xffffff,{map:ft,roughness:.7}),0,-.05,1.6,g);
  const bb=tex(1024,560,(c,W,H)=>{c.fillStyle='#1f4a3c';c.fillRect(0,0,W,H);for(let i=0;i<26;i++){c.fillStyle='rgba(255,255,255,.025)';c.fillRect(rnd()*W,rnd()*H,200+rnd()*260,30)}flower(c,120,150,56,'#ff9aa8');flower(c,W-120,150,56,'#9ad8ff');for(let i=0;i<15;i++){c.fillStyle=['#ff9aa8','#ffe28a','#9ad8ff','#a8f0a0'][i%4];c.beginPath();c.arc(50+i*66,520,12,0,7);c.fill()}});
  box(2.7,1.5,.05,M(0x7a4522),0,2.05,Z+.07,g);box(2.56,1.38,.02,M(0xffffff,{map:bb,roughness:.95}),0,2.05,Z+.1,g);box(2.6,.05,.14,M(0x7a4522),0,1.29,Z+.14,g);
  const fl=[];for(let r=0;r<2;r++)for(let i=0;i<15;i++){const x=-2.45+i*.35,s=mesh(new THREE.BufferGeometry().setFromPoints([[-.13,0,0],[.13,0,0],[0,-.26,0]].map(a=>new THREE.Vector3(...a))),M([0xe5402e,0xf6b52a,0x2f9a62,0x2f7fc4,0xd94a94][(i+r*2)%5],{side:2}),x,3.12+.2*Math.pow(x/2.45,2)+r*.32,Z+.5+r*.5,g);s.geometry.computeVertexNormals();s.castShadow=false;fl.push(s)}
  const he=new THREE.HemisphereLight(0xffffff,0xb08a6a,1.05);S.add(he);const su=new THREE.DirectionalLight(0xffe2b0,1.9);su.position.set(3,5,4.5);su.castShadow=true;su.shadow.mapSize.set(1024,1024);Object.assign(su.shadow.camera,{left:-3.5,right:3.5,top:4,bottom:-3});su.shadow.bias=-.0008;su.shadow.normalBias=.03;su.shadow.radius=5;S.add(su);const f=new THREE.DirectionalLight(0xdfeaff,.5);f.position.set(-3,2,6);S.add(f);
  return{S,g,tick(t){fl.forEach((m,i)=>{m.rotation.x=.18*Math.sin(t*2+i*.8)})}}}

// ---------- ep05 additions: winter bedroom, big bed, razai (quilt), aangan with alav (bonfire), peanuts, winter clothes ----------
const knit=(a,b)=>{const t=tex(128,128,(c,W)=>{c.fillStyle=a;c.fillRect(0,0,W,W);c.fillStyle=b;c.fillRect(0,40,W,16);c.fillRect(0,72,W,8);c.strokeStyle='rgba(0,0,0,.16)';c.lineWidth=3;for(let x=0;x<W;x+=8){c.beginPath();c.moveTo(x,0);c.lineTo(x,W);c.stroke()}});t.wrapS=t.wrapT=1000;t.repeat.set(4,1);return t};
// hand-knitted cap with a pompom
export function woolCap(p,a='#2f7f9a',b='#ffd23c'){const g=new THREE.Group();p.head.add(g);const m=M(0xffffff,{map:knit(a,b),roughness:1});const c=mesh(new THREE.SphereGeometry(.352,30,18,0,Math.PI*2,0,Math.PI*.5),m,0,.045,-.01,g);c.scale.set(1,1.05,1);const r=mesh(new THREE.TorusGeometry(.335,.04,10,36),M(new THREE.Color(b).getHex(),{roughness:1}),0,.1,-.005,g);r.rotation.x=Math.PI/2;ball(.085,M(new THREE.Color(b).getHex(),{roughness:1}),0,.44,-.02,g,14);g.rotation.x=-.16;return g}
// monkey cap: covers the whole head, face stays open
export function monkeyCap(p,col=0x6b4a34){const g=new THREE.Group();p.head.add(g);const m=M(col,{roughness:1,side:2});const s=mesh(new THREE.SphereGeometry(.348,34,22,0,Math.PI*2,.78,Math.PI-.78),m,0,0,-.01,g);s.rotation.x=Math.PI/2;const r=mesh(new THREE.TorusGeometry(.246,.03,10,36),M(0x8a6248,{roughness:1}),0,0,.235,g);cyl(.17,.24,.2,m,0,-.33,-.01,g);ball(.05,M(0x8a6248,{roughness:1}),0,.355,-.02,g,12);return g}
export function muffler(p,col=0xc4281f){const y=p.head.position.y-.29,m=M(col,{roughness:1}),g=new THREE.Group();p.body.add(g);const r=mesh(new THREE.TorusGeometry(.13,.06,10,28),m,0,y,.005,g);r.rotation.x=Math.PI/2;r.scale.set(1.12,1,1);const t=box(.1,.24,.04,m,.07,y-.14,.155,g);t.rotation.set(-.12,0,-.08);return g}
// wool shawl round the shoulders, hides the arms: .on(true|false)
export function shawl(p,col=0x8a6a4a,rim=0xd9b26a){const g=new THREE.Group();p.body.add(g);const y=p.head.position.y-.4,m=M(col,{roughness:1,side:2});const a=mesh(new THREE.LatheGeometry([[.1,.14],[.2,.07],[.3,-.04],[.34,-.2],[.37,-.42],[.4,-.56]].map(q=>new THREE.Vector2(...q)),34),m,0,y,0,g);a.scale.z=.82;const r=mesh(new THREE.TorusGeometry(.4,.02,8,40),M(rim,{roughness:1}),0,y-.55,0,g);r.rotation.x=Math.PI/2;r.scale.y=.82;const f=box(.035,.58,.02,M(rim,{roughness:1}),.04,y-.25,.29,g);f.rotation.set(-.13,0,.1);return{g,on(v){g.visible=v;p.L.sh.visible=p.R.sh.visible=!v}}}
// a peanut in its shell (.1 long at scale 1, lies along x)
export function peanut(s=1){const g=new THREE.Group(),m=M(0xd6a45e,{roughness:.95});const a=ball(.03,m,-.026,0,0,g,12);a.scale.x=1.15;const b=ball(.027,m,.028,0,0,g,12);b.scale.x=1.15;g.scale.setScalar(s);return g}
// half an empty shell, hollow side up
export function shellHalf(s=1){const g=new THREE.Group(),m=M(0xd6a45e,{roughness:.95,side:2});for(const[x,r]of[[-.026,.032],[.028,.029]]){const h=mesh(new THREE.SphereGeometry(r,12,8,0,Math.PI*2,Math.PI/2,Math.PI/2),m,x,0,0,g);h.scale.x=1.2}g.scale.setScalar(s);return g}
// big peanut for close shots: .open(k) lifts the top half; inside is empty
export function bigShell(){const g=new THREE.Group(),T=tex(128,64,(c,W,H)=>{c.fillStyle='#d9a864';c.fillRect(0,0,W,H);c.strokeStyle='#a8763a';c.lineWidth=3;for(let i=0;i<9;i++){c.beginPath();c.moveTo(i*16,0);c.lineTo(i*16+6,H);c.stroke()}for(let i=0;i<4;i++){c.beginPath();c.moveTo(0,i*18);c.lineTo(W,i*18+4);c.stroke()}}),o=M(0xffffff,{map:T,roughness:.95}),n=M(0xf6e3bd,{roughness:.9,side:1});
  const half=u=>{const h=new THREE.Group();for(const[x,r]of[[-.1,.125],[.1,.112]])for(const[m,k]of[[o,1],[n,.93]]){const q=mesh(new THREE.SphereGeometry(r*k,22,12,0,Math.PI*2,u?0:Math.PI/2,Math.PI/2),m,x,0,0,h);q.scale.x=1.15}return h};const lo=half(0);g.add(lo);const hg=new THREE.Group();hg.position.set(0,0,-.11);g.add(hg);const up=half(1);up.position.z=.11;hg.add(up);return{g,open(k){hg.rotation.x=-1.9*k}}}
// paper cone made of old newspaper (grey lines only), full of peanuts; stands on its tip
export function thonga(){const g=new THREE.Group(),T=tex(256,256,(c,W)=>{c.fillStyle='#e9e2cf';c.fillRect(0,0,W,W);c.fillStyle='#8f8a7e';for(let y=12;y<W;y+=14)for(let x=8;x<W;x+=62)c.fillRect(x,y,50-(y*7+x)%18,5)}),c=mesh(new THREE.ConeGeometry(.2,.46,26,1,true),M(0xffffff,{map:T,side:2,roughness:.95}),0,.23,0,g);c.rotation.x=Math.PI;for(let i=0;i<26;i++){const a=i*2.4,r=.032*Math.sqrt(i),q=peanut(1.15);q.position.set(Math.cos(a)*r,.47+.07*(1-r/.17),Math.sin(a)*r);q.rotation.set(i,i*1.7,.3*Math.sin(i));g.add(q)}return g}
// the quilt. Local origin = middle of the mattress top. Sitters are at z=-.6, sleepers' pillows at z=-.7
// .sit({cx,bodies:[x..],t,wave,w}) over people sitting against the headboard; .lie({...}) over sleepers; .edge(x) = top hem point (local)
export function razai(w=2.45,o={}){const A=o.a||'#a81f2c',B=o.b||'#14604f',plain=o.plain;
  const T=tex(1024,800,(c,W,H)=>{c.fillStyle=A;c.fillRect(0,0,W,H);if(!plain){for(let y=0;y<5;y++)for(let x=0;x<7;x++){const X=120+x*131+(y%2)*-40,Y=130+y*135;c.fillStyle='#2f9a6a';for(const s of[-1,1]){c.beginPath();c.ellipse(X+s*46,Y+14,24,10,s*.5,0,7);c.fill()}flower(c,X,Y,34,(x+y)%3?'#ffb13a':'#ff8aa8')}}
    c.strokeStyle='rgba(0,0,0,.2)';c.lineWidth=5;for(let i=-H;i<W+H;i+=86){for(const s of[0,1]){c.beginPath();c.moveTo(i,0);c.lineTo(i+(s?-H:H),H);c.stroke()}}c.strokeStyle=B;c.lineWidth=92;c.strokeRect(20,20,W-40,H-40);c.strokeStyle=plain?B:'#f4c542';c.lineWidth=8;c.strokeRect(70,70,W-140,H-140)});
  const bT=tex(1024,800,(c,W,H)=>{c.fillStyle='#fff';c.fillRect(0,0,W,H);c.strokeStyle='#000';c.lineWidth=14;c.filter='blur(7px)';for(let i=-H;i<W+H;i+=86)for(const s of[0,1]){c.beginPath();c.moveTo(i,0);c.lineTo(i+(s?-H:H),H);c.stroke()}});bT.colorSpace=THREE.NoColorSpace;
  const nx=72,ny=46,geo=new THREE.PlaneGeometry(1,1,nx,ny),m=mesh(geo,M(0xffffff,{map:T,bumpMap:bT,bumpScale:5,side:2,roughness:.92}),0,0,0);const roll=mesh(new THREE.BufferGeometry(),M(new THREE.Color(B).getHex(),{roughness:.9}),0,0,0,m);
  const P=[[0,-.39,.40],[.1,-.3,.39],[.3,.0,.25],[.6,.55,.17],[.8,.98,.13],[.87,1.16,.05],[1,1.21,-.28]],Lp=[[0,-.3,.0],[.3,.15,.0],[.8,1.0,.0],[.88,1.17,-.05],[1,1.21,-.3]];
  const at=(Q,v)=>{let i=1;while(i<Q.length-1&&v>Q[i][0])i++;const a=Q[i-1],b=Q[i],k=clamp((v-a[0])/(b[0]-a[0]));return[lerp(a[1],b[1],k),lerp(a[2],b[2],k)]};let fn=null;
  const put=f=>{fn=f;const p=geo.attributes.position;let i=0;for(let r=0;r<=ny;r++)for(let c=0;c<=nx;c++){const q=f(c/nx-.5,r/ny);p.setXYZ(i++,q[0],q[1],q[2])}p.needsUpdate=true;geo.computeVertexNormals();const pt=[];for(let j=0;j<=26;j++){const q=f(j/26-.5,0);pt.push(new THREE.Vector3(q[0],q[1]+.01,q[2]))}roll.geometry.dispose();roll.geometry=new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pt),52,.04,8)};
  const hang=(x,y)=>{const e=Math.abs(x)-1.27;return e>0?[Math.sign(x)*(1.27+.05*Math.min(1,e*6)),Math.min(y,.06)-e*.95]:[x,y]};
  return{g:m,edge(x){let u=0,b=9;for(let i=-40;i<=40;i++){const q=fn(i/81,0),d=Math.abs(q[0]-x);if(d<b){b=d;u=i/81}}const q=fn(u,0);return[q[0],q[1],q[2]]},
    sit({cx=0,bodies=[],t=0,wave=0,w:ww=w,up=0}={}){put((u,v)=>{let x=cx+u*ww,[z,y]=at(P,v),s=0,kn=0;for(const b of bodies){const d=(x-b)/.27;s=Math.max(s,Math.exp(-d*d*d*d));kn+=Math.exp(-Math.pow((x-b)/.15,2))}const ch=clamp(1-v/.45);y=lerp(y*(.42+.58*s),y,1-ch*.9-(1-ch)*.45)+.07*kn*Math.exp(-Math.pow((v-.38)/.2,2))+.016*Math.sin(x*17+v*9)*(1-v*.5)+wave*.05*Math.sin(t*17+x*8+v*7)*Math.sin(Math.PI*clamp(v*1.1))+up*(1-v);if(v<.8)y=Math.max(y,.05);const h=hang(x,y);return[h[0],h[1],z]})},
    lie({cx=0,bodies=[],t=0,wave=0,w:ww=w}={}){put((u,v)=>{let x=cx+u*ww,[z,y]=at(Lp,v),s=0;for(const b of bodies){const d=(x-b)/.31;s=Math.max(s,Math.exp(-d*d*d*d))}y+=(.1+.37*s)*(1-.3*v)*(v<.86?1:.4)+.014*Math.sin(x*15+v*12)+wave*.05*Math.sin(t*16+x*9+v*6);z+=.03*Math.sin(x*7);const h=hang(x,y);return[h[0],h[1],z]})}}}
// wide wooden bed; mattress top at y=.5, headboard at z=-1, foot at z=1.15
export function palang(){const g=new THREE.Group(),w=M(0x7a4320,{roughness:.5}),d=M(0x5a2f16,{roughness:.55});box(2.66,.3,2.2,M(0xe9dcc0),0,.35,.08,g);box(2.74,.16,2.3,w,0,.2,.08,g);for(const x of[-1.3,1.3])for(const z of[-1,1.15])cyl(.06,.05,.3,d,x,.12,z,g);
  box(2.76,.78,.08,w,0,.72,-1.06,g);box(2.86,.07,.13,d,0,1.13,-1.06,g);for(const s of[-1,1]){cyl(.06,.06,1.2,d,s*1.38,.6,-1.06,g);ball(.085,d,s*1.38,1.24,-1.06,g)}for(let i=0;i<3;i++){const q=box(.66,.44,.02,M(0x9a5a2c,{roughness:.45}),(i-1)*.84,.86,-1.01,g)}
  const pl=[];for(let i=0;i<4;i++){const q=ball(.3,M([0xf3ead2,0xf2c9b0,0xf3ead2,0xbfd8d2][i],{roughness:.95}),-.87+.58*i,.55,-.74,g,20);q.scale.set(.92,.3,.66);pl.push(q)}return{g,pillows:pl}}
// winter bedroom. .mode(night 0..1, dark 0..1, morning 0..1); .modern(true) = plain grey room of today
export function sardiRoom(){const S=new THREE.Scene();S.background=new THREE.Color(0x0a0a12);const g=new THREE.Group(),old=new THREE.Group(),neu=new THREE.Group();S.add(g);g.add(old,neu);const Z=-1.55;
  const wt=tex(1024,1024,(c,W)=>{c.fillStyle='#e7b98a';c.fillRect(0,0,W,W);for(let i=0;i<220;i++){c.fillStyle=`rgba(120,60,30,${rnd()*.05})`;c.beginPath();c.arc(rnd()*W,rnd()*W,10+rnd()*60,0,7);c.fill()}c.fillStyle='#31557f';c.fillRect(0,640,W,384);c.fillStyle='#f6e3b8';c.fillRect(0,596,W,44);for(let i=0;i<16;i++)flower(c,32+i*64,618,15,i%2?'#c4322a':'#2f7f6a')}),wm=M(0xffffff,{map:wt,roughness:.95}),gm=M(0xb9bcc4,{roughness:.95});
  const W=[box(5.2,3.8,.1,wm,0,1.9,Z,g)];for(const s of[-1,1]){const w=box(6,3.8,.1,wm,s*2.5,1.9,1.4,g);w.rotation.y=Math.PI/2;W.push(w)}
  const ft=tex(256,256,(c,w)=>{c.fillStyle='#8a3a2a';c.fillRect(0,0,w,w);c.strokeStyle='#6a291d';c.lineWidth=6;c.strokeRect(0,0,w,w)});ft.wrapS=ft.wrapT=1000;ft.repeat.set(8,10);box(6,.1,9,M(0xffffff,{map:ft,roughness:.5}),0,-.05,2.4,g);
  const rg=tex(512,300,(c,W,H)=>{['#1f5c6a','#f0b429','#b3261f','#f3e3c0','#1f5c6a'].forEach((k,i,a)=>{c.fillStyle=k;c.fillRect(i*22,i*22,W-i*44,H-i*44)});for(let i=0;i<5;i++)flower(c,140+i*58,150,22,'#f0b429')});box(2.5,.025,1.3,M(0xffffff,{map:rg,roughness:.95}),0,.012,2.15,old);
  for(const[x,z,r,c]of[[-.55,1.75,.2,0x2f6fb0],[-.33,1.8,.05,0x2f6fb0],[.42,1.8,-.1,0xd8452e],[.62,1.72,-.3,0xd8452e]]){const s=box(.11,.03,.26,M(c),x,.045,z,old);s.rotation.y=r;const t=mesh(new THREE.TorusGeometry(.045,.012,6,14,Math.PI),M(0xf3ead2),x,.06,z+.02,old);t.rotation.y=r}
  // window with bars, fog outside
  const wn=new THREE.Group();wn.position.set(-.98,2.28,Z+.06);g.add(wn);const sky=new THREE.MeshBasicMaterial({color:0x2a3a66});box(.9,1.0,.02,sky,0,0,0,wn).castShadow=false;const fr=M(0x6b3a1c);for(const x of[-.46,.46])box(.07,1.1,.08,fr,x,0,.02,wn);for(const y of[-.52,.52])box(.98,.07,.08,fr,0,y,.02,wn);for(let i=1;i<5;i++)box(.018,1,.02,M(0x2b2b2b),-.45+i*.18,0,.03,wn);const fg=glow(1.3,0xbfd0ff,.35,wn);fg.position.z=.05;
  // pegs with sweaters
  box(1.15,.08,.05,fr,1.0,2.72,Z+.07,old);[[.62,0xd8452e,0xf6d23c],[1.0,0x2f7f6a,0xf3ead2],[1.38,0x8a4fa0,0xffb0c0]].forEach(([x,a,b])=>{cyl(.018,.018,.1,M(0xe0b04a),x,2.72,Z+.14,old,8).rotation.x=Math.PI/2;const t=tex(128,160,(c,W,H)=>{c.fillStyle='#'+a.toString(16).padStart(6,'0');c.fillRect(0,0,W,H);c.fillStyle='#'+b.toString(16).padStart(6,'0');for(let y=0;y<3;y++)for(let i=0;i<8;i++){c.beginPath();c.moveTo(i*16,50+y*30);c.lineTo(i*16+8,38+y*30);c.lineTo(i*16+16,50+y*30);c.fill()}c.fillRect(0,H-14,W,14)});const q=cap(.13,.2,M(0xffffff,{map:t,roughness:1}),x,2.42,Z+.13,old);q.scale.z=.45;for(const s of[-1,1]){const r=cap(.045,.3,M(a,{roughness:1}),x+s*.15,2.4,Z+.12,old);r.rotation.z=s*.16}});
  // bare bulb on a cord
  const bulb=new THREE.Group();bulb.position.set(.12,3.0,.1);g.add(bulb);cyl(.008,.008,.9,M(0x1a1a1a),0,.5,0,bulb,6);cyl(.035,.045,.1,M(0x2a1a10),0,.07,0,bulb,12);const bm=new THREE.MeshBasicMaterial({color:0xffe2a0,toneMapped:false}),bb=ball(.07,bm,0,-.03,0,bulb,16);bb.castShadow=false;const bg=glow(1.6,0xffb45a,.6,bulb);
  // today's room: switchboard and a tidy lamp
  box(.34,.2,.03,M(0xf4f4f6,{roughness:.3}),1.5,1.75,Z+.07,neu);for(let i=0;i<4;i++)box(.05,.09,.02,M(0xffffff,{roughness:.2}),1.39+i*.075,1.75,Z+.09,neu);box(.8,.55,.03,M(0x2c3038),.75,2.4,Z+.07,neu);box(.72,.47,.01,M(0x7f8ca0),.75,2.4,Z+.09,neu);neu.visible=false;
  const he=new THREE.HemisphereLight(0xffe6c8,0x6a5060,1);S.add(he);const pt=new THREE.PointLight(0xffb668,12,9,1.4);pt.position.set(.12,2.85,.7);pt.castShadow=true;pt.shadow.mapSize.set(512,512);pt.shadow.bias=-.004;pt.shadow.normalBias=.03;pt.shadow.radius=4;S.add(pt);const mn=new THREE.DirectionalLight(0x8fb0ff,0);mn.position.set(-3,5,3);S.add(mn);const fl=new THREE.DirectionalLight(0xffdcb8,.8);fl.position.set(.5,2,6);S.add(fl);
  const su=new THREE.DirectionalLight(0xffd79a,0);su.position.set(-3,4,3.2);su.castShadow=true;su.shadow.mapSize.set(1024,1024);Object.assign(su.shadow.camera,{left:-3,right:3,top:3,bottom:-3});su.shadow.bias=-.0008;su.shadow.normalBias=.03;S.add(su);
  return{S,g,mode(n,d,m){he.intensity=.62*n+1.15*d+1.15*m;he.color.set(d>.5?0xb4bcf4:m>.5?0xffffff:0xffe6c8);pt.intensity=13*n;pt.castShadow=true;/* always on: three.js shows one stale quilt frame when a shadowless scene follows a shadowed one */bm.color.set(n>.3?0xffe2a0:0x5a5550);bg.material.opacity=.6*n;mn.intensity=1.7*d;fl.intensity=.75*n+1.0*d+.55*m;fl.color.set(d>.5?0xb8c8ff:0xffdcb8);su.intensity=2*m;su.castShadow=m>.05;sky.color.set(m>.5?0xcfe6f4:0x2a3a66);fg.material.opacity=m>.5?.5:.3},
    modern(v){old.visible=!v;neu.visible=v;W.forEach(w=>w.material=v?gm:wm)}}}
// bonfire: logs in a ring of bricks. .set(t,k). Flames stand at the origin
export function alav(){const g=new THREE.Group(),lg=M(0x5a331a,{roughness:1}),ch=M(0x2a1710,{roughness:1,emissive:0x7a1e04,emissiveIntensity:.8});for(let i=0;i<11;i++){const a=i/11*Math.PI*2,b=box(.17,.1,.1,M(i%2?0xb0552f:0x9a4526,{roughness:1}),Math.cos(a)*.4,.05,Math.sin(a)*.4,g);b.rotation.y=-a+Math.PI/2}
  for(let i=0;i<6;i++){const h=new THREE.Group();h.rotation.y=i*1.047;g.add(h);const l=cyl(.042,.05,.56,i%2?lg:ch,.13,.17,0,h,10);l.rotation.z=.85;l.castShadow=false}
  const pr=[[0,0],[.1,.05],[.135,.15],[.115,.28],[.06,.42],[0,.58]].map(q=>new THREE.Vector2(...q)),ge=new THREE.LatheGeometry(pr,14),F=[];for(const[c,s,n,o]of[[0xff5a14,1.05,7,.8],[0xff9a1f,.78,5,.9],[0xffe27a,.48,3,1]])for(let i=0;i<n;i++){const a=i/n*6.28+s*3,m=new THREE.Mesh(ge,new THREE.MeshBasicMaterial({color:c,transparent:true,opacity:o,toneMapped:false,depthWrite:false}));const r=.13*(i?1:0)*s;m.position.set(Math.cos(a)*r,.1,Math.sin(a)*r);m.renderOrder=3-s;g.add(m);F.push({m,s,p:i*1.7+s*9})}
  const sp=[...Array(26)].map(()=>{const q=ball(.011,new THREE.MeshBasicMaterial({color:0xffb040,toneMapped:false}),0,0,0,g,6);q.castShadow=false;return q}),g1=glow(1.5,0xff7a20,.55,g),g2=glow(4.2,0xff5a10,.2,g);g1.position.y=.35;g2.position.y=.4;const li=new THREE.PointLight(0xff8a38,0,9,1.3);li.position.set(0,.62,0);li.castShadow=true;li.shadow.mapSize.set(512,512);li.shadow.bias=-.005;li.shadow.normalBias=.04;li.shadow.radius=5;g.add(li);
  return{g,li,set(t,k=1){const f=1+.1*Math.sin(t*13)+.07*Math.sin(t*29+1);F.forEach(({m,s,p})=>{const h=.8+.3*Math.sin(t*11+p)+.14*Math.sin(t*23+p*2);m.scale.set(s*1.05,s*1.25*h*k,s*1.05);m.rotation.z=.12*Math.sin(t*7+p);m.rotation.x=.1*Math.cos(t*6+p)});li.intensity=6.5*f*k;g1.material.opacity=.5*f*k;g2.material.opacity=.17*f*k;sp.forEach((q,i)=>{const u=(t*.55+i*.137)%1;q.position.set(Math.sin(i*2.1+u*5)*.16*(1+u),.35+u*1.5,Math.cos(i*3.3+u*4)*.16);q.scale.setScalar((1-u)*k)})}}}
// open courtyard of an old house on a foggy winter night
export function aangan(){const S=new THREE.Scene();S.background=tex(16,512,(c,w,H)=>{const q=c.createLinearGradient(0,0,0,H);q.addColorStop(0,'#070d28');q.addColorStop(.5,'#1d2c5e');q.addColorStop(1,'#51597f');c.fillStyle=q;c.fillRect(0,0,w,H)});const g=new THREE.Group();S.add(g);const Z=-2.3;
  const st=[];for(let i=0;i<110;i++){const s=glow(.1+rnd()*.15,0xfff4d8,.9,S);s.position.set((rnd()-.5)*18,3.4+rnd()*8,-9);st.push({s,p:rnd()*6})}const mo=ball(.42,new THREE.MeshBasicMaterial({color:0xfaf3da}),1.55,5.3,-8,S,24);mo.castShadow=false;glow(3,0xaec4ff,.5,S).position.copy(mo.position);
  const bt=tex(512,512,(c,W)=>{c.fillStyle='#7d4a34';c.fillRect(0,0,W,W);for(let y=0;y<16;y++)for(let x=-1;x<8;x++){c.fillStyle=['#a8603f','#b56a46','#9c5638','#ad6442'][(x*3+y*5+9)%4];c.fillRect(x*64+(y%2)*32+2,y*32+2,60,28)}});bt.wrapS=bt.wrapT=1000;bt.repeat.set(3,1.4);const ft=tex(512,512,(c,W)=>{c.fillStyle='#6e4a3a';c.fillRect(0,0,W,W);for(let y=0;y<8;y++)for(let x=0;x<8;x++){c.fillStyle=['#9a6a50','#8f6049','#a27258'][(x+y*2)%3];c.fillRect(x*64+2,y*64+2,60,60)}});ft.wrapS=ft.wrapT=1000;ft.repeat.set(4,4);
  box(8,.1,9,M(0xffffff,{map:ft,roughness:.85}),0,-.05,1.6,g);const wl=M(0xe3c592,{roughness:.95}),bm=M(0xffffff,{map:bt,roughness:.95});
  // house wall with a lit door on the left, low brick wall on the right
  box(1.0,2.7,.16,wl,-2.3,1.35,Z,g);box(.95,2.7,.16,wl,-.28,1.35,Z,g);box(1.1,.75,.16,wl,-1.28,2.33,Z,g);box(3.4,.1,.34,M(0xb5522f),-1.4,2.74,Z+.05,g);box(1.06,1.96,.02,new THREE.MeshBasicMaterial({color:0xffb45e}),-1.28,.98,Z-.06,g).castShadow=false;const fr=M(0x2f7a6a,{roughness:.6});for(const x of[-1.84,-.74])box(.1,2.0,.22,fr,x,1,Z+.02,g);box(1.2,.1,.22,fr,-1.28,1.98,Z+.02,g);for(const s of[-1,1]){const h=new THREE.Group();h.position.set(-1.29+s*.5,.97,Z+.12);h.rotation.y=s*-.9;g.add(h);box(.5,1.88,.05,fr,s*.25,0,0,h);for(const y of[-.45,.45])box(.34,.7,.03,M(0x3f9a86),s*.25,y,.02,h)}const dl=new THREE.PointLight(0xffa850,3.2,4,1.5);dl.position.set(-1.28,1.3,Z+.7);g.add(dl);
  box(2.6,1.25,.2,bm,1.5,.62,Z,g);box(2.7,.08,.3,M(0xd08a5e),1.5,1.29,Z,g);for(const s of[-1,1]){const w=box(6,s<0?2.7:1.25,.2,s<0?wl:bm,s*2.75,s<0?1.35:.62,.6,g);w.rotation.y=Math.PI/2}
  // tulsi planter with a diya
  const tu=new THREE.Group();tu.position.set(1.28,0,Z+.75);g.add(tu);box(.62,.16,.62,M(0xd98a5a),0,.08,0,tu);box(.44,.52,.44,M(0xe8a266),0,.42,0,tu);box(.56,.1,.56,M(0xd98a5a),0,.72,0,tu);box(.18,.22,.02,M(0x7a3a20),0,.42,.225,tu);for(let i=0;i<26;i++){const a=i*2.4,r=.05+.022*(i%9);ball(.06,M(i%3?0x3f8f4a:0x5aa85a),Math.cos(a)*r,.86+.02*i*.9,Math.sin(a)*r,tu,8)}const df=ball(.022,new THREE.MeshBasicMaterial({color:0xffe9a0,toneMapped:false}),0,.38,.25,tu,10);df.scale.y=1.8;glow(.5,0xffa040,.6,tu).position.set(0,.39,.27);
  // neem branches over the wall
  const tr=new THREE.Group();tr.position.set(2.0,0,Z-.7);g.add(tr);cyl(.1,.16,2.6,M(0x4a3020),0,1.3,0,tr);for(let i=0;i<24;i++){const a=i*2.4,r=.24*Math.sqrt(i%12);ball(.26,M(i%2?0x24513a:0x2e6346),Math.cos(a)*r,2.6+(i%5)*.2,Math.sin(a)*r*.6,tr,10).castShadow=false}
  const fog=[...Array(9)].map((_,i)=>{const f=glow(3.6,0x9fb0d8,.1,S);f.position.set(-3+i*.8,.5+(i%3)*.35,Z+.5+(i%4)*.4);return f});
  const he=new THREE.HemisphereLight(0x93a8f0,0x5a4048,.85);S.add(he);const mn=new THREE.DirectionalLight(0xa9c0ff,1.0);mn.position.set(3,7,2);S.add(mn);const fl=new THREE.DirectionalLight(0xffcfa0,.95);fl.position.set(-.5,2.2,6);S.add(fl);
  return{S,g,tick(t){st.forEach(q=>q.s.material.opacity=.6+.35*Math.sin(t*2.2+q.p));fog.forEach((f,i)=>{f.position.x=-3+((i*.8+t*.12)%7.2);f.material.opacity=.1+.03*Math.sin(t+i)})}}}
