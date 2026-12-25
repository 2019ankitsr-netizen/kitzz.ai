import sys,json,numpy as np,soundfile as sf
sys.path.insert(0,'vo');import script
SR=24000;t=.12;parts=[np.zeros(int(.12*SR))];o=[];SP=float(sys.argv[1]) if len(sys.argv)>1 else 1
import librosa
ON={'01':[0,.36,.74,.96,1.42],'02':[0,.42,.70,.90,1.36,1.55,1.70,2.12],'03':[0,.62,.84,1.12,1.68,2.12,2.50,3.04],'04':[0,.44,1.10,1.72,2.60,3.46,4.02,4.20,4.40,5.12,5.38],
'05':[0,1.18,1.52,2.30,2.70,3.22,3.60,3.92,4.26,4.62],'06':[0,.24,1.08,1.36,1.48,1.98,2.16,2.40,3.08,3.96,4.40],'07':[0,.28,.50,.90,1.16,1.54,2.00,2.52,3.58,4.06,4.52,5.02],
'08':[0,.84,1.46,1.92,2.18,2.82,3.14,3.50,3.86,4.32,4.82,5.34],'09':[0,.34,.78,1.22,1.46,1.68,1.90,2.34,2.50,2.78,2.94,3.74,3.88,4.36,4.70,5.24,5.74],'10':[0,.38,.66,.98,1.30,1.64]}
for lid,_,dev,rom,_,p,_ in script.LINES:
    a,_=sf.read(f'vo/sv/{lid}.wav');
    if SP!=1:a=librosa.effects.time_stretch(a,rate=SP)
    a=a/np.sqrt((a[abs(a)>.02]**2).mean())*.1;d=len(a)/SR
    # word times from the voiced envelope: spread characters over non-silent audio
    h=240;e=np.array([np.sqrt((a[i:i+h]**2).mean()) for i in range(0,len(a)-h,h)]);vo=(e>.012).astype(float)+.02;c=np.cumsum(vo)/vo.sum()
    ws=rom.split();dw=dev.split();wt=np.array([len(w.strip('।!?,.'))+.6 for w in dw]);cw=np.concatenate([[0],np.cumsum(wt)[:-1]])/wt.sum()
    w=[(round(t+float(np.searchsorted(c,q+.004))*h/SR,3),x) for q,x in zip(cw,ws)]
    assert len(ON[lid])==len(ws),(lid,len(ws));w=[(round(t+q,3),x) for q,x in zip(ON[lid],ws)]
    o.append(dict(id=lid,start=round(t,3),end=round(t+d,3),words=w));g=max(.06,p*.62);parts+=[a,np.zeros(int(g*SR))];t+=d+g
v=np.concatenate(parts);sf.write('vo/vo.wav',v/abs(v).max()*.9,SR);json.dump(o,open('vo/timeline.json','w'),ensure_ascii=False);print('total',round(t,2))
