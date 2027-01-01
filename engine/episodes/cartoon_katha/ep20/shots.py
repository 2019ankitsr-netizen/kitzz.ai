from engine import *
import engine as E
import os, importlib.util as _iu

_HERE = E.HERE
def _load(ep):
    sp = _iu.spec_from_file_location('shots_' + ep, os.path.join(_HERE, ep, 'shots.py')); m = _iu.module_from_spec(sp); sp.loader.exec_module(m); return m
E7 = _load('ep07'); E11 = _load('ep11'); E12 = _load('ep12'); E14 = _load('ep14'); E17 = _load('ep17'); E18 = _load('ep18')
shani, crow, oil_pot, oil_stream, SHANI = E7.shani, E7.crow, E7.oil_pot, E7.oil_stream, E7.SHANI
glow, water = E11.glow, E11.water
big_num = E12.big_num
red_x = E14.red_x
moon, tree = E17.moon, E17.tree
BHAKT_M, BHAKT_F = E17.BHAKT_M, E17.BHAKT_F
steam = E18.steam

HL = ['GAON', 'DARWAAZE', 'DARWAAZA', 'TAALA', 'KYUN', 'MANYATA', 'RAKHWAALI', 'SHANI', 'DEV', 'SHINGNAPUR', 'MAHARASHTRA',
      'BAADH', 'NADI', 'KAALI', 'SHILA', 'CHARWAAHE', 'DANDE', 'CHHUA', 'LAAL', 'DHAAR', 'PATTHAR', 'RAAT', 'DIYE', 'SAPNE',
      'POOJA', 'SHANIVAAR', 'TEL', 'MANDIR', 'CHHAT', 'AASMAAN', 'DARWAAZON', 'RAKSHA', 'KHULE', 'BHAROSA', 'DOST', 'BHEJO',
      'TEEN', 'FOLLOW']
WIDE = {}
NUDGE = None
CTA_TITLE = 'DARWAAZE KYUN NAHI?'
CTA_BUTTONS = [('BHEJO TAALA-CHECKER DOST KO', '#e0337a', 820, 'plane'), ('FOLLOW KARO', '#1f6fe5', 990, 'plus')]

SHEP = dict(skin='#c98a5e', cloth='#f3efe4', sash='#c0392b', legs='#f3efe4')          # lead shepherd (white kurta, red gamchha)
SHEP2 = dict(skin='#b9794f', cloth='#e9dcc0', sash='#2e8b6e', legs='#e9dcc0')
SHEP3 = dict(skin='#d99a6c', cloth='#f08a24', legs='#f3efe4')
TURBAN = ['#f08a24', '#f6c431', '#d7263d']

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
def head_xy(x, y, sc, seated=False): return x, y - ((40 if seated else 45) + 105 + 64)*sc

# ---------------- characters ----------------
def pheta(c, hx, hy, sc, col):
    """Maharashtrian pheta (turban) with a short tail"""
    r = 76*sc
    p = skia.Path(); p.moveTo(hx - r*1.02, hy - r*0.35); p.cubicTo(hx - r*1.1, hy - r*1.45, hx + r*1.1, hy - r*1.45, hx + r*1.02, hy - r*0.35)
    p.quadTo(hx, hy - r*0.62, hx - r*1.02, hy - r*0.35); p.close(); shape(c, p, col, outline=5*sc)
    for i in range(3):
        q = skia.Path(); q.moveTo(hx - r*0.9, hy - r*(0.55 + i*0.22)); q.quadTo(hx, hy - r*(0.85 + i*0.2), hx + r*0.9, hy - r*(0.55 + i*0.22))
        c.drawPath(q, strokep(darker(col, 0.75), 4*sc))
    t = skia.Path(); t.moveTo(hx + r*0.8, hy - r*0.7); t.quadTo(hx + r*1.5, hy - r*0.5, hx + r*1.35, hy + r*0.3)
    t.lineTo(hx + r*1.1, hy + r*0.2); t.quadTo(hx + r*1.2, hy - r*0.3, hx + r*0.75, hy - r*0.45); t.close(); shape(c, t, col, outline=4*sc)

