from engine import *
import engine as E
import os, importlib.util as _iu

_HERE = E.HERE
def _load(ep):
    sp = _iu.spec_from_file_location('shots_' + ep, os.path.join(_HERE, ep, 'shots.py')); m = _iu.module_from_spec(sp); sp.loader.exec_module(m); return m
E3 = _load('ep03'); E10 = _load('ep10'); E12 = _load('ep12'); E15 = _load('ep15'); E17 = _load('ep17')
god = E3.god
turtle = E10.turtle
asura = E12.asura
shivling, shrine_bg, belpatra = E15.shivling, E15.shrine_bg, E15.belpatra
temple_bg, kund, tree = E17.temple_bg, E17.kund, E17.tree
DEVA, DEVA2, BHAKT_F, BHAKT_M = E17.DEVA, E17.DEVA2, E17.BHAKT_F, E17.BHAKT_M

HL = ['SHIVLING', 'JAL', 'KYUN', 'SOMVAAR', 'SAWAN', 'ZEHER', 'SHIV', 'DEVTA', 'ASUR', 'AMRIT', 'MANTHAN', 'MANDAR',
      'VASUKI', 'HALAHAL', 'KAILASH', 'MAHADEV', 'VISH', 'PARVATI', 'GALA', 'NEELA', 'NEELKANTH', 'JALAN', 'THANDA',
      'GANGA', 'DOODH', 'SHEETALTA', 'ABHISHEK', 'DHANYAVAAD', 'DOST', 'BHEJO', 'FOLLOW', 'MANYATA']
WIDE = {}
NUDGE = None
CTA_TITLE = 'JAL KYUN CHADHAATE HAIN?'
CTA_BUTTONS = [('BHEJO SOMVAAR WALE DOST KO', '#e0337a', 820, 'plane'), ('FOLLOW KARO', '#1f6fe5', 990, 'plus')]

_NOW = [0.0]
def kchip(text, x, y, col, k=1.0):
    n = E.NUDGE
    if n and y < 420 and n[0] - 0.3 <= _NOW[0] <= n[1] + 0.3: y += 120
    E.OVER.append(lambda c: chip(c, text, x, y, col, k))

def wt(shot, word):
    l = [x for x in TL if x['shot'] == shot][0]
    m = [t for t, x in l['words'] if x.lower().strip("'.,!?").startswith(word.lower())]
    return (m[0] if m else l['start']) - l['start'] + 0.05

def after(u, t, dur=0.2): return ease((u - t)/dur) if u > t else 0.0

PARVATI_P = dict(PARVATI)
POISON, POISON_D, POISON_G = '#3f8f3a', '#3a2458', '#9dff6a'
WATER, WATER_L = '#5fb6e8', '#dff3ff'

# ---------------- geometry helpers for gods drawn with person() ----------------
def head_y(y, sc, seated=False): return y - ((40 if seated else 45) + 105 + 64)*sc
def mouth_pt(x, y, sc, seated=False): return (x, head_y(y, sc, seated) + 42*sc)
def throat_pt(x, y, sc, seated=False): return (x, head_y(y, sc, seated) + 80*sc)

def blue_throat(c, x, y, sc, k, T, seated=False):
    """Neelkanth: deep blue band at the throat that glows"""
    if k <= 0: return
    tx, ty = throat_pt(x, y, sc, seated)
    warm_glow(c, tx, ty, 120*sc*k, '#4a7dff', 150*k)
    c.drawPath(oval(tx, ty - 2*sc, 54*sc, 20*sc), fillp(Color=C('#1a2f9a', int(245*k))))
    c.drawPath(oval(tx, ty - 2*sc, 54*sc, 20*sc), strokep(INK, 4*sc, int(255*k)))
    c.drawPath(oval(tx - 14*sc, ty - 8*sc, 16*sc, 5*sc), fillp(Color=C('#6f9bff', int(200*k))))
    for i in range(3):
        a = T*2 + i*2.1
        sparkle(c, tx + math.cos(a)*60*sc, ty + math.sin(a)*22*sc, 9*sc, '#cfe0ff', int(200*k))

# ---------------- props ----------------
def lota(c, x, y, s, tilt=0, col='#c8743a'):
    """copper lota; (x, y) = centre of the pot; tilt in degrees (negative pours to the left)"""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s)
    shape(c, oval(0, 10, 62, 54), col, outline=5)
    shape(c, rrect(-26, -62, 26, -30, 6), col, outline=5)
    shape(c, oval(0, -62, 40, 12), darker(col, 0.85), outline=5, shade=False)
    c.drawLine(-50, 6, 50, 6, strokep('#f2b731', 6))
    c.restore()

