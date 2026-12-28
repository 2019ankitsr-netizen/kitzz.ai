// Ep 03: वीसीआर वाली रात. One branch per script line id. T(id) = start of that line.
import {THREE,clamp,ease,ramp,lerp,person,snowTV,chai,nightHouse,room,cam,path,box,cyl,ball,M,vcr,cassette,garland,rickshaw,hall,chadar,zed} from '../kit.js';
export function build({T,E,END}){
  const BOY={kind:'boy',top:0xe5532d,bottom:0x2b4a86},GIRL={kind:'girl',top:0xf0b429,bottom:0x8a2f6b},MUM={kind:'mummy',top:0xc23a5c,top2:0x2d7f73,border:0xf2c14a},PAPA={kind:'papa',top:0xf3ead6,bottom:0x55627a},DADI={kind:'dadi',top:0xf1ead8,top2:0xf4efe2,border:0xb5352c,skin:0xa86c44},
    COUS={kind:'boy',top:0x3f9a5a,bottom:0x6a4630,skin:0xa9683e},UN1={kind:'papa',top:0x4f8fc0,bottom:0x3a3a44,skin:0xa5653c,hair:0x5a544e},UN2={kind:'papa',top:0xc98a3a,bottom:0x40524a,skin:0xc08552},AUNT={kind:'mummy',top:0x5a3f9a,top2:0xd98a2b,border:0xc4281f,skin:0xc48a5c},PULL={kind:'papa',top:0x5f8f58,bottom:0x4a4038,skin:0x9a5f38};
  const put=(p,x,y,z,r=0)=>{p.g.position.set(x,y,z);p.g.rotation.set(0,r,0);p.g.visible=true;return p};
  const relax=p=>{p.arms([0,0,-.15,-.2],[0,0,.15,-.2]);p.body.rotation.set(0,0,0);p.head.rotation.set(0,0,0);p.talk(0,0);if(p.legs&&p.stand)p.legs.forEach(l=>{l.h.rotation.set(0,0,0);l.kn.rotation.set(0,0,0)})};
  const mk=(o,par,sit)=>{const p=person(o);if(sit)p.sit();else p.stand=1;par.add(p.g);return p};
  // ---- family room: VCR arrives / three cassettes / repair
  const R=room(),TV=snowTV();TV.g.position.set(0,0,-1.45);R.g.add(TV.g);const b1=mk(BOY,R.g),g1=mk(GIRL,R.g),p1=mk(PAPA,R.g),u1=mk(UN1,R.g),v1=mk(UN2,R.g),V=vcr();R.g.add(V.g);
  const CS=[['१',0xd8452e],['२',0x2f7f9a],['३',0x3f8f4a]].map(([n,c])=>{const k=cassette(n,'#'+c.toString(16));R.g.add(k.g||k);return k});
  const tb=new THREE.Group();R.g.add(tb);box(1.15,.06,.62,M(0x8a5228),0,.72,0,tb);for(const x of[-.5,.5])for(const z of[-.24,.24])box(.06,.7,.06,M(0x6b3a1c),x,.35,z,tb);const cloth=box(1.0,.012,.6,M(0xf5efe2),0,.755,.02,tb);
  // loose tape: a shiny brown ribbon spilling out of the slot
  const rib=new THREE.Group();R.g.add(rib);{const pt=[];for(let i=0;i<=60;i++){const k=i/60;pt.push(new THREE.Vector3(-.12+.42*Math.sin(k*15)*k*(.5+k*.4),-.02-.42*Math.max(0,k-.18)+.09*Math.cos(k*21)*(1-k*.5),.3+.16*Math.sin(k*6)))}const c=new THREE.CatmullRomCurve3(pt),g=new THREE.TubeGeometry(c,220,.013,5);const m=new THREE.Mesh(g,M(0x6a3a22,{roughness:.2,metalness:.35,emissive:0x1c0c06}));rib.add(m)}
  const sd=new THREE.Group();cyl(.03,.036,.15,M(0xe0a52a),0,0,0,sd,10);cyl(.009,.009,.17,M(0xd3dae2,{metalness:.5,roughness:.3}),0,-.15,0,sd,8);v1.R.el.add(sd);sd.position.set(0,-.3,.03);sd.rotation.x=-.5;
  // ---- lane: cycle rickshaw
  const L=nightHouse(false),K=rickshaw(),pu=mk(PULL,K.g),p2=mk(PAPA,K.g),V2=vcr(),ga=garland(.47,.17,30);K.g.add(V2.g,ga);L.g.add(K.g);const b2=mk(BOY,L.g),g2=mk(GIRL,L.g),m2=mk(MUM,L.g);
  // ---- hall full of neighbours
  const H=hall();const gr=mk(GIRL,H.g,1),co=mk(COUS,H.g,1),bo=mk(BOY,H.g,1),da=mk(DADI,H.g,1),mu=mk(MUM,H.g,1),pa=mk(PAPA,H.g,1),au=mk(AUNT,H.g,1),un=mk(UN1,H.g,1),w1=mk(UN2,H.g),w2=mk({...COUS,top:0xd8a02e},H.g),ds=mk(DADI,H.g);
  const SEAT=[[gr,-.68,0,.95,.0],[co,.0,0,1.08,0],[bo,.68,0,.95,0],[da,-.38,0,.12,.05],[mu,.4,0,.12,-.05],[pa,-.8,.53,-.95,.1],[au,0,.53,-.95,0],[un,.8,.53,-.95,-.1],[w1,-.27,.62,H.BZ-.36,.05],[w2,.3,1.02,H.BZ-.34,-.05]];
  const heap=new THREE.Group();H.g.add(heap);{const pp=cyl(.24,.2,.02,M(0xf0ead8),0,.03,0,heap,18);for(let i=0;i<34;i++){const a=i*2.4,r=.018*Math.sqrt(i)*1.7,q=ball(.028,M(i%2?0xd9a765:0xc08a4a),Math.cos(a)*r,.05+.07*(1-r/.2),Math.sin(a)*r,heap,8);q.scale.set(1.6,.9,.9);q.rotation.y=a}}
  const shells=[];for(let i=0;i<14;i++){const q=ball(.026,M(0xd9a765),0,0,0,H.g,8);q.scale.set(1.7,.8,1);shells.push(q)}
  const Zs=[...Array(6)].map((_,i)=>{const z=zed(i%2?'ख':'Z');H.g.add(z);return z}),C1=chadar(1.55,0x3f8f86),C2=chadar(1.2,0x9a4f7f);H.g.add(C1.g,C2.g);const cu=chai();H.g.add(cu.g);
  const fe=new THREE.Group();{const q=ball(.05,M(0xf4f0e6),0,.12,0,fe,12);q.scale.set(.7,2.6,.25);cyl(.006,.006,.24,M(0xcfc6b0),0,-.05,0,fe,6)}H.g.add(fe);
  const C=new THREE.PerspectiveCamera(42,9/16,.05,90);
  const sleepy=(p,t,i,k)=>{if(k>.5)p.sleep();p.head.rotation.set(.12*k+.05*Math.sin(t*2.2+i)*k,0,(i%2?-1:1)*.34*k);p.body.rotation.z=(i%2?-1:1)*.1*k;p.arms([-.5,0,.2,-.6],[-.5,0,-.2,-.6])};
  const seatAll=(t)=>{SEAT.forEach(([p,x,y,z,r],i)=>{put(p,x,y,z,r);relax(p);p.blink(t,i*.63);p.g.scale.setScalar(1);p.arms([-.55,0,.15,-.7],[-.55,0,-.15,-.7])});heap.visible=false;shells.forEach(s=>s.visible=false);Zs.forEach(s=>s.visible=false);C1.g.visible=C2.g.visible=false;cu.g.visible=false;fe.visible=false;ds.g.visible=false;H.back.visible=true;H.day(0)};
  const wide=(k,a=0,b=1)=>cam(C,path([.1,1.95,6.35],[-.05,1.92,6.05],ease(lerp(a,b,k))),[0,1.1,0],42);
  const snores=(t,src)=>Zs.forEach((z,i)=>{const s=src[i%src.length],q=(t*.42+i*.37)%1;z.visible=true;z.position.set(s[0]+.1+.12*Math.sin(q*6+i)+q*.1,s[1]+.32+q*.5,s[2]+.25);z.scale.setScalar(.12+.16*q);z.material.opacity=Math.sin(q*Math.PI)*.95});
  return function(t,id){
    const q=t-T(id),d=E(id)-T(id),k=clamp(q/d);
    if(id==='h'||id==='f'||id==='s'){ // ------------ family room
      R.dim=1;R.power(id==='s'?.55:.8);R.fan.rotation.y=t*9;[b1,g1,p1,u1,v1].forEach((p,i)=>{relax(p);p.blink(t,i*.7);p.g.visible=false});rib.visible=false;tb.visible=id!=='h';CS.forEach(c=>c.visible=false);V.g.visible=true;V.set(t);V.slot(0);V.g.rotation.set(0,0,0);sd.visible=id==='s';TV.g.visible=true;cloth.visible=true;
      if(id==='h'){TV.draw(t,1);const a=ramp(t,.0,.5),j=ramp(t,.5,.7),hop=Math.abs(Math.sin(t*7.5))*.1*j*(1-.6*ramp(t,2.4,3));put(b1,lerp(-1.15,-.3,a),Math.abs(Math.sin(t*13))*.05*(1-a)+hop*.7,lerp(-.2,.45,a),lerp(1.2,.14,a));b1.arms([-1.12,0,.22,-.42],[-1.12,0,-.22,-.42]);b1.talk(t,j);b1.head.rotation.z=.07*Math.sin(t*7.5)*j;
        V.g.position.set(b1.g.position.x+.05,.66+b1.g.position.y,b1.g.position.z+.42);V.g.rotation.set(.12,b1.g.rotation.y,0);V.g.scale.setScalar(.82);
        const e=ramp(t,.12,.62);put(g1,lerp(1.25,.5,e),Math.abs(Math.sin(t*8+1))*.14*j+Math.abs(Math.sin(t*13))*.05*(1-e),lerp(-.3,.15,e),lerp(-1.3,-.22,e));const up=j*(1-.35*ramp(t,2.4,3));g1.arms([-2.5*up-.3,0,-.3,-.5],[-2.5*up-.3,0,.3,-.5+.3*Math.sin(t*12)*up]);g1.talk(t+.3,j);
        const kk=ramp(t,0,E('h'));cam(C,path([.2,1.45,5.7],[.08,1.4,5.2],kk),path([.1,1.56,0],[.08,1.52,0],kk),40)}
      if(id==='f'){tb.scale.y=1.3;TV.draw(t,1);TV.g.visible=true;tb.position.set(0,0,.75);V.g.scale.setScalar(1);V.g.position.set(0,.982,.72);const on=[.12,.3,.46].map(x=>ramp(k,x-.09,x));CS.forEach((c,i)=>{c.visible=on[i]>.01;c.position.set(lerp(.06,-.12+.03*(i-1),on[i]),lerp(1.95,1.195+i*.09,on[i]),.76);c.rotation.set(0,.1*(1-i),(1-on[i])*.5);c.scale.setScalar(1.12)});
        const ins=ramp(k,.66,.84);if(ins>0){const c=CS[2];c.position.set(lerp(-.06,-.12,ins),lerp(1.375,1.068,ramp(k,.66,.74)),lerp(.76,1.2,ramp(k,.62,.7))-.52*ramp(k,.75,.84));c.rotation.y=0;c.scale.setScalar(1);V.slot(ramp(k,.66,.74)*(1-ramp(k,.86,.9)));if(k>.85)c.visible=false}
        put(b1,-.58,.5,-.02,.2);put(g1,.58,.5,-.02,-.2);const w=on[0]+on[1]+on[2];[b1,g1].forEach((p,i)=>{p.g.position.y=.5+.07*Math.abs(Math.sin(t*8+i))*(ramp(k,.8,.86));p.head.rotation.set(.16,(i?1:-1)*.05,0);p.talk(t+i*.3,.75)});const cl=.2*Math.sin(t*13);b1.arms([-1.4,0,.25+cl,-1],[-1.4,0,-.25-cl,-1]);g1.arms([-1.2-w*.25,0,.1,-1.3],[-2.1-.2*Math.sin(t*9),0,.25,-.6]);
        cam(C,path([.25,2.0,5.3],[-.08,1.9,4.9],ease(k)),path([0,1.3,.4],[0,1.28,.5],k),42)}
      if(id==='s'){tb.scale.y=1.3;TV.draw(t,.12+.1*Math.sin(t*5));tb.position.set(0,0,.75);V.g.scale.setScalar(1);const hit=x=>Math.max(0,1-Math.abs(k-x)/.05),h=Math.max(hit(.62),hit(.8));V.g.position.set(0,.982+.03*h,.72);V.g.rotation.z=.04*Math.sin(t*50)*h;V.slot(1);rib.visible=true;rib.position.set(0,1.09,.74);const gr_=.55+.45*ramp(k,.05,.5);rib.scale.set(gr_*.85,-gr_*.95,1);rib.rotation.z=.03*Math.sin(t*3);
        const a=ramp(k,.3,.42),b=ramp(k,.4,.52);put(p1,0,.12,-.2,0);p1.head.rotation.set(.22,.12*Math.sin(t*3),.1);p1.arms([-.7,0,.1,-.8],[-2.35,0,-.32,-1.35+.12*Math.sin(t*12)]);p1.talk(t,.0);
        put(u1,lerp(-1.7,-.68,a),Math.abs(Math.sin(t*11))*.04*(1-a),.12,lerp(1.2,.42,a));u1.body.rotation.x=.12*a;u1.arms([-.4,0,-.1,-.5],[lerp(-.4,-2.0,a)+1.0*h,0,-.1,-.35]);u1.head.rotation.set(.12,.05,0);u1.talk(t,a);
        put(v1,lerp(1.7,.68,b),Math.abs(Math.sin(t*11))*.04*(1-b),.12,lerp(-1.2,-.4,b));v1.body.rotation.x=.12*b;v1.arms([-.6,0,.1,-.9],[-1.75-.12*Math.sin(t*6),0,.25,-1.0]);v1.head.rotation.set(.12,-.1,.06*Math.sin(t*5));v1.talk(t+.7,b*.8);
        cam(C,path([-.2,2.0,5.7],[.12,1.95,5.4],ease(k)),path([0,1.4,.2],[0,1.38,.3],k),42)}
      return{scene:R.S,cam:C}}
    if(id==='r'){ // ------------ lane
      L.tick(t);[pu,p2,b2,g2,m2].forEach((p,i)=>{relax(p);p.blink(t,i*.8)});V2.set(t);const a=ramp(k,0,.62),X=lerp(-1.7,-.22,a),roll=X*3.2;K.g.position.set(X,.0,lerp(1.75,2.5,a));K.g.rotation.y=-.98;K.roll(roll);K.g.position.y=.015*Math.abs(Math.sin(X*14));
      put(pu,.36,.2,0,Math.PI/2);pu.body.position.y=0;pu.body.rotation.x=.3;pu.head.rotation.set(-.2,-.25,0);pu.arms([-1.12,0,.05,-.25],[-1.12,0,-.05,-.25]);const c=roll*1.3;pu.legs.forEach((l,i)=>{const s=c+i*Math.PI;l.h.rotation.set(-.75-.42*Math.sin(s),0,0);l.kn.rotation.set(.95+.45*Math.cos(s),0,0)});pu.talk(t,.25);
      put(p2,-.5,.16,.0,Math.PI/2);p2.legs.forEach(l=>{l.h.rotation.set(-1.35,0,0);l.kn.rotation.set(1.3,0,0)});p2.arms([-.95,0,.12,-.55],[-.95,0,-.12,-.55]);p2.head.rotation.set(-.06,-.3,.05*Math.sin(t*4));p2.talk(t,0);
      V2.g.position.set(-.02,.88,0);V2.g.rotation.y=Math.PI/2;V2.g.scale.setScalar(.82);ga.position.set(.24,.86,0);ga.scale.setScalar(.85);ga.rotation.y=Math.PI/2;
      const jn=ramp(k,.5,.72);put(b2,lerp(-1.9,-1.05,jn),Math.abs(Math.sin(t*8))*.13*jn,lerp(1.6,2.3,jn),.25);put(g2,lerp(2.0,.98,jn),Math.abs(Math.sin(t*8+1.2))*.13*jn,lerp(1.6,2.0,jn),-.3);put(b2,.5,.3+.06*Math.abs(Math.sin(t*8))*jn-.7*(1-ramp(k,.3,.42)),L.D/2-.3,-.1);for(const p of[b2,g2]){const s=.35*Math.sin(t*9+(p===g2?2:0));p.arms([-2.6*jn,0,-.35+s,-.5],[-2.6*jn,0,.35+s,-.5]);p.body.rotation.z=.12*Math.sin(t*8)*jn;p.talk(t,jn)}
      put(m2,.08,.0,.35,0);m2.arms([-1.2,0,.25,-1.2],[-1.2,0,-.25,-1.2]);m2.talk(t,.5*jn);m2.g.visible=true;m2.g.position.set(-.12,.0,L.D/2-.3);
      cam(C,path([.45,1.9,10.2],[.1,1.8,9.3],ease(k)),path([0,1.22,2.2],[.05,1.16,2.2],k),38);return{scene:L.S,cam:C}}
    // ------------ hall
    seatAll(t);H.flick(t);
    if(id==='m'){SEAT.forEach(([p,x,y,z],i)=>{const win=i>7,st=win?.7+.09*(i-8):.02+i*.07,a=ramp(k,st,st+.1);p.g.visible=a>.02;if(win)p.g.position.y=y-.75*(1-a);else{p.g.scale.setScalar(.6+.4*a);p.g.position.y=y+.35*Math.sin(a*Math.PI)}p.talk(t+i*.31,(i%3===0||win)?.8:.15);p.head.rotation.y=(i%2?-1:1)*.2*(1-ramp(k,.7,.8))});
      const wv=ramp(k,.84,.9);w1.arms([-2.3*wv,0,-.2+.3*Math.sin(t*10),-.5],[0,0,.15,-.2]);w2.arms([-1.2,0,.1,-1],[-1.2,0,-.1,-1]);wide(k,0,1)}
    if(id==='p'){const sec=ramp(k,.5,.58),joy=1-sec;SEAT.forEach(([p,x,y,z],i)=>{const j=i>7?.5:1;p.g.position.y=y+Math.abs(Math.sin(t*8+i*.9))*.07*joy*j;p.talk(t+i*.3,joy);if(joy>.05){const cl=.24*Math.sin(t*13+i);if(i===2)p.arms([-1.75,0,.52,-1.75],[-1.75,0,-.52,-1.75]);else if(i%3===0)p.arms([-2.5*joy-.3,0,-.3,-.4],[-2.5*joy-.3,0,.3,-.4]);else p.arms([-1.05,0,.22+cl,-1.05],[-1.05,0,-.22-cl,-1.05])}
        if(sec>.5&&i<8){const m=.5+.5*Math.sin(t*6+i*1.7);p.arms([-.6,0,.3,-.8],[lerp(-.75,-1.15,m),0,-.35,lerp(-.7,-1.95,m)]);p.talk(t*.7+i,.3)}});
      if(sec>.02){heap.visible=true;heap.position.set(.34,0,1.5);heap.scale.setScalar(1.25*sec);shells.forEach((s,i)=>{const p=SEAT[i%8],u=(t*1.15+i*.31)%1,dx=(i%2?-1:1)*.35;s.visible=true;s.position.set(p[1]+dx*u,p[2]+.75+u*1.1-u*u*1.8,p[3]+.35+.2*u);s.rotation.set(t*8+i,i,t*5)})}
      wide(k,.2,1)}
    if(id==='t'){const a=i=>ramp(k,.12+((i*3)%10)*.045,.2+((i*3)%10)*.045);SEAT.forEach(([p,x,y,z],i)=>{if(i===3){p.arms([-.5,0,.2,-.7],[-.5,0,-.2,-.7]);p.head.rotation.y=.25*Math.sin(q*2.2)*ramp(k,.6,.7);return}const s=a(i);sleepy(p,t,i,s);if(i===7||i===1)p.talk(0,0),p.mouth.scale.y=.02+s*(.4+.35*Math.sin(t*5));p.g.position.y=y+.012*Math.sin(t*2.4+i)});
      if(k>.4)snores(t,[[.8,1.85,-.95],[0,.95,1.08],[-.8,1.85,-.95]]);H.flick(t,.8);wide(k,.4,1)}
    if(id==='d'){SEAT.forEach(([p,x,y,z],i)=>{if(i===3){p.g.visible=false;return}sleepy(p,t,i,1);p.g.position.y=y+.012*Math.sin(t*2.4+i)});const pull=ramp(k,.42,.8),wk=ramp(k,0,.3);da.g.visible=false;
      put(gr,-.2,0,1.05,.08);put(bo,.52,0,1.05,-.08);gr.body.rotation.z=-.08;bo.body.rotation.z=.08;gr.head.rotation.z=-.16;bo.head.rotation.z=.2;[au,w1,w2,co].forEach(p=>p.g.visible=false);put(mu,.42,0,.05,0);put(pa,-.42,.53,-.95,.1);put(un,.55,.53,-.95,-.1);co.mouth.scale.y=.4+.3*Math.sin(t*5);
      put(ds,lerp(-1.5,-.82,wk),Math.abs(Math.sin(q*7))*.02*(1-wk),.55,lerp(1.2,.55,wk));ds.body.rotation.x=.2*ramp(k,.3,.45);ds.blink(t);ds.head.rotation.set(.18,.1,.04*Math.sin(t*2));ds.arms([-1.0,0,.0,-.35],[-1.0-.35*Math.sin(pull*Math.PI),0,-.1,-.35]);
      C1.g.visible=true;C1.g.position.set(.16,0,1.05);C1.set(lerp(.12,1,pull),t,Math.sin(pull*Math.PI)*.45);heap.visible=false;H.flick(t,.75);
      cam(C,path([.3,1.8,6.5],[.0,1.65,5.9],ease(k)),path([-.17,1.02,.6],[-.17,.96,.7],k),40)}
    if(id==='g'){H.day(1);H.flick(t,1);[w1,w2,un,au].forEach(p=>p.g.visible=p===un||p===au);put(da,0,.0,1.05,0);da.talk(t,0);const sm=ramp(k,.62,.74);
      const P=[[gr,-.72,0,.72,.75],[bo,.74,0,.72,-.75],[co,.42,0,.05,-.35],[mu,-.42,0,-.02,.35],[pa,-.78,.53,-.95,.3],[au,0,.53,-.95,0],[un,.78,.53,-.95,-.3]];P.forEach(([p,x,y,z,r],i)=>{put(p,x,y,z,r);const on=(1-sm);p.talk(t+i*.37,on*.9);const s=.18*Math.sin(t*7+i);p.arms([-.9*on-.3,0,-.45*on+.1,-1.0+s],[-.9*on-.3,0,.45*on-.1,-1.0-s]);p.body.rotation.x=.12*sm;p.head.rotation.y=-r*.35+.12*Math.sin(t*4+i)*on});
      da.head.rotation.set(-.02,.28*Math.sin(q*2.6)*(1-sm),.1*sm*Math.sin(t*3.2));cu.g.visible=true;cu.set(t);const sip=ramp(k,.3,.42)*(1-ramp(k,.5,.58));da.arms([-.55,0,.2,-.8],[lerp(-.75,-.95,sip),0,-.3,lerp(-1.0,-1.85,sip)]);C.updateMatrixWorld();H.S.updateMatrixWorld(true);const v=new THREE.Vector3();da.R.h.getWorldPosition(v);cu.g.position.set(v.x-.02,v.y-.03,v.z+.08);
      cam(C,path([.1,1.85,6.2],[0,1.75,5.6],ease(k)),path([0,1.1,.3],[0,1.06,.5],k),41)}
    if(id==='c'){[da,mu,pa,au,un,w1,w2].forEach((p,i)=>{p.g.visible=false;sleepy(p,t,i,1)});put(co,0,0,.85,0);co.sleep();co.body.rotation.x=.05*Math.sin(t*2.2);co.head.rotation.set(-.12,0,.26);co.mouth.scale.y=.45+.35*Math.sin(t*4.4);co.smile.visible=false;C2.g.visible=true;C2.g.position.set(0,0,.85);C2.set(.85,t,0);
      put(gr,-.68,0,.95,.45);put(bo,.68,0,.95,-.45);gr.blink(t);bo.blink(t,.9);const tk=.5+.5*Math.sin(t*9);bo.arms([-1.75,0,.5,-.45-.14*tk],[-.5,0,-.2,-.8]);bo.talk(t,.5);bo.body.rotation.z=.08;gr.arms([-.5,0,.2,-.8],[-1.7,0,-.45,-1.75]);gr.body.rotation.x=.08*Math.sin(t*11);gr.talk(t+.5,.35);
      C.updateMatrixWorld();H.S.updateMatrixWorld(true);const v=new THREE.Vector3();bo.L.h.getWorldPosition(v);fe.visible=true;fe.position.set(v.x-.05,v.y+.04,v.z+.05);fe.rotation.set(0,0,1.05+.25*Math.sin(t*9));snores(t,[[0,.85,.8]]);Zs.forEach((z,i)=>{if(i>1)z.visible=false;const u=(t*.42+i*.5)%1;z.position.set(.08+.14*u,1.14+u*.13,1.0);z.scale.setScalar(.1+.08*u);z.material.opacity=Math.sin(u*Math.PI)});
      H.flick(t,.9);cam(C,path([.15,1.5,5.6],[0,1.45,5.3],ease(k)),path([0,1.17,.8],[0,1.15,.8],k),42)}
    return{scene:H.S,cam:C}}}
