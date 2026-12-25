import * as T from 'three';
import {mergeGeometries as MG} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import {Water} from 'three/examples/jsm/objects/Water.js';
import {EffectComposer} from 'three/examples/jsm/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/examples/jsm/postprocessing/RenderPass.js';
import {UnrealBloomPass} from 'three/examples/jsm/postprocessing/UnrealBloomPass.js';
import {OutputPass} from 'three/examples/jsm/postprocessing/OutputPass.js';
import {ShaderPass} from 'three/examples/jsm/postprocessing/ShaderPass.js';
let sd=7;const R=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
const W=1080,H=1920;
const rnd=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});rnd.setSize(W,H);rnd.shadowMap.enabled=true;rnd.shadowMap.type=T.PCFSoftShadowMap;rnd.shadowMap.autoUpdate=false;
// ---------- noise + textures
const P=new Float32Array(65536);for(let i=0;i<65536;i++)P[i]=R();
const vn=(x,y,per)=>{const xi=Math.floor(x),yi=Math.floor(y),f=x-xi,g=y-yi,m=a=>((a%per)+per)%per,
 h=(a,b)=>P[(m(a)*157+m(b)*311)&65535],s=f*f*(3-2*f),t=g*g*(3-2*g);
 return (h(xi,yi)*(1-s)+h(xi+1,yi)*s)*(1-t)+(h(xi,yi+1)*(1-s)+h(xi+1,yi+1)*s)*t};
const fbm=(u,v,per,o=5)=>{let a=.5,s=0;for(let i=0;i<o;i++){s+=a*vn(u*per,v*per,per);per*=2;a*=.5}return s};
function tex(n,fn,rep=1,srgb=true){const c=document.createElement('canvas');c.width=c.height=n;const x=c.getContext('2d'),d=x.createImageData(n,n);
 for(let j=0;j<n;j++)for(let i=0;i<n;i++){const p=fn(i/n,j/n),k=(j*n+i)*4;d.data[k]=p[0];d.data[k+1]=p[1];d.data[k+2]=p[2];d.data[k+3]=255}
 x.putImageData(d,0,0);const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rep,rep);t.anisotropy=8;if(srgb)t.colorSpace=T.SRGBColorSpace;return t}
function nrm(n,h,k,rep=1){const e=1/n;return tex(n,(u,v)=>{const a=(h(u-e,v)-h(u+e,v))*k,b=(h(u,v-e)-h(u,v+e))*k,l=Math.hypot(a,b,1);return[(a/l*.5+.5)*255,(-b/l*.5+.5)*255,(1/l*.5+.5)*255]},rep,false)}
const brick=(u,v,nx,ny)=>{const r=Math.floor(v*ny),x=(u*nx+(r%2)*.5),cx=x-Math.floor(x),cy=v*ny-r;const e=Math.min(cx*ny/nx*1.6,(1-cx)*ny/nx*1.6,cy,1-cy);return[Math.min(1,e/.07),P[(Math.floor(x)%nx*31+r*97)&65535]]};
const mix=(a,b,t)=>a.map((q,i)=>q+(b[i]-q)*t);
const plH=(u,v)=>fbm(u,v,8,6);
const memo={};const me=(k,f)=>memo[k]||(memo[k]=f());const T_pl=()=>me('pl',()=>tex(1024,(u,v)=>{const n=fbm(u,v,4,6),g=Math.max(0,fbm(u*1,v*.25,16,4)-.5)*2.4;return mix([236,226,206],[168,150,122],Math.min(1,g+Math.max(0,n-.5)*1.6))},.14));
const T_fl=()=>me('fl',()=>tex(1024,(u,v)=>{const[b,q]=brick(u,v,6,8);return mix([88,76,64],mix([188,168,140],[150,128,106],q),b*(0.75+.25*fbm(u,v,16)))},.12));
// arabesque band: geometric/floral ornament only, never imitation scripture
function band(rep){const c=document.createElement('canvas');c.width=1024;c.height=256;const x=c.getContext('2d');x.fillStyle='#14161b';x.fillRect(0,0,1024,256);
 x.strokeStyle=x.fillStyle='#efe6d2';x.lineCap='round';x.lineWidth=7;for(const y of[12,244]){x.beginPath();x.moveTo(0,y);x.lineTo(1024,y);x.stroke()}
 for(let i=0;i<4;i++){const X=128+i*256;x.lineWidth=6;x.save();x.translate(X,128);for(let k=0;k<8;k++){x.rotate(Math.PI/4);x.beginPath();x.ellipse(0,-46,15,34,0,0,7);x.stroke();x.beginPath();x.arc(0,-46,6,0,7);x.fill()}x.beginPath();x.arc(0,0,13,0,7);x.fill();x.restore();
  for(const s of[1,-1]){x.lineWidth=7;x.beginPath();x.moveTo(X+82,128);x.bezierCurveTo(X+100,128-s*90,X+156,128-s*90,X+150,128-s*45);x.bezierCurveTo(X+146,128-s*20,X+118,128-s*28,X+124,128-s*50);x.stroke();
   for(const q of[-1,1]){x.beginPath();x.ellipse(X+128+q*36,128+s*74,9,22,q*.9*s,0,7);x.fill()}}}
 const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t}
// ---------- geometry helpers
const world=g=>{g=g.index?g.toNonIndexed():g;g.computeVertexNormals&&!g.attributes.normal&&g.computeVertexNormals();const p=g.attributes.position,n=g.attributes.normal,u=new Float32Array(p.count*2);
 for(let i=0;i<p.count;i+=3){const a=Math.abs(n.getX(i)),b=Math.abs(n.getY(i)),c=Math.abs(n.getZ(i));for(let k=i;k<i+3;k++){const x=p.getX(k),y=p.getY(k),z=p.getZ(k);const w=b>a&&b>c?[x,z]:a>c?[z,y]:[x,y];u[k*2]=w[0];u[k*2+1]=w[1]}}
 g.setAttribute('uv',new T.BufferAttribute(u,2));for(const k in g.attributes)if(!['position','normal','uv'].includes(k))g.deleteAttribute(k);return g};
