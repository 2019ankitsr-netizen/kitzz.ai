# original synthesized score + SFX, ducked voice, -14 LUFS
import json,sys,numpy as np,soundfile as sf,scipy.signal as ss,librosa,pyloudnorm as pyln
SR=48000;TL=json.load(open('tl.json'));S,E,W=TL['S'],TL['E'],TL['w'];n=int(E*SR);rng=np.random.default_rng(4)
mus=np.zeros((n,2));fx=np.zeros((n,2))
def put(b,t,x,g=1,p=0):
    i=int(t*SR)
    if i>=n or i<0:return
    x=x[:n-i];b[i:i+len(x),0]+=x*g*np.cos((p+1)*np.pi/4)*1.2;b[i:i+len(x),1]+=x*g*np.sin((p+1)*np.pi/4)*1.2
memo={}
def pluck(f,d=1.4,br=.5,dec=.996):
    k=(round(f,1),d,br)
    if k in memo:return memo[k]
    N=int(SR/f);buf=rng.uniform(-1,1,N);buf=ss.lfilter([1-br],[1,-br],buf);a=np.zeros(N+1);a[0]=1;a[N-1]=-dec*.5;a[N]=-dec*.5
    x=np.zeros(int(d*SR));x[:N]=buf;y=ss.lfilter([1],a,x);y=y+.25*np.tanh(3*y);y*=np.exp(-np.arange(len(y))/SR*1.6);y[-2400:]*=np.linspace(1,0,2400);y/=abs(y).max();memo[k]=y;return y
def bell(f,d=2.2):
    t=np.arange(int(d*SR))/SR;return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*q) for r,a,q in((1,1,2.2),(2.01,.5,3.5),(2.99,.3,5),(4.2,.18,8)))/2
def drum(f0=62,d=.45,sl=70):
    t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(f0*t+sl/28*(1-np.exp(-28*t))))*np.exp(-t*8)
def tick(d=.09,fc=6000):
    x=rng.standard_normal(int(d*SR));b=ss.butter(2,fc,'high',fs=SR,output='sos');return ss.sosfilt(b,x)*np.exp(-np.arange(len(x))/SR*60)*.5
def tin(f=330):
    t=np.arange(int(.3*SR))/SR;return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.0*t))*np.exp(-t*16)
def whoosh(d=.75):
    N=int(d*SR);x=rng.standard_normal(N);u=np.linspace(0,1,N);o=np.zeros(N)
    for a,b,c in((300,900,.25),(900,2600,.5),(2600,7000,.75)):
        o+=ss.sosfilt(ss.butter(2,[a,b],'band',fs=SR,output='sos'),x)*np.exp(-((u-c)/.2)**2)
    return o*np.sin(np.pi*u)*.9
