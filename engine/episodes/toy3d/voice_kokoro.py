"""python3 voice_kokoro.py EP    Kokoro read (KOKORO='hm_omega' in script.py); writes vo.wav + timeline.json like voice3.py"""
import sys,os,re,json,importlib.util,numpy as np,soundfile as sf
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/../..');import audio as A
D=sys.argv[1];s=importlib.util.spec_from_file_location('s',f'{D}/script.py');S=importlib.util.module_from_spec(s);s.loader.exec_module(S)
os.makedirs(f'{D}/takes',exist_ok=True);SR=A.SR;t=.2;parts=[np.zeros(int(SR*t),'float32')];out=[]
for i,spk,dev,cap,sp,p,_ in S.LINES:
    a=A.trim(np.asarray(A.say(dev,S.KOKORO,speed=sp,lang='hi'),'float32'));sf.write(f'{D}/takes/{i}.wav',a,SR);d=len(a)/SR
    w=cap.split();k=[len(re.sub(r'\W','',x))+2+(5 if re.search(r'[।?!,]$',x) else 0) for x in w];c=np.cumsum([0]+k)/sum(k)
    out.append(dict(id=i,start=round(t,3),end=round(t+d,3),words=[(round(t+d*c[j],3),x) for j,x in enumerate(w)]));print(i,round(d,2))
    parts+=[a,np.zeros(int(SR*p),'float32')];t+=d+p
v=np.concatenate(parts);sf.write(f'{D}/vo.wav',v/abs(v).max()*.9,SR);json.dump(out,open(f'{D}/timeline.json','w'),ensure_ascii=False,indent=1);print('total',round(t,1))
