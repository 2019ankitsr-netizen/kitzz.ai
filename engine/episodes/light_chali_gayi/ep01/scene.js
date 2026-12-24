// Ep 01: लाइट चली गई. One branch per script line id. T(id) = start of that line.
import {THREE,clamp,ease,ramp,lerp,person,lantern,charpai,handfan,tv,room,rooftop,handShadow,cam,path,cyl,ball,box,glow,M} from '../kit.js';
export function build({T,E,END}){
  const R=room(),TV=tv(),La=lantern();TV.g.position.set(-.05,0,-1.75);R.g.add(TV.g);R.g.add(La.g);
  const boy=person({kind:'boy',top:0xe5532d,bottom:0x2b4a86}).sit(),girl=person({kind:'girl',top:0xf0b429,bottom:0x8a2f6b}).sit(),mum=person({kind:'mummy',top:0xc23a5c,top2:0x2d7f73,border:0xf2c14a});
  R.g.add(boy.g,girl.g,mum.g);
  const book=box(.34,.03,.25,M(0x3b6fb5),.45,.05,.72,R.g),pg=box(.3,.02,.22,M(0xf7f1e0),.45,.07,.72,R.g);
  // match flame in mummy's hand
  const stick=cyl(.007,.007,.16,M(0xe8cf9a),0,-.28,.06,mum.R.el,6);stick.rotation.x=1.1;const fl=glow(.5,0xffb050,0,mum.R.el);fl.position.set(0,-.3,.15);const ml=new THREE.PointLight(0xffa850,0,4,1.6);ml.position.copy(fl.position);mum.R.el.add(ml);
  const dog=handShadow('dog'),bird=handShadow('bird');for(const s of[dog,bird]){s.g.position.z=-2.12;R.g.add(s.g)}
  const wg=glow(5.4,0xff8a30,0,R.g);wg.position.set(0,1.75,-2.05);
  const F=rooftop(),c1=charpai(),c2=charpai(),La2=lantern();c1.position.set(-.85,0,-.6);c2.position.set(.85,0,-.6);F.g.add(c1,c2,La2.g);La2.g.position.set(1.75,0,.55);La2.g.scale.setScalar(.9);
  const b2=person({kind:'boy',top:0xe5532d,bottom:0x2b4a86}),g2=person({kind:'girl',top:0xf0b429,bottom:0x8a2f6b}),da=person({kind:'dadi',top:0xf1ead8,top2:0xf4efe2,border:0xb5352c,skin:0xa86c44}).sit(),fan=handfan();F.g.add(b2.g,g2.g,da.g);da.R.el.add(fan);fan.position.set(0,-.27,.05);fan.rotation.set(1.5,0,0);
  const drops=[];for(let i=0;i<46;i++){const d=ball(.022,new THREE.MeshBasicMaterial({color:0xbfe0ff}),0,-5,0,F.g,8);d.castShadow=false;drops.push(d)}const pail=new THREE.Group();cyl(.16,.12,.26,M(0x3a86c8,{roughness:.35}),0,0,0,pail);
  const C=new THREE.PerspectiveCamera(42,9/16,.05,90);
  const cut=T('h')+.62; // the moment the power goes
  function kidsFloor(){boy.g.position.set(-.46,0,.45);girl.g.position.set(.46,0,.38);boy.g.rotation.y=2.75;girl.g.rotation.y=-2.65;boy.g.visible=girl.g.visible=true}
  function roofBase(t){F.tick(t);F.town(0);La2.set(.55,t);drops.forEach(d=>d.visible=false);b2.g.rotation.set(0,0,0);g2.g.rotation.set(0,0,0);b2.g.visible=g2.g.visible=da.g.visible=true;fan.visible=true}
  function lying(t){ // kids flat on their charpais, heads on pillows
    for(const[p,x]of[[b2,-.85],[g2,.85]]){p.g.rotation.set(-Math.PI/2,0,0);p.g.position.set(x,.62,.42);p.arms([0,0,-.35,-.3],[0,0,.35,-.3])}
    da.g.position.set(-.02,0,-.95);da.g.rotation.y=.1;}
  return function(t,id){
    if(['h','t','m','s'].includes(id)){ // ---- room
      let on=t<cut?1:0;if(t>cut-.28&&t<cut)on=Math.sin(t*95)>0?1:.35;const k=on;
      R.dim=(id==='s'||(id==='m'&&t-T('m')>(E('m')-T('m'))*.62))?.5:1;R.power(k);R.fan.rotation.y=t<cut?t*14:cut*14+ (1-Math.exp(-(t-cut)*.8))*17;TV.draw(t,t<cut?1:clamp(1-(t-cut)*2.6));
      dog.g.visible=bird.g.visible=false;wg.material.opacity=0;mum.g.visible=false;fl.material.opacity=0;ml.intensity=0;stick.visible=false;La.g.visible=true;La.g.position.set(1.35,0,-.35);La.set(0,t);book.visible=pg.visible=true;TV.g.visible=true;
      kidsFloor();boy.blink(t);girl.blink(t,1.2);boy.head.rotation.set(0,0,0);girl.head.rotation.set(0,0,0);boy.talk(t,0);girl.talk(t,0);
      if(id==='h'){ // facing TV, then spin round to us and shout
        const s=ramp(t,cut+.15,cut+.6),j=t>cut?Math.abs(Math.sin((t-cut)*7))*.09*(1-ramp(t,cut+1.8,cut+2.6)):0;boy.g.rotation.y=lerp(2.75,.25,s);girl.g.rotation.y=lerp(-2.65,-.25,s);boy.g.position.y=j;girl.g.position.y=j*.8;
        const up=s*(1-.5*ramp(t,cut+2.2,cut+2.8));boy.arms([-2.7*up,0,-.35,-.3],[-2.7*up,0,.35,-.3]);girl.arms([-2.6*up,0,-.35,-.3],[-2.6*up,0,.35,-.3]);const sh=t>cut+.3&&t<cut+2?1:0;boy.talk(t,sh);girl.talk(t+.3,sh);
        const q=ramp(t,0,E('h'));cam(C,path([.2,1.35,4.5],[.05,1.05,3.75],q),path([0,.95,-.7],[0,.72,0],q),46)}
      if(id==='t'){boy.g.rotation.y=.35;girl.g.rotation.y=-.35;const u=ramp(t,T('t')+1.6,T('t')+2.1);const jig=u*Math.sin(t*9)*.12;boy.g.position.y=u*Math.abs(Math.sin(t*9))*.06;boy.arms([-2.5*u,0,-.4,-.4],[-2.5*u,0,.4,-.4]);girl.arms([-1.5*u,0,.2,-1.3],[-1.5*u,0,-.2,-1.3]);boy.body.rotation.z=jig;girl.body.rotation.z=-jig;
        boy.talk(t,u*.7);girl.talk(t,u*.7);const thr=ramp(t,T('t')+1.7,T('t')+2.5);book.position.set(.45+thr*.9,.05+Math.sin(thr*Math.PI)*.8,.72-thr*.5);book.rotation.set(thr*5,thr*3,0);pg.visible=thr<.02;
        const q=ramp(t,T('t'),E('t'));R.power(.0);cam(C,path([-.7,1.1,3.95],[.5,1.0,3.6],q),[0,.62,-.1],44)}
      else{boy.body.rotation.z=girl.body.rotation.z=0;book.position.set(.45,.05,.72);book.rotation.set(0,0,0)}
      if(id==='m'){const q=t-T('m'),d=E('m')-T('m'),lit=d*.36,lamp=d*.6;boy.g.position.set(-.78,0,.0);girl.g.position.set(-.38,0,-.75);boy.g.rotation.y=.8;girl.g.rotation.y=.6;boy.arms([0,0,-.15,-.5],[0,0,.15,-.5]);girl.arms([0,0,-.15,-.5],[0,0,.15,-.5]);book.visible=pg.visible=false;
        mum.g.visible=true;const w=ramp(q,0,lit);mum.g.position.set(lerp(1.6,.52,w),Math.abs(Math.sin(q*6))*.03*(1-w),-.28);mum.g.rotation.y=lerp(-1.3,-.25,w);La.g.position.set(.2,.0,.62);
        const bend=ramp(q,lit+.3,lamp);mum.body.rotation.x=.42*bend;mum.head.rotation.x=.2*bend;mum.arms([-.4-.5*bend,0,-.1,-.6],[-1.0-.05*bend,0,-.12,-.75+.35*bend]);mum.blink(t,.5);
        const f=ramp(q,lit,lit+.12)*(1-ramp(q,lamp+.15,lamp+.4));stick.visible=q>lit*.6;fl.material.opacity=f*(.85+.15*Math.sin(t*30));ml.intensity=2.6*f*(.92+.08*Math.sin(t*27));const L=ramp(q,lamp,lamp+.7);La.set(L,t);
        cam(C,path([.1,1.25,4.3],[.15,1.15,3.7],ramp(q,0,d)),path([.1,.95,-.2],[.12,.78,0],ramp(q,0,d)),42)}
      if(id==='s'){const q=t-T('s'),d=E('s')-T('s'),sw=d*.72;book.visible=pg.visible=false;TV.g.visible=false;La.g.position.set(0,0,.7);La.set(.95,t);La.g.visible=true;
        boy.g.position.set(-.62,0,.1);girl.g.position.set(.62,0,.1);boy.g.rotation.y=2.85;girl.g.rotation.y=-2.85;boy.arms([-2.75,0,.35,-.2],[-2.75,0,-.35,-.2]);girl.arms([-2.75,0,.35,-.2],[-2.75,0,-.35,-.2]);
        wg.material.opacity=.5+.03*Math.sin(t*11);dog.g.visible=q<sw&&q>d*.28;bird.g.visible=q>=sw;const e=ramp(q,d*.28,d*.28+.35);dog.g.scale.setScalar(.95*(.7+.3*e));dog.m.opacity=.78*e;dog.g.position.set(-.42+.03*Math.sin(t*3),1.75,-2.1);dog.set(clamp(Math.sin(q*10))*1);
        const b=clamp((q-sw)/(d-sw));bird.g.scale.setScalar(.95);bird.m.opacity=.78*ramp(q,sw,sw+.2);bird.g.position.set(lerp(-.55,.6,b),1.6+.4*b+.05*Math.sin(t*9),-2.1);bird.g.rotation.z=-.15;bird.set(Math.sin(t*11));
        const n=ramp(q,0,d);cam(C,path([.0,1.25,3.7],[0,1.35,3.0],n),path([0,1.12,-1.4],[0,1.25,-1.6],n),44)}
      return{scene:R.S,cam:C}}
    // ---- rooftop
    roofBase(t);
    if(id==='r'){const q=t-T('r'),d=E('r')-T('r');da.g.visible=false;const w=ramp(q,.1,d*.8);const st=Math.sin(q*13);b2.g.position.set(lerp(-1.7,-.35,w),Math.abs(st)*.05,1.15);b2.g.rotation.y=lerp(1.4,.2,w);b2.legs.forEach((l,i)=>{l.h.rotation.set((i?1:-1)*st*.7*(1-w*.9),0,0);l.kn.rotation.set(.4*(1-w),0,0)});
      b2.R.el.add(pail);pail.position.set(0,-.3,.1);pail.visible=true;b2.arms([-.9,0,.2,-.7],[-1.0+.35*Math.sin(q*6),0,-.2,-.7]);b2.talk(t,.6);g2.g.position.set(.72,Math.abs(Math.sin(q*8))*.07,.95);g2.g.rotation.y=-.4;g2.arms([-2.5,0,-.4,-.3],[-2.5+.3*Math.sin(q*8),0,.4,-.3]);g2.talk(t,.6);
      g2.legs.forEach(l=>{l.h.rotation.set(0,0,0);l.kn.rotation.set(0,0,0)});drops.forEach((o,i)=>{const p=((q*1.5+i/46)%1),a=i*2.4;o.visible=q>.25;o.position.set(b2.g.position.x+.35+Math.cos(a)*.25+p*(.5+.5*Math.sin(i*1.7)),.75+p*1.1-p*p*1.9,1.35+Math.sin(a)*.2+p*.5)});
      const k=ramp(q,0,d);cam(C,path([1.3,1.75,6.0],[.5,1.45,5.5],k),path([0,1.35,-1],[.12,1.05,-.6],k),44)}
    else{pail.visible=false;for(const p of[b2,g2])p.legs.forEach(l=>{l.h.rotation.set(0,0,0);l.kn.rotation.set(0,0,0)})}
    if(id==='d'){const q=t-T('d'),d=E('d')-T('d');da.g.position.set(-.1,.0,.55);da.g.rotation.y=.12;for(const[p,x,r]of[[b2,-.72,.8],[g2,.68,-.8]]){p.sit();p.g.position.set(x,0,1.0);p.g.rotation.y=r;p.head.rotation.set(-.12,0,0);p.blink(t,x);p.arms([-.9,0,.3,-1.5],[-.9,0,-.3,-1.5])}
      da.arms([-.7,0,-.2,-.9+.2*Math.sin(q*3)],[-1.25,.0,.35+.32*Math.sin(q*5.2),-.55]);da.talk(t,q>.3?.8:0);da.blink(t);da.head.rotation.set(.05,.18*Math.sin(q*1.1),.05*Math.sin(q*2));La2.g.position.set(.12,0,1.75);La2.set(.75,t);
      const k=ramp(q,0,d);cam(C,path([-.6,1.25,5.0],[.3,1.1,4.45],k),path([-.05,.85,.3],[-.05,.75,.5],k),40)}
    else{for(const p of[b2,g2]){p.body.position.y=0;p.head.rotation.set(0,0,0)}La2.g.position.set(1.75,0,.55)}
    if(id==='n'||id==='b'||id==='e'||id==='c'){lying(t);da.talk(t,0);da.arms([-.7,0,-.2,-.9],[-1.2,0,.3+.3*Math.sin(t*3.6),-.6]);da.blink(t)}
    if(id==='n'){const q=t-T('n'),d=E('n')-T('n'),k=ramp(q,0,d);const z=q>d*.62;for(const p of[b2,g2])z?p.sleep():p.blink(t,p===b2?0:1);const pt=1-ramp(q,d*.5,d*.62);b2.R.sh.rotation.set(-1.55*pt,0,.35);g2.L.sh.rotation.set(-1.45*pt,0,-.35);
      cam(C,path([0,4.3,1.3],[0,1.9,3.4],ramp(q,d*.16,d*.66)),path([0,.5,-.15],[.8,4.6,-3.6],ramp(q,d*.16,d*.66)),48)}
    if(id==='b'){const q=t-T('b'),d=E('b')-T('b'),on=d*.3;F.town(clamp((q-on)/.7));const s=ramp(q,on+.35,on+.8);for(const[p,x]of[[b2,-.85],[g2,.85]]){p.g.rotation.set(0,x*-.15,0);p.g.position.set(x,.46+Math.abs(Math.sin(q*8+x))*.14*s,.1);if(s<=0){p.g.rotation.x=-Math.PI/2;p.g.position.set(x,.62,.42);p.sleep()}else{p.blink(t,x);p.arms([-2.7*s,0,-.35,-.3],[-2.7*s,0,.35,-.3]);p.talk(t+x,1)}}
      if(s<=0){b2.talk(t,0);g2.talk(t,0)}da.g.position.set(-.02,0,-.95);da.head.rotation.y=.2*Math.sin(q*3);da.talk(t,s);const k=ramp(q,0,d);cam(C,path([0,1.9,5.4],[0,1.75,6.1],k),path([0,1.35,-1.5],[0,1.45,-1.5],k),46)}
    if(id==='e'||id==='c'){F.town(.3);b2.sleep();g2.sleep();b2.talk(t,0);g2.talk(t,0);const q=t-T('e'),d=END-T('e'),k=clamp(q/d);cam(C,path([1.0,2.3,4.3],[-.3,2.5,5.2],ease(k)),path([.0,1.0,-.6],[0,1.85,-1.8],ease(k)),46)}
    return{scene:F.S,cam:C}}}