def lota_lip(x, y, s, tilt=0):
    a = math.radians(tilt); lx, ly = (-40 if tilt < 0 else 40)*s, -62*s
    return (x + lx*math.cos(a) - ly*math.sin(a), y + lx*math.sin(a) + ly*math.cos(a))

def kalash(c, x, y, s, tilt=0):
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s)
    shape(c, oval(0, 10, 70, 66), '#d8a23a', outline=5)
    shape(c, rrect(-30, -76, 30, -44, 6), '#d8a23a', outline=5)
    for i in range(5):
        lp = oval(-36 + i*18, -90, 12, 26); c.drawPath(lp, fillp(Color=C('#4fae4a'))); c.drawPath(lp, strokep(INK, 3))
    c.drawLine(-60, 0, 60, 0, strokep('#d7263d', 7))
    c.restore()

def stream(c, p0, p1, T, col=WATER, hi=WATER_L, w=22, sag=80, k=1.0):
    """pouring liquid: thick arc from p0 to p1 with moving highlights and splash drops at p1"""
    if k <= 0: return
    x1 = lerp(p0[0], p1[0], k); y1 = lerp(p0[1], p1[1], k)
    p = skia.Path(); p.moveTo(*p0); p.quadTo((p0[0] + x1)/2, min(p0[1], y1) - sag*0.2 + sag*0.0, x1, y1)
    c.drawPath(p, strokep(INK, w + 8)); c.drawPath(p, strokep(col, w))
    pm = skia.PathMeasure(p, False); L = pm.getLength()
    for i in range(5):
        f = ((T*1.6 + i/5) % 1.0)
        pos, _ = pm.getPosTan(f*L)
        c.drawCircle(pos.x(), pos.y(), w*0.22, fillp(Color=C(hi, 220)))
    if k >= 1:
        for i in range(6):
            ph = (T*2.2 + i/6) % 1
            ang = math.pi*(1.15 + 0.7*i/5)
            c.drawCircle(x1 + math.cos(ang)*ph*70, y1 + math.sin(ang)*ph*50 + ph*ph*60, 7*(1 - ph) + 2, fillp(Color=C(hi, int(230*(1 - ph)))))

def offer_arm(c, x0, y0, x1, y1, skin='#e2a47a', sleeve='#d7263d'):
    """an arm reaching in from the frame edge (x0, y0) to the hand at (x1, y1)"""
    capsule(x0, y0, (x0 + x1)/2, (y0 + y1)/2, 52, sleeve, c, 6)
    capsule((x0 + x1)/2, (y0 + y1)/2, x1, y1, 38, skin, c, 6)
    c.drawLine((x0 + x1)/2 - 10, (y0 + y1)/2 - 22, (x0 + x1)/2 + 10, (y0 + y1)/2 + 22, strokep('#f2b731', 8))

def poison_cloud(c, x, y, r, T, k=1.0, a=255):
    """Halahal: swirling dark green/purple vapour with a sickly glow (no faces, nothing gory)"""
    if k <= 0: return
    warm_glow(c, x, y, r*1.9*k, POISON_G, 110*a/255)
    for i in range(11):
        ang = i*2.4 + T*0.9*(1 if i % 2 else -1)
        rr = r*k*(0.35 + 0.5*((i*37) % 10)/10)
        bx = x + math.cos(ang)*r*0.6*k; by = y + math.sin(ang)*r*0.45*k
        col = POISON if i % 3 else POISON_D
        c.drawCircle(bx, by, rr*0.55, fillp(Color=C(col, int(a*0.92))))
        c.drawCircle(bx, by, rr*0.55, strokep(INK, 4, int(a*0.6)))
    for i in range(5):
        sp = skia.Path(); a0 = T*1.4 + i*1.25
        sp.moveTo(x + math.cos(a0)*r*0.2*k, y + math.sin(a0)*r*0.2*k)
        sp.quadTo(x + math.cos(a0 + 0.8)*r*0.7*k, y + math.sin(a0 + 0.8)*r*0.5*k, x + math.cos(a0 + 1.6)*r*0.95*k, y + math.sin(a0 + 1.6)*r*0.6*k)
        c.drawPath(sp, strokep(POISON_G, 7, int(a*0.7)))