def shepherd(c, P, x, y, sc, T, turban='#f08a24', stick=True, spk=None, flip=False, **kw):
    if spk: kw.setdefault('talk', talk(spk, T))
    soft_shadow(c, x, y + 4*sc, 95*sc, 16*sc, a=100)
    hands = person(c, P, x, y, sc, T, flip=flip, **kw)
    seated = kw.get('seated', False)
    hx, hy = head_xy(x, y, sc, seated)
    hy += (math.sin(T*2.2 + kw.get('seed', 0))*3*sc) if kw.get('bob', True) else 0
    pheta(c, hx, hy, sc, turban)
    c.drawLine(hx - 26*sc, hy + 30*sc, hx - 4*sc, hy + 26*sc, strokep(INK, 5*sc)); c.drawLine(hx + 4*sc, hy + 26*sc, hx + 26*sc, hy + 30*sc, strokep(INK, 5*sc))
    if stick and 'R' in hands:
        sx, sy = hands['R']
        c.drawLine(sx, sy - 120*sc, sx + 8*sc, sy + 150*sc, strokep(INK, 14*sc)); c.drawLine(sx, sy - 120*sc, sx + 8*sc, sy + 150*sc, strokep('#8a5a2a', 8*sc))
    return hands

def shani_dev(c, x, y, sc, T, aura=1.0, **kw):
    hx, hy = head_xy(x, y, sc)
    if aura > 0:
        warm_glow(c, hx, hy + 120*sc, 420*sc, '#6f86ff', 120*aura)
        glow(c, hx, hy, 170*sc, '#c9d4ff', 150*aura)
    soft_shadow(c, x, y + 4*sc, 120*sc, 20*sc, a=110)
    kw.setdefault('talk', talk('SHANI', T)); kw.setdefault('mood', 'normal')
    return shani(c, x, y, sc, T, **kw)

def sheep(c, x, y, s, T, flip=False, seed=0):
    c.save(); c.translate(x, y + math.sin(T*3 + seed)*2*s); c.scale(-s if flip else s, s)
    soft_shadow(c, 0, 4, 70, 12, a=90)
    for lx in (-34, -12, 16, 36): c.drawLine(lx, -20, lx, 2, strokep(INK, 10)); c.drawLine(lx, -20, lx, 2, strokep('#4a3a30', 5))
    for dx, dy, r in ((-36, -46, 30), (-8, -56, 34), (22, -50, 32), (40, -40, 24), (0, -34, 30), (-30, -30, 24)):
        shape(c, circle(dx, dy, r), '#f4efe6', outline=4, shade=False)
    shape(c, oval(68, -58, 22, 18), '#4a3a30', outline=4, shade=False)
    c.drawPath(oval(58, -74, 12, 6), fillp(Color=C('#4a3a30')))
    c.drawCircle(76, -62, 4, fillp(Color=C('#ffffff'))); c.drawCircle(77, -62, 2, fillp(Color=C('#111111')))
    c.restore()

# ---------------- props / places ----------------
def house(c, x, y, s, T, door_k=0.0, lit=0.0, wall='#f1dcb0', roof='#b8552e', seed=0):
    """Maharashtra village house: lime wall, clay-tile roof, open door frame (no door); door_k draws a wooden door leaf"""
    c.save(); c.translate(x, y); c.scale(s, s)
    soft_shadow(c, 10, 4, 200, 20, a=70)
    shape(c, rrect(-170, -250, 170, 0, 6), wall, outline=6)
    c.drawRect(skia.Rect(-170, -40, 170, 0), fillp(Color=C('#c98f5a')))
    c.drawLine(-170, -40, 170, -40, strokep(INK, 4))
    shape(c, poly([(-205, -235), (0, -350), (205, -235)]), roof, outline=6)
    for i in range(7): c.drawLine(-180 + i*60, -250, -20 + i*7, -335, strokep(darker(roof, 0.75), 4))
    # empty door frame
    c.drawPath(rrect(-55, -175, 55, -2, 6), fillp(Color=C('#2a1a12')))
    if lit > 0:
        g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -175), skia.Point(0, 0)], [C('#ffe6a0', int(230*lit)), C('#ff9f3a', int(200*lit))]))
        c.drawPath(rrect(-50, -170, 50, -2, 6), g)
    if door_k > 0:
        d = rrect(-50, -170, 50, -2, 4); c.drawPath(d, fillp(Color=C('#8a5530', int(255*door_k))))
        for k in range(3): c.drawLine(-50, -140 + k*50, 50, -140 + k*50, strokep('#5e361c', 5, int(255*door_k)))
        c.drawCircle(32, -86, 7, fillp(Color=C('#d9a441', int(255*door_k))))
    c.drawPath(rrect(-55, -175, 55, -2, 6), strokep('#6a3e22', 12))
    c.drawPath(rrect(-55, -175, 55, -2, 6), strokep(INK, 4))
    # window
    c.drawPath(rrect(95, -180, 145, -120, 4), fillp(Color=C('#2a1a12') if lit <= 0 else C('#ffd98a', int(120 + 120*lit))))
    c.drawPath(rrect(95, -180, 145, -120, 4), strokep(INK, 5))
    for k in range(3): c.drawLine(104 + k*16, -180, 104 + k*16, -120, strokep('#6a3e22', 4))
    # tulsi/rangoli dots at the threshold
    for k in range(5): c.drawCircle(-48 + k*24, 8, 5, fillp(Color=C(['#d7263d', '#f6c431', '#ffffff', '#2e8b6e', '#f28c28'][k])))
    c.restore()
    if lit > 0:
        warm_glow(c, x, y - 90*s, 170*s, '#ffb347', 110*lit)

