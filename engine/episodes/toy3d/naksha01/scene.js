import {THREE,clamp,ease,ramp,lerp,ball,cyl,glow,M,cam,path} from '/lcg/kit.js';
import {india,at,route,train,palm,teaRows,temple,label} from '/sets/map.js';
const PTS=[[27.47,94.91],[26.7,94.2],[25.9,93.73],[26.1,92.6],[26.14,91.74],[26.35,90.5],[26.3,89.45],[26.7,88.35],[25.1,88.0],[23.6,87.5],[22.33,87.32],[21.5,86.9],[20.27,85.84],[19.2,84.75],[17.69,83.22],[16.5,80.64],[14.4,79.95],[12.97,79.14],[11.66,78.15],[11,76.97],[10.78,76.65],[9.98,76.28],[8.9,76.6],[8.49,76.95],[8.12,77.5]];
export async function build({T,E,END}){const W=await india(),R=route(PTS),Tr=train(1.15);W.g.add(R.g,Tr.g);const c=new THREE.PerspectiveCamera(42,9/16,.05,90);
  const put=(o,la,lo,s=1)=>{const p=at(la,lo,.13);o.position.copy(p);o.scale.setScalar(s);W.g.add(o);return o};
  W.g.add(teaRows(at(27.15,95.45,.13)),teaRows(at(26.95,94.35,.13)));for(const[a,b,s]of[[10.4,76.35,1],[9.5,76.55,.9],[9.1,76.85,1.05],[8.75,77.0,.9],[10.9,76.2,.8],[8.35,77.25,.95],[11.5,75.9,.85],[16.2,80.9,.7],[17.3,82.3,.7],[20.1,86.2,.7]])put(palm(),a,b,s);put(temple(.42),19.9,85.55,1);put(temple(.5,0xc9a05a),10.9,78.8,.9);put(temple(.34,0xe8d8b8),22.7,88.1,.9);
  const l1=label('डिब्रूगढ़'),l2=label('कन्याकुमारी',1.7),l3=label('बंगाल',1.1),l4=label('ओडिशा',1.1),l5=label('आंध्र',1.1),l6=label('केरल',1.1);for(const[l,a,b,h]of[[l1,27.47,94.6,.75],[l2,8.1,77.6,.62],[l3,23.4,87.9,.75],[l4,20.3,85.4,.95],[l5,16.6,80.5,.8],[l6,10.3,76.4,.85]]){l.userData.b=at(a,b,.15);W.g.add(l)}
  const stops=[];for(let i=0;i<26;i++){const p=R.cv.getPointAt((i+.5)/26);const g=new THREE.Group();ball(.05,M(0xff5a36,{roughness:.3,emissive:0x661400}),0,.2,0,g,12);cyl(.008,.008,.18,M(0xffffff),0,.09,0,g,6);g.position.copy(p);W.g.add(g);stops.push(g)}
  const P=u=>R.cv.getPointAt(clamp(u,.0001,.9999));
  return(t,id)=>{W.tick(t);const q=t-T(id),d=E(id)-T(id),k=clamp(q/d);[l1,l2,l3,l4,l5,l6].forEach(l=>l.visible=false);stops.forEach(s=>s.visible=false);let u=1,v;W.cl.forEach((o,i)=>{o.visible=true;o.position.y=1.7+.05*Math.sin(t+i)});
    const chase=(u,dist,h,side,look=.05)=>{const a=P(u),b=P(u-.035),f=a.clone().sub(b).setY(0).normalize(),r=new THREE.Vector3(-f.z,0,f.x);const pos=a.clone().addScaledVector(f,-dist).addScaledVector(r,side);pos.y=h;const lk=P(u+look);lk.y=.15;return[pos.toArray(),lk.toArray()]};
    if(id==='h'){v=ramp(q,0,d*.8);u=v;R.set(v);const e=ease(k);cam(c,path([.15,18.2,9.2],[.15,16.6,8.8],e),[.12,0,.0],42)}
    else if(id==='n'){W.cl.forEach(o=>o.visible=false);u=lerp(.02,.1,k);R.set(1);const e=ease(k);cam(c,path([3.3,2.0,3.0],[1.9,2.6,3.6],e),path([2.6,.2,-.7],[1.2,.1,-.3],e),44);u=lerp(.2,.33,k)}
    else if(id==='a'){u=lerp(.02,.085,ease(k));R.set(u);const a=at(27.0,94.6);cam(c,path([a.x-1.5,1.35,a.z+2.5],[a.x-.7,1.1,a.z+2.1],ease(k)),[a.x-.12,.18,a.z-.05],40);l1.visible=true;W.cl.forEach(o=>o.visible=false)}
    else if(id==='b'){u=lerp(.24,.66,k);R.set(u);const[p,l]=chase(u,1.75,1.5,.95);cam(c,p,l,46);l3.visible=u<.42&&u>.27;l4.visible=u>.4&&u<.55;l5.visible=u>.55}
    else if(id==='c'){u=lerp(.66,.8,k);R.set(u);const[p,l]=chase(u,1.5,1.25,.9);cam(c,p,l,46);W.cl.forEach(o=>o.visible=false)}
    else if(id==='k'){u=lerp(.84,.999,ease(clamp(k*1.08)));R.set(u);const a=at(9.5,76.8);cam(c,path([a.x-1.5,1.4,a.z+1.7],[a.x-.55,1.15,a.z+2.6],ease(k)),path([a.x,.2,a.z-.3],[a.x+.12,.15,a.z+.35],ease(k)),42);l6.visible=k<.5;l2.visible=k>.5;W.cl.forEach(o=>o.visible=false)}
    else if(id==='d'){R.set(ramp(q,0,d*.7));u=ramp(q,0,d*.7);cam(c,path([.15,17.2,8.4],[.15,18.2,9.0],ease(k)),[.12,0,1.3],42)}
    else if(id==='s'){R.set(1);u=1;stops.forEach((s,i)=>{const z=clamp((q-i*.045)*5);s.visible=z>0;s.scale.setScalar(z*(1+.4*Math.sin(z*3.14)))});cam(c,path([2.4,10.5,9.6],[1.0,11.6,10.2],ease(k)),[.9,0,.7],44)}
    else{u=(k*.9)%1;R.set(1);stops.forEach(s=>{s.visible=true;s.scale.setScalar(.8)});cam(c,path([.15,18.2,9.4],[.15,17.6,9.0],ease(k)),[.12,0,-.9],42);u=lerp(.05,.6,k)}
    Tr.g.children.forEach(o=>o.scale.setScalar(['h','d','z','s','n'].includes(id)?2.6:1.15));Tr.set(R.cv,u);[l1,l2,l3,l4,l5,l6].forEach((l,i)=>{const b=l.userData.b;const D=c.position.distanceTo(b),w=D*(i<2?.3:.24);l.position.copy(b);l.position.y=.2+D*.1;l.scale.set(w,w*150/512,1)});return{scene:W.S,cam:c}}}