def poison_stream(c, p0, p1, T, k=1.0, n=14, lift=120):
    """green vapour dots spiralling from p0 into p1 (the poison being drunk)"""
    for i in range(n):
        f = ((T*0.9 + i/n) % 1.0)
        if f > k: continue
        x = lerp(p0[0], p1[0], f) + math.sin(f*9 + T*3)*40*(1 - f)
        y = lerp(p0[1], p1[1], f) - math.sin(f*math.pi)*lift
        rr = 26*(1 - f) + 6
        warm_glow(c, x, y, rr*2.2, POISON_G, 120)
        c.drawCircle(x, y, rr, fillp(Color=C(POISON if i % 2 else POISON_D, 230))); c.drawCircle(x, y, rr, strokep(INK, 3))

def heat_waves(c, x, y, w, h, T, a=200):
    for i in range(6):
        xx = x - w/2 + i*w/5
        p = skia.Path(); p.moveTo(xx, y)
        for k in range(6):
            yy = y - (k + 1)*h/6; p.quadTo(xx + 22*math.sin(T*5 + i + k), yy + h/12, xx + 22*math.sin(T*5 + i + k + 1), yy)
        c.drawPath(p, strokep('#ff9a3a', 6, a))

def steam(c, x, y, T, a=200, n=6):
    for i in range(n):
        ph = (T*0.7 + i/n) % 1
        cloud(c, x + math.sin(i*2 + T)*80, y - ph*260, 0.35 + ph*0.3, int(a*(1 - ph)))

def sweat_drop(c, x, y, s):
    p = skia.Path(); p.moveTo(x, y - 20*s); p.quadTo(x + 14*s, y, x, y + 10*s); p.quadTo(x - 14*s, y, x, y - 20*s)
    c.drawPath(p, fillp(Color=C('#bfe3f5'))); c.drawPath(p, strokep(INK, 3))

def ganga_stream(c, x, y, T, k=1.0, w=30):
    """Ganga flowing out of Shiva's jata: arcs up and pours down to the right"""
    if k <= 0: return
    p = skia.Path(); p.moveTo(x, y); p.cubicTo(x + 60, y - 220, x + 300, y - 260, x + 380, y + 120)
    pm = skia.PathMeasure(p, False); L = pm.getLength()
    seg = skia.Path(); pm.getSegment(0, L*k, seg, True)
    warm_glow(c, x + 200, y - 120, 260*k, '#bfe8ff', 120)
    c.drawPath(seg, strokep(INK, w + 8)); c.drawPath(seg, strokep('#7cc8f0', w)); c.drawPath(seg, strokep('#e6f7ff', w*0.3))
    for i in range(6):
        f = ((T*1.2 + i/6) % 1.0)*k
        pos, _ = pm.getPosTan(f*L); sparkle(c, pos.x(), pos.y(), 10, '#ffffff', 220)

def ocean(c, y0, T):
    g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, 1920)], [C('#e9f3f7'), C('#8fb7cf')]))
    c.drawRect(skia.Rect(-200, y0, 1300, 2200), g)
    for i in range(10):
        yy = y0 + 22 + i*i*6 + i*20; off = (T*36*(1 + i*0.15)) % 150
        for kx in range(-1, 9):
            xx = kx*150 + off - 75
            w = skia.Path(); w.moveTo(xx, yy); w.quadTo(xx + 38, yy - 12, xx + 76, yy); c.drawPath(w, strokep('#ffffff', 5, 200))

