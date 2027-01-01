"""python3 post.py EP SILENT.mp4 OUT.mp4   voice + crowd shouts + original synth score + night ambience, ducked, -14 LUFS.
Episode-specific sounds: define SFX(T,E) in EP/script.py returning [(kind, time, volume)]; kinds are the functions in FX below."""
import sys,os,json,subprocess,importlib.util,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/../..');import audio as A
SR=A.SR;D,VID,OUT=sys.argv[1:4];s=importlib.util.spec_from_file_location('s',f'{D}/script.py');S=importlib.util.module_from_spec(s);s.loader.exec_module(S)
TL=json.load(open(f'{D}/tl.json'));at={l['id']:l for l in TL['lines']};END=TL['end'];T=lambda i:at[i]['start'];E=lambda i:at[i]['end'];N=int(SR*END)
R=np.random.default_rng(4);ns=lambda d:R.standard_normal(int(SR*d)).astype('float32')
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x).astype('float32')
t_=lambda d:np.arange(int(SR*d))/SR
def fan(d=1.):return (bp(ns(d),80,420)*.5*(1+.5*np.sin(2*np.pi*9*t_(d)))).astype('float32')
def powerdown():
    d=.7;t=t_(d);f=420*np.exp(-t*4)+40;x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*4)*.5;k=bp(ns(.05),300,3000)*np.exp(-t_(.05)*70)*2;x[:len(k)]+=k;return x.astype('float32')
def powerup():
    d=.5;t=t_(d);f=60+500*(t/d)**2;x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/d)*.35;return x.astype('float32')
def match():
    d=.7;t=t_(d);return (bp(ns(d),1800,7000)*(np.exp(-t*5)*(t<.7))*np.minimum(1,t/.05)*.8).astype('float32')
def splash():
    d=.9;t=t_(d);return (bp(ns(d),500,4500)*np.exp(-t*4.5)*np.minimum(1,t/.03)*(1+.6*np.sin(2*np.pi*13*t))*.7).astype('float32')
def swish():
    d=.5;t=t_(d);return (bp(ns(d),250,1300)*np.sin(np.pi*t/d)**2*.6).astype('float32')
def wipe():
    d=.36;t=t_(d);return (bp(ns(d),400,2400)*np.sin(np.pi*t/d)**2*.5).astype('float32')
def shimmer():
    x=np.zeros(int(SR*1.6),'float32')
    for i,m in enumerate([76,81,83,88]):A.place(x,A.note(A.mtof(m),1.1,'bell',.12),i*.12)
    return x
def pop():return A.sfx('pop')
def static(): # TV snow hiss
    d=.8;t=t_(d);return (bp(ns(d),1200,7500)*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.35)*.45).astype('float32')
def creak(): # metal pole turning
    d=.55;t=t_(d);f=330+90*np.sin(2*np.pi*3.1*t)+60*t;x=np.sin(2*np.pi*np.cumsum(f)/SR)+.5*np.sin(2*np.pi*np.cumsum(f*2.7)/SR);return (x*np.sin(np.pi*t/d)**2*(.5+.5*np.sign(np.sin(2*np.pi*31*t)))*.16).astype('float32')
def flap():
    d=.7;t=t_(d);return (bp(ns(d),200,1600)*np.maximum(0,np.sin(2*np.pi*9*t))*np.sin(np.pi*t/d)*.7).astype('float32')
def hoot():
    x=np.zeros(int(SR*.9),'float32')
    for a,d in((0,.22),(.34,.42)):
        t=t_(d);A.place(x,(np.sin(2*np.pi*(390-40*t/d)*t)*np.sin(np.pi*t/d)*.4).astype('float32'),a)
    return x
def clink():
    d=.6;t=t_(d);return ((np.sin(2*np.pi*2350*t)+.6*np.sin(2*np.pi*3720*t))*np.exp(-t*11)*.22).astype('float32')
def tring(): # cycle-rickshaw bell
    d=.7;t=t_(d);return (sum(np.sin(2*np.pi*f*t)*a for f,a in((2100,1),(3170,.6),(4420,.3)))*np.exp(-t*5)*(.55+.45*np.sin(2*np.pi*17*t))*.2).astype('float32')
def clunk(): # cassette going into the machine
    x=np.zeros(int(SR*.3),'float32')
    for a,v in((0,.7),(.09,1)):A.place(x,bp(ns(.12),180,1900)*np.exp(-t_(.12)*45).astype('float32')*v,a)
    return x
def seeti(): # joyful two-finger whistle
    d=.75;t=t_(d);f=1500+900*np.sin(np.pi*np.minimum(1,t/.5))+30*np.sin(2*np.pi*24*t);return (np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/d)**.7*.22).astype('float32')
def crackle(): # peanut shells
    x=np.zeros(int(SR*.7),'float32')
    for a in(0,.05,.17,.21,.36,.44):A.place(x,bp(ns(.03),1500,6500)*np.exp(-t_(.03)*120).astype('float32')*1.1,a)
    return x
def snore():
    d=1.;t=t_(d);e=np.sin(np.pi*t/d)**2;return (bp(ns(d),90,900)*(.5+.5*np.sign(np.sin(2*np.pi*(26+8*t)*t)))*e*.9+np.sin(2*np.pi*95*t)*e*.12).astype('float32')
def birds():
    x=np.zeros(int(SR*1.6),'float32')
    for a in(0,.16,.32,.9,1.06):
        t=t_(.12);A.place(x,(np.sin(2*np.pi*np.cumsum(2900+1300*np.sin(np.pi*t/.12))/SR)*np.sin(np.pi*t/.12)*.2).astype('float32'),a)
    return x
