import sys,os,time,numpy as np,soundfile as sf,librosa
sys.path.insert(0,'vo');import script
from sv import gen
SR=24000;os.makedirs('vo/sv',exist_ok=True);only=sys.argv[1:]
for l in script.LINES:
    f=f'vo/sv/{l[0]}.wav'
    if os.path.exists(f) and l[0] not in only: continue
    best=None;exp=len(l[2].replace(' ',''))*.085
    for seed in ([5,11] if l[0] not in only else [23,31,47]):
        w=gen('Hindi (Male)',l[2]+' <happy>',seed,.7);i=np.where(abs(w)>.012)[0];w=w[max(0,i[0]-480):i[-1]+2400]
        f0,_,_=librosa.pyin(w,fmin=65,fmax=400,sr=SR);m=float(np.nanmedian(f0));d=len(w)/SR
        sc=abs(m-150)/20+abs(d-exp)/exp*2;print(l[0],seed,round(d,2),'exp',round(exp,2),'f0',round(m),round(sc,2),flush=True)
        if best is None or sc<best[0]: best=(sc,w)
    sf.write(f,best[1],SR)
print('ALL DONE')