def manthan_scene(c, T, u, churn=1.0, poison_k=0.0, pull_mood='determined', chars=True):
    WL = 1000
    def above(cc):
        sky(cc, '#8ec9f0', '#ffe8c8') if poison_k < 0.5 else sky(cc, '#3a3a5a', '#7a8a5a')
        sun(cc, 860, 380, 70, '#fff1b8')
        for x, y, s in ((170, 300, 0.9), (760, 250, 0.7)): cloud(cc, ((x + T*10) % 1400) - 160, y, s, 220)
        mountain(cc, 540, WL + 10, 380, 640, '#9b8a6a', '#7a6a4f', snow=False)       # Mandar
        for i in range(5):                                                         # trees on the slopes
            pine(cc, 470 + i*35 - 20*(i % 2), WL - 150 - i*90 + (i % 2)*40, 0.6)
    above(c)
    ocean(c, WL, T)
    reflect(c, above, WL, T, depth=330, alpha=90, amp=8, tint='#e9f3f7')
    turtle(c, 540, WL + 40, 0.45, T)
    # coils of the serpent around the mountain, rotating with the churn
    ph = (T*1.4*churn) % 1.0
    for k in range(4):
        yy = WL - 110 - k*120 + ph*120
        if yy < WL - 520 or yy > WL - 40: continue
        hw = 190*(1 - (WL - yy)/700) + 20
        band = skia.Path(); band.moveTo(540 - hw, yy + 26); band.quadTo(540, yy - 34, 540 + hw, yy + 26)
        c.drawPath(band, strokep(INK, 40)); c.drawPath(band, strokep('#4f9a52', 30))
        for j in range(5): c.drawCircle(540 - hw*0.7 + j*hw*0.35, yy + 4 - 18*math.sin(j/4*math.pi), 5, fillp(Color=C('#d9e86a')))
    # rope out to both teams
    pull = math.sin(T*2.8)*18*churn
    rl = skia.Path(); rl.moveTo(380 + pull, WL - 80); rl.cubicTo(250 + pull, WL - 20, 160 + pull, WL + 40, -60, WL + 30)
    rr = skia.Path(); rr.moveTo(700 + pull, WL - 80); rr.cubicTo(830 + pull, WL - 20, 920 + pull, WL + 40, 1000 + pull, WL + 20)
    for pth in (rl, rr): c.drawPath(pth, strokep(INK, 36)); c.drawPath(pth, strokep('#4f9a52', 26))
    hx, hy = 1010 + pull, WL + 10                                                  # Vasuki's head (asura side)
    shape(c, oval(hx, hy, 52, 36), '#4f9a52', outline=5)
    for sd in (-1, 1): c.drawCircle(hx + 14, hy - 12 + sd*0, 7, fillp(Color=C('#ffffff'))); c.drawCircle(hx + 16, hy - 12, 4, fillp(Color=C('#111111')))
    tg = skia.Path(); tg.moveTo(hx + 50, hy + 8); tg.lineTo(hx + 76, hy + 4); tg.moveTo(hx + 50, hy + 8); tg.lineTo(hx + 74, hy + 18)
    c.drawPath(tg, strokep('#d7263d', 4))
    if chars:
        for i, (px, P) in enumerate(((80, DEVA), (215, DEVA2), (340, DEVA))):
            soft_shadow(c, px - pull, WL + 175, 70, 12, a=90)
            person(c, P, px - pull*0.5, WL + 170, 0.58, T, arms=('out', 'out'), mood=pull_mood, look=0.8, flip=True, seed=i, bob=False)
        for i, px in enumerate((740, 870)):
            soft_shadow(c, px + pull, WL + 175, 70, 12, a=90)
            asura(c, px + pull*0.5, WL + 170, 0.58, T, arms=('out', 'out'), mood=pull_mood, look=-0.8, seed=4 + i, bob=False)
    if poison_k > 0:
        poison_cloud(c, 540, WL - 160, 300, T, poison_k)

def lingam_offering(c, T, u, milk=False, pour_k=1.0, warm=True, bel=1):
    shrine_bg(c, T, warm)
    warm_glow(c, 540, 850, 360, '#fff2b0', 120)
    soft_shadow(c, 520, 1085, 300, 30, a=90)
    shivling(c, 520, 1080, 1.25, T, bel=bel, wet=pour_k > 0)
    tilt = -lerp(10, 60, ease(pour_k*1.5))
    lx, ly = 800, 560
    offer_arm(c, 1150, 760, lx + 40, ly + 40)
    lota(c, lx, ly, 1.0, tilt)
    if pour_k > 0.3:
        stream(c, lota_lip(lx, ly, 1.0, tilt), (530, 700), T, k=after(pour_k, 0.3, 0.3), sag=60)
    if milk:
        offer_arm(c, -70, 760, 250, 600, skin='#d99a6c', sleeve='#2e8b6e')
        lota(c, 240, 560, 0.9, 50, col='#d9d9d9')
        stream(c, lota_lip(240, 560, 0.9, 50), (500, 705), T, col='#fbfbfb', hi='#e6e6e6', sag=60)