def scribble(): # felt pen squeaking on paper
    d=.7;t=t_(d);return (bp(ns(d),1500,5200)*np.abs(np.sin(2*np.pi*5.5*t))*np.sin(np.pi*t/d)*.32).astype('float32')
def drip():
    d=.22;t=t_(d);return (np.sin(2*np.pi*np.cumsum(520+1500*(t/d)**1.6)/SR)*np.exp(-t*16)*.55).astype('float32')
def shaker(): # glitter jar
    x=np.zeros(int(SR*.9),'float32')
    for i in range(5):A.place(x,bp(ns(.09),4200,9500)*np.exp(-t_(.09)*38).astype('float32')*.6,i*.15)
    return x
def fire(): # bonfire: soft roar with snaps
    d=1.25;t=t_(d);x=(bp(ns(d),90,700)*np.sin(np.pi*t/d)**.6*(.7+.3*np.sin(2*np.pi*7*t))*.4).astype('float32')
    for a in R.random(7)*1.1:A.place(x,bp(ns(.025),1200,6000)*np.exp(-t_(.025)*150).astype('float32')*(.5+R.random()*.7),a)
    return x[:int(SR*d)]
def rustle(): # heavy quilt being pulled
    d=.55;t=t_(d);return (bp(ns(d),250,2600)*np.sin(np.pi*t/d)**1.5*(.6+.4*np.sin(2*np.pi*11*t))*.75).astype('float32')
def chatter(): # teeth clicking in the cold
    x=np.zeros(int(SR*.8),'float32')
    for i in range(9):A.place(x,bp(ns(.02),1600,4200)*np.exp(-t_(.02)*190).astype('float32')*1.1,i*.075)
    return x
FX=dict(fire=fire,rustle=rustle,chatter=chatter,scribble=scribble,drip=drip,shaker=shaker,tring=tring,clunk=clunk,seeti=seeti,crackle=crackle,snore=snore,birds=birds,static=static,creak=creak,flap=flap,hoot=hoot,clink=clink,fan=fan,powerdown=powerdown,powerup=powerup,match=match,splash=splash,swish=swish,wipe=wipe,shimmer=shimmer,pop=pop,thud=lambda:A.kick(.6))
fx=np.zeros(N+SR,'float32')
for k,t,v in S.SFX(T,E):A.place(fx,FX[k]()*v,t)
for l in TL['lines'][1:]:A.place(fx,wipe()*.3,l['start']-.36)
# crickets after dark
q0=S.DARK(T,E);c=np.zeros(N+SR,'float32');t=q0+.3
while t<END-.3:
    d=.32;x=t_(d);A.place(c,(np.sin(2*np.pi*4300*x)*np.maximum(0,np.sin(2*np.pi*26*x))*np.sin(np.pi*x/d)*.03).astype('float32'),t);t+=.55+R.random()*.35
# crowd: each voice repeated at small delays and pitches so it feels like a street
for name,(txt,lid,off) in S.CROWD.items():
    t0=T(lid)+off if off is not None else S.CROWD_AT(T,E)[name]
    for i in range(3):
        p=f'{D}/takes/crowd_{name}_{i}.wav'
        if not os.path.exists(p):continue
        for j,(dl,ps,v) in enumerate([(0,1,.30),(.11,1.12,.2),(.23,.9,.16),(.34,1.2,.12)]):
            subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-af',f'rubberband=pitch={ps},highpass=f=250,lowpass=f=4200,aecho=0.8:0.6:70|130:0.35|0.2','-ar',str(SR),'/tmp/cw.wav'],check=True)
            a,_=sf.read('/tmp/cw.wav',dtype='float32');A.place(fx,a/(abs(a).max()+1e-6)*v*S.CROWD_VOL,t0+dl+i*.07)
# score: slow santoor-like plucks over a warm drone; opens up at S.LIFT
mu=np.zeros(N+SR*3,'float32');beat=60/76;SC=[62,64,66,69,71,74,76,78];pr=[50,47,43,45];t=q0+.1;b=0;pat=[0,3,5,4,2,3,1,0,2,4,7,5,4,3,2,4];lift=S.LIFT(T,E)
while t<END:
    up=lift[0]<=t<lift[1]
    if b%8==0:
        r=pr[(b//8)%4]
        for iv in(0,7,12,16 if r in(50,43) else 15):A.place(mu,A.note(A.mtof(r+iv),beat*8+.6,'pad',.055),t)
        A.place(mu,A.note(A.mtof(r-12),beat*7,'bass',.07),t)
    if b%2==0 or up or b%7==3:A.place(mu,A.note(A.mtof(SC[pat[b%16]]+(12 if up else 0)),beat*2.4,'pluck',.11 if up else .085),t)
    if up and b%2==0:A.place(mu,A.kick(.25),t)
    t+=beat/2 if up else beat*.75;b+=1
mu=mu[:N];k=int(SR*1.2);mu[-k:]*=np.linspace(1,.25,k)
v,_=sf.read(f'{D}/voice.wav',dtype='float32');v=np.pad(v,(0,max(0,N-len(v))))[:N]
A.mixdown(v,mu,(fx+c)[:N],'/tmp/lcg_mix.wav',music_db=-17)
g=-14-A.lufs('/tmp/lcg_mix.wav')
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/lcg_mix.wav','-af',f'volume={g+.15:.2f}dB,alimiter=limit=0.84:level=disabled','-ar','48000','/tmp/lcg_mix2.wav'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',VID,'-i','/tmp/lcg_mix2.wav','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',OUT,'/tmp/lcg_chk.wav'],check=True);print('LUFS',round(A.lufs('/tmp/lcg_chk.wav'),2),'size MB',round(os.path.getsize(OUT)/1e6,1))
