// Ep 05: रज़ाई और मूँगफली. One branch per script line id. T(id) = start of that line.
import {THREE,clamp,ease,ramp,lerp,person,cam,path,ball,M,reach,chai,zed,woolCap,monkeyCap,muffler,shawl,peanut,shellHalf,bigShell,thonga,razai,palang,sardiRoom,alav,aangan,box,cyl} from '../kit.js';
export function build({T,E,END}){
  const BOY={kind:'boy',top:0xe5532d,bottom:0x2b4a86},GIRL={kind:'girl',top:0xf0b429,bottom:0x8a2f6b},COUS={kind:'boy',top:0x3f9a5a,bottom:0x6a4630,skin:0xa9683e},PAPA={kind:'papa',top:0xe9dfc8,bottom:0x55627a,s:.94},DADI={kind:'dadi',top:0xf1ead8,top2:0xf4efe2,border:0xb5352c,skin:0xa86c44},GROWN={kind:'papa',top:0xe5532d,bottom:0x2b4a86};
  const put=(p,x,y,z,r=0)=>{p.g.position.set(x,y,z);p.g.rotation.set(0,r,0);p.g.visible=true;return p};
  const relax=(p,t,i)=>{p.arms([-.3,0,-.1,-.5],[-.3,0,.1,-.5]);p.body.rotation.set(0,0,0);p.head.rotation.set(0,0,0);p.talk(0,0);p.blink(t,i*.7+.3)};
  const W=(o,x,y,z)=>{o.updateMatrixWorld(true);const v=o.localToWorld(new THREE.Vector3(x,y,z));return[v.x,v.y,v.z]};
  const mk=(o,par,sit)=>{const p=person(o);if(sit)p.sit();par.add(p.g);return p};
  const dress=(b,c,p)=>{muffler(b,0x2f7f9a);woolCap(c,'#8a2f6b','#f4e3b0');monkeyCap(p)};
  // ---- bedroom: seated set, lying set
  const R=sardiRoom(),B=palang();R.g.add(B.g);const Q=razai();Q.g.position.y=.5;R.g.add(Q.g);const Q2=razai(1.35,{a:'#8d96a6',b:'#5f6878',plain:1});Q2.g.position.y=.5;R.g.add(Q2.g);
  const b=mk(BOY,R.g,1),s=mk(GIRL,R.g,1),c=mk(COUS,R.g,1),p=mk(PAPA,R.g,1);dress(b,c,p);const sh=shawl(p,0x7d5236,0xe0b060);
  const lb=mk(BOY,R.g),ls=mk(GIRL,R.g),lc=mk(COUS,R.g),lp=mk(PAPA,R.g);dress(lb,lc,lp);const gr=mk(GROWN,R.g,1);
  const cone=thonga(),cup=chai(),one=peanut(1.9),BS=bigShell();R.g.add(cone,cup.g,one,BS.g);
  const pile=[...Array(54)].map((_,i)=>{const q=i%4?shellHalf(1.25):peanut(1.1);R.g.add(q);return q}),fly=[...Array(12)].map(()=>{const q=shellHalf(1.3);R.g.add(q);return q});
  const Zs=[0,1,2,3].map(i=>{const z=zed(i%2?'ख':'Z');R.g.add(z);return z});
  const all=[b,s,c,p,lb,ls,lc,lp,gr],X=[-.87,-.29,.29,.87],SZ=-.6;
  const reset=t=>{all.forEach((o,i)=>{relax(o,t,i%4);o.g.visible=false});[cone,cup.g,one,BS.g,...pile,...fly,...Zs].forEach(o=>o.visible=false);sh.on(false);Q.g.visible=true;Q2.g.visible=false;R.modern(false);B.pillows.forEach(q=>q.visible=true)};
  const sit=(o,x,dy=0,r=0)=>put(o,x,.5+dy,SZ,r);
  const hold=(o,x,d=.17)=>{for(const[k,q]of[['L',-d],['R',d]]){const e=Q.edge(x+q);reach(o,k,[e[0],e[1]+.55,e[2]+.05])}};
  const C=new THREE.PerspectiveCamera(42,9/16,.05,90);
  const heads=(k)=>cam(C,path([.1,2.1,5.75],[0,2.02,5.5],ease(k)),path([0,1.5,-.4],[0,1.47,-.4],k),42);
  // ---- courtyard
  const A=aangan(),F=alav();A.g.add(F.g);F.g.position.set(0,0,.75);F.g.scale.setScalar(.92);const ab=mk(BOY,A.g,1),as=mk(GIRL,A.g,1),ac=mk(COUS,A.g,1),ad=mk(DADI,A.g,1),ap=mk({...PAPA,s:1},A.g,1);dress(ab,ac,ap);shawl(ad,0x9a3f4f,0xf0c860).on(true);
  const seat=box(1.9,.3,.5,M(0x7a4522),0,.15,-.55,A.g);
  return function(t,id){
    const q=t-T(id),dd=E(id)-T(id),k=clamp(q/dd);
    if(id==='a'){A.tick(t);F.set(t);[ab,as,ac,ad,ap].forEach((o,i)=>relax(o,t,i));put(ad,-.45,.3,-.5,.1);put(ap,.45,.3,-.5,-.1);put(ab,-.8,0,.3,.75);put(as,.8,0,.3,-.75);ac.g.visible=false;
      const rub=.05*Math.sin(t*11);[[ab,1],[as,-1],[ap,0]].forEach(([o,sd],i)=>{const a=ramp(k,.12+i*.06,.3+i*.06),x=o.g.position.x*.52,y=i===2?.86:.66,z=i===2?.0:.55;for(const[w,e]of[['L',-1],['R',1]])reach(o,w,[lerp(o.g.position.x+e*.15,x+e*.085+rub*e*.5,a),lerp(y-.2,y+rub*e,a),lerp(z-.1,z,a)]);o.head.rotation.set(.1,.0,.05*Math.sin(t*3+i))});
      const no=ramp(k,.62,.7);ad.head.rotation.set(0,.28*Math.sin(t*6)*no,.04*Math.sin(t*2));ad.talk(t,no*.9);ab.talk(t,(1-no)*.6);as.talk(t+.4,(1-no)*.5);ab.body.rotation.z=.02*Math.sin(t*19);as.body.rotation.z=.02*Math.sin(t*19+1);
      cam(C,path([-.3,2.0,6.7],[.12,1.9,6.35],ease(k)),path([0,.92,0],[0,.88,0],k),42);return{scene:A.S,cam:C}}
    reset(t);
    if(id==='h'||id==='c'){ // heads pop out of the quilt; at the end everyone ducks back in, so the loop closes
      R.mode(1,0,0);const O=[b,s,c,p],h=id==='h',dv=h?0:ramp(k,.86,.97),tug=h?0:ramp(k,.1,.2)*(1-ramp(k,.8,.86)),cx=.3*Math.sin(q*3.6)*tug;
      O.forEach((o,i)=>{const st=.02+[0,2,1,3][i]*.13,a=h?ramp(q,st,st+.24):1-dv,ov=h?.16*Math.sin(clamp((q-st)/.42)*Math.PI):0;sit(o,X[i]+cx*.12,-(i===3?1.12:1.02)*(1-a)+ov*(q<st+.42?1:0)+.03*Math.abs(Math.sin(t*6+i)),0);o.head.rotation.z=.07*Math.sin(t*5+i*1.3);o.head.rotation.y=.12*Math.sin(t*2+i);o.talk(t+i*.37,h?ramp(q,.5,.7)*.8:.75*(i===0||i===2?1:.5))});
      Q.sit({cx,bodies:X,t,wave:h?1-ramp(q,.5,.9):Math.max(tug*.5,dv)});O.forEach((o,i)=>{if(o.g.position.y>.2)hold(o,X[i]+(i<2?.05:-.05)*0)});
      if(!h){b.body.rotation.z=.12*Math.cos(q*3.6)*tug;c.body.rotation.z=.12*Math.cos(q*3.6)*tug;p.body.rotation.z=.1*Math.cos(q*3.6)*tug}
      cam(C,path([.12,2.2,5.9],[0,2.15,5.75],h?ease(k):0),path([0,1.78,-.4],[0,1.76,-.4],h?k:0),42)}
    if(id==='i'){R.mode(1,0,0);const J=[[b,.1,.34,0],[s,.28,.5,1],[c,.46,.66,2]],b0=[X[3]];sit(p,X[3]);let wv=0;J.forEach(([o,a,e,i])=>{const u=ramp(k,a,e),r=clamp((k-a)/(e-a)),L=i===2?1:-1;o.g.visible=k>a-.08;const sx=i===2?.29:X[i];put(o,lerp(L*1.75,sx,u),.5+.95*Math.sin(r*Math.PI)*(r<1?1:0)+(u>=1?.03*Math.abs(Math.sin(t*16)):0),lerp(.35,SZ,u),(1-u)*-L*1.0);if(r<1){o.arms([-2.5,0,-.5,-.3],[-2.5,0,.5,-.3]);o.talk(t,1)}else{b0.push(sx)}wv+=r>.85?Math.max(0,1-(k-e)/.1):0});
      const br=ramp(k,.7,.74)*(1-ramp(k,.9,.98));Q.sit({bodies:b0,t,wave:clamp(wv*1.3+br*.5)});
      p.g.position.y+=.28*Math.sin(clamp((k-.69)/.1)*Math.PI);p.head.rotation.set(-.15*br,-.35*ramp(k,.1,.2),.1*Math.sin(t*22)*br);p.talk(t,br);p.eyes.forEach(e=>e.scale.multiplyScalar(1));J.forEach(([o,a,e],i)=>{if(k>=e){hold(o,o.g.position.x);o.body.rotation.z=.035*Math.sin(t*24+i);o.talk(t*1.4+i,.35+.4*br);o.head.rotation.y=.3*br}});hold(p,X[3]);
      cam(C,path([-.15,2.15,5.95],[.05,2.05,5.6],ease(k)),path([0,1.32,-.4],[0,1.28,-.4],k),42)}
    if(id==='f'){R.mode(1,0,0);const sw=[ramp(k,.06,.16),ramp(k,.24,.33),ramp(k,.4,.49)],calm=ramp(k,.52,.6),P=[X[0],X[1],X[2],X[3]];const pos=[0,1,2,3];let xs=[...X];const swap=(i,j,a)=>{const xi=xs[i],xj=xs[j];xs[i]=lerp(xi,xj,a);xs[j]=lerp(xj,xi,a);return Math.sin(a*Math.PI)};
      const ord=[b,s,c,p],hp=[0,0,0,0];xs=[X[0],X[1],X[3],X[2]];let h1=swap(0,1,sw[0]);hp[0]+=h1;let h2=swap(3,2,sw[1]);hp[2]+=h2;let h3=swap(1,0,sw[2]);hp[1]+=h3;
      ord.forEach((o,i)=>{sit(o,xs[i],.5*hp[i]+.03*Math.abs(Math.sin(t*9+i))*(1-calm));o.g.position.z+=.28*hp[i]-.12*(h1+h2+h3)*(hp[i]>0?0:1);o.head.rotation.z=.1*Math.sin(t*10+i)*(1-calm);o.talk(t+i*.3,(1-calm)*.9)});
      const cx=-.42*ramp(k,.56,.68);Q.sit({cx,w:2.35,bodies:xs,t,wave:(1-calm)*.7});[b,s,c].forEach((o,i)=>{if(hp[i]<.05)hold(o,xs[i]);if(calm>.5)o.smile.visible=true});
      const cold=ramp(k,.68,.76);if(cold>.01){p.body.rotation.z=.05*Math.sin(t*34)*cold;p.head.rotation.set(.1,-.45*cold,.05*Math.sin(t*34)*cold);p.talk(t*1.9,.45*cold);p.arms([-1.25,0,.45,-1.5],[-1.25,0,-.45,-1.5])}else hold(p,xs[3]);
      cam(C,path([-.05,2.15,5.9],[.1,2.0,5.55],ease(k)),path([0,1.3,-.4],[0,1.24,-.4],k),42)}
    if(id==='p'){R.mode(1,0,0);const O=[b,s,c,p];Q.sit({bodies:X,t});O.forEach((o,i)=>{sit(o,X[i]);const m=.5+.5*Math.sin(t*7+i*1.7),z=SZ+.4;reach(o,'R',[X[i]+.1,lerp(1.02,1.24,m),lerp(z,SZ+.3,m)]);reach(o,'L',[X[i]-.12,1.0,z]);o.talk(t*.9+i,.45);o.head.rotation.set(.08,.15*Math.sin(t*1.7+i),.04*Math.sin(t*4+i))});
      cone.visible=true;cone.position.set(0,.68,.12);cone.rotation.set(-.12,0,.06*Math.sin(t*3));cone.scale.setScalar(.98);
      pile.forEach((o,i)=>{const on=ramp(k,.05+i*.0155,.1+i*.0155),a=i*2.4,x=Math.sin(i*12.9)*1.02,z=.15+.75*Math.abs(Math.sin(i*7.3));if(on<=0||(Math.abs(x)<.2&&z<.4))return;o.visible=true;o.position.set(x,lerp(1.15,.755-.05*(z-.3),on*on),lerp(z-.3,z,on));o.rotation.set((1-on)*6+.2*Math.sin(i),a,(1-on)*5)});
      fly.forEach((o,i)=>{const u=(t*1.5+i*.29)%1,x=X[i%4],dx=(i%3-1)*.35;o.visible=k>.06;o.position.set(x+dx*u,1.1+1.1*u-1.5*u*u,SZ+.4+.55*u);o.rotation.set(t*9+i,i,t*7)});
      cam(C,path([.25,2.35,5.7],[-.05,2.25,5.25],ease(k)),path([0,1.2,-.2],[0,1.14,-.1],k),43)}
    if(id==='k'){R.mode(1,0,0);const Y=[-.42,.42];sit(b,Y[0],0,.22);sit(s,Y[1],0,-.22);Q.sit({bodies:Y,t,w:2.2});const gv=ramp(k,.3,.46),op=ramp(k,.66,.76),la=ramp(k,.8,.86);BS.g.visible=true;const w=[lerp(-.2,.03,gv)+.0,1.02+.1*Math.sin(gv*Math.PI)-.03*op,.04];BS.g.position.set(...w);BS.g.rotation.set(.42,lerp(.3,-.1,gv),.05*Math.sin(t*3));BS.g.scale.setScalar(.86);BS.open(op);
      if(gv<.95)reach(b,'R',[w[0]-.16,w[1]-.06,w[2]-.03]);else if(la<.5)b.R.sh.rotation.set(-.6,0,.1);reach(b,'L',[-.58,1.0,-.2]);if(gv>.5)reach(s,'L',[w[0]-.02,w[1]-.14,w[2]-.02]);else reach(s,'L',[.25,1.0,-.15]);reach(s,'R',gv>.8?[w[0]+.22,w[1]-.05,w[2]-.03]:[.58,1.0,-.2]);
      b.head.rotation.set(.04,.35*(1-la*.3),.08*Math.sin(t*3));b.talk(t,(k<.62?.55*ramp(k,.4,.5):0)+la);s.head.rotation.set(.2*gv*(1-la),-.3+.15*gv,0);s.talk(t,op*(1-la)*.5);if(op>.6&&la<.5)s.mouth.scale.y=1.1;
      if(la>0){b.arms([-1.2,0,.4,-1.7],[-1.2,0,-.4,-1.7]);b.g.position.y+=.05*Math.abs(Math.sin(t*12))*la;b.body.rotation.x=.12*Math.sin(t*11)*la;s.head.rotation.set(-.05,-.5*la,.06*Math.sin(t*14));s.talk(t,.7*la)}
      for(let i=0;i<20;i++){const o=pile[i];o.visible=true;o.position.set(Math.sin(i*12.9)*.95,.74,.2+.6*Math.abs(Math.sin(i*7.3)));o.rotation.set(.2,i*2.4,0)}
      cam(C,path([-.25,1.85,4.3],[.12,1.8,3.95],ease(k)),path([0,1.34,-.4],[0,1.33,-.4],k),42)}
    if(id==='x'){R.mode(0,1,0);const O=[lb,ls,lc,lp],sx=.58*(ramp(k,.02,.03)*0-ramp(k,.26,.34)+2*ramp(k,.44,.53)-1.9*ramp(k,.63,.71)+1.85*ramp(k,.82,.9)),mv=Math.abs(Math.cos(k*16))*ramp(k,.24,.3);
      O.forEach((o,i)=>{const zf=i===3?.78:.52;o.g.visible=true;o.g.rotation.set(-Math.PI/2,0,0);o.g.position.set(X[i],.7,zf);o.sleep();o.arms([0,0,-.12,-.2],[0,0,.12,-.2]);o.head.rotation.set(.12,0,(i%2?-1:1)*.14)});
      Q.lie({cx:sx,w:2.3,bodies:X,t,wave:mv*.55});const cb=clamp((sx-.15)/.3),cp=clamp((-sx-.15)/.3);
      for(const[o,v]of[[lb,cb],[lp,cp]]){o.g.position.x+=.02*Math.sin(t*36)*v;if(v>.3){o.blink(t);o.talk(t*1.5,.5*v);o.arms([-1.1*v,0,.55*v,-1.5*v],[-1.1*v,0,-.55*v,-1.5*v]);o.legs.forEach((l,j)=>{l.h.rotation.x=-.7*v;l.kn.rotation.x=1.1*v})}else o.legs.forEach(l=>{l.h.rotation.x=0;l.kn.rotation.x=0})}
      if(cb<.2&&k>.24&&sx<0){const e=Q.edge(-.72);reach(lb,'R',[e[0],e[1]+.56,e[2]])}if(cp<.2&&sx>0){const e=Q.edge(.72);reach(lp,'L',[e[0],e[1]+.56,e[2]])}
      Zs.forEach((z,i)=>{const u=(t*.45+i*.5)%1,x=i<2?X[1]:X[2];z.visible=true;z.position.set(x+.16+.14*u,1.2+.05*u,-.9-.16*u);z.scale.setScalar(.09+.07*u);z.material.opacity=Math.sin(u*Math.PI)*.95});
      cam(C,path([0,6.25,3.0],[0,6.05,2.6],ease(k)),path([0,.5,-.28],[0,.5,-.3],k),41)}
    if(id==='d'){R.mode(0,0,1);const Y=[-.9,-.36,.18],O=[b,s,c],wk=ramp(k,.12,.3),lk=ramp(k,.56,.66);O.forEach((o,i)=>{sit(o,Y[i],-.16+.14*wk+.01*Math.sin(t*2.4+i),0);if(wk<.5)o.sleep();o.head.rotation.set(.1*(1-wk),.5*lk,(i%2?-1:1)*.2*(1-wk));const ya=i===1?ramp(k,.24,.32)*(1-ramp(k,.44,.5)):0;o.mouth.scale.y=.02+1.3*ya;if(ya>.2){o.smile.visible=false;o.sleep()}o.talk;if(lk>.3)o.talk(t+i*.4,.5*(1-ramp(k,.85,.92)))});
      Q.sit({cx:-.33,w:1.95,bodies:Y,t,up:.1});O.forEach((o,i)=>hold(o,Y[i],.13));
      sit(p,.9,.0,-.12);p.g.position.z+=.12;sh.on(true);const cz=1-ramp(k,.82,.9);p.body.rotation.z=.028*Math.sin(t*33)*cz;p.head.rotation.set(.06,-.1-.45*ramp(k,.76,.84),.03*Math.sin(t*33)*cz);p.talk(t*2,.18*cz*ramp(k,.4,.5));cup.g.visible=true;cup.g.scale.setScalar(1.25);cup.set(t);cup.g.position.set(.84,.93,-.1);p.R.sh.visible=true;reach(p,"R",[.94,1.02,-.05]);
      cam(C,path([.0,2.15,6.0],[.14,2.05,5.8],ease(k)),path([.05,1.3,-.4],[.07,1.24,-.4],k),42)}
    if(id==='e'){R.modern(true);R.mode(.12,.75,.1);Q.g.visible=false;Q2.g.visible=true;B.pillows.forEach((o,i)=>o.visible=true);sit(gr,.0,.0,0);Q2.sit({bodies:[0],t,w:1.35});const fd=ramp(k,.42,.58),lk=ramp(k,.05,.2)*(1-ramp(k,.36,.44));
      one.visible=true;const y=lerp(.74,1.17,fd);one.position.set(lerp(.36,.16,fd),y,lerp(.1,-.14,fd));one.rotation.set(.2,t*.8*fd,.25);gr.head.rotation.set(.1+.1*fd,-.5*Math.sin(clamp((k-.05)/.35)*Math.PI*2)*(lk>0?1:0)+.12*fd,.05*Math.sin(t*1.6)*fd);if(fd>.02)reach(gr,'R',[one.position.x+.06,y-.06,one.position.z-.03]);else hold(gr,0);const e=Q2.edge(-.16);reach(gr,'L',[e[0],e[1]+.55,e[2]+.05]);
      cam(C,path([.0,2.15,5.9],[0,1.85,4.6],ease(k)),path([0,1.2,-.4],[0,1.22,-.4],k),42)}
    return{scene:R.S,cam:C}}}