def night_temple(c, T, u, t_on, name):
    FL = 1180
    lamps = [(70 + i*118, FL - 6) for i in range(9)]
    def scene(cc):
        temple_bg(cc, T, 'night', floor_y=FL, door=1.0)
        for i in range(3):   # Sawan rain clouds
            cloud(cc, ((180 + i*360 + T*14) % 1400) - 160, 250 + 40*(i % 2), 1.0, 150)
        lamp_row(cc, [(150, 1050), (930, 1050), (150, 850), (930, 850), (150, 650), (930, 650)], u, T, t_on=t_on + 0.6, gap=0.3, s=0.6)
        lamp_row(cc, lamps, u, T, t_on=t_on, gap=0.18, s=0.7)
    c.save(); cam(c, lerp(1.06, 1.0, ease(u/2.0)) if name == 'sawan' else 1.0, 540, 1000)
    scene(c)
    # the Shivling inside the sanctum gets a stream of water from a hanging kalash (jaladhari)
    ip = FL - 330
    c.drawLine(540, 430, 540, ip - 250, strokep(INK, 4))
    kalash(c, 540, ip - 210, 0.55, 0)
    stream(c, (540, ip - 160), (540, ip - 150*0.5 - 40), T, w=8, sag=0)
    kund(c, FL + 70, T)
    reflect(c, scene, FL + 70, T, depth=700, alpha=150, amp=7)
    for i in range(26):   # light Sawan rain
        rx = (i*97 + T*60) % 1080; ry = (i*233 + T*900) % 1500 + 200
        c.drawLine(rx, ry, rx - 10, ry + 40, strokep('#bcd4ff', 3, 110))
    c.restore()

