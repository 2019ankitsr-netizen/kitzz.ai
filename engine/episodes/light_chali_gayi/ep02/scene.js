// Ep 02: एंटीना घुमाओ. One branch per script line id. T(id) = start of that line.
import {THREE,clamp,ease,ramp,lerp,person,antenna,snowTV,owl,chai,nightHouse,room,rooftop,charpai,cam,path,box,glow,M} from '../kit.js';
export function build({T,E,END}){
  const BOY={kind:'boy',top:0xe5532d,bottom:0x2b4a86},GIRL={kind:'girl',top:0xf0b429,bottom:0x8a2f6b},MUM={kind:'mummy',top:0xc23a5c,top2:0x2d7f73,border:0xf2c14a},PAPA={kind:'papa',top:0xf3ead6,bottom:0x55627a},DADI={kind:'dadi',top:0xf1ead8,top2:0xf4efe2,border:0xb5352c,skin:0xa86c44};
  const put=(p,x,y,z,r=0)=>{p.g.position.set(x,y,z);p.g.rotation.y=r;p.g.visible=true;return p};
  const relax=p=>{p.arms([0,0,-.15,-.2],[0,0,.15,-.2]);p.body.rotation.set(0,0,0);p.head.rotation.set(0,0,0);p.talk(0,0);if(p.legs)p.legs.forEach(l=>{if(p.stand){l.h.rotation.set(0,0,0);l.kn.rotation.set(0,0,0)}})};
  // --- room with the TV
  const R=room(),TV=snowTV();TV.g.position.set(.05,0,-1.1);R.g.add(TV.g);const g1=person(GIRL),d1=person(DADI).sit(),b1=person(BOY);g1.stand=b1.stand=1;R.g.add(g1.g,d1.g,b1.g);
  // --- cutaway house: room below, Papa above
  const H=nightHouse(true),TV2=snowTV();TV2.g.scale.setScalar(.98);TV2.g.position.set(-1.45,0,-.35);TV2.g.rotation.y=.62;H.g.add(TV2.g);
  const g2=person(GIRL).sit(),b2=person(BOY).sit(),m2=person(MUM).sit(),d2=person(DADI).sit(),p2=person(PAPA),A2=antenna();p2.stand=1;H.g.add(g2.g,b2.g,m2.g,d2.g,p2.g,A2.g);
  // --- front of the house with the window
  const F=nightHouse(false),b3=person(BOY),p3=person(PAPA),A3=antenna();b3.stand=p3.stand=1;F.g.add(b3.g,p3.g,A3.g);
  // --- on the roof
  const O=rooftop(),A4=antenna(2.15),p4=person(PAPA),m4=person(MUM),b4=person(BOY),g4=person(GIRL),ow=owl(),cu=chai(),ch=charpai();p4.stand=b4.stand=g4.stand=1;O.g.add(A4.g,p4.g,m4.g,b4.g,g4.g,ow.g,cu.g,ch);ch.position.set(-2.1,0,-1.6);ch.rotation.y=.5;
  const key=new THREE.PointLight(0xffc890,5,9,1.4);key.position.set(-1.2,2.4,3);O.S.add(key);
  const C=new THREE.PerspectiveCamera(42,9/16,.05,90);
  const hold=(p,k=1,up=.25)=>[0,0,lerp(.15,1.57+up,k),0,lerp(0,-.1,k)]; // right arm out to the pole
  const walk=(p,q,v=1)=>{const s=Math.sin(q*11);p.legs.forEach((l,i)=>{l.h.rotation.set((i?1:-1)*s*.55*v,0,0);l.kn.rotation.set(.35*v,0,0)})};
  const roofPapa=(p,A,RY,k,turn)=>{const X=A===A2?-1.2:0;put(p,X-.36,RY,0,0);A.g.position.set(X+.36,RY,.02);A.set(turn);p.arms([0,0,-.15,-.2],hold(p,k))};
  function family(t,joy,laugh){ // people in the cutaway room, facing the TV on the left but readable from the front
    put(g2,-.42,0,.62,-.62);put(b2,.36,0,.5,-.6);put(d2,1.12,0,.35,-.5);put(m2,1.8,0,-.2,-.5);
    [g2,b2,d2,m2].forEach((p,i)=>{relax(p);p.blink(t,i*.7);p.g.position.y=(p===g2||p===b2?1:.25)*Math.abs(Math.sin(t*8+i))*.1*joy;p.talk(t+i*.4,Math.max(joy,laugh)*.9);p.body.rotation.x=-.1*laugh+.07*laugh*Math.sin(t*10+i)});
    g2.arms([-2.6*joy,0,-.35,-.4],[-2.6*joy,0,.35,-.4]);b2.arms([-2.6*joy,0,-.35,-.4],[-2.6*joy,0,.35,-.4]);const cl=.25*Math.sin(t*12)*joy;m2.arms([-1.0*joy,0,.2+cl,-1*joy-.2],[-1.0*joy,0,-.2-cl,-1*joy-.2]);d2.arms([-.6,0,.1,-.8],[-.6-.5*joy,0,-.1,-.8])}
  const slump=(k)=>{for(const p of[g2,b2]){p.arms([-1.7*k,0,.55*k-.15,-1.7*k-.2],[-1.7*k,0,-.55*k+.15,-1.7*k-.2]);p.head.rotation.x=.12*k}};
  return function(t,id){
    const q=t-T(id),d=E(id)-T(id),k=clamp(q/d);
    if(id==='h'||(id==='t'&&k<.45)||id==='s'){ // ---- room
      R.dim=1;R.power(.62);R.fan.rotation.y=t*9;relax(g1);g1.blink(t);d1.blink(t,1);b1.blink(t,.4);d1.talk(t,0);b1.talk(t,0);d1.g.visible=b1.g.visible=true;R.S.background.set(0x07060a);
      if(id==='h'){const bad=.42;TV.draw(t,t<bad?1:Math.max(0,.25*Math.sin(t*9)));
        const hit=ramp(t,.35,.5)*(1-ramp(t,.75,1)),turn=ramp(t,.75,1.15);put(g1,-.66,0,.1,lerp(2.1,.35,turn));g1.arms([-1.6*hit-2.2*turn,0,-.3,-.6],[-1.2-1.0*turn+.5*hit,0,.2+.1*turn,-.7+.2*Math.sin(t*12)*turn]);
        g1.head.rotation.y=turn*.42*Math.sin((t-1)*9)*(1-ramp(t,2.6,3));g1.talk(t,turn*(t<2.6?1:.15));TV.g.rotation.z=.03*Math.sin(t*60)*hit;
        d1.g.visible=false;relax(b1);put(b1,.7,0,.1,lerp(-1.9,-.25,turn));b1.arms([-1.5*turn,0,.4,-1.8*turn-.2],[-1.5*turn,0,-.4,-1.8*turn-.2]);b1.talk(t,t>1&&t<2.4?.6:0);
        cam(C,path([.2,1.4,4.7],[-.04,1.38,4.55],ramp(t,0,E('h'))),path([.02,1.37,-.3],[.02,1.36,-.3],ramp(t,0,E('h'))),46)}
      if(id==='t'){TV.g.rotation.z=0;TV.draw(t,.04);g1.g.visible=d1.g.visible=b1.g.visible=false;const e=k/.45;cam(C,path([-.35,1.0,1.55],[-.1,.98,.75],ease(e)),path([-.05,.92,-.9],[-.04,.92,-.9],e),42)}
      if(id==='s'){TV.g.rotation.z=0;const fl=.35+.35*Math.sin(t*7)*Math.sin(t*3.1);TV.draw(t,fl);put(g1,.36,0,-.38,3.5);b1.g.visible=false;d1.g.visible=false;
        const look=ramp(q,d*.36,d*.48);g1.g.rotation.y=lerp(3.7,6.0,look);g1.body.rotation.x=.3*(1-look);g1.arms([-1.3,0,.15,-.5*(1-look)-1.2*look],[-1.3+.0*look,0,lerp(-.15,.3,look),-.5+lerp(0,-1.0+.4*Math.sin(t*10),look)]);g1.talk(t,look);g1.g.position.x=lerp(.36,.5,look);
        cam(C,path([-.5,1.2,2.9],[.0,1.15,2.6],ease(k)),path([.14,1.08,-.6],[.24,1.08,-.6],k),44)}
      return{scene:R.S,cam:C}}
    if(id==='w'){ // ---- window and roof edge
      F.tick(t);relax(b3);relax(p3);const a=k<.28?0:k<.62?1:-1,sw=ramp(k,.3,.42)-2*ramp(k,.66,.78),tr=sw*.9;roofPapa(p3,A3,F.RY,1,.3+tr+.05*Math.sin(t*14)*(k>.28?1:0));p3.g.position.z=A3.g.position.z=.45;p3.g.rotation.y=0;p3.body.rotation.z=.07*sw;p3.head.rotation.set(.28,-.2,0);p3.blink(t);p3.talk(t,0);
      put(b3,0,.28,F.D/2-.12,0);b3.body.rotation.x=.12;b3.head.rotation.set(-.28,0,.12*sw);b3.blink(t,1);b3.talk(t,1);const j=.18*Math.sin(t*11);
      if(k<.3)b3.arms([-2.1,0,.35,-1.5],[-2.1,0,-.35,-1.5]);else if(sw>0)b3.arms([-.4,0,-.1,-.6],[0,0,1.75+j,0]);else b3.arms([0,0,-1.75-j,0],[-.4,0,.1,-.6]);
      cam(C,path([.4,1.95,12.6],[0,2.0,11.9],ease(k)),[0,2.07,.4],32);return{scene:F.S,cam:C}}
    if(id==='b'||id==='p'||id==='d'){ // ---- cutaway
      H.tick(t);relax(p2);
      if(id==='b'){const on=T('b')+d*.33,s=ramp(t,on-.12,on+.05),joy=ramp(t,on+.1,on+.4);TV2.draw(t,s);family(t,joy,0);if(!joy)slump(1-ramp(t,on-.1,on));roofPapa(p2,A2,H.RY,1,lerp(-.9+.5*Math.sin(q*3.2),.35,s));p2.head.rotation.set(.2,-.15,0);p2.blink(t);p2.g.position.y=H.RY;if(s>.5){p2.head.rotation.x=.05;p2.talk(t,.7);p2.arms([-2.5*joy,0,-.3,-.4],hold(p2,1))}
        cam(C,path([0,2.3,14.6],[0,2.25,13.8],ease(k)),[0,1.72,0],33)}
      if(id==='p'){const off=(a,b)=>ramp(k,a,a+.05)*(1-ramp(k,b,b+.05)),o=off(.47,2);TV2.draw(t,1-o);family(t,.55*(1-o),0);if(o>.1)slump(o);roofPapa(p2,A2,H.RY,1-.75*o,.35);p2.head.rotation.set(.12,.25*o,0);p2.blink(t);p2.talk(t,o*.5);p2.g.position.x=-1.56-.1*o;if(o>.5)p2.arms([-1.2,0,-.5,-1.5],[-1.2,0,.5,-1.5]);
        cam(C,path([.1,2.2,13.8],[-.1,2.2,13.4],ease(k)),[0,1.72,0],33)}
      if(id==='d'){TV2.draw(t,1);family(t,0,1);d2.head.rotation.z=.1*Math.sin(t*5);roofPapa(p2,A2,H.RY,1,.35);const u=ramp(k,.45,.6);p2.head.rotation.set(-.42*u,-.25*u,0);p2.blink(t);const z=ease(clamp((k-.44)/.36));cam(C,path([.1,2.0,13.5],[-1.0,3.1,6.6],z),path([.05,1.66,0],[-1.2,3.12,0],z),lerp(33,38,z))}
      return{scene:H.S,cam:C}}
    // ---- on the roof
    O.tick(t);O.town(.45);relax(p4);relax(b4);relax(g4);p4.blink(t);m4.g.visible=b4.g.visible=g4.g.visible=ow.g.visible=cu.g.visible=false;p4.g.visible=true;p4.body.position.y=0;m4.talk(t,0);A4.g.position.set(.42,0,.32);A4.set(.35);
    const stance=()=>{put(p4,-.32,0,.3,0);p4.arms([0,0,-.15,-.2],hold(p4,1))};
    if(id==='t'){const e=clamp((k-.45)/.55),w=ramp(e,0,.62);put(p4,lerp(-1.75,-.32,w),Math.abs(Math.sin(q*11))*.04*(1-w),lerp(.9,.3,w),lerp(1.1,0,ramp(e,.45,.7)));walk(p4,q,w<.98?1:0);const h=ramp(e,.55,.8);p4.arms([.5*Math.sin(q*11)*(1-h),0,-.15,-.5*(1-h)-.2],h>0?hold(p4,h):[-.5*Math.sin(q*11),0,.15,-.5]);A4.set(.35+ramp(e,.75,1)*.7);p4.talk(t,.3);cam(C,path([.5,1.7,6.0],[.1,1.55,5.3],e),[0,1.42,0],42)}
    if(id==='f'){stance();const l=ramp(k,.1,.34),land=ramp(k,.34,.4);p4.L.sh.rotation.set(-.2,0,-1.2);p4.L.el.rotation.set(0,0,-1.5);p4.legs[0].h.rotation.x=-.75;p4.legs[0].kn.rotation.x=1.35;p4.body.rotation.z=-.03+.015*Math.sin(t*3);ow.g.visible=true;ow.g.position.set(lerp(1.9,-.34,l),lerp(2.9,1.78,l)+.0*land,.3);ow.g.scale.setScalar(1.15);ow.set(t,1-land);ow.hd.rotation.y=land*.7*Math.sin(t*1.7);
      const lk=ramp(k,.46,.56);p4.head.rotation.x=-.06*lk;p4.eyes.forEach(e=>{e.position.y=.02*lk});p4.talk(t,0);cam(C,path([-.35,1.5,5.6],[.0,1.55,4.9],ease(k)),path([-.05,1.4,.2],[-.1,1.45,.3],k),42)}
    else p4.eyes.forEach(e=>{e.position.y=0});
    if(id==='m'){stance();const w=ramp(k,0,.42),gv=ramp(k,.46,.6);m4.g.visible=true;put(m4,lerp(-2.1,-1.02,w),Math.abs(Math.sin(q*7))*.03*(1-w),.62,lerp(1.4,.75,w));m4.arms([-.3,0,-.1,-.5],[-1.15*(1-.6*gv),0,-.1,-.5]);m4.blink(t,.8);m4.talk(t,w>.9?.6:0);
      const sip=ramp(k,.66,.82);p4.arms([lerp(-.9,-1.15,sip),0,lerp(-.35,.35,sip),lerp(-.5,-1.75,sip)],hold(p4,1));p4.head.rotation.y=-.35*(1-sip)*ramp(k,.2,.4);cu.g.visible=true;cu.set(t);C.updateMatrixWorld();O.S.updateMatrixWorld(true);const src=gv<.5?m4.R:p4.L,v=new THREE.Vector3();src.h.getWorldPosition(v);cu.g.position.set(v.x,v.y-.02,v.z+.08);cu.g.scale.setScalar(1.15);
      cam(C,path([-.2,1.55,5.8],[-.4,1.5,5.2],ease(k)),path([-.46,1.36,.2],[-.44,1.36,.3],k),42)}
    if(id==='e'){stance();const n=ramp(k,.3,.42)*(1-ramp(k,.86,.95));p4.head.rotation.set(0,.36*Math.sin(q*6)*n,.05);p4.arms([-.5*n,0,-.5*n-.15,-1.5*n-.2],hold(p4,1));p4.talk(t,k>.22&&k<.92?.9:0);p4.L.sh.rotation.z-=.12*Math.sin(q*5)*n;cam(C,path([.35,1.5,4.1],[.0,1.55,4.7],ease(k)),path([-.12,1.38,.3],[-.1,1.42,.3],k),40)}
    if(id==='c'){ // the children come up and hold the pole with him
      const w=ramp(q,0,.9);A4.g.position.set(.0,0,.1);A4.set(.35+.5*Math.sin(q*1.1));put(p4,-.74,0,.0,.12);p4.arms([-.2,0,-.15,-.3],[0,0,1.45,0]);p4.head.rotation.set(.12,.4,0);p4.talk(t,.0);
      b4.g.visible=g4.g.visible=true;put(b4,lerp(1.9,.42,w),Math.abs(Math.sin(q*10))*.06*(1-w),.42,lerp(-1.2,-.25,w));put(g4,lerp(2.6,.98,w),Math.abs(Math.sin(q*10+1))*.06*(1-w),.62,lerp(-1.2,-.3,w));if(w<.97){walk(b4,q);walk(g4,q)}
      b4.arms([0,0,-1.9*w-.1,-.1],[-.3,0,.2,-.4]);g4.arms([-.3,0,-.2,-.4],[0,0,2.4*w+.15+.3*Math.sin(q*8)*w,0]);b4.blink(t,.5);g4.blink(t,1.4);b4.talk(t,w*.6*(Math.sin(q*1.7)>0?1:.0));g4.talk(t+.4,w*.8);cam(C,path([.2,1.65,6.7],[.05,1.7,7.0],ease(k)),path([.08,1.58,0],[.08,1.6,0],k),42)}
    return{scene:O.S,cam:C}}}
