import skia, json, math, sys, subprocess, numpy as np, soundfile as sf
from art import *
from cast import *

W, H, FPS = 1080, 1920, 30
import os, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
EPDIR = os.path.abspath(os.environ.get('EPDIR', os.path.join(HERE, 'ep01')))
TL = json.load(open(f'{EPDIR}/timeline.json'))
VO, VSR = sf.read(f'{EPDIR}/vo.wav', dtype='float32')
DUR = len(VO) / VSR + 0.5
NF = int(DUR * FPS)
# mouth envelope per frame
hop = VSR // FPS
env = np.array([np.sqrt(np.mean(VO[i*hop:(i+1)*hop]**2)) if i*hop < len(VO) else 0 for i in range(NF + 2)])
env = np.clip(env / (np.percentile(env[env > 0.005], 90) + 1e-6), 0, 1)
LILITA = skia.Typeface.MakeFromFile(os.path.join(HERE, 'fonts', 'LilitaOne-Regular.ttf'))

def talk(spk, T):
    for l in TL:
        if l['spk'] == spk and l['start'] <= T <= l['end']:
            return float(env[min(int(T*FPS), NF)])
    return 0.0

def line(i): return TL[i]
SHOTS = []
for i, l in enumerate(TL):
    s = 0 if i == 0 else l['start'] - 0.05
    e = TL[i+1]['start'] - 0.05 if i + 1 < len(TL) else DUR + 1
    SHOTS.append((l['shot'], s, e, l))

def ease(x): x = max(0, min(1, x)); return x*x*(3 - 2*x)
def lerp(a, b, x): return a + (b - a) * x

def cam(c, z, fx=540, fy=960, dx=0, dy=0):
    c.translate(fx + dx, fy + dy); c.scale(z, z); c.translate(-fx, -fy)

def kailash_bg(c, T, mood='day', z=1.0):
    c.save(); cam(c, 1 + (z - 1)*0.35)
    if mood == 'day': sky(c, '#8ec9f0', '#ffe2bd'); sun(c, 800, 480, 90, '#fff1b8')
    elif mood == 'sunset': sky(c, '#f6a6b2', '#ffd8b0'); sun(c, 780, 560, 120)
    elif mood == 'dusk': sky(c, '#3b2f6b', '#f0907a'); sun(c, 700, 820, 140, '#ffb46b')
    elif mood == 'gold': sky(c, '#ffcf7a', '#fff1cc'); sun(c, 540, 600, 150, '#fff6d8')
    for i, (x, y, s) in enumerate([(160, 300, 0.9), (880, 230, 0.7), (620, 380, 0.55)]):
        cloud(c, ((x + T*12*(1 + i*0.3)) % 1400) - 160, y, s, 235)
    kailash(c, 540, 900, 1.25)
    mountain(c, 120, 900, 520, 360, '#a6a7cf', '#8180ad'); mountain(c, 980, 900, 560, 430, '#a6a7cf', '#8180ad')
    mountain(c, -60, 900, 360, 240, '#9b9cc6', '#77769f', snow=False); mountain(c, 1150, 900, 380, 260, '#9b9cc6', '#77769f', snow=False)
    c.restore()
    c.save(); cam(c, 1 + (z - 1)*0.7)
    for x, y, s in [(40, 930, 1.1), (130, 905, 0.8), (1010, 925, 1.0), (930, 900, 0.7)]: pine(c, x, y, s)
    c.restore()
    c.save(); cam(c, z)
    ground(c, 890 if mood != 'gold' else 890, near='#6fb046' if mood != 'dusk' else '#4c7a3a', far='#9cc95a' if mood != 'dusk' else '#7a8f55')
    c.restore()

def tint(c, col, a):
    c.drawRect(skia.Rect(0, 0, W, H), fillp(Color=C(col, a)))

def speedlines(c, x, y, ang, n=6, L=220, a=180):
    for i in range(n):
        o = (i - n/2) * 18
        dx, dy = math.cos(ang), math.sin(ang)
        c.drawLine(x - dx*40 - dy*o, y - dy*40 + dx*o, x - dx*(40 + L) - dy*o, y - dy*(40 + L) + dx*o, strokep('#ffffff', 6, a))