const box=(w,h,d,x,y,z)=>new T.BoxGeometry(w,h,d).translate(x,y+h/2,z);
const lathe=(pts,x,y,z,s=1,seg=32,fl=0,amt=0)=>{const g=new T.LatheGeometry(pts.map(p=>new T.Vector2(p[0]*s,p[1]*s)),seg);if(fl){const p=g.attributes.position;for(let i=0;i<p.count;i++){const X=p.getX(i),Z=p.getZ(i),k=1+amt*(Math.abs(Math.cos(Math.atan2(Z,X)*fl/2))-.6);p.setX(i,X*k);p.setZ(i,Z*k)}g.computeVertexNormals()}return g.translate(x,y,z)};
const onion=()=>{const c=new T.CatmullRomCurve3([[.86,0],[1.02,.18],[1.08,.42],[1.0,.72],[.76,1.0],[.42,1.24],[.15,1.42],[.05,1.6]].map(p=>new T.Vector3(p[0],p[1],0)));return c.getPoints(40).map(p=>[p.x,p.y])};
const ON=onion();
const FIN=[[.0,0],[.2,0],[.24,.06],[.1,.14],[.07,.25],[.17,.38],[.17,.48],[.06,.6],[.05,.72],[.12,.82],[.1,.92],[.035,1.02],[.02,1.5],[0,1.55]];
const DOMELET=[[.3,0],[.34,.05],[.26,.1],[.33,.22],[.36,.36],[.3,.54],[.16,.7],[.05,.8],[.03,1.05],[0,1.1]];
function archPts(w,h,spr,n=7,cus=.1){const a=[],N=70,rise=h-spr;for(let i=0;i<=N;i++){const t=Math.PI*i/N,c=Math.cos(t),s=Math.sin(t);const k=1-cus*(1-Math.abs(Math.sin(n*t)));const pt=Math.pow(1-Math.abs(c),3)*.14;a.push([c*w/2*k,spr+rise*(s*.88+pt)*k])}return a}
const holePath=(cx,y0,w,h,spr,n,c)=>{const p=new T.Path();p.moveTo(cx-w/2,y0);const a=archPts(w,h,spr,n,c);p.lineTo(cx+w/2,y0);a.forEach(q=>p.lineTo(cx+q[0],y0+q[1]));p.closePath();return p};
function wall(x0,x1,y0,y1,d,z,holes){const s=new T.Shape();s.moveTo(x0,y0);s.lineTo(x1,y0);s.lineTo(x1,y1);s.lineTo(x0,y1);s.closePath();holes.forEach(h=>s.holes.push(holePath(h[0],y0+.02,...h.slice(1))));return new T.ExtrudeGeometry(s,{depth:d,bevelEnabled:false,curveSegments:4}).translate(0,0,z)}
function archTrim(cx,y0,w,h,spr,z,r=.07,n=7,c=.1){const pts=archPts(w,h,spr,n,c).map(q=>new T.Vector3(cx+q[0]*1.03,y0+q[1]+.04,z));pts.unshift(new T.Vector3(cx+w/2*1.03,y0,z));pts.push(new T.Vector3(cx-w/2*1.03,y0,z));return new T.TubeGeometry(new T.CatmullRomCurve3(pts,false,'catmullrom',.1),130,r,5)}
const quad=(w,h,x,y,z,ru,ry=0)=>{const g=new T.PlaneGeometry(w,h);const u=g.attributes.uv;for(let i=0;i<4;i++)u.setX(i,u.getX(i)*ru);return g.rotateY(ry).translate(x,y,z)};

function sky(night){return new T.Mesh(new T.SphereGeometry(400,48,32),new T.ShaderMaterial({side:T.BackSide,depthWrite:false,fog:false,uniforms:{n:{value:night}},vertexShader:'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
fragmentShader:`varying vec3 d;uniform float n;float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}float v(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<6;i++){s+=a*v(p);p=p*2.03+7.;a*=.5;}return s;}
void main(){vec3 e=normalize(d);float y=max(e.y,0.);vec2 q=vec2(atan(e.x,-e.z)*4.,y*9.);float c=smoothstep(.46,.8,fb(q*vec2(1.,1.6)+3.));
vec3 day=mix(vec3(.62,.78,.92),vec3(.12,.34,.72),pow(y,.6));day=mix(day,vec3(1.,.97,.93),c*.75);
vec3 ng=mix(vec3(1.25,.42,.13),vec3(.42,.13,.26),smoothstep(0.,.13,y));ng=mix(ng,vec3(.085,.06,.2),smoothstep(.1,.3,y));ng=mix(ng,vec3(.012,.018,.075),smoothstep(.27,.6,y));
ng+=c*mix(vec3(.75,.23,.1),vec3(.10,.05,.11),smoothstep(.02,.3,y))*.75;vec2 g=vec2(atan(e.x,-e.z)*150.,e.y*150.);vec2 id=floor(g);float s=h(id);vec2 o=fract(g)-.5-(vec2(h(id+3.),h(id+9.))-.5)*.6;
ng+=step(.965,s)*smoothstep(.13,.0,length(o))*(s-.955)*34.*smoothstep(.16,.42,y)*(1.-c)*vec3(.9,.95,1.1);
gl_FragColor=vec4(mix(day,ng,n),1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`}))}

