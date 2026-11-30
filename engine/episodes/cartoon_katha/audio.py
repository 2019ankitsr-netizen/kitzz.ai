import json, os, sys, numpy as np, soundfile as sf, subprocess, importlib.util
EPDIR = sys.argv[1]
from scipy.signal import resample_poly, butter, sosfilt
SR = 48000
TL = json.load(open(f'{EPDIR}/timeline.json'))
vo, vsr = sf.read(f'{EPDIR}/vo.wav', dtype='float32')
vo = resample_poly(vo, SR, vsr).astype(np.float32)
DUR = len(vo) / SR + 0.5
N = int(DUR * SR) + SR
mus = np.zeros(N, np.float32); sfx = np.zeros(N, np.float32)
rng = np.random.default_rng(1)
def st(i): return TL[i]['start'] - (0.05 if i else 0)
S = {}
for i, l in enumerate(TL): S.setdefault(l['shot'], st(i))

def add(buf, t, x, g=1.0):
    i = int(t * SR); x = x[: max(0, N - i)]; buf[i:i+len(x)] += x * g

def tone(f, d, harm=(1, .5, .3, .2, .12, .08), dec=1.5):
    t = np.arange(int(d*SR)) / SR
    y = sum(a * np.sin(2*np.pi*f*(k+1)*t) * np.exp(-t*dec*(1 + k*0.3)) for k, a in enumerate(harm))
    return (y * np.minimum(1, t*200)).astype(np.float32)

D = 146.83
# --- tanpura drone: Pa Sa' Sa' Sa every 2.4 s, whole reel
for t0 in np.arange(0, DUR, 2.4):
    for j, f in enumerate([D*0.75, D*2*0.5*2/2*1.0, D, D/2]):
        add(mus, t0 + j*0.6, tone(f, 2.6, harm=(1, .7, .6, .5, .4, .3, .25, .2), dec=0.9), 0.05)

# --- percussion (tabla-ish), 84 bpm keherwa feel
beat = 60/84
def dha(): t = np.arange(int(0.35*SR))/SR; f = 95*np.exp(-t*6) + 55; return (np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)).astype(np.float32)
def na():
    t = np.arange(int(0.12*SR))/SR; y = np.sin(2*np.pi*520*t)*np.exp(-t*40) + rng.normal(0, .3, len(t))*np.exp(-t*60)
    return y.astype(np.float32)
pat = [('d', 1), ('n', .6), ('n', .5), ('d', .7), ('n', .6), ('d', .9), ('n', .5), ('n', .6)]
def perc(a, b, g=0.22, dens=1):
    t = a; i = 0
    while t < b:
        k, v = pat[i % 8]
        add(mus, t, dha() if k == 'd' else na(), g * v * (1.0 if k == 'd' else 0.7))
        t += beat/2/dens; i += 1
# --- bansuri-style flute phrases (D major pentatonic)
def flute(notes, t0, g=0.16):
    t = t0
    for semi, d in notes:
        if semi is None: t += d; continue
        f = D*2 * 2**(semi/12); n = int(d*SR); tt = np.arange(n)/SR
        vib = 1 + 0.006*np.sin(2*np.pi*5.2*tt)*np.minimum(1, tt*3)
        ph = 2*np.pi*np.cumsum(f*vib)/SR
        env = np.minimum(1, tt/0.06) * np.minimum(1, (d - tt)/0.12)
        y = (np.sin(ph) + 0.25*np.sin(2*ph) + 0.05*rng.normal(0, 1, n)) * env
        add(mus, t, y.astype(np.float32), g); t += d
P1 = [(7, .5), (9, .5), (12, 1.0), (9, .5), (7, .5), (4, 1.2), (None, .4), (2, .5), (4, .5), (7, 1.5)]
P2 = [(12, .6), (14, .6), (16, 1.2), (14, .5), (12, .5), (9, 1.0), (7, .6), (9, .6), (12, 2.0)]
# --- sfx
def whoosh(d=0.8, up=True):
    n = int(d*SR); x = rng.normal(0, 1, n).astype(np.float32); out = np.zeros(n, np.float32)
    seg = 512
    for i in range(0, n, seg):
        k = i/n; fc = 300 + (3000*k if up else 3000*(1-k))
        sos = butter(2, [fc*0.7, fc*1.3], btype='band', fs=SR, output='sos'); out[i:i+seg] = sosfilt(sos, x[i:i+seg])
    return out * np.sin(np.pi*np.arange(n)/n)**2 * 2.5
def chime():
    return sum(tone(f, 1.8, harm=(1, .3), dec=2.2) * a for f, a in [(D*8, .5), (D*8*1.5, .35), (D*16, .25), (D*12, .3)])
def pop():
    t = np.arange(int(0.12*SR))/SR; f = 400 + 900*t/0.12
    return (np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*30)).astype(np.float32)
def thud():
    t = np.arange(int(0.4*SR))/SR; return (np.sin(2*np.pi*(70*np.exp(-t*4))*t)*np.exp(-t*10) + rng.normal(0, .2, len(t))*np.exp(-t*30)).astype(np.float32)
def bell(): return tone(D*4, 3.0, harm=(1, .6, .4, .3, .2), dec=1.0)
def sting():
    return (tone(D*2*2**(1/12), 0.6, dec=4) + tone(D*2*2**(6/12), 0.6, dec=4)) * 0.6

spec = importlib.util.spec_from_file_location('cues', f'{EPDIR}/cues.py'); CU = importlib.util.module_from_spec(spec); spec.loader.exec_module(CU)
CU.music(S, TL, DUR, perc, flute, P1, P2)
CU.sfxcues(S, TL, DUR, add, sfx, whoosh, pop, chime, thud, bell, sting, na, round(DUR*0.4, 2))
# --- ducking
e = np.abs(np.pad(vo, (0, N - len(vo))))
win = int(0.25*SR); k = np.ones(win)/win
env = np.convolve(e, k, 'same'); env = np.clip(env / 0.03, 0, 1)
duck = 1 - 0.6*env
mix = mus*duck*1.0 + sfx*0.8 + np.pad(vo, (0, N - len(vo)))*1.0
mix = mix[:int(DUR*SR)]
mix /= max(1e-6, np.abs(mix).max()) / 0.9
sf.write('/tmp/mix_raw.wav', mix, SR)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/mix_raw.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', f'{EPDIR}/mix.wav'], check=True)
print('ok', DUR)
