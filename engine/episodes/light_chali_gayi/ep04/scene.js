// Ep 04: ग्रीटिंग कार्ड वाली रात. One branch per script line id. T(id) = start of that line.
import {THREE,clamp,ease,ramp,lerp,person,room,lantern,cam,path,box,cyl,ball,M,glow,reach,card,paper,sketchPen,penCap,glitter,faceGlitter,glitterJar,specs,desk,schoolBag,trunk,classroom} from '../kit.js';
export function build({T,E,END}){
  const BOY={kind:'boy',top:0xe5532d,bottom:0x2b4a86},GIRL={kind:'girl',top:0xf0b429,bottom:0x8a2f6b},DADI={kind:'dadi',top:0xf1ead8,top2:0xf4efe2,border:0xb5352c,skin:0xa86c44},DOST={kind:'boy',top:0x3f9a5a,bottom:0x6a4630,skin:0xa9683e},
    MAM={kind:'mummy',top:0x2f5fa8,top2:0xe07a9a,border:0xf4d060,skin:0xc48a5c},K1={kind:'girl',top:0x4f8fd0,bottom:0x40406a,skin:0xc08552},K2={kind:'boy',top:0x8a4fb0,bottom:0x40524a,skin:0x9a5f38},GROWN={kind:'papa',top:0xe5532d,bottom:0x2b4a86,skin:0xb9784a};
  const put=(p,x,y,z,r=0)=>{p.g.position.set(x,y,z);p.g.rotation.set(0,r,0);p.g.visible=true;return p};
  const relax=(p,t,i)=>{p.arms([0,0,-.15,-.2],[0,0,.15,-.2]);p.body.rotation.set(0,0,0);p.head.rotation.set(0,0,0);p.talk(0,0);p.blink(t,i*.7+.3)};
  const mk=(o,par,sit)=>{const p=person(o);if(sit)p.sit();par.add(p.g);return p};
  const at=(o,x,y,z,rx=0,ry=0,rz=0,s=1)=>{o.visible=true;o.position.set(x,y,z);o.rotation.set(rx,ry,rz);o.scale.setScalar(s)};
  const W=(o,x,y,z)=>{o.updateMatrixWorld(true);const v=o.localToWorld(new THREE.Vector3(x,y,z));return[v.x,v.y,v.z]};
  // ---- home at night
  const R=room(),b=mk(BOY,R.g),g=mk(GIRL,R.g),d=mk(DOST,R.g),da=mk(DADI,R.g,1),gr=mk(GROWN,R.g);
  const tb=new THREE.Group();R.g.add(tb);box(1.5,.06,.62,M(0x8a5228),0,.92,0,tb);for(const x of[-.68,.68])for(const z of[-.24,.24])box(.07,.9,.07,M(0x6b3a1c),x,.45,z,tb);
  const la=lantern();R.g.add(la.g);const P=paper(),pen=sketchPen(0x1f6fc4),cp=penCap(0x1f6fc4,1.5),gl=new THREE.Group();R.g.add(P.g,pen,cp,gl);cyl(.075,.06,.2,M(0xbfe6f5,{transparent:true,opacity:.45,roughness:.15}),0,0,0,gl,18);cyl(.066,.055,.12,M(0x5ab4e8,{transparent:true,opacity:.75,roughness:.1}),0,-.03,0,gl,18);
  const dr=[0,1].map(()=>{const q=ball(.026,M(0x58b8f0,{roughness:.1,emissive:0x1a5a80}),0,0,0,R.g,12);q.scale.y=1.4;return q});
  const pens=[0xe23b2e,0x1f9a56,0xf39a1f,0x8a35b0].map((c,i)=>{const q=sketchPen(c,true);R.g.add(q);return q});
  const G1=glitter(170,.026),G2=glitter(150,.026),jar=glitterJar(),fg=faceGlitter(b);R.g.add(G1.m,G2.m,jar);
  const cS=card('saal'),cD=card('dost',{ins:'saal'}),cDa=card('dadi',{paper:'#fff0c8'}),old=card('dost',{ins:'saal',paper:'#f3e0b0'});R.g.add(cS.g,cD.g,cDa.g,old.g);
  const TR=trunk(),stool=box(1.05,.5,.62,M(0x7a4522),.36,.25,.45,R.g);R.g.add(TR.g);const oldies=[['scene','#ffe0e0'],['madam','#e0f0ff'],['saal','#fff8e6']].map(([k,p],i)=>{const c=card(k,{paper:p,w:.42,h:.34,v:i});R.g.add(c.g);return c});
  const dw=new THREE.Group();R.g.add(dw);box(1.7,.4,.8,M(0x7a4522),0,.2,-.35,dw);box(1.74,.1,.84,M(0xc4453a),0,.44,-.35,dw);box(1.74,.03,.86,M(0xf0c04a),0,.4,-.34,dw);
  const kids=[b,g,d,da,gr],home=(t,pw)=>{R.dim=1;R.power(pw);R.fan.rotation.y=t*.0;kids.forEach((p,i)=>{relax(p,t,i);p.g.visible=false});[tb,la.g,P.g,pen,cp,gl,...dr,...pens,jar,cS.g,cD.g,cDa.g,old.g,TR.g,stool,dw,...oldies.map(c=>c.g)].forEach(o=>o.visible=false);G1.hide();G2.hide();fg.visible=false;la.set(0,t);[cS,cD,cDa,old].forEach(c=>c.open(0))};
  const lamp=(t,x,y,z,k=1)=>{la.g.visible=true;la.g.position.set(x,y,z);la.set(k,t)};
  // ---- classroom
  const K=classroom(),D1=desk(2.3,.5),D2=desk(2.0,1.0);K.g.add(D1,D2);const kb=mk(BOY,K.g),kd=mk(DOST,K.g),kg=mk(GIRL,K.g),k1=mk(K1,K.g),k2=mk(K2,K.g),mam=mk(MAM,K.g);specs(mam);
  const SC=['#fff8e6','#ffe9d0','#e6f4ff','#ffe6ee','#eefadc'].map((p,i)=>{const c=card('scene',{w:.5,h:.4,paper:p,v:i});K.g.add(c.g);return c}),cM=card('madam');K.g.add(cM.g);const bag=schoolBag();K.g.add(bag);const conf=glitter(220,.04);K.g.add(conf.m);
  const fly=['saal','scene','dost','madam','dadi','saal'].map((k,i)=>{const c=card(k,{w:.36,h:.29,v:i,paper:['#fff8e6','#ffe0e6','#e2f2ff','#fff0c8'][i%4]});K.g.add(c.g);return c});
  const nb=new THREE.Group();K.g.add(nb);box(.3,.38,.03,M(0x3f6fb0),0,0,0,nb);box(.27,.35,.01,M(0xfff8e6),0,0,.018,nb);for(const s of[-1,1]){const q=box(.2,.03,.01,M(0xe02a20),0,0,.026,nb);q.rotation.z=s*.8}
  const CK=[kb,kd,kg,k1,k2,mam],cls=t=>{K.tick(t);CK.forEach((p,i)=>{relax(p,t,i);p.g.visible=false});[D1,D2,bag,nb,cM.g,...SC.map(c=>c.g),...fly.map(c=>c.g)].forEach(o=>o.visible=false);conf.hide();[cM,...SC,...fly].forEach(c=>c.open(0))};
  const C=new THREE.PerspectiveCamera(42,9/16,.05,90);
  // two friends with the card between them: used by the hook and the ending so the loop is seamless
  const duo=(t,q,B,c,a)=>{const hop=.05*Math.abs(Math.sin(t*7));put(b,lerp(-.95,-.6,a),hop,.15,.16);put(B,lerp(.95,.6,a),.05*Math.abs(Math.sin(t*7+1.2)),.15,-.16);const pop=ramp(q,0,.42),ov=1+.18*Math.sin(clamp(q/.6)*Math.PI);at(c.g,0,lerp(.5,1.2,pop)+.015*Math.sin(t*5),.5,-.05,(1-pop)*3.1+.07*Math.sin(t*3),.05*Math.sin(t*4),.3+.7*pop*ov);reach(b,'R',W(c.g,-.31,-.12,0));reach(B,'L',W(c.g,.31,-.12,0));b.arms;b.talk(t,.8);B.talk(t+.4,.7);b.head.rotation.z=.06*Math.sin(t*6);B.head.rotation.z=-.06*Math.sin(t*6+.5)};
  return function(t,id){
    const q=t-T(id),dd=E(id)-T(id),k=clamp(q/dd);
    if('ftm'.includes(id)){cls(t);
      if(id==='f'){D1.visible=D2.visible=true;D1.position.set(0,0,.95);D2.position.set(0,0,-.3);const S=[[kb,-.72,0,.45,0],[kg,0,0,.45,0],[kd,.72,0,.45,0],[k1,-.38,.52,-.8,0],[k2,.38,.52,-.8,0]],st=[.04,.2,.36,.52,.64];
        S.forEach(([p,x,y,z],i)=>{const a=ramp(k,st[i],st[i]+.07),w=i>2;put(p,x,y+.09*Math.sin(a*Math.PI),z);p.head.rotation.y=(k>.72?.22*Math.sin(t*5+i*1.3):0);const c=SC[i];at(c.g,x,lerp(w?1.0:.45,w?1.27:.74,a),z+.32,-.08,(1-a)*2.5,.03*Math.sin(t*4+i),.01+a*(w?.92:1));reach(p,'L',[x-.25*a-.03,c.g.position.y,z+.3]);reach(p,'R',[x+.25*a+.03,c.g.position.y,z+.3]);p.talk(t+i*.3,k>.72?.7:.25)});
        cam(C,path([.15,1.55,6.5],[-.05,1.5,6.0],ease(k)),path([0,1.14,0],[0,1.11,0],k),42)}
      if(id==='t'){const a=ramp(k,.06,.3),h=ramp(k,.5,.62),z=.5;put(mam,.42,0,.1,-.3);put(kb,lerp(-1.3,-.5,a),Math.abs(Math.sin(t*10))*.04*(1-a),z-.1,.5);const c=ramp(k,.24,.4);at(cM.g,lerp(-.5,-.02,c),lerp(.7,1.06,c),z+.22,-.05,.05*Math.sin(t*3),.03*Math.sin(t*4),.55+.45*c);cM.open(.1*h+.04*Math.sin(t*4)*h);reach(kb,'R',W(cM.g,-.3,-.12,0));
        // the notebook with red crosses stays behind his back
        at(nb,kb.g.position.x-.34,.7,z-.02,.1,.5,.18,.9);reach(kb,'L',[kb.g.position.x-.3,.62,z+.0]);kb.head.rotation.set(-.12,.25,.08*Math.sin(t*3));kb.talk(t,h*.4);mam.head.rotation.set(.16,-.2,.09*Math.sin(t*2.6)*h);mam.talk(t,h*.35);reach(mam,'L',W(cM.g,.3,-.1,0));mam.arms;const pat=h*(.5+.5*Math.sin(t*6));mam.R.sh.rotation.set(-1.4*h,0,.2);mam.R.el.rotation.set(-1.2*h-.2-.2*pat,0,-.5*h);
        conf.burst(q-dd*.5,[0,1.3,-.5],.9);cam(C,path([-.15,1.55,5.7],[.05,1.5,5.2],ease(k)),path([-.04,1.24,0],[-.03,1.22,0],k),42)}
      if(id==='m'){D1.visible=true;D1.position.set(0,.08,.85);const j=ramp(k,.8,.86);put(k1,-.36,.45,-.75,.1);put(k2,.38,.45,-.75,-.1);put(kb,-.66,.12,.3,.45*(1-j));put(kd,.66,.12,.3,-.45*(1-j));at(bag,0,.58,.88,0,0,.02*Math.sin(t*6),.92);
        [kb,kd,k1,k2].forEach((p,i)=>{p.g.position.y+=.1*Math.abs(Math.sin(t*8+i))*j;p.talk(t+i*.35,.3+.6*j);const s=.25*Math.sin(t*10+i);if(j>.02)p.arms([-2.75*j,0,-.5+s,-.2],[-2.75*j,0,.5+s,-.2])});
        if(j<.5){const x=ramp(k,.08,.38),y=.3*Math.sin(x*Math.PI);at(fly[0].g,lerp(-.4,.4,x),.98+y,.72,0,.5*Math.sin(x*6.28),.25*Math.sin(x*3.14),.95);at(fly[1].g,lerp(.4,-.4,x),.98+y*.35,.78,0,-.5*Math.sin(x*6.28),-.25*Math.sin(x*3.14),.95);const o=ramp(k,.4,.48),dn=ramp(k,.5,.58);for(const[i,s]of[[0,1],[1,-1]]){const c=fly[i].g;if(o>0){c.position.set(lerp(s*.4,s*.14,o),lerp(.98,1.32,o)-.32*dn,lerp(i?.78:.62,.88,o))}}
          reach(kb,'R',x<.5?W(fly[0].g,-.18,0,0):W(fly[1].g,-.18,0,0));reach(kd,'L',x<.5?W(fly[1].g,.18,0,0):W(fly[0].g,.18,0,0));reach(kb,'L',[-.75,.7,.55]);reach(kd,'R',[.75,.7,.55])}
        // cards keep landing in the bag and stick out of it like a bunch of flowers
        fly.forEach((c,i)=>{const s=.46+i*.05,a=ramp(k,s,s+.1);if(k>s||i<2&&k>.56){const X=(i-2.5)*.115,Y=1.02+.07*(i%2)+.03;const fy=i<2?ramp(k,.5,.58):a;at(c.g,X,lerp(1.95,Y,fy),.86-.035*(i%3),-.1,0,-(i-2.5)*.15+.03*Math.sin(t*5+i),.95)}});
        conf.burst(q-dd*.8,[0,1.5,.6],1.35);cam(C,path([.1,1.6,6.3],[0,1.5,5.7],ease(k)),path([0,1.26,0],[0,1.26,0],k),42)}
      return{scene:K.S,cam:C}}
    if(id==='h'){home(t,.8);lamp(t,-.0,0,1.0,.5);la.g.visible=false;duo(t,q+.1,g,cS,ramp(t,-.1,.32));cS.open(.13*Math.max(0,Math.sin((t-1)*3))*ramp(t,1,1.4));G1.burst(q-.28,[0,1.25,.6],1.1);const kk=ramp(t,0,E('h'));cam(C,path([.15,1.5,5.6],[.05,1.45,5.1],kk),path([.03,1.5,0],[.0,1.48,0],kk),40)}
    if(id==='s'){home(t,.7);tb.visible=true;tb.position.set(0,0,.62);put(g,.2,.47,.0,0);pens.forEach((p,i)=>at(p,.5+.075*i,.97,.42+.0*i,0,0,-.05+.03*i,.82));
      const wet=ramp(k,.78,.98),mv=ramp(k,.36,.44)*(1-ramp(k,.72,.78)),L=[-.4,1.2,.62];at(P.g,...L,-.28,.1,.03);P.draw(wet,k<.8);const dry=[-.12+.24*((t*1.6)%1),.05+.05*Math.sin(t*38)],tp=k<.76?dry:P.tip(wet),p0=W(P.g,tp[0],tp[1],.015),cx=.3,cy=.955;const dip=ramp(k,.62,.68)*(1-ramp(k,.71,.75)),p1=[cx,lerp(1.32,1.03,dip),.72];
      const w=[lerp(p0[0],p1[0],mv),lerp(p0[1],p1[1],mv)+.0,lerp(p0[2],p1[2],mv)];at(pen,w[0],w[1],w[2],lerp(-.25,0,mv),0,lerp(-1.05,-.35*(1-dip),mv),.85);if(k<.36)pen.rotation.z+=.1*Math.sin(t*30);
      at(cp,cx,cy,.72);const po=ramp(k,.42,.48)*(1-ramp(k,.6,.64));at(gl,lerp(.55,cx+.12,po),lerp(1.07,1.36,po),.72,0,0,1.25*po);if(k>.38&&k<.62)pen.position.x-=.2*mv;
      [.5,.57].forEach((s,i)=>{const u=(k-s)/.05;dr[i].visible=u>0&&u<1;dr[i].position.set(cx+.01,1.34-.32*u*u,.72)});
      reach(g,'L',W(pen,0,.3,0));if(po>.05)reach(g,'R',W(gl,.05,.0,0));else reach(g,'R',[.42,1.02,.45]);const sad=1-ramp(k,.74,.8);g.head.rotation.set(.14,-.3+.35*mv,.09*Math.sin(t*(k<.36?9:3))*(k<.36?1:.5));g.talk(t,k<.34?.35:(1-sad)*.8);g.g.position.y+=.05*Math.abs(Math.sin(t*9))*(1-sad);
      cam(C,path([.12,1.75,4.9],[-.02,1.7,4.45],ease(k)),path([0,1.33,.4],[0,1.31,.5],k),42)}
    if(id==='g'){home(t,.7);tb.visible=true;tb.position.set(0,0,.62);const hit=ramp(k,.52,.58),lean=ramp(k,.2,.45);put(g,.42,.47,.0,-.15);put(b,lerp(-.62,-.36,lean),.47,.05,.12);const c=[-.02,1.12,.66];at(cS.g,c[0],c[1],c[2],-.5,0,0,1);
      const sh=Math.sin(t*22)*(1-hit),aw=ramp(k,.56,.64),jx=lerp(lerp(.12,.02,ramp(k,.42,.52)),.12,aw),jy=lerp(1.6,1.44,aw);at(jar,jx,jy+.04*sh,.55,0,0,(2.4+.25*sh)*(1-aw),1.25);reach(g,'L',[jx+.09,jy+.04*sh,.5]);reach(g,'R',[.62,1.0,.45]);reach(b,'L',[-.6,1.0,.45]);reach(b,'R',[-.3,1.02,.5]);
      if(k<.55)G1.shake(t,[jx-.06,jy-.1,.6],.55,.13);G2.burst(q-dd*.52,[-.36,1.7,.42],.75);fg.visible=k>.54;fg.twinkle(t);const post=ramp(k,.58,.64);b.head.rotation.set(.25*lean*(1-hit)-.05*hit,.22*(1-hit),hit*.07*Math.sin(t*14)*(1-ramp(k,.8,.95)));if(k>.52&&k<.62)b.sleep();b.talk(t,hit*(1-post)*1);if(post>.5){b.smile.visible=true}g.talk(t*1.3,post*.95);g.body.rotation.x=.07*Math.abs(Math.sin(t*11))*post;g.head.rotation.set(-.1*post,-.3+.1*post,.06*Math.sin(t*9)*post);
      cam(C,path([-.1,1.8,4.9],[-.06,1.72,4.4],ease(k)),path([0,1.36,.4],[0,1.38,.5],k),42)}
    if(id==='b'){home(t,0);tb.visible=true;tb.position.set(0,0,.62);const pk=ramp(k,.44,.54),hd=ramp(k,.6,.68);put(b,.1,.47,.02,-.05);put(g,lerp(-1.75,-.55,pk),.42+.05*Math.abs(Math.sin(t*10))*(1-pk),-.2,.35);g.g.visible=pk>.02;lamp(t,.55,.95,.62,.95);la.g.scale.setScalar(.95);
      const wr=1-hd;at(cD.g,lerp(-.12,.1,hd),lerp(1.2,1.22,hd),lerp(.62,.5,hd),lerp(-.35,-.08,hd),hd*3.14,.02,1);const px=.2+.03*Math.sin(t*9),py=-.17+.03*Math.sin(t*14),w=W(cD.g,px,py,.03);if(wr>.5){at(pen,...w,-.3,0,-.5);reach(b,'R',W(pen,0,.25,0));reach(b,'L',W(cD.g,-.3,-.12,.02))}else{reach(b,'L',[-.14,1.16,.56]);reach(b,'R',[.34,1.16,.56])}
      b.head.rotation.set(.2*wr-.05*hd,lerp(.1,-.35,hd)+.0,.04*Math.sin(t*3));b.talk(t,hd*.6);b.body.rotation.y=.12*hd;g.head.rotation.set(.1,.25,.14*Math.sin(t*3));g.talk(t,hd*.75);reach(g,'R',[-.38,1.0,.4]);
      pens.forEach((p,i)=>at(p,-.5+.06*i,.99,.86,1.5,0,.5+.2*i,.8));cam(C,path([.1,1.78,4.85],[0,1.72,4.4],ease(k)),path([0,1.34,.4],[0,1.35,.5],k),42)}
    if(id==='d'){home(t,0);dw.visible=true;put(da,0,.49,-.2,0);lamp(t,.0,0,1.25,.95);const go=ramp(k,.7,.8),j=ramp(k,.8,.86);put(b,lerp(-.8,-.66,go),.0+.06*Math.abs(Math.sin(t*8))*j,.35,.3);put(g,lerp(.8,.66,go),.06*Math.abs(Math.sin(t*8+1))*j,.35,-.3);
      const ask=1-go;da.talk(t,ask*ramp(k,.12,.2)*.9);da.head.rotation.set(0,.32*Math.sin(t*2.4)*ask,.1*Math.sin(t*3)*j);if(j<.4)da.arms([-.9,0,-.5,-.9],[-.9-.2*Math.sin(t*6),0,.5,-.9]);else{da.arms([-1.55,0,.35,-1.75],[-1.55,0,-.35,-1.75]);da.body.rotation.z=.05*Math.sin(t*4)}
      [b,g].forEach((p,i)=>{p.head.rotation.y=(i?-1:1)*.35*(1-go);p.talk(t+i*.4,j*.8)});if(go>.02){cDa.g.traverse(o=>{o.castShadow=false});at(cDa.g,0,lerp(.35,.92,go),.62,-.08,(1-go)*3.1,.03*Math.sin(t*4),.4+.6*go);reach(b,'R',W(cDa.g,-.31,0,0));reach(g,'L',W(cDa.g,.31,0,0));G2.burst(q-dd*.8,[0,1.05,.7],.8)}else{const w=.6;b.arms([-.5,0,.3,-1.6],[-2.0,0,-.5,-1.7]);g.arms([-1.2,0,.4,-1.6],[-.3,0,.2,-.5])}
      cam(C,path([.1,1.7,5.6],[0,1.6,5.1],ease(k)),path([0,1.2,.1],[0,1.17,.2],k),42)}
    if(id==='e'){home(t,.55);stool.visible=true;put(gr,-.5,.0,.12,.5);const op=ramp(k,.06,.3),up=ramp(k,.36,.6),u2=ramp(k,.62,.8);at(TR.g,.32,.5,.45,0,-.12,0,1);TR.open(op);oldies.forEach((c,i)=>at(c.g,.12+.22*i,.84+.05*op+.03*(i%2),.4-.05*i,-.25,.1*(i-1),.12*(1-i),.9));
      at(old.g,lerp(.36,.2,up),lerp(.72,1.32,up)+.012*Math.sin(t*2.5),lerp(.42,.72,up),-.05,-.08,.04*Math.sin(t*2),.75+.25*up);old.g.visible=up>.03;old.open(0);
      if(up<.3){reach(gr,'R',[.05,.92+.25*op,.5]);reach(gr,'L',[-.35,.9,.5])}else{reach(gr,'R',W(old.g,-.3,-.1,0));reach(gr,'L',[-.2,1.0,.6])}gr.head.rotation.set(.16-.05*u2,.3,.1*u2*Math.sin(t*1.8+1));gr.talk(t,0);G1.shake(t*.35,[.36,1.5,.5],.7,.4);if(op<.5)G1.hide();
      cam(C,path([-.15,1.65,5.2],[.0,1.6,4.6],ease(k)),path([-.03,1.25,.2],[-.03,1.27,.3],k),42)}
    if(id==='c'){home(t,0);lamp(t,0,0,1.15,.9);const a=ramp(k,0,.12);duo(t,q+.15,d,cD,a);const fl=ramp(k,.86,.97);if(fl>0){cD.g.rotation.y+=fl*3.1;if(fl>.5){cD.g.visible=false;at(cS.g,...cD.g.position.toArray(),-.05,(fl-1)*3.1,cD.g.rotation.z,1)}}
      cam(C,path([-.1,1.5,5.5],[.05,1.48,5.2],ease(k)),path([0,1.5,0],[0,1.5,0],k),40)}
    return{scene:R.S,cam:C}}}