const cam=new T.PerspectiveCamera(2*Math.atan(960/1800)*180/Math.PI,W/H,.5,900);
function build(L){sd=99;const S=new T.Scene(),night=L>=5,pbr=L>=2;
 const tone=()=>{rnd.toneMapping=pbr?T.ACESFilmicToneMapping:T.NoToneMapping;rnd.toneMappingExposure=night?1.0:.78};const dim=[];let shadowed=false;const plain=(t)=>{tone();if(!shadowed){rnd.shadowMap.needsUpdate=true;shadowed=true}if(window_w)window_w.material.uniforms.time.value=t;rnd.setRenderTarget(null);rnd.render(S,cam)};let window_w=null;
 const add=(gs,m,cast=true)=>{const g=Array.isArray(gs)?MG(gs.map(world)):gs;const o=new T.Mesh(g,m);o.castShadow=cast;o.receiveShadow=true;S.add(o);return o};
 if(L===0){ // the lazy-prompt version
  S.background=new T.Color('#8fc4ea');S.add(new T.HemisphereLight('#fff','#c9b9a0',2.1));const s=new T.DirectionalLight('#fff',1.5);s.position.set(-20,30,40);S.add(s);
  const m=c=>new T.MeshLambertMaterial({color:c}),b=(c,...a)=>add([box(...a)],m(c));
  b('#79b356',200,.2,120,0,-.3,0);b('#cdb890',36,1,14,0,0,-6);b('#e9dcc0',27,8.5,12,0,1,-9);b('#dccba6',17,9,4,0,1,-2);
  for(const x of[-6.6,-3.4,0,3.4,6.6])b('#3b3a44',x?1.9:2.6,x?5:6.4,.2,x,1,.05);
  for(const x of[-13,13,-8,8]){b('#cbb78f',2,12,2,x,1,x*x>100?-4:-1);b('#e2b23c',1.4,1.4,1.4,x,13,x*x>100?-4:-1)}
  b('#cbb78f',9,2,9,0,9.5,-9);[[8,2],[9,2],[7,1.6],[5,1.5],[3,1.4],[1,2.2]].reduce((y,[w,h])=>{b('#e8b52f',w,h,w,0,y,-9);return y+h},11.5);
  b('#2f86d2',11,.1,38,0,0,25);b('#d8c8a4',.8,.6,38,-5.9,0,25);b('#d8c8a4',.8,.6,38,5.9,0,25);b('#444',13,.4,1.4,0,1.1,17);
  for(const s of[-1,1])for(let i=0;i<4;i++){b('#7a5230',.4,1.4,.4,s*8.8,0,8+i*8);b('#3f8d3c',1.8,3,1.8,s*8.8,1.4,8+i*8)}
  for(const[x,z,c]of[[-3,4,'#d44'],[4,5,'#fff'],[7,3,'#46c'],[-7.4,7,'#fff']]){b(c,.6,1.3,.5,x,0,z);b('#8a5a3c',.4,.4,.4,x,1.3,z)}
  return{render:plain}}
 // ---- lights
 const env=new T.Scene();env.add(sky(night?1:0));const pm=new T.PMREMGenerator(rnd);
 if(pbr){S.environment=pm.fromScene(env,0,.1,900).texture;S.environmentIntensity=night?.42:.62;S.add(sky(night?1:0))}else S.background=new T.Color('#8fc4ea');
 const sun=new T.DirectionalLight(night?'#7f93ff':'#ffe2b8',night?.55:pbr?3.6:1.6);sun.position.set(-30,34,34);S.add(sun);S.add(sun.target);sun.castShadow=L>=3;sun.shadow.mapSize.set(4096,4096);Object.assign(sun.shadow.camera,{left:-32,right:32,top:32,bottom:-32,near:1,far:130});sun.shadow.bias=-.0004;sun.shadow.normalBias=.04;sun.shadow.radius=3;
 if(!pbr)S.add(new T.HemisphereLight('#fff','#c9b9a0',1.9));
 if(night)S.fog=new T.FogExp2('#3a1c30',.0035);
 // ---- materials
 const std=o=>new T.MeshStandardMaterial(o),lam=c=>new T.MeshLambertMaterial({color:c});
 const plN=pbr&&me('pn',()=>nrm(1024,plH,9,.14)),flN=pbr&&me('fn',()=>nrm(1024,(u,v)=>brick(u,v,6,8)[0]*.35+fbm(u,v,16)*.25,14,.12));
 const M=pbr?{pl:std({map:T_pl(),normalMap:plN,normalScale:new T.Vector2(.8,.8),roughness:.82}),tr:std({color:'#f3e6c8',roughness:.6,map:T_pl()}),st:std({map:T_fl(),normalMap:flN,roughness:night?.42:.75,normalScale:new T.Vector2(1.1,1.1)}),
  go:std({color:'#ffb938',metalness:1,roughness:.27,envMapIntensity:night?2.2:1.7}),bl:std({map:me('bd',()=>band()),roughness:.45}),ir:std({color:'#14171a',metalness:.7,roughness:.4}),gr:std({map:me('gr',()=>tex(512,(u,v)=>mix([44,70,26],[92,122,48],fbm(u,v,32,4)),.3)),roughness:1}),lf:std({color:'#2c5226',roughness:.9}),wd:std({color:'#4a2a16',roughness:.7}),gn:std({color:'#1f5a48',roughness:.6})}
 :{pl:lam('#e9dcc0'),tr:lam('#f5ead0'),st:lam('#cdb890'),go:lam('#e8b52f'),bl:lam('#3b3a44'),ir:lam('#444'),gr:lam('#79b356'),lf:lam('#3f8d3c'),wd:lam('#7a5230'),gn:lam('#3a7a66')};
 const glow=(c,i)=>new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(i)});
 const inside=night?new T.MeshStandardMaterial({color:'#d9a866',emissive:'#ff9a3c',emissiveIntensity:.16,roughness:.8}):pbr?std({color:'#8a7452',roughness:.9}):lam('#8a7452');
 const bulbs=[];let im=null;const bline=(a,b,n)=>{for(let i=0;i<=n;i++)bulbs.push([0,1,2].map(k=>a[k]+(b[k]-a[k])*i/n))};
 // ---- ground, platform
 const g0=new T.PlaneGeometry(300,300).rotateX(-Math.PI/2).translate(0,-.05,0);add([g0],M.gr,false);
 add([box(6.4,.12,48,-9.3,-.06,30),box(6.4,.12,48,9.3,-.06,30),box(44,.14,9,0,-.06,4.6)],M.st);
 const st=[box(40,1.25,18,0,0,-9)];for(let i=0;i<5;i++)st.push(box(20-i*.5,.25*(i+1),.42,0,0,2.3-i*.42));add(st,M.st);
 const B=1.25,pl=[],tr=[],go=[],bl=[],gn=[];
 // ---- main block with wing arches
 const wing=[];for(const s of[-1,1])for(const x of[10.4])wing.push([s*x,2.1,4.9,2.7,7,.1]);
 pl.push(wall(-13.5,13.5,B,B+8.2,.7,-3.7,wing),box(27,8.2,10,0,B,-9.6));
 // ---- portico: five cusped arches
 const xs=[-6.55,-3.55,0,3.55,6.55],aw=x=>x?2.1:3.1,ah=x=>x?5.1:6.35;
 pl.push(wall(-8.5,8.5,B,B+8.6,.8,0,xs.map(x=>[x,aw(x),ah(x),x?2.9:3.4,7,.1])));
 pl.push(box(17,.5,4,0,B+8.1,-1.8),box(.7,8.4,3.4,-8.15,B,-1.9),box(.7,8.4,3.4,8.15,B,-1.9));
 for(const x of xs){tr.push(archTrim(x,B,aw(x),ah(x),x?2.9:3.4,.83,.075));}
 for(const w of wing)tr.push(archTrim(w[0],B,w[1],w[2],w[3],-2.97,.07));
 // columns
 const COL=[[.36,0],[.36,.2],[.24,.34],[.3,.5],[.24,.75],[.19,1.2],[.18,2.5],[.24,2.62],[.17,2.72],[.3,2.95],[.34,3.05],[.34,3.15],[0,3.15]];
 for(const x of[-8.05,-5.05,-1.95,1.95,5.05,8.05]){tr.push(lathe(COL,x,B,.95,1,16,8,.07));tr.push(lathe([[.15,0],[.15,4.3],[.24,4.4],[.24,4.6],[0,4.6]],x,B+3.1,.92,1,12))}
 // cornices + ornament bands
 const corn=(x0,x1,y,z)=>{const w=x1-x0,c=(x0+x1)/2;tr.push(box(w+.3,.14,.5,c,y,z),box(w+.55,.12,.85,c,y+.14,z),box(w+.3,.12,.55,c,y+.26,z));const n=Math.round(w/.36);for(let i=0;i<n;i++)tr.push(box(.13,.2,.34,x0+(i+.5)*w/n,y-.2,z+.18))};
 corn(-8.6,8.6,B+8.6,.65);corn(-13.6,-8.7,B+8.2,-3.1);corn(8.7,13.6,B+8.2,-3.1);
 bl.push(quad(16.6,.85,0,B+7.72,.83,5));for(const s of[-1,1])bl.push(quad(4.2,.8,s*11,B+7.4,-2.97,1.3));
 for(const x of xs)if(x){bl.push(quad(2.2,.62,x,B+5.95,.83,.9))}
 for(const s of[-1,1])bl.push(quad(3.6,.5,s*10.7,B+6,-2.97,1.8));
 // parapet: mini arches then solid domelets
 const par=(x0,x1,y,z)=>{const n=Math.round((x1-x0)/.85),w=(x1-x0)/n,h=[];for(let i=0;i<n;i++)h.push([x0+(i+.5)*w,.5,.85,.45,3,.08]);pl.push(wall(x0,x1,y,y+1.15,.22,z,h));tr.push(box(x1-x0+.1,.12,.36,(x0+x1)/2,y+1.15,z+.11));for(let i=0;i<=n;i++)tr.push(lathe(DOMELET,x0+i*w,y+1.27,z+.11,.72,12));gn.push(box(x1-x0,1,.06,(x0+x1)/2,y,z-.1))};
 par(-8.3,8.3,B+8.98,.35);par(-13.3,-8.5,B+8.58,-3.4);par(8.5,13.3,B+8.58,-3.4);
 // turrets with cupolas
 const turret=(x,z,h,s)=>{pl.push(box(1.5*s,h,1.5*s,x,B,z));for(const y of[.0,.36,.7,1])tr.push(box(1.75*s,.2,1.75*s,x,B+h*y-(y?.1:0),z));
  for(const y of[.1,.44,.76]){const ww=.8*s,hh=h*.2;tr.push(archTrim(x,B+h*y,ww,hh,hh*.6,z+.76*s,.045,5,.08));bl.push(quad(ww*.8,hh*.75,x,B+h*y+hh*.4,z+.755*s,.12))}
  const y=B+h+.1;for(let i=0;i<8;i++){const a=i*Math.PI/4+.39;tr.push(lathe([[.1,0],[.07,.15],[.06,1.1],[.11,1.25],[0,1.25]],x+Math.cos(a)*.6*s,y,z+Math.sin(a)*.6*s,s,8))}
  tr.push(lathe([[0,0],[1,0],[1.02,.08],[.8,.16],[0,.16]],x,y+1.25*s,z,s,24));go.push(lathe(ON,x,y+1.4*s,z,.68*s,32,16,.09));go.push(lathe(FIN,x,y+2.45*s,z,.62*s,12));
  bline([x-.88*s,B+h+.2,z+.88*s],[x+.88*s,B+h+.2,z+.88*s],7);for(const q of[-1,1])bline([x+q*.8*s,B+.3,z+.8*s],[x+q*.8*s,B+h,z+.8*s],Math.round(h*2.6))};
 turret(-9.25,.1,10.6,1);turret(9.25,.1,10.6,1);turret(-13.8,-3.2,10.2,1);turret(13.8,-3.2,10.2,1);
 // ---- drum + golden dome
 const dz=-9,dy=B+8.2;pl.push(lathe([[5.2,0],[5.2,1.5],[4.5,1.6],[4.4,3.6],[4.75,3.8],[4.75,4],[0,4]],0,dy,dz,1,48));
 for(let i=0;i<24;i++){const a=i*Math.PI/12;const g=archTrim(0,0,.75,1.5,1,0,.05,3,.08);g.translate(0,dy+1.9,4.5).rotateY(a).translate(0,0,dz);tr.push(g);const q=quad(.6,1.05,0,dy+2.5,4.47,.12);q.rotateY(a).translate(0,0,dz);bl.push(q);tr.push(lathe(DOMELET,Math.sin(a)*4.6,dy+4,dz+Math.cos(a)*4.6,.7,10))}
 go.push(lathe(ON,0,0,0,4.05,192,32,.075).scale(1,1.16,1).translate(0,dy+4.05,dz));go.push(lathe([[1.1,0],[1.25,.1],[.8,.3],[.35,.5],[0,.5]],0,dy+10.72,dz,1,32,12,.2));go.push(lathe(FIN,0,dy+11.1,dz,1.5,20));
 go.push(new T.TorusGeometry(.42,.07,8,30,Math.PI*1.45).rotateZ(Math.PI*.775).translate(0,dy+13.75,dz));
 for(const s of[-1,1]){pl.push(lathe([[1.5,0],[1.5,1.7],[1.65,1.8],[0,1.8]],s*5.6,dy+.4,-6.4,1,24));go.push(lathe(ON,s*5.6,dy+2.2,-6.4,1.35,96,20,.08));go.push(lathe(FIN,s*5.6,dy+4.3,-6.4,.9,14))}
 add(pl,M.pl);add(tr,M.tr);add(go,M.go);add(bl.map(g=>{const u=g.attributes.uv.array.slice();const q=world(g);return q}).length?MG(bl.map(g=>g.toNonIndexed())):bl,M.bl);add(gn,M.gn);
 // interior back wall with doors
 add([box(16,8,.1,0,B,-2.98)],inside,false);const dr=[],dt=[];for(const x of xs){dr.push(wall(x-.75,x+.75,B,B+3.9,.08,-2.92,[]));dt.push(archTrim(x,B,1.6,4.4,2.9,-2.8,.09,5))}add(dr,M.wd);add(dt,M.go);
 // ---- pool rim, bridge, planting, lamps
 add([box(.9,.62,38.6,-5.95,0,25.4),box(.9,.62,38.6,5.95,0,25.4),box(12.8,.62,.9,0,0,6.2)],M.st);
 const ir=[],bz=19,by=x=>.75+1.0*(1-(x/7)**2);for(let i=0;i<28;i++){const x=-7+i*.5+.25;ir.push(box(.52,.1,1.5,x,by(x)-.1,bz));for(const z of[-.75,.75]){ir.push(box(.05,.72,.05,x,by(x),bz+z));ir.push(box(.52,.05,.07,x,by(x)+.7,bz+z));ir.push(box(.52,.035,.05,x,by(x)+.35,bz+z));if(i%2)ir.push(new T.TorusGeometry(.14,.02,5,14).translate(x+.25,by(x)+.52,bz+z))}}
 for(const s of[-1,1])for(const z of[-.75,.75])ir.push(box(.2,1.3,.2,s*7,.5,bz+z));
 const tk=[],lf=[],lampP=[];for(const s of[-1,1]){for(let i=0;i<5;i++){const z=7+i*6.6,x=s*(11.2);const hh=4.2+R()*.8;tk.push(new T.CylinderGeometry(.1,.14,1,8).translate(x,.5,z));for(let k=0;k<420;k++){const t=Math.pow(R(),.8),a=R()*6.283,r=(1-t)*(.35+.6*Math.min(1,t*7))*(.75+.3*R());const q=new T.TetrahedronGeometry(.17+.1*R());q.scale(1,1.5,1).rotateY(R()*6).rotateZ(R()-.5).translate(x+Math.cos(a)*r,.7+t*hh,z+Math.sin(a)*r);lf.push(q)}}
  for(let i=0;i<4;i++){const z=9.5+i*6.6,x=s*7.6;ir.push(lathe([[.2,0],[.2,.15],[.09,.3],[.055,.6],[.05,2.3],[.1,2.4],[0,2.4]],x,0,z,1,10));ir.push(lathe([[.19,0],[.05,.2],[0,.28]],x,2.78,z,1,8));lampP.push([x,2.6,z])}
  for(let k=0;k<1500;k++){const q=new T.TetrahedronGeometry(.11+.07*R());q.rotateY(R()*6).rotateX(R()*3).translate(s*(12.9+R()*.8),.1+R()*.65,-1+R()*42);lf.push(q)}}
 for(const s of[-1,1])for(let t=0;t<3;t++){const x=s*(17.5+t*3.2),z=-14-t*5;for(let k=0;k<1500;k++){const a=R()*6.283,b=Math.acos(2*R()-1),r=3.1*Math.cbrt(R())*(1+.25*Math.sin(a*3+t));const q=new T.TetrahedronGeometry(.3+.2*R());q.rotateY(R()*6).rotateX(R()*3).translate(x+r*Math.sin(b)*Math.cos(a),6.6+t+r*.85*Math.cos(b),z+r*Math.sin(b)*Math.sin(a));lf.push(q)}tk.push(new T.CylinderGeometry(.25,.4,5,8).translate(x,2.5,z))}
 add([box(90,5.6,2,-58,0,-24),box(90,5.6,2,58,0,-24)],M.lf,false);add(ir,M.ir);add(tk,M.wd);add(lf,M.lf);
 // visitors
 const cl=['#f4efe4','#f4efe4','#b8324a','#2d6f8f','#d9952e','#5b3f86','#2f7a58'];const pe=[[-2.6,3.4],[-1.9,3.5],[3.1,4.2],[3.9,4.1],[6.6,3.6],[-6.9,4.4],[-8.4,9],[-8.9,9.2],[8.6,14],[-9,20],[9.2,24.5],[8.7,24.6],[.9,2.9],[-4.6,5]];
 const PB=[[.0,0],[.2,0],[.22,.1],[.17,.55],[.2,.95],[.22,1.2],[.17,1.36],[.06,1.42],[0,1.42]];const sk=[],hr=[];
 pe.forEach(([x,z],i)=>{const h=.95+R()*.14;const m=pbr?std({color:cl[i%7],roughness:.9}):lam(cl[i%7]);const g=lathe(PB,0,0,0,h,14);g.scale(1,1,.72);const a1=new T.CapsuleGeometry(.055,.5,4,8);const L1=a1.clone().rotateZ(.14).translate(-.23*h,.98*h,.03),L2=a1.clone().rotateZ(-.14).translate(.23*h,.98*h,.03);add([g.translate(x,0,z),L1.translate(x,0,z),L2.translate(x,0,z)],m);sk.push(new T.SphereGeometry(.115,14,12).scale(.9,1.12,1).translate(x,1.55*h,z));hr.push(new T.SphereGeometry(.125,14,10,0,6.3,0,1.6).translate(x,1.59*h,z-.012))});
 add(sk,pbr?std({color:'#8b5a3a',roughness:.7}):lam('#8a5a3c'));add(hr,pbr?std({color:'#15110f',roughness:.8}):lam('#222'));
 // ---- water
 if(L>=4){const wh=(u,v)=>fbm(u,v,10,4)+.5*fbm(v+.3,u,22,3);const wn=nrm(512,wh,night?5:7);
  const w=new Water(new T.PlaneGeometry(11,38),{textureWidth:608,textureHeight:1080,waterNormals:wn,sunDirection:sun.position.clone().normalize(),sunColor:night?0x223355:0xffe8c8,waterColor:night?0x03080d:0x0c3a3e,distortionScale:night?.5:.7,fog:false});w.material.uniforms.size.value=5;w.material.uniforms.time.value=3.2;w.rotation.x=-Math.PI/2;w.position.set(0,.42,25.4);S.add(w);window_w=w}
 else add([box(11,.4,38,0,0,25.4)],pbr?std({color:'#2f86d2',roughness:.9}):lam('#2f86d2'));
 // ---- lights on
 const lampM=night?glow('#ffc37a',5):pbr?std({color:'#f5ead0',roughness:.3}):lam('#fff');add(lampP.map(p=>new T.SphereGeometry(.17,12,10).translate(...p)),lampM,false);
 if(night){bline([-8.7,B+8.92,1.2],[8.7,B+8.92,1.2],52);bline([-13.4,B+8.6,-2.6],[-10.1,B+8.6,-2.6],12);bline([10.1,B+8.6,-2.6],[13.4,B+8.6,-2.6],12);
  for(const x of xs)archPts(aw(x)*1.12,ah(x)*1.035,x?2.95:3.45,7,.04).forEach((q,i)=>i%3==0&&bulbs.push([x+q[0],B+q[1],.95]));
  for(let i=0;i<60;i++){const a=i*Math.PI/30;bulbs.push([Math.sin(a)*4.85,dy+4.02,dz+Math.cos(a)*4.85]);bulbs.push([Math.sin(a)*5.25,dy+1.6,dz+Math.cos(a)*5.25])}
  bline([-5.45,.66,7],[-5.45,.66,43],72);bline([5.45,.66,7],[5.45,.66,43],72);
  for(let i=0;i<28;i++){const x=-7+i*.5+.25;bulbs.push([x,by(x)+.78,bz+.78])}
  bulbs.sort((a,b)=>Math.abs(a[0])+a[1]*.5-Math.abs(b[0])-b[1]*.5);im=new T.InstancedMesh(new T.SphereGeometry(.05,6,5),glow('#ffb35a',6),bulbs.length),mm=new T.Matrix4();bulbs.forEach((b,i)=>im.setMatrixAt(i,mm.makeTranslation(...b)));S.add(im);
  // chandeliers
  const ch=[],cg=[];for(const x of xs){const y=B+(x?3.7:4.5),r=x?.42:.7;cg.push(new T.CylinderGeometry(.02,.02,3.4,5).translate(x,y+1.9,-1.4));for(let t=0;t<3;t++)for(let k=0;k<12-t*3;k++){const a=k/(12-t*3)*6.283,q=r*(1-t*.28);ch.push(new T.SphereGeometry(.055,6,5).translate(x+Math.cos(a)*q,y+t*.26,-1.4+Math.sin(a)*q))}cg.push(new T.TorusGeometry(r,.03,5,24).rotateX(Math.PI/2).translate(x,y-.07,-1.4))}const cm=glow('#ffdca0',7);dim.push([cm,'color',cm.color.clone()]);dim.push([lampM,'color',lampM.color.clone()]);dim.push([inside,'emissiveIntensity',.16]);add(ch,cm,false);add(cg,M.go);
  const pt=(c,i,x,y,z,d=22)=>{const p=new T.PointLight(c,i,d,1.8);p.position.set(x,y,z);S.add(p);dim.push([p,'intensity',i])};
  pt('#ff9a44',17,0,B+4.3,-1.2,14);pt('#ff9a44',10,-5.3,B+3.6,-1.2,11);pt('#ff9a44',10,5.3,B+3.6,-1.2,11);
  const sp=(c,i,x,y,z,tx,ty,tz,an)=>{const s=new T.SpotLight(c,i,60,an,.8,1.5);s.position.set(x,y,z);s.target.position.set(tx,ty,tz);S.add(s,s.target);dim.push([s,'intensity',i]);return s};
  const k=sp('#ffa254',95,-9,.6,13,-2,9,0,.75);k.castShadow=true;k.shadow.mapSize.set(2048,2048);k.shadow.bias=-.0005;k.shadow.normalBias=.03;sp('#ff9a4c',60,9,.6,13,3,8,0,.75);
  sp('#ffbe62',42,-7.4,B+9.6,-3.6,-1,dy+7,dz+2,.6);sp('#ffbe62',42,7.4,B+9.6,-3.6,1,dy+7,dz+2,.6);
  sp('#ffc873',330,-15,7,26,0,dy+8.5,dz,.3);sp('#ffc873',200,16,7,26,0,dy+8.5,dz,.3);
  for(const p of lampP)if(p[2]<24)pt('#ffa050',5,p[0],p[1],p[2],9);
  // warm haze sprites
  const hc=document.createElement('canvas');hc.width=hc.height=128;const hx=hc.getContext('2d'),gr=hx.createRadialGradient(64,64,0,64,64,64);gr.addColorStop(0,'rgba(255,170,90,.5)');gr.addColorStop(1,'rgba(255,120,40,0)');hx.fillStyle=gr;hx.fillRect(0,0,128,128);const ht=new T.CanvasTexture(hc);
  for(const[x,y,z,s,o]of[[0,4,3,22,.16],[-8,3,5,14,.1],[8,3,5,14,.1],[0,17,-13,20,.16]]){const q=new T.Sprite(new T.SpriteMaterial({map:ht,blending:T.AdditiveBlending,depthWrite:false,opacity:o}));q.scale.set(s,s*.8,1);q.position.set(x,y,z);S.add(q);dim.push([q.material,'opacity',o])}
 }
 if(!night)return{render:plain};
 const rt=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,samples:4});const co=new EffectComposer(rnd,rt);co.addPass(new RenderPass(S,cam));co.addPass(new UnrealBloomPass(new T.Vector2(W/2,H/2),.32,.5,1.0));co.addPass(new OutputPass());
 co.addPass(new ShaderPass({uniforms:{tDiffuse:{value:null}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'varying vec2 u;uniform sampler2D tDiffuse;void main(){vec3 c=texture2D(tDiffuse,u).rgb;float l=dot(c,vec3(.3,.59,.11));c=mix(vec3(l),c,1.12);c+=mix(vec3(-.012,.0,.03),vec3(.02,.005,-.015),l);vec2 q=u-.5;c*=1.-.55*dot(q,q)*1.3;gl_FragColor=vec4(c,1.);}'}));
 return{render:(t,p)=>{tone();if(!shadowed){rnd.shadowMap.needsUpdate=true;shadowed=true}window_w.material.uniforms.time.value=t;for(const[o,k,v,c]of dim){const q=c?c(p):p;if(k==='color')o.color.copy(v).multiplyScalar(Math.max(.02,q));else o[k]=v*q}im.count=Math.floor(bulbs.length*Math.min(1,p*1.15));co.render()}}
}