def kartik_on_peacock(c, x, y, sc, T, flying=True, flip=False, mood='determined', sweat=False, talkv=0):
    peacock(c, x, y, sc, T, flying=flying, flip=flip)
    person(c, KARTIK, x + (-10 if not flip else 10)*sc, y - 70*sc, sc*0.62, T, talk=talkv, mood=mood, seated=True, arms=('down', 'hold'), bob=False, flip=flip)
    if sweat:
        for k in range(2):
            d = skia.Path(); xx = x + (60 + k*30)*sc*(-1 if flip else 1); yy = y - 260*sc + k*20
            d.moveTo(xx, yy); d.quadTo(xx - 12, yy + 22, xx, yy + 26); d.quadTo(xx + 12, yy + 22, xx, yy)
            c.drawPath(d, fillp(Color=C('#8fd3ff'))); c.drawPath(d, strokep(INK, 3))

def family_platform(c, T, kids=True, fruit_on=True, ganesh_mood='normal', look=0):
    platform(c, 540, 1000)
    trishul(c, 300, 1010, 0.95)
    person(c, SHIVA, 440, 1000, 0.85, T, talk=0, seated=True, arms=('bless', 'down'), seed=1)
    person(c, PARVATI, 640, 1000, 0.85, T, talk=talk('PARVATI', T), seated=True, arms=('down', 'bless'), seed=2)
    if kids:
        person(c, GANESH, 230, 1150, 0.78, T, arms=('down', 'down'), mood=ganesh_mood, look=look, seed=3)
        person(c, KARTIK, 860, 1150, 0.78, T, talk=talk('KARTIK', T), arms=('down', 'hold'), look=-look, seed=4)
    if fruit_on: fruit(c, 540, 720 + math.sin(T*2)*10, 34, T)

def chip(c, text, x, y, col, k=1.0):
    f = skia.Font(LILITA, 54); w = f.measureText(text) + 70
    c.save(); c.translate(x, y); c.scale(k, k)
    r = rrect(-w/2, -46, w/2, 40, 40); c.drawPath(r, fillp(Color=C(col))); c.drawPath(r, strokep(INK, 7))
    c.drawString(text, -w/2 + 35, 18, f, fillp(Color=C('#ffffff')))
    c.restore()

def plane_icon(c, x, y, s):
    p = poly([(x - s, y), (x + s, y - s*0.8), (x + s*0.2, y + s), (x - s*0.1, y + s*0.2)])
    c.drawPath(p, fillp(Color=C('#ffffff'))); c.drawPath(p, strokep(INK, 4))
    c.drawLine(x - s*0.1, y + s*0.2, x + s, y - s*0.8, strokep(INK, 4))

def bookmark_icon(c, x, y, s):
    p = poly([(x - s*0.6, y - s), (x + s*0.6, y - s), (x + s*0.6, y + s), (x, y + s*0.45), (x - s*0.6, y + s)])
    c.drawPath(p, fillp(Color=C('#ffffff'))); c.drawPath(p, strokep(INK, 4))

def cta_cards(c, u, k):
    f1 = skia.Font(LILITA, 92); f2 = skia.Font(LILITA, 60)
    c.save(); c.translate(540, 600); c.scale(k, k)
    t1 = EP.CTA_TITLE; w = f1.measureText(t1)
    if w > 860: f1 = skia.Font(LILITA, 92*860/w); w = f1.measureText(t1)
    c.drawString(t1, -w/2, 0, f1, strokep(INK, 14)); c.drawString(t1, -w/2, 0, f1, fillp(Color=C('#ffd23f')))
    c.restore()
    pulse = 1 + 0.05*math.sin(u*8)
    for i, (txt, col, yy, icon) in enumerate(EP.CTA_BUTTONS):
        kk = ease((u - 0.3 - i*0.6) / 0.3) * (pulse if u > 1.5 + i*0.6 else 1)
        if kk <= 0: continue
        c.save(); c.translate(500, yy); c.scale(kk, kk)
        w = f2.measureText(txt) + 170
        r = rrect(-w/2, -62, w/2, 62, 62); c.drawPath(r, fillp(Color=C(col))); c.drawPath(r, strokep(INK, 8))
        ix = -w/2 + 70
        if icon == 'plus':
            c.drawLine(ix - 22, 0, ix + 22, 0, strokep('#ffffff', 12)); c.drawLine(ix, -22, ix, 22, strokep('#ffffff', 12))
        else: plane_icon(c, ix, 0, 26)
        c.drawString(txt, ix + 50, 22, f2, fillp(Color=C('#ffffff')))
        c.restore()