B=60/104;R=146.83 # D
sc=[0,2,4,6,7,9,11];nt=lambda d:R*2**((sc[d%7]+12*(d//7))/12)
def layer(a,b,lv):
    k=0;t=a;pat=[0,4,7,4,9,7,4,2, 0,4,6,4,8,7,4,1]
    while t<b-.05:
        st=k%16
        if lv>=1 and k%2==0: put(mus,t,pluck(nt(pat[st]),1.4,.55),.15 if lv<5 else .19,.35*(-1)**(k//2))
        if lv>=2 and k%2==1: put(mus,t,pluck(nt(pat[st]+7),.9,.35),.075,-.4*(-1)**(k//2))
        if lv>=3 and st in(0,6,8,14): put(mus,t,drum(),.34)
        if lv>=3 and st in(4,11,12): put(mus,t,tin(),.10,.2)
        if lv>=4: put(mus,t,tick(),.055 if k%2 else .09,.5)
        if lv>=5 and st%4==0: put(mus,t,bell(nt(pat[st]+14)),.05,-.5)
        t+=B/2;k+=1
def pad(a,b,ds,g):
    t=np.arange(int((b-a)*SR))/SR;e=np.clip(t/.5,0,1)*np.clip((b-a-t)/.35,0,1)
    for ch in(0,1):
        x=sum(np.sin(2*np.pi*(nt(d)*(1+(ch-.5)*.004))*t+d)+.3*np.sin(4*np.pi*nt(d)*t)+.12*np.sin(6*np.pi*nt(d)*t) for d in ds)
        i=int(a*SR);m=min(len(t),n-i);mus[i:i+m,ch]+=(x*e*g)[:m]
for f in(R/2,R/2*1.498,R): # tanpura bed
    for q in np.arange(0,E,B*4): put(mus,q+{R/2:0,R:B}.get(f,B*2),pluck(f,2.6,.6,.999),.09)
pt=lambda f0:None
hk=S['hook2']-.05;layer(hk+.3,S['k1']-.15,5);pad(hk+.3,S['k1'],[0,4,7],.022)
layer(S['k1'],W['k1'],1);layer(W['k1'],W['k2'],2);layer(W['k2'],S['k3'],3);layer(W['k3'],S['k4'],3);layer(W['k4'],W['k5'],4)
pad(W['k4'],W['k5'],[0,2,4],.016);layer(W['lit']+.05,W['end'],5);pad(W['lit'],W['end'],[0,4,7,9],.024)
for t in(hk,S['k1']-.05,W['k1'],W['k2'],W['k3'],W['k4'],W['k5'],W['end']): put(fx,t-.08,whoosh(),.22,-.2)
for t in(W['k1'],W['k2'],W['k3'],W['k4']): put(fx,t+.42,bell(nt(14)),.12,.3)
for i in range(10): put(fx,W['lit']+i*.13,bell(nt(14+[0,2,4,7,9,11,14,16,18,21][i]),1.4),.075,(-1)**i*.5)
put(fx,hk+.42,drum(48,1.1,90),.5);put(fx,W['lit']+.1,drum(46,1.2,90),.55)
for k in range(9): put(fx,.05+k*.075,tick(.03,2500),.10) # typing on the prompt chip
for t in(S['hook']+.1,): put(fx,t,tin(220),.12)
t=W['k4']+.5
for k in range(14): put(fx,t+k*.16+rng.uniform(0,.08),tin(700+rng.uniform(0,900))*.5,.035,rng.uniform(-.7,.7))
put(fx,W['save'],bell(nt(16),.8),.10);put(fx,W['send'],bell(nt(18),.9),.12)
for i in range(5): put(fx,S['cta']+.05+i*.14,tick(.04,3500),.16)
wet=np.stack([ss.fftconvolve(mus[:,c],rng.standard_normal(int(1.2*SR))*np.exp(-np.arange(int(1.2*SR))/SR*5),'full')[:n] for c in(0,1)],1);mus+=wet/abs(wet).max()*abs(mus).max()*.12
v,sr=sf.read('vo/vo.wav');v=librosa.resample(v,orig_sr=sr,target_sr=SR)
v=ss.sosfilt(ss.butter(2,75,'high',fs=SR,output='sos'),v);hs=ss.sosfilt(ss.butter(1,4500,'high',fs=SR,output='sos'),v);v=v+.35*hs
env=np.sqrt(ss.sosfiltfilt(ss.butter(1,12,fs=SR,output='sos'),v**2).clip(1e-8));thr=.09;v=v*np.where(env>thr,(env/thr)**-.35,1);v/=abs(v).max()
V=np.zeros(n);m=min(n,len(v));V[:m]=v[:m]
a=np.clip(ss.sosfiltfilt(ss.butter(1,3,fs=SR,output='sos'),(abs(V)>.03).astype(float)),0,1);duck=1-.58*a
mus*=.85/abs(mus).max()*.84;out=mus*duck[:,None]+fx*(1-.3*a)[:,None]*.8+V[:,None]*.86
me=pyln.Meter(SR)
for _ in range(3): out*=10**((-14-me.integrated_loudness(out))/20);out=np.where(abs(out)>.8,np.sign(out)*(.8+.09*np.tanh((abs(out)-.8)/.09)),out)
f=int(.02*SR);out[:f]*=np.linspace(0,1,f)[:,None];out[-f:]*=np.linspace(1,0,f)[:,None]
sf.write('mix.wav',out,SR);print('LUFS',round(me.integrated_loudness(out),2),'peak',round(abs(out).max(),2),'vo/music dB',round(20*np.log10(np.sqrt((V[abs(V)>.03]**2).mean())*.86/np.sqrt(((mus*duck[:,None])[abs(V)>.03]**2).mean())),1))
