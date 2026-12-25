"""python3 prep.py EP [max_seconds]  -> EP/voice.wav + EP/tl.json (timing for render.py). Tightens the read if it runs long."""
import sys,json,subprocess,importlib.util,numpy as np,soundfile as sf
D=sys.argv[1];MAX=float(sys.argv[2]) if len(sys.argv)>2 else 50
s=importlib.util.spec_from_file_location('s',f'{D}/script.py');S=importlib.util.module_from_spec(s);s.loader.exec_module(S)
if not S.LINES:
    json.dump(dict(lines=[dict(id=i,start=a+(.06 if a else 0),end=b) for i,a,b in S.TIMELINE],end=S.TIMELINE[-1][2]),open(f'{D}/tl.json','w'));sys.exit('silent episode: tl.json written')
L=json.load(open(f'{D}/timeline.json'));a,sr=sf.read(f'{D}/vo.wav',dtype='float32');dur=L[-1]['end']
k=min(1.15,max(1.0,dur/(MAX-.6)));print('raw',round(dur,1),'tempo',round(k,3))
if k>1.01:
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{D}/vo.wav','-af',f'rubberband=tempo={k}','-ar','24000',f'{D}/voice.wav'],check=True)
else:sf.write(f'{D}/voice.wav',a,sr);k=1.0
T=lambda x:round(x/k,3)
out=[dict(id=l['id'],start=T(l['start']),end=T(l['end']),words=[(T(t),w) for t,w in l['words']]) for l in L]
json.dump(dict(lines=out,end=round(out[-1]['end']+.55,2)),open(f'{D}/tl.json','w'),ensure_ascii=False,indent=1);print('length',round(out[-1]['end']+.55,2))