def street(c, T, lit=0.0, doors=0.0, night=False, xs=(150, 540, 930), y=1000, s=0.95):
    for i, x in enumerate(xs):
        house(c, x, y, s, T, door_k=doors, lit=lit, wall=['#f1dcb0', '#e9c48f', '#f4e6c8'][i % 3], roof=['#b8552e', '#a9482a', '#c0603a'][i % 3], seed=i)

def village_bg(c, T, mood='day', hy=1000):
    if mood == 'day': sky(c, '#8ec9f0', '#ffe8c4'); sun(c, 860, 380, 80, '#fff4c8')
    elif mood == 'dusk': sky(c, '#3b2f6b', '#f0907a'); sun(c, 760, 760, 110, '#ffb46b')
    else: sky(c, '#0d1030', '#2b1f4a'); stars(c, T, 80); moon(c, 860, 340, 48)
    for x, yy, sc_ in ((180, 300, 0.9), (780, 250, 0.7)):
        if mood == 'day': cloud(c, ((x + T*10) % 1400) - 160, yy, sc_, 220)
    nf = mood != 'day'
    mountain(c, 200, hy - 120, 700, 260, '#b7a98f' if not nf else '#3a3a6a', '#9c8f78' if not nf else '#2a2a55', snow=False)
    mountain(c, 880, hy - 120, 720, 300, '#b7a98f' if not nf else '#3a3a6a', '#9c8f78' if not nf else '#2a2a55', snow=False)
    ground(c, hy - 120, near='#c9a36a' if mood == 'day' else ('#7a6040' if mood == 'dusk' else '#3a3048'),
           far='#d8b77e' if mood == 'day' else ('#8a7050' if mood == 'dusk' else '#4a3e58'), flowers=False)

def black_slab(c, x, y, s, T, glowk=0.0, oiled=0.0, ang=0.0):
    """the swayambhu black stone slab (plain, no face)"""
    if glowk > 0: warm_glow(c, x, y - 180*s, 380*s, '#8fa0ff', 150*glowk)
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    soft_shadow(c, 0, 0, 110, 18, a=120)
    p = skia.Path(); p.moveTo(-82, 0); p.lineTo(-88, -250); p.lineTo(-70, -300); p.quadTo(-20, -322, 30, -312); p.lineTo(78, -290); p.lineTo(90, -200); p.lineTo(84, 0); p.close()
    shape(c, p, '#25262e', outline=6)
    c.save(); c.clipPath(p, doAntiAlias=True)
    g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeLinear([skia.Point(-60, 0), skia.Point(40, 0)], [C('#ffffff', 0), C('#ffffff', int(40 + 90*oiled)), C('#ffffff', 0)]))
    c.drawRect(skia.Rect(-90, -340, 90, 0), g)
    if oiled > 0:
        for k in range(5):
            dx = -50 + k*25; c.drawLine(dx, -300 + k*8, dx + 4, -40, strokep('#ffd23f', 5, int(90*oiled)))
    c.restore()
    c.restore()