# ---------------- shots ----------------
def shot(c, name, u, d, T, l):
    _NOW[0] = T
    if name == 'hook':
        c.save(); cam(c, lerp(1.12, 1.0, ease(u/1.2)), 540, 900)
        lingam_offering(c, T, u, pour_k=min(1.0, u/0.8 + 0.4))
        c.restore()
        kchip('SHIVLING PAR JAL', 540, 330, '#1f6fe5', ease(u/0.2))
        ts = wt('hook', 'Somvaar'); tw = wt('hook', 'Sawan')
        if u > ts: kchip('SOMVAAR', 300, 450, '#c0392b', after(u, ts))
        if u > tw: kchip('SAWAN', 780, 450, '#2e8b6e', after(u, tw))
        tq = wt('hook', 'aakhir')
        if u > tq: qmark(c, 860, 760, 2.4*after(u, tq, 0.18), skia.Font(LILITA, 110))
    elif name == 'twist':
        kailash_bg(c, T, 'dusk'); tint(c, '#1a1030', 60)
        c.save(); cam(c, lerp(1.0, 1.1, u/d), 540, 900)
        poison_cloud(c, 540, 520, 230, T, 1.0)
        tz = wt('twist', 'zeher')
        warm_glow(c, 540, 820, 380, '#bfe0ff', 120)
        soft_shadow(c, 540, 1250, 150, 22, a=110)
        god(c, SHIVA, 540, 1250, 1.1, T, arms=('hold', 'hold'), mood='determined', bob=False, seed=2)
        poison_stream(c, (540, 560), mouth_pt(540, 1250, 1.1), T, k=after(u, 0.2, 0.6), lift=40)
        blue_throat(c, 540, 1250, 1.1, after(u, tz, 0.5), T)
        c.restore()
        kchip('POORI DUNIYA KA', 540, 330, '#3a2458', ease(u/0.2))
        if u > tz: kchip('ZEHER PEE LIYA!', 540, 450, '#2f7d3a', after(u, tz))
    elif name == 'manthan':
        c.save(); cam(c, lerp(1.0, 1.06, u/d), 540, 900)
        manthan_scene(c, T, u)
        c.restore()
        kchip('SAMUDRA MANTHAN', 540, 330, '#1f6fe5', ease(u/0.2))
        ta = wt('manthan', 'amrit')
        if u > ta: kchip('AMRIT KE LIYE', 540, 450, '#f2a20c', after(u, ta))
    elif name == 'vasuki':
        c.save(); cam(c, lerp(1.25, 1.35, u/d), 540, 820)
        manthan_scene(c, T, u, churn=1.3)
        c.restore()
        tm = wt('vasuki', 'Mandar'); tv = wt('vasuki', 'Vasuki')
        kchip('MANDAR = MATHAANI', 540, 330, '#8a5a2a', after(u, tm))
        if u > tv: kchip('VASUKI = RASSI', 540, 450, '#2f7d3a', after(u, tv))
    elif name == 'poison':
        th = wt('poison', 'Halahal')
        pk = after(u, th - 0.3, 0.9)
        c.save()
        sh = 10*pk*math.sin(T*40) if u < th + 0.8 else 0
        cam(c, lerp(1.0, 1.08, u/d), 540 + sh, 900)
        manthan_scene(c, T, u, churn=1.0 - pk*0.8, poison_k=pk, pull_mood='shock' if pk > 0.3 else 'determined')
        c.restore()
        kchip('AMRIT SE PEHLE...', 540, 330, '#f2a20c', ease(u/0.2))
        if u > th: kchip('HALAHAL!', 540, 450, '#2f7d3a', after(u, th))
    elif name == 'panic':
        tp = wt('panic', 'Ped'); tn = wt('panic', 'nadiyaan'); td = wt('panic', 'bhaage')
        WL = 1010
        def above(cc):
            sky(cc, '#4a4a3a', '#9aa06a')
            warm_glow(cc, 540, 500, 600, POISON_G, 60)
            mountain(cc, 200, WL, 560, 300, '#7a7a5a', '#5a5a42', snow=False); mountain(cc, 900, WL, 620, 340, '#7a7a5a', '#5a5a42', snow=False)
            dry = after(u, tp, 0.8)
            for x, s in ((120, 1.0), (330, 0.8), (930, 0.95)):
                tree(cc, x, WL, s, col=E16mix('#3f8f4a', '#9a7a3a', dry))
        above(c)
        g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeLinear([skia.Point(0, WL), skia.Point(0, 1920)], [C('#5a7a5a'), C('#2a3a2a')]))
        c.drawRect(skia.Rect(0, WL, 1080, 1920), g)
        reflect(c, above, WL, T, depth=420, alpha=150, amp=10)
        bk = after(u, tn, 0.4)
        for i in range(18):   # boiling bubbles
            ph = (T*1.5 + i/18) % 1
            bx = (i*61) % 1080; by = WL + 60 + (i*47) % 300 - ph*40
            c.drawCircle(bx, by, (8 + 14*ph)*bk, strokep('#d8ffd0', 4, int(220*(1 - ph)*bk)))
        if bk > 0: steam(c, 540, WL + 40, T, int(160*bk), n=5)
        poison_cloud(c, 160, 420, 160, T, 1.0, a=200)
        dk = after(u, td, 0.3)
        for i, (P, x0) in enumerate(((DEVA, 260), (DEVA2, 120))):
            x = x0 + (u - td)*380 if u > td else x0
            soft_shadow(c, x, 1235, 70, 12, a=90)
            person(c, P, x, 1230, 0.72, T, arms=('up', 'up') if dk else ('down', 'down'), mood='shock', look=0.8, seed=i)
        kchip('PED SOOKHE', 540, 330, '#8a6a2a', after(u, tp))
        if u > tn: kchip('NADIYAAN UBLI', 540, 450, '#2f7d3a', after(u, tn))
        if u > td: kchip('CHALO KAILASH!', 540, 570, '#1f6fe5', after(u, td))
    elif name == 'plea':
        kailash_bg(c, T, 'dusk')
        c.save(); cam(c, lerp(1.0, 1.08, u/d), 540, 950)
        poison_cloud(c, 160, 380, 140, T, 1.0, a=180)
        warm_glow(c, 720, 820, 360, '#bfe0ff', 120)
        soft_shadow(c, 720, 1100, 150, 22)
        god(c, SHIVA, 720, 1100, 1.0, T, seated=True, arms=('fold', 'fold'), mood='happy', look=-0.6, bob=False, seed=2)
        for i, (P, x) in enumerate(((DEVA, 260), (DEVA2, 110))):
            soft_shadow(c, x, 1250, 70, 12)
            person(c, P, x, 1250, 0.8, T, arms=('fold', 'fold'), mood='sad', look=0.8, talk=talk('DEVA', T) if i == 0 else 0, seed=i)
        c.restore()
        kchip('MAHADEV, BACHAIYE!', 540, 330, '#c0392b', ease(u/0.2))
    elif name == 'shiva_says':
        kailash_bg(c, T, 'dusk')
        c.save(); cam(c, lerp(1.25, 1.35, u/d), 540, 860)
        poison_cloud(c, 240, 420, 170, T, 1.0, a=200)
        warm_glow(c, 600, 800, 420, '#bfe0ff', 150)
        rays(c, 600, 800, T, '#fff2b0', 40)
        soft_shadow(c, 600, 1250, 150, 22)
        god(c, SHIVA, 600, 1250, 1.05, T, arms=('bless', 'down'), mood='normal', talk=talk('SHIVA', T), look=-0.4, bob=False, seed=2)
        c.restore()
        kchip('DARO MAT', 540, 330, '#1f6fe5', ease(u/0.2))
        ts = wt('shiva_says', 'swayam')
        if u > ts: kchip('MAIN PEE LOONGA', 540, 450, '#6b3fa0', after(u, ts))
    elif name == 'drink':
        kailash_bg(c, T, 'dusk'); tint(c, '#1a1030', 70)
        c.save(); cam(c, lerp(1.0, 1.12, u/d), 540, 880)
        shrink = 1 - 0.75*ease(u/d)
        poison_cloud(c, 540, 420, 260*shrink + 30, T, 1.0)
        warm_glow(c, 540, 820, 380, '#bfe0ff', 120)
        soft_shadow(c, 540, 1250, 150, 22, a=110)
        god(c, SHIVA, 540, 1250, 1.1, T, arms=('hold', 'hold'), mood='determined', bob=False, seed=2)
        poison_stream(c, (540, 470), mouth_pt(540, 1250, 1.1), T, k=1.0, n=18, lift=30)
        c.restore()
        kchip('POORA HALAHAL', 540, 330, '#2f7d3a', ease(u/0.2))
        te = wt('drink', 'ek')
        if u > te: kchip('EK HI BAAR MEIN', 540, 450, '#3a2458', after(u, te))
    elif name == 'parvati':
        kailash_bg(c, T, 'dusk')
        tg = wt('parvati', 'gala')
        c.save(); cam(c, lerp(1.1, 1.25, u/d), 600, 900)
        warm_glow(c, 480, 820, 380, '#bfe0ff', 120)
        soft_shadow(c, 480, 1250, 150, 22)
        god(c, SHIVA, 480, 1250, 1.05, T, arms=('down', 'down'), mood='sad', bob=False, seed=2)
        soft_shadow(c, 760, 1250, 120, 20)
        person(c, PARVATI_P, 760, 1250, 1.0, T, arms=('down', 'down'), mood='shock' if u < tg else 'determined', look=-0.8, flip=True, bob=False, seed=3)
        hk = after(u, tg - 0.5, 0.5)
        tx, ty = throat_pt(480, 1250, 1.05)
        sx, sy = 760 - 50, 1250 - 150
        hxx, hyy = lerp(sx - 30, tx + 30, hk), lerp(sy + 60, ty + 4, hk)
        capsule(sx, sy, hxx, hyy, 26, PARVATI_P['skin'], c, 5); shape(c, circle(hxx, hyy, 17), PARVATI_P['skin'], outline=5)
        for i in range(4): c.drawCircle(sx + (hxx - sx)*0.55 + i*6, sy + (hyy - sy)*0.55 - 10 + i*6, 5, fillp(Color=C('#f2b731')))
        if hk >= 1: warm_glow(c, tx, ty, 90, '#ffd98a', 160)
        c.restore()
        kchip('MATA PARVATI', 540, 330, '#c7283c', ease(u/0.2))
        if u > tg: kchip('GALA THAAM LIYA', 540, 450, '#6b3fa0', after(u, tg))
    elif name == 'neelkanth':
        kailash_bg(c, T, 'gold')
        tn = wt('neelkanth', 'neela'); tk = wt('neelkanth', 'Neelkanth')
        c.save(); cam(c, lerp(1.15, 1.3, ease(u/d)), 540, 860)
        warm_glow(c, 540, 820, 420, '#bfe0ff', 140)
        soft_shadow(c, 540, 1150, 150, 22)
        god(c, SHIVA, 540, 1150, 1.1, T, arms=('bless', 'down'), mood='happy', bob=False, seed=2)
        blue_throat(c, 540, 1150, 1.1, after(u, tn - 0.4, 0.6), T)
        c.restore()
        kchip('GALE MEIN RUKA', 540, 330, '#2f7d3a', ease(u/0.2))
        if u > tk:
            kchip('NEELKANTH', 540, 450, '#1f3fb0', after(u, tk))
            for i in range(8): sparkle(c, 540 + math.cos(i + T)*300, 760 + math.sin(i*1.3 + T)*200, 14, '#fff6c4', 220)
    elif name == 'heat':
        kailash_bg(c, T, 'dusk')
        hk = after(u, 0.3, 1.2)
        tint(c, '#ff5a1a', int(70*hk))
        c.save(); cam(c, lerp(1.0, 1.08, u/d), 540, 900)
        warm_glow(c, 540, 900, 460, '#ff7a1a', 150*hk)
        soft_shadow(c, 540, 1150, 160, 24)
        god(c, SHIVA, 540, 1150, 1.15, T, seated=True, arms=('fold', 'fold'), mood='sad', bob=False, seed=2)
        blue_throat(c, 540, 1150, 1.15, 1.0, T, seated=True)
        heat_waves(c, 540, 1150, 560, 520, T, int(220*hk))
        hy = head_y(1150, 1.15, True)
        for i in range(3):
            ph = (T*0.9 + i/3) % 1
            sweat_drop(c, 540 + (i - 1)*95, hy - 40 + ph*80, 1.0)
        c.restore()
        kchip('TEZ JALAN', 540, 330, '#d24b2a', ease(u/0.2))
        tt = wt('heat', 'tapne')
        if u > tt: kchip('SHAREER TAPNE LAGA', 540, 450, '#c0392b', after(u, tt))
    elif name == 'cooling':
        kailash_bg(c, T, 'gold')
        tj = wt('cooling', 'jal'); tg = wt('cooling', 'Ganga')
        heat = 1 - after(u, tj, 1.5)
        c.save(); cam(c, lerp(1.0, 1.05, u/d), 540, 900)
        warm_glow(c, 540, 900, 460, '#ff7a1a', 120*heat)
        warm_glow(c, 540, 860, 420, '#bfe8ff', 150*(1 - heat))
        soft_shadow(c, 540, 1150, 160, 24)
        god(c, SHIVA, 540, 1150, 1.05, T, seated=True, arms=('fold', 'fold'), mood='sad' if heat > 0.5 else 'happy', bob=False, seed=2)
        blue_throat(c, 540, 1150, 1.05, 1.0, T, seated=True)
        hy = head_y(1150, 1.05, True)
        if heat > 0.05: heat_waves(c, 540, 1150, 520, 480, T, int(200*heat))
        for i, (P, x, tilt, sd) in enumerate(((DEVA, 170, 55, 1), (DEVA2, 910, -55, -1))):
            soft_shadow(c, x, 1180, 70, 12)
            person(c, P, x, 1180, 0.8, T, arms=('up', 'up'), mood='happy', look=0.8*sd, flip=sd < 0, seed=i)
            kx = x + sd*55; ky = 1180 - 370
            kalash(c, kx, ky, 0.75, tilt)
            if u > tj - 0.3:
                lip = (kx + sd*55, ky - 35)
                stream(c, lip, (540 - sd*45, hy - 60), T, k=after(u, tj - 0.3, 0.4), sag=90)
        if u > tj: steam(c, 540, hy - 60, T, int(200*(1 - after(u, tj + 1.5, 1.0))), n=5)
        ganga_stream(c, 560, hy - 110, T, k=after(u, tg - 0.2, 0.8))
        c.restore()
        kchip('MANYATA HAI', 540, 330, '#6b3fa0', ease(u/0.2))
        if u > tj: kchip('THANDA JAL', 540, 450, '#1f6fe5', after(u, tj))
        if u > tg: kchip('GANGA KI DHAARA', 540, 570, '#2e8bb8', after(u, tg))
    elif name == 'today':
        td = wt('today', 'doodh')
        c.save(); cam(c, lerp(1.0, 1.06, u/d), 540, 900)
        lingam_offering(c, T, u, milk=u > td, pour_k=1.0)
        c.restore()
        kchip('AAJ BHI', 540, 330, '#6b3fa0', ease(u/0.2))
        if u > td: kchip('JAL + DOODH', 540, 450, '#1f6fe5', after(u, td))
        ts = wt('today', 'sheetalta')
        if u > ts: kchip('SHEETALTA', 540, 570, '#2e8bb8', after(u, ts))
    elif name in ('sawan', 'cta'):
        ta = wt('sawan', 'manthan') if name == 'sawan' else -99
        night_temple(c, T, u if name == 'sawan' else 99, ta, name)
        if name == 'sawan':
            kchip('SAWAN', 540, 330, '#2e8b6e', ease(u/0.2))
            tj = wt('sawan', 'abhishek')
            if u > tj: kchip('JAL ABHISHEK', 540, 450, '#1f6fe5', after(u, tj))
        else:
            tint(c, '#1b1030', 120)
            cta_cards(c, u, ease(u/0.35))
    elif name == 'thanks':
        c.save(); cam(c, lerp(1.0, 1.1, u/d), 540, 900)
        lingam_offering(c, T, u, pour_k=1.0, warm=True)
        c.restore()
        kchip('AGLI BAAR...', 540, 330, '#3a2418', ease(u/0.2))
        tt = wt('thanks', 'dhanyavaad')
        if u > tt:
            kchip('DHANYAVAAD', 540, 450, '#c0392b', after(u, tt))
            for i in range(6): sparkle(c, 520 + math.cos(i + T)*260, 800 + math.sin(i*1.3 + T)*180, 14, '#fff6c4', 220)

def E16mix(a, b, k):
    ca, cb = [int(a[i:i+2], 16) for i in (1, 3, 5)], [int(b[i:i+2], 16) for i in (1, 3, 5)]
    return '#%02x%02x%02x' % tuple(int(lerp(x, y, k)) for x, y in zip(ca, cb))
