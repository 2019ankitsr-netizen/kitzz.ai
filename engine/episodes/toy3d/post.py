"""python3 post.py EP SILENT.mp4 OUT.mp4   voice + series score + sound effects, ducked, -14 LUFS.
script.py may define SFX(T,E) -> [(kind, time, volume)]; kinds are the functions below. T = line start, E = line end."""
import sys,os,json,subprocess,importlib.util,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/../..');import audio as A
SR=A.SR;D,VID,OUT=sys.argv[1:4];s=importlib.util.spec_from_file_location('s',f'{D}/script.py');S=importlib.util.module_from_spec(s);s.loader.exec_module(S)
TL=json.load(open(f'{D}/tl.json'));at={l['id']:l for l in TL['lines']};END=TL['end'];T=lambda i:at[i]['start'];E=lambda i:at[i]['end'];N=int(SR*END)
R=np.random.default_rng(4);ns=lambda d:R.standard_normal(int(SR*d)).astype('float32');t_=lambda d:np.arange(int(SR*d))/SR
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x).astype('float32');f32=lambda x:np.asarray(x,'float32')
def sweep(f0,f1,d,v=.4,sh=1):t=t_(d);f=f0+(f1-f0)*(t/d)**sh;return f32(np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/d)**.6*v)
def thunder():t=t_(2.6);return f32(bp(ns(2.6),30,260)*np.exp(-t*1.6)*np.minimum(1,t/.02)*(1+.5*np.sin(t*23))*2.6)
def heart():x=np.zeros(int(SR*.7),'float32');A.place(x,A.kick(.8),0);A.place(x,A.kick(.55),.23);return x
def owl():x=np.zeros(int(SR*1.4),'float32');A.place(x,sweep(420,380,.28,.25),0);A.place(x,sweep(430,350,.7,.25),.42);return x
def magic():
    x=np.zeros(int(SR*2.2),'float32')
    for i in range(16):A.place(x,A.note(A.mtof(74+[0,3,6,9][i%4]+12*(i//8)),.7,'bell',.09),i*.09)
    return x
def pour():t=t_(1.1);return f32(bp(ns(1.1),300,1800)*(1+.7*np.sin(2*np.pi*11*t))*np.sin(np.pi*t/1.1)*.5)
def rumble():t=t_(1.8);return f32(bp(ns(1.8),40,300)*(t/1.8)**1.5*(1+.8*np.sin(2*np.pi*7*t))*1.8)
def boom():t=t_(1.2);return f32(np.sin(2*np.pi*np.cumsum(90*np.exp(-t*5)+34)/SR)*np.exp(-t*3.4)*.95+bp(ns(1.2),60,900)*np.exp(-t*9)*.8)
def sting():return f32(sum(np.pad(A.note(A.mtof(m),1.8,'pad',.16),(0,0)) for m in(47,53,59,60)))
def boing():t=t_(.6);return f32(np.sin(2*np.pi*np.cumsum(180+160*np.exp(-t*3)*np.abs(np.sin(2*np.pi*7*t)))/SR)*np.exp(-t*5)*.5)
def grow():return sweep(120,900,.75,.35,1.6)
def cluck():
    x=np.zeros(int(SR*.9),'float32')
    for i,(f,d) in enumerate([(700,.07),(760,.07),(720,.07),(1050,.3)]):
        t=t_(d);A.place(x,f32(np.sign(np.sin(2*np.pi*np.cumsum(f*(1+.35*np.sin(np.pi*t/d)))/SR))*np.sin(np.pi*t/d)*.12),i*.14)
    return x
def saw():t=t_(.9);return f32(bp(ns(.9),1500,6000)*np.abs(np.sin(2*np.pi*2.7*t))*.45)
def snap():return f32(np.concatenate([bp(ns(.05),800,6000)*1.2,A.note(330,.6,'bell',.3)]))
def alarm():t=t_(1.3);return f32(np.sign(np.sin(2*np.pi*np.where((t*6).astype(int)%2,980,740)*t))*.07*np.minimum(1,(1.3-t)*6))
def splash():t=t_(1.0);return f32(bp(ns(1.0),500,4500)*np.exp(-t*4)*np.minimum(1,t/.03)*.6)
def pops():
    x=np.zeros(int(SR*1.4),'float32')
    for i in range(6):A.place(x,A.note(420+90*i,.14,'mallet',.3),i*.2)
    return x
def horn():t=t_(1.3);return f32(sum(np.tanh(2*np.sin(2*np.pi*f*t)) for f in(311,370,466))*.07*np.minimum(1,t/.05)*np.minimum(1,(1.3-t)/.25))
def zap():return sweep(300,2400,.5,.18)
def ding():return A.note(1318,.9,'bell',.3)
def pop():return A.sfx('pop')
def whoosh():t=t_(.45);return f32(bp(ns(.45),300,2200)*np.sin(np.pi*t/.45)**2*.6)
def shiver(): # teeth chattering
    x=np.zeros(int(SR*1.2),'float32')
    for i in range(15):A.place(x,f32(bp(ns(.03),1400,5200)*np.exp(-t_(.03)*140))*(.5+.3*(i%2)),i*.072)
    return x
def freeze(): # crackle of ice, then a glassy shimmer
    x=np.zeros(int(SR*1.3),'float32')
    for i in range(12):A.place(x,f32(bp(ns(.025),2500,9000)*np.exp(-t_(.025)*180)),i*.035)
    for i in range(6):A.place(x,A.note(1568*(1+.122*i),.7,'bell',.09),.12+i*.05)
    return x
def icedrop():
    x=np.zeros(int(SR*.8),'float32');A.place(x,A.kick(.5),0)
    for i,f in enumerate((2093,2637,3136)):A.place(x,A.note(f,.35,'bell',.16-.04*i),i*.045)
    return x
def creak():t=t_(.6);return f32(np.sign(np.sin(2*np.pi*np.cumsum(150+60*np.sin(t*9))/SR))*np.sin(np.pi*t/.6)*.08)
def drips():
    x=np.zeros(int(SR*2.2),'float32')
    for i in range(11):A.place(x,sweep(520+70*((i*5)%7),1250+90*((i*3)%5),.07,.3),i*.17+.03*(i%3))
    return x
def birds():
    x=np.zeros(int(SR*1.8),'float32')
    for i,f in enumerate((2600,3100,2800,3300,2500,3000)):A.place(x,sweep(f,f*1.25,.09,.12),i*.24+.05*(i%2))
    return x
def moo():t=t_(1.1);f=150+28*np.sin(np.pi*t/1.1);return f32(np.tanh(2.2*np.sin(2*np.pi*np.cumsum(f)/SR)+.6*np.sin(4*np.pi*np.cumsum(f)/SR))*np.sin(np.pi*t/1.1)**.7*.3)
FX={k:v for k,v in globals().items() if callable(v)};X=np.zeros(N+SR*4,'float32')
for k,t,v in getattr(S,'SFX',lambda T,E:[])(T,E):A.place(X,FX[k]()*v,max(0,t))
if S.LINES:
    for l in TL['lines'][1:]:A.place(X,whoosh()*.22,l['start']-.22)
M=np.zeros(N+SR*5,'float32');P=lambda m,d,k,v,t:A.place(M,A.note(A.mtof(m),d,k,v),t)
def score(kind):
    t=0;b=0
    if kind=='raat':
        d=bp(ns(END+1),90,420);tt=t_(END+1);A.place(X,f32(d*(.10+.07*np.sin(tt*.9)*np.sin(tt*.37))),0) # wind
        while t<END:
            for m in(38,45,50):P(m,6.5,'pad',.10,t)
            P(26,5.5,'bass',.12,t)
            for q,m in((1.2,74),(2.9,73),(4.1,69)):P(m+(0 if b%2 else 1),2.6,'bell',.05,t+q)
            for q in(0,1.5,3,4.5):A.place(M,heart()*.34,t+q)
            t+=6;b+=1
    elif kind=='gaanv':
        bt=60/118;sc=[62,64,66,69,71,74,76,78];pat=[0,2,3,2,4,3,2,1,0,2,3,5,4,3,1,2];pr=[50,50,55,57]
        while t<END:
            i=b%16
            P(sc[pat[i]],bt*.9,'pluck',.15,t)
            if b%8==0:
                for iv in(0,7,12,16):P(pr[(b//8)%4]+iv,bt*4+.2,'pad',.04,t)
            if i%4==0 or i%8==3:A.place(M,A.kick(.38),t)
            if i%4 in(2,3):A.place(M,A.snare(.09),t)
            if i%2:A.place(M,A.hat(.05),t)
            t+=bt/2;b+=1
    elif kind=='sharir':
        bt=60/108;pr=[57,53,60,55];sc=[0,3,7,10,12,10,7,3]
        while t<END:
            r=pr[(b//8)%4];P(r+12+sc[b%8],bt*.8,'mallet',.13,t)
            if b%8==0:
                for iv in(0,3,7,10):P(r+iv-12+12,bt*4+.2,'pad',.035,t)
                P(r-24,bt*3.6,'bass',.12,t)
            if b%4==0:A.place(M,A.kick(.34),t)
            if b%4==2:A.place(M,A.snare(.08),t)
            A.place(M,A.hat(.04),t+bt/4);t+=bt/2;b+=1
    elif kind=='naksha':
        bt=60/96;pr=[50,57,55,57];sc=[62,64,66,69,71,74,71,69]
        while t<END:
            r=pr[(b//8)%4]
            for q,v in((0,.16),(.08,.10)):A.place(M,f32(bp(ns(.05),200,2600)*np.exp(-t_(.05)*60)*v*5),t+q) # wheels on the joints
            if b%8==0:
                for iv in(0,7,12,16):P(r+iv,bt*4+.4,'pad',.05,t)
                P(r-12,bt*3.6,'bass',.12,t)
            if b%2==0 or b%7==3:P(sc[(b*3)%8]+(12 if b%16>11 else 0),bt*1.8,'pluck',.12,t)
            t+=bt/2;b+=1
    else: # asmr: hot oil, no music
        tt=t_(END);z=ns(END);env=np.interp(tt,[0,.3,4.8,5,9.9,10.1,END],[.5,.75,.8,1,1,.12,.08]);X[:N]+=f32((bp(z,2500,9000)*.24+bp(z,500,1800)*.10)*env*(1+.3*np.sin(tt*5.1)*np.sin(tt*2.3)))[:N]
        for _ in range(260):
            q=R.random()*END;g=1 if q<10 else .12;c=f32(bp(ns(.03),1200,9000)*np.exp(-t_(.03)*160)*(.5+R.random())*g);A.place(X,c,q)
        for _ in range(110):
            q=R.random()*10;A.place(X,sweep(260+R.random()*300,520+R.random()*500,.05,.10),q)
        k=10.9
        while k<END-.2:A.place(X,f32(sweep(500,1500,.09,.30)+0),k);A.place(X,A.note(1400+R.random()*500,.25,'bell',.05),k+.03);k+=.34+R.random()*.22
score(S.SERIES);M=M[:N];X=X[:N]
if S.LINES:
    k=int(SR*.8);M[-k:]*=np.linspace(1,.3,k,dtype='float32');v,_=sf.read(f'{D}/voice.wav',dtype='float32')
    if S.SERIES=='raat': # small stone-room tail on the narrator
        n=int(SR*.9);ir=f32(R.standard_normal(n)*np.exp(-t_(.9)*6.5));ir/=np.sqrt((ir**2).sum());v=v+fftconvolve(v,ir)[:len(v)].astype('float32')*.10
    v=np.pad(v,(0,max(0,N-len(v))))[:N];A.mixdown(v,M,X,f'/tmp/{D}_m.wav',music_db={'raat':-15,'gaanv':-19,'sharir':-19,'naksha':-18}[S.SERIES])
else:sf.write(f'/tmp/{D}_m.wav',X/abs(X).max()*.7,SR)
for i in range(4): # settle on -14 LUFS under the limiter
    g=-14-A.lufs(f'/tmp/{D}_m.wav');subprocess.run(['ffmpeg','-v','error','-y','-i',f'/tmp/{D}_m.wav','-af',f'volume={g+.1:.2f}dB,alimiter=limit=0.84:level=disabled','-ar','48000',f'/tmp/{D}_n.wav'],check=True);os.replace(f'/tmp/{D}_n.wav',f'/tmp/{D}_m.wav')
subprocess.run(['ffmpeg','-v','error','-y','-i',VID,'-i',f'/tmp/{D}_m.wav','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',OUT,f'/tmp/{D}_c.wav'],check=True);print(D,'LUFS',round(A.lufs(f'/tmp/{D}_c.wav'),2),'MB',round(os.path.getsize(OUT)/1e6,1),'s',END)