// ================= TIMELINE =================
const TL=window.TL,FPS=30;const cv=document.createElement('canvas');cv.width=W;cv.height=H;const X=cv.getContext('2d');
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),sm=x=>{x=cl(x);return x*x*(3-2*x)},eo=x=>1-Math.pow(1-cl(x),3);
const at=k=>TL.S[k],E=TL.E;
// level sequence with glowing wipes: [time, level, direction]
const SEQ=[[0,0,1],[at('hook2')-.05,5,1],[at('k1')-.05,0,-1],[TL.w.k1,1,1],[TL.w.k2,2,-1],[TL.w.k3,3,1],[TL.w.k4,4,-1],[TL.w.k5,5,1],[TL.w.end,0,-1]];const WD=.62;
// camera keys: t, pos, target, vertical shift px
const K=[[0,[0,4.3,50],[0,4.3,0],70],[at('five'),[0,4.6,47.5],[0,4.6,0],70],[at('k1'),[0,4.6,48],[0,4.6,0],70],
[TL.w.k1+.5,[-3,6,42],[0,6,0],70],[at('k2')-.1,[-7,8.5,31],[0,8.2,-3],60],[TL.w.k2+.6,[-5,11.5,27],[0,12.2,-7],60],[at('k3')-.1,[2,12,27],[0,12.2,-7],60],
[TL.w.k3-.2,[10,5,27],[1.5,5.4,0],60],[at('k4')-.1,[7,4.2,28],[1,5,0],60],[TL.w.k4-.1,[0,3.6,44],[0,2.6,0],0],[at('k5')-.1,[0,2.6,43],[0,2.4,0],0],[TL.w.k5+.3,[0,4.3,46],[0,4.3,0],60],[TL.w.k5+3.6,[0,4.6,51],[0,4.6,0],70],[TL.w.end,[0,4.3,49],[0,4.3,0],70],[E,[0,4.3,50],[0,4.3,0],70]];
function camera(t){let i=0;while(i<K.length-2&&t>=K[i+1][0])i++;const a=K[i],b=K[i+1],m=K[Math.max(0,i-1)],n=K[Math.min(K.length-1,i+2)],d=b[0]-a[0],u=cl((t-a[0])/d);
 const h=(p0,p1,p2,p3)=>{const ma=i==0?0:(p2-p0)/(b[0]-m[0])*d,mb=i+2>=K.length?0:(p3-p1)/(n[0]-a[0])*d,lim=v=>Math.sign(v)*Math.min(Math.abs(v),3*Math.abs(p2-p1)),A=(p2-p1)*(p1-p0)<=0?0:lim(ma),B=(p3-p2)*(p2-p1)<=0?0:lim(mb),u2=u*u,u3=u2*u;return(2*u3-3*u2+1)*p1+(u3-2*u2+u)*A+(-2*u3+3*u2)*p2+(u3-u2)*B};
 const v=(j,c)=>h(m[j][c],a[j][c],b[j][c],n[j][c]);cam.position.set(v(1,0),v(1,1),v(1,2));cam.lookAt(v(2,0),v(2,1),v(2,2));cam.setViewOffset(W,H,0,-h(m[3],a[3],b[3],n[3]),W,H);cam.updateMatrixWorld()}