def chauthara(c, x, y, s, T, oiled=0.0, glowk=0.0):
    """open-air raised platform with the black shila: no roof, no walls"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(3):
        w = 420 - k*80; shape(c, rrect(-w, -60 - k*60, w, -k*60, 8), ['#d9d2c4', '#e8e2d4', '#f4efe4'][k], outline=5, sdx=0, sdy=-6)
    for i in range(7): c.drawLine(-260 + i*86, -180, -260 + i*86, -120, strokep('#c9c0ae', 3))
    c.restore()
    black_slab(c, x, y - 180*s, s*0.95, T, glowk=glowk, oiled=oiled)

def lock_icon(c, x, y, s, a=255):
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.addArc(skia.Rect(-38, -90, 38, -14), 180, 180); c.drawPath(p, strokep(INK, 22, a)); c.drawPath(p, strokep('#b9bcc6', 12, a))
    r = rrect(-60, -50, 60, 50, 14); c.drawPath(r, fillp(Color=C('#f2b731', a))); c.drawPath(r, strokep(INK, 7, a))
    c.drawCircle(0, -6, 12, fillp(Color=C(INK, a))); c.drawRect(skia.Rect(-5, -4, 5, 26), fillp(Color=C(INK, a)))
    c.restore()

def bubble(c, x, y, k, w=260, h=190, tail=(-150, 190)):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k)
    for f, r in ((0.5, 14), (0.75, 22)): c.drawCircle(tail[0]*f, tail[1]*f + h*0.3, r, fillp(Color=C('#ffffff'))); c.drawCircle(tail[0]*f, tail[1]*f + h*0.3, r, strokep(INK, 4))
    shape(c, oval(0, 0, w, h), '#f4f1ff', outline=6, shade=False)
    c.restore()

def mini_temple(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    shape(c, rrect(-90, -120, 90, 0, 4), '#f0d9a6', outline=5)
    shape(c, poly([(-110, -120), (0, -300), (110, -120)]), '#e0a84a', outline=5)
    c.drawPath(poly([(0, -300), (0, -350), (36, -336), (0, -322)]), fillp(Color=C('#f08a24'))); c.drawLine(0, -300, 0, -352, strokep(INK, 4))
    c.drawPath(rrect(-30, -80, 30, 0, 28), fillp(Color=C('#3a2418')))
    c.restore()

def charpai(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    for lx in (-200, 200): c.drawLine(lx, -60, lx, 0, strokep(INK, 16)); c.drawLine(lx, -60, lx, 0, strokep('#8a5a2a', 9))
    shape(c, rrect(-220, -80, 220, -56, 8), '#a86a35', outline=5, shade=False)
    for i in range(12): c.drawLine(-200 + i*36, -78, -180 + i*36, -58, strokep('#e9d8a8', 4))
    c.restore()

def rain(c, T, a=200, n=60):
    for i in range(n):
        x = (i*97 + T*300) % 1200 - 60; y = (i*173 + T*1500) % 2000 - 80
        c.drawLine(x, y, x - 14, y + 44, strokep('#cfe6ff', 4, a))

def oil_scene(c, T, u, t_on, oiled=1.0, devotees=True, dusk=True, HY=1010):
    """Saturday evening at the open-air shila: dusk sky, diyas lighting one by one, oil abhishek, warm glow, soft shadows"""
    village_bg(c, T, 'dusk' if dusk else 'day', hy=HY + 120)
    warm_glow(c, 540, 820, 520, '#ffb347', 70)
    chauthara(c, 540, HY, 0.95, T, oiled=oiled, glowk=0.6)
    pts = [(540 + dx, HY - 150) for dx in (-330, -250, 250, 330)] + [(540 + dx, HY - 90) for dx in (-390, -300, 300, 390)] + [(540 + dx, HY - 30) for dx in (-420, -330, 330, 420)]
    pts.sort(key=lambda p: abs(p[0] - 540))
    lamp_row(c, pts, u, T, t_on=t_on, gap=0.22, s=0.55)
    if devotees:
        h = person(c, BHAKT_M, 250, 1250, 0.8, T, mood='happy', arms=('hold', 'hold'), look=0.8, seed=1)
        soft_shadow(c, 250, 1254, 80, 14)
        oil_pot(c, 330, 900, 0.7, tilt=-60)
        oil_stream(c, 380, 880, 470, 760, T, a=int(255*min(1, oiled)))
        soft_shadow(c, 860, 1254, 80, 14)
        person(c, BHAKT_F, 860, 1250, 0.8, T, mood='happy', arms=('fold', 'fold'), look=-0.8, seed=2)

# ---------------- shots ----------------
def shot(c, name, u, d, T, l):
    _NOW[0] = T
    if name == 'hook':
        village_bg(c, T, 'day')
        c.save(); cam(c, lerp(1.25, 1.02, ease(u/1.2)), 540, 900)
        street(c, T, y=1060, s=1.0)
        c.restore()
        td = wt('hook', 'darwaaze')
        if u > td: kchip('DARWAAZE HI NAHI!', 540, 400, '#d7263d', after(u, td))
        tt = wt('hook', 'taala')
        if u > tt:
            k = after(u, tt, 0.25); lock_icon(c, 820, 680, 1.2*k); red_x(c, 820, 680, 90, after(u, tt + 0.2))
            kchip('NA TAALA', 540, 520, '#6b3fa0', k)
        tq = wt('hook', 'aakhir')
        if u > tq: qmark(c, 250, 720, 2.4*after(u, tq, 0.18), skia.Font(LILITA, 110))
    elif name == 'twist':
        village_bg(c, T, 'dusk')
        ks = 0.35*after(u, 0.1, 0.8) + 0.65*after(u, wt('twist', 'Shani'), 0.6)
        c.save(); cam(c, lerp(1.0, 1.06, u/d), 540, 900)
        if ks > 0:
            c.save(); c.translate(540, 1180); c.scale(0.9 + 0.1*ks, 0.9 + 0.1*ks); c.translate(-540, -1180)
            shani_dev(c, 540, 1180, 1.75, T, aura=ks, talk=0, arms=('bless', 'down'), mood='happy')
            c.restore()
        street(c, T, xs=(120, 960), y=1250, s=0.8)
        c.restore()
        tr = wt('twist', 'rakhwaali')
        if u > tr: kchip('RAKHWAALI?', 540, 400, '#6b3fa0', after(u, tr))
        if u > wt('twist', 'Shani'): kchip('KHUD SHANI DEV!', 540, 520, '#1f3fa5', after(u, wt('twist', 'Shani')))
    elif name == 'village':
        village_bg(c, T, 'day')
        c.save(); cam(c, lerp(1.0, 1.1, u/d), 540, 900)
        street(c, T, xs=(120, 380, 700, 960), y=1000, s=0.6)
        # signboard
        shape(c, rrect(290, 560, 790, 700, 16), '#f6c431', outline=7)
        for px in (360, 720): c.drawLine(px, 700, px, 880, strokep(INK, 16)); c.drawLine(px, 700, px, 880, strokep('#8a5a2a', 9))
        f = skia.Font(LILITA, 64); s = 'SHANI SHINGNAPUR'; w = f.measureText(s)
        if w > 460: f = skia.Font(LILITA, 64*460/w); w = f.measureText(s)
        c.drawString(s, 540 - w/2, 650, f, fillp(Color=C(INK)))
        for i, x in enumerate((220, 860)): sheep(c, x + 20*math.sin(T + i), 1170, 0.9, T, flip=i == 1, seed=i)
        c.restore()
        tm = wt('village', 'Maharashtra')
        if u > tm: kchip('MAHARASHTRA', 540, 400, '#f08a24', after(u, tm))
        tk = wt('village', 'kaise')
        if u > tk: qmark(c, 880, 470, 2.0*after(u, tk, 0.18), skia.Font(LILITA, 110))
    elif name in ('flood', 'shepherds', 'redstream'):
        WL = 1060
        stormy = name == 'flood'
        tb = wt('flood', 'baadh') if stormy else 0
        def above(cc):
            if stormy:
                sky(cc, '#2a3548', '#5a6a7a')
                for i in range(4): cloud(cc, ((i*300 + T*30) % 1400) - 160, 260 + (i % 2)*80, 1.2, 200)
            else:
                sky(cc, '#8ec9f0', '#ffe8c4'); sun(cc, 860, 380, 80, '#fff4c8')
            mountain(cc, 180, WL - 40, 640, 260, '#8a8aa8' if stormy else '#b7a98f', '#6a6a88' if stormy else '#9c8f78', snow=False)
            mountain(cc, 900, WL - 40, 700, 300, '#8a8aa8' if stormy else '#b7a98f', '#6a6a88' if stormy else '#9c8f78', snow=False)
            shape(cc, poly([(-40, WL - 60), (1120, WL - 60), (1120, WL + 2), (-40, WL + 2)]), '#7a8a4a' if not stormy else '#4a5a3a', outline=5, shade=False)
            tree(cc, 90, WL - 50, 0.8); tree(cc, 1000, WL - 50, 0.7)
        above(c)
        lvl = WL + (lerp(120, -20, after(u, tb, 1.5)) if stormy else 0)
        g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeLinear([skia.Point(0, WL), skia.Point(0, 1920)], [C('#4a6a8a' if stormy else '#3f78a8'), C('#1a2f4a')]))
        c.drawRect(skia.Rect(0, WL, 1080, 1920), g)
        reflect(c, above, WL, T, depth=460, alpha=110 if stormy else 170, amp=12 if stormy else 7)
        if stormy:
            water(c, lvl + 60, T, top='#5a7a95', bot='#2a3f5a', a=170)
            rain(c, T)
            ts = wt('flood', 'kaali')
            f = ease(min(1, max(0, (u - ts + 0.8)/1.6)))
            sx = lerp(-160, 700, f); bobk = (1 - f)
            black_slab(c, sx, WL + 70 + 14*math.sin(T*3)*bobk, 0.8, T, ang=lerp(-30, 0, f) + 6*math.sin(T*2)*bobk)
            if u > tb: kchip('BHAARI BAADH', 540, 400, '#1f6fe5', after(u, tb))
            if u > ts: kchip('KAALI SHILA', 540, 520, '#25262e', after(u, ts))
        else:
            black_slab(c, 700, WL + 70, 0.8 if name == 'shepherds' else 1.15, T, glowk=0.3 if name == 'redstream' else 0)
            if name == 'shepherds':
                f = ease(min(1, u/2.0)); walk = u < 2.0
                for i, (P, tb_) in enumerate(((SHEP, TURBAN[0]), (SHEP2, TURBAN[1]), (SHEP3, TURBAN[2]))):
                    sx = lerp(-250 - i*140, 470 - i*170, f)
                    shepherd(c, P, sx, 1235 - (i % 2)*20, 0.78, T*(2.2 if walk else 1), turban=tb_, arms=('down', 'hold'), look=0.6, seed=i)
                for i in range(3): sheep(c, lerp(-400 - i*120, 120 + i*90, f), 1285 + (i % 2)*30, 0.75, T*(2.4 if walk else 1), seed=i + 3)
                tc = wt('shepherds', 'chhua')
                if u > tc - 0.4:
                    k = after(u, tc - 0.4, 0.4)
                    c.drawLine(560, 1060, lerp(560, 650, k), lerp(1060, 940, k), strokep(INK, 14)); c.drawLine(560, 1060, lerp(560, 650, k), lerp(1060, 940, k), strokep('#8a5a2a', 8))
                if u > tc: kchip('DANDE SE CHHUA', 540, 400, '#8a5a2a', after(u, tc))
                tch = wt('shepherds', 'charwaahe')
                if u > tch and u < tc: kchip('CHARWAAHE', 540, 400, '#f08a24', after(u, tch))
            else:
                k = ease(min(1, u/1.6))
                # stylised red trickle (no gore): a thin bright ribbon with sparkles
                p = skia.Path(); p.moveTo(690, 860); p.cubicTo(700, 900, 680, 950, 690, lerp(860, 1130, k))
                c.drawPath(p, strokep(INK, 16)); c.drawPath(p, strokep('#e0303a', 9))
                for i in range(6): sparkle(c, 700 + math.cos(T*2 + i)*140, 850 + math.sin(T*1.6 + i*1.3)*160, 12, '#ffe0e0', int(200*k))
                for i, (x, P, tb_) in enumerate(((220, SHEP, TURBAN[0]), (400, SHEP2, TURBAN[1]))):
                    shepherd(c, P, x, 1240, 0.78, T, turban=tb_, mood='shock', arms=('up', 'up') if i == 0 else ('out', 'out'), look=0.8, seed=i, stick=False)
                tl = wt('redstream', 'laal')
                if u > tl: kchip('LAAL DHAAR!', 540, 400, '#d7263d', after(u, tl))
    elif name == 'shock':
        sky(c, '#8ec9f0', '#ffe8c4')
        shape(c, rrect(-40, 1060, 1120, 1920, 0), '#7a8a4a', outline=0, shade=False)
        rays(c, 800, 900, T, '#ffffff', 40)
        c.save(); cam(c, lerp(1.2, 1.3, u/d), 540, 900)
        black_slab(c, 850, 1150, 1.0, T, glowk=0.6)
        shepherd(c, SHEP, 430, 1200, 1.05, T, turban=TURBAN[0], spk='SHEP', mood='shock', arms=('up', 'point'), look=0.7, stick=False)
        c.restore()
        ta = wt('shock', 'aam')
        if u > ta: kchip('AAM PATTHAR NAHI!', 540, 400, '#d7263d', after(u, ta))
    elif name == 'dream':
        village_bg(c, T, 'night', hy=1120)
        tdy = wt('dream', 'diye')
        pts = [(150, 1000), (540, 1000), (930, 1000)]
        kl = [after(u, tdy + i*0.35, 0.35) for i in range(3)]
        for i, x in enumerate((150, 540, 930)):
            house(c, x, 1000, 0.95, T, lit=kl[i], wall=['#f1dcb0', '#e9c48f', '#f4e6c8'][i], roof=['#b8552e', '#a9482a', '#c0603a'][i])
        lamp_row(c, [(x + dx, 1030) for x in (150, 540, 930) for dx in (-120, 120)], u, T, t_on=tdy, gap=0.18, s=0.5)
        tint(c, '#0b0c2a', 60)
        ts = wt('dream', 'Shani'); tsp = wt('dream', 'sapne')
        charpai(c, 330, 1170, 0.9)
        soft_shadow(c, 330, 1170, 200, 20, a=90)
        shepherd(c, SHEP, 330, 1110, 0.62, T, turban=TURBAN[0], seated=True, mood='sleep' if False else 'happy', arms=('fold', 'fold'), stick=False, bob=False)
        for i in range(3):
            ph = (T*0.6 + i/3) % 1
            f = skia.Font(LILITA, 40 + 20*ph); c.drawString('z', 400 + ph*80 + i*10, 860 - ph*120, f, fillp(Color=C('#ffffff', int(230*(1 - ph)))))
        kb = after(u, tsp - 0.3, 0.5)
        bubble(c, 700, 600, kb, w=300, h=230, tail=(-300, 320))
        if kb > 0.5:
            c.save(); c.translate(700, 600); c.scale(kb, kb)
            glow(c, 0, 0, 220, '#8fa0ff', 120)
            shani_dev(c, 0, 190, 0.62, T, aura=0, talk=0, crowon=False, mood='happy', arms=('bless', 'down'))
            c.restore()
        if u > tdy: kchip('DIYE JALE', 540, 400, '#f08a24', after(u, tdy))
        if u > tsp: kchip('SAPNE MEIN SHANI DEV', 540, 520 if u > tdy else 400, '#1f3fa5', after(u, tsp))
    elif name in ('shani_says', 'sky_roof', 'promise'):
        sky(c, '#0b0f2e', '#2a2a6a'); stars(c, T, 100)
        if name == 'sky_roof':
            ka = after(u, wt('sky_roof', 'aasmaan'), 0.8)
            rays(c, 540, 300, T, '#c9d4ff', int(70*ka))
            for i in range(14): sparkle(c, 540 + math.cos(T*0.5 + i*0.45)*480, 380 + math.sin(T*0.7 + i)*200, 10 + 4*math.sin(T*4 + i), '#e6ecff', int(220*ka))
        shape(c, rrect(-40, 1180, 1120, 1920, 0), '#2a2440', outline=0, shade=False)
        c.save(); cam(c, lerp(1.0, 1.06, u/d), 540, 900)
        if name == 'promise':
            kd = 1 - after(u, wt('promise', 'darwaazon') + 0.3, 1.0)
            kr = after(u, wt('promise', 'raksha'), 0.8)
            shani_dev(c, 540, 1100, 1.35, T, arms=('bless', 'down'), mood='happy')
            for i, x in enumerate((170, 910)):
                house(c, x, 1320, 0.75, T, door_k=kd, lit=0.8, wall=['#f1dcb0', '#f4e6c8'][i])
            if kr > 0:
                p = skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeRadial(skia.Point(540, 1320), 700, [C('#8fa0ff', 0), C('#8fa0ff', int(40*kr)), C('#c9d4ff', int(130*kr))], [0.0, 0.8, 1.0]))
                c.drawCircle(540, 1320, 700*kr, p)
        else:
            shani_dev(c, 420, 1240, 1.3, T, arms=('bless', 'point') if name == 'shani_says' else ('up', 'down'), mood='happy', look=0.5)
            black_slab(c, 860, 1250, 0.9, T, glowk=0.8, oiled=after(u, wt('shani_says', 'tel'), 0.6) if name == 'shani_says' else 1.0)
        c.restore()
        if name == 'shani_says':
            tp = wt('shani_says', 'pooja'); tt = wt('shani_says', 'tel')
            if u > tp: kchip('ROZ POOJA', 540, 400, '#f08a24', after(u, tp))
            if u > tt:
                kchip('SHANIVAAR = TEL', 540, 520, '#1f3fa5', after(u, tt))
                oil_pot(c, 900, 760, 0.7*after(u, tt, 0.3), tilt=-50)
                oil_stream(c, 950, 740, 880, 940, T, a=int(255*after(u, tt, 0.4)))
        elif name == 'sky_roof':
            tc = wt('sky_roof', 'chhat'); ta = wt('sky_roof', 'aasmaan')
            k = after(u, 0.0, 0.3)
            c.save(); c.translate(780, 520); c.scale(0.55*k, 0.55*k); mini_temple(c, 0, 200, 1.0); c.restore()
            if u > tc: red_x(c, 780, 470, 110, after(u, tc))
            if u > tc and u < ta: kchip('CHHAT NAHI CHAHIYE', 540, 400, '#d7263d', after(u, tc))
            if u > ta: kchip('AASMAAN = MERI CHHAT', 540, 400, '#1f3fa5', after(u, ta))
        else:
            td = wt('promise', 'darwaazon'); tr = wt('promise', 'raksha')
            if u > td: kchip('DARWAAZE NAHI', 540, 400, '#8a5530', after(u, td))
            if u > tr: kchip('RAKSHA MAIN KAROONGA', 540, 520, '#1f3fa5', after(u, tr))
    elif name == 'offer':
        sky(c, '#0b0f2e', '#2a2a6a'); stars(c, T, 100)
        shape(c, rrect(-40, 1180, 1120, 1920, 0), '#2a2440', outline=0, shade=False)
        shani_dev(c, 800, 1180, 1.05, T, talk=0, mood='happy', look=-0.6, crowon=False)
        shepherd(c, SHEP, 300, 1260, 0.95, T, turban=TURBAN[0], spk='SHEP', mood='happy', arms=('fold', 'fold'), look=0.7, stick=False)
        kb = after(u, wt('offer', 'mandir') - 0.2, 0.4)
        bubble(c, 360, 560, kb, w=230, h=190, tail=(-40, 260))
        if kb > 0.5:
            c.save(); c.translate(360, 560); c.scale(kb*0.55, kb*0.55); mini_temple(c, 0, 180, 1.0); c.restore()
        tm = wt('offer', 'mandir')
        if u > tm: kchip('SUNDAR MANDIR!', 540, 400, '#f08a24', after(u, tm))
    elif name == 'today':
        sky(c, '#8ec9f0', '#ffe8c4'); sun(c, 860, 360, 80, '#fff4c8'); rays(c, 540, 420, T, '#ffffff', 40)
        for i, (x, y, s) in enumerate(((170, 300, 0.9), (800, 250, 0.7))): cloud(c, ((x + T*12) % 1400) - 160, y, s, 225)
        ground(c, 1010, near='#c9a36a', far='#d8b77e', flowers=False)
        c.save(); cam(c, lerp(1.15, 1.0, ease(u/2.5)), 540, 900)
        chauthara(c, 540, 1130, 1.0, T, oiled=1.0, glowk=0.3)
        c.restore()
        tk = wt('today', 'khule'); tb = wt('today', 'bina')
        if u < tk: kchip('MANYATA HAI', 540, 400, '#6b3fa0', after(u, 0.1))
        if u > tk: kchip('KHULE AASMAAN KE NEECHE', 540, 400, '#1f6fe5', after(u, tk))
        if u > tb: kchip('BINA CHHAT', 540, 520, '#d7263d', after(u, tb))
    elif name == 'doors_today':
        village_bg(c, T, 'day')
        c.save(); cam(c, lerp(1.0, 1.15, u/d), 540, 950)
        street(c, T, y=1060, s=1.0)
        c.restore()
        for i, x in enumerate((150, 540, 930)):
            tk = wt('doors_today', 'darwaaze') + i*0.25
            if u > tk: red_x(c, x, 780, 60, after(u, tk))
        tk = wt('doors_today', 'darwaaze')
        if u > tk: kchip('AAJ BHI DARWAAZE NAHI', 540, 400, '#8a5530', after(u, tk))
    elif name == 'evening':
        oil_scene(c, T, u, 0.2, oiled=1.0)
        tt = wt('evening', 'tel'); td = wt('evening', 'diye'); tb = wt('evening', 'bharosa')
        if u > tt and u < tb: kchip('TEL + DIYE', 540, 400, '#f08a24', after(u, tt))
        if u > tb: kchip('BHAROSA', 540, 400, '#1f3fa5', after(u, tb))
        if u > wt('evening', 'dekh'):
            crow(c, 900, 560, 0.9, T, flip=True)
    elif name == 'cta':
        c.save(); cam(c, 1.1, 540, 900)
        oil_scene(c, T, 10.0, 0.0, oiled=1.0, devotees=False)
        c.restore()
        tint(c, '#1b1030', 130)
        cta_cards(c, u, ease(u/0.35))