# ------------------------------------------------------------------ captions
spec = importlib.util.spec_from_file_location('shots', f'{EPDIR}/shots.py'); EP = importlib.util.module_from_spec(spec)
import sys as _s; _s.modules['engine'] = _s.modules[__name__]
spec.loader.exec_module(EP)
HL, WIDE, NUDGE, shot = EP.HL, EP.WIDE, EP.NUDGE, EP.shot
if NUDGE is None: NUDGE = (round(DUR*0.4, 2), round(DUR*0.4 + 1.5, 2))
WORDS = []
for l in TL:
    for j, (t, w) in enumerate(l['words']):
        nxt = l['words'][j+1][0] if j + 1 < len(l['words']) else l['end'] + 0.12
        disp = w.replace('...', '').strip('.,').upper()
        if disp: WORDS.append((t, nxt, disp))

def caption(c, T):
    for t0, t1, w in WORDS:
        if t0 <= T < t1:
            core = w.strip('?!')
            col = '#ffd23f' if core in HL else '#ffffff'
            k = 1 + 0.12 * max(0, 1 - (T - t0) / 0.09)
            f = skia.Font(LILITA, 104); tw = f.measureText(w)
            if tw > 740: f = skia.Font(LILITA, 104 * 740 / tw); tw = f.measureText(w)
            c.save(); c.translate(520, 1205); c.scale(k, k)
            c.drawString(w, -tw/2, 0, f, strokep(INK, 16)); c.drawString(w, -tw/2, 0, f, fillp(Color=C(col)))
            c.restore()
            return (520 - tw*k/2, 1205 - 80, 520 + tw*k/2, 1205 + 22)
    return None

OVER = []
def nudge(c, T):
    if NUDGE[0] <= T <= NUDGE[1]:
        u = T - NUDGE[0]; k = ease(u/0.2) * ease((NUDGE[1] - T)/0.2)
        f = skia.Font(LILITA, 50); txt = 'SAVE KARO'; w = f.measureText(txt) + 120
        c.save(); c.translate(110 + w/2, 340); c.scale(k, k)
        r = rrect(-w/2, -48, w/2, 48, 48); c.drawPath(r, fillp(Color=C('#111111', 220))); c.drawPath(r, strokep('#ffd23f', 5))
        bookmark_icon(c, -w/2 + 52, 0, 22); c.drawString(txt, -w/2 + 92, 18, f, fillp(Color=C('#ffffff')))
        c.restore()

def frame(T, boxes=None):
    s = skia.Surface(W, H); c = s.getCanvas()
    for name, s0, s1, l in SHOTS:
        if s0 <= T < s1:
            c.save()
            if name in WIDE: cam(c, WIDE[name], 540, 760)
            OVER.clear(); shot(c, name, T - s0, s1 - s0, T, l); c.restore()
            for fn in OVER: fn(c)
            break
    nudge(c, T)
    b = None if T > TL[-1]['start'] - 0.05 else caption(c, T)
    if boxes is not None and b: boxes.append((T, b))
    return s

def render_range(a, b, out):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for i in range(a, b):
        img = frame(i / FPS).makeImageSnapshot()
        p.stdin.write(img.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    p.stdin.close(); p.wait()

if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        for t in [float(x) for x in sys.argv[2:]]:
            frame(t).makeImageSnapshot().save(f'{EPDIR}/st_{t:05.1f}.png')
    else:
        a, b = int(sys.argv[2]), int(sys.argv[3]); render_range(a, min(b, NF), sys.argv[4])