const LV={};const lev=L=>LV[L]||(LV[L]=build(L));
const box2=[];window.boxes=box2;
function txt(s,x,y,size,col,o={}){X.font=`${o.w||800} ${size}px ${o.f||'Inter'}`;X.textAlign=o.al||'center';X.textBaseline='alphabetic';X.lineJoin='round';if(o.sh!==0){X.shadowColor='rgba(0,0,0,.65)';X.shadowBlur=22;X.shadowOffsetY=5}X.strokeStyle='rgba(8,8,22,.9)';const sw=o.sw??size*.13;if(sw>0){X.lineWidth=sw;X.strokeText(s,x,y)}X.shadowColor='transparent';X.shadowBlur=0;X.shadowOffsetY=0;X.fillStyle=col;X.fillText(s,x,y);const w=X.measureText(s).width;const l=X.textAlign==='center'?x-w/2:x;box2.push([s,l,y-size*.8,l+w,y+size*.22]);return w}
const rr=(x,y,w,h,r)=>{X.beginPath();X.roundRect(x,y,w,h,r)};
const TT=[['k1','1/5','Procedural','modeling',1],['k2','2/5','PBR','materials',2],['k3','3/5','Shadow','mapping',3],['k4','4/5','Water','shader',4],['k5','5/5','Emissive light','+ bloom',5]];
function overlay(t){box2.length=0;
 // prompt chip on the hook
 const chip=t<at('hook2')-.05?1:t>TL.w.end+.3?eo((t-TL.w.end-.3)/.3):0;if(chip>0){X.globalAlpha=chip;X.fillStyle='rgba(18,18,30,.93)';rr(120,290,840,150,38);X.fill();X.globalAlpha=chip;txt('Prompt',165,340,34,'#ffc95c',{al:'left',sw:0,sh:0,w:700});txt('"Lucknow ka Imambara bana do"',165,403,48,'#fff',{al:'left',sw:0,sh:0,w:700});X.globalAlpha=1}
 // five keywords
 {const a=at('five')+.15,b=at('k1')-.05;if(t>a&&t<b+.25){const k=eo((t-a)/.35),q=1-cl((t-b)/.25);X.globalAlpha=k*q;txt('5',540,455+(1-k)*30,190,'#ffd052',{w:900});txt('keywords',540,545+(1-k)*30,82,'#fff',{w:900});X.globalAlpha=1}}
 for(const[k,n,a,b]of TT){const s=TL.w[k+'t'],e=s+(k==='k5'?2.0:2.3);if(t>s&&t<e+.3){const q=1-cl((t-e)/.3);const p=eo((t-s)/.32);X.globalAlpha=p*q;const y=(1-p)*34;txt(n,540,316+y,46,'#ffc95c',{w:800});txt(a,540,402+y,88,'#fff',{w:900});txt(b,540,492+y,88,'#fff',{w:900});X.globalAlpha=1}}
 // progress dots
 if(t>at('k1')&&t<at('cta')){let c=0;for(const[k]of TT)if(t>TL.w[k])c++;for(let i=0;i<5;i++){X.fillStyle=i<c?'#ffc95c':'rgba(255,255,255,.55)';X.strokeStyle='rgba(8,8,22,.5)';X.lineWidth=3;rr(440+i*42,1018,30,10,5);X.stroke();X.fill()}}
 // mid save chip
 {const a=TL.w.save,e=a+1.7;if(t>a&&t<e){const p=eo((t-a)/.25)*(1-cl((t-e+.25)/.25)),pu=1+.03*Math.sin((t-a)*9);X.save();X.translate(540,945);X.scale(p*pu,p*pu);X.fillStyle='#ffc95c';rr(-215,-46,430,92,46);X.fill();mark(-165,-24,34,48,'#17131f');X.font='800 50px Inter';X.textAlign='center';X.fillText('Save kar lo',28,17);X.restore()}}
 // recap + send card
 {const a=at('cta')-.1,b=TL.w.end;if(t>a&&t<b+.3){const f=eo((t-a)/.4)*(1-cl((t-b)/.3));X.globalAlpha=f*.66;X.fillStyle='#090a1c';X.fillRect(0,0,W,H);const l=['Procedural modeling','PBR materials','Shadow mapping','Water shader','Emissive light + bloom'];
  l.forEach((s,i)=>{const p=eo((t-a-.15-i*.14)/.35);X.globalAlpha=p*f;const y=360+i*88;txt(String(i+1),150+(1-p)*-40,y,60,'#ffc95c',{al:'left',w:900,sw:4});txt(s,222+(1-p)*-40,y,60,'#fff',{al:'left',w:800,sw:4})});
  const c=TL.w.send,p=eo((t-c)/.4);if(p>0){const pu=1+.018*Math.sin((t-c)*7);X.globalAlpha=f*p;X.save();X.translate(510,900);X.scale(pu*(.9+.1*p),pu*(.9+.1*p));X.fillStyle='#ffc95c';rr(-370,-98,740,196,44);X.fill();plane(-318,-46,96,'#17131f');X.restore();txt('Us dost ko bhejo',330,888,54,'#17131f',{al:'left',sw:0,sh:0,w:900});txt('jo bole "AI bekaar hai"',330,950,45,'#17131f',{al:'left',sw:0,sh:0,w:700})}X.globalAlpha=1}}
 caption(t)}
function mark(x,y,w,h,c){X.fillStyle=c;X.beginPath();X.moveTo(x,y);X.lineTo(x+w,y);X.lineTo(x+w,y+h);X.lineTo(x+w/2,y+h*.7);X.lineTo(x,y+h);X.closePath();X.fill()}
function plane(x,y,s,c){X.fillStyle=c;X.beginPath();X.moveTo(x,y+s*.42);X.lineTo(x+s,y);X.lineTo(x+s*.62,y+s*.95);X.lineTo(x+s*.42,y+s*.6);X.closePath();X.fill();X.strokeStyle='#ffc95c';X.lineWidth=5;X.beginPath();X.moveTo(x+s*.42,y+s*.6);X.lineTo(x+s*.93,y+s*.07);X.stroke()}
function caption(t){const c=TL.C.find(c=>t>=c.a&&t<c.b);if(!c)return;X.font='800 58px Inter';const ls=c.lines,LH=74,y0=1145-(ls.length-1)*LH/2+20;ls.forEach((l,i)=>{X.font='800 58px Inter';const sp=16,ws=l.map(w=>X.measureText(w[1]).width),tot=ws.reduce((a,b)=>a+b,0)+sp*(l.length-1);let x=540-tot/2;l.forEach((w,j)=>{const on=t>=w[0]&&t<w[2];txt(w[1],x,y0+i*LH,58,on?'#ffc95c':'#fff',{al:'left',w:800});x+=ws[j]+sp})})}
const PW=t=>t<at('k1')+1?1:cl((t-TL.w.lit)/1.7);
window.frame=function(t,q=.93){camera(t);let i=SEQ.length-1;while(i>0&&t<SEQ[i][0])i--;const[ts,L,dir]=SEQ[i];const w=i>0?(t-ts)/WD:1;
 const draw=(L)=>{lev(L).render(t+3,PW(t))};
 if(w<1){const x=sm(w)*(W+260)-130,xx=dir>0?x:W-x;draw(SEQ[i-1][1]);X.drawImage(rnd.domElement,0,0);const slant=70;draw(L);X.save();X.beginPath();if(dir>0){X.moveTo(-200,0);X.lineTo(xx+slant,0);X.lineTo(xx-slant,H);X.lineTo(-200,H)}else{X.moveTo(W+200,0);X.lineTo(xx+slant,0);X.lineTo(xx-slant,H);X.lineTo(W+200,H)}X.closePath();X.clip();X.drawImage(rnd.domElement,0,0);X.restore();
  X.save();X.globalCompositeOperation='lighter';for(const[lw,a]of[[70,.10],[34,.18],[14,.4],[5,.95]]){X.strokeStyle=`rgba(255,205,120,${a})`;X.lineWidth=lw;X.beginPath();X.moveTo(xx+slant,0);X.lineTo(xx-slant,H);X.stroke()}for(let k=0;k<26;k++){const h=(k*.618+t*.7)%1,yy=h*H,o=((k*37%17)/17-.5)*150-dir*30;X.fillStyle=`rgba(255,215,140,${.8*(1-Math.abs(o)/110)})`;X.beginPath();X.arc(xx+slant-2*slant*h+o,yy,2+k%4,0,7);X.fill()}X.restore()}
 else{draw(L);X.drawImage(rnd.domElement,0,0)}
 overlay(t);return cv.toDataURL('image/jpeg',q)};
window.READY=true;
