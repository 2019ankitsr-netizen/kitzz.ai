from engine import *
import engine as E
import os, importlib.util as _iu, random as _rnd

_HERE = E.HERE
def _load(ep):
    sp = _iu.spec_from_file_location('shots_' + ep, os.path.join(_HERE, ep, 'shots.py')); m = _iu.module_from_spec(sp); sp.loader.exec_module(m); return m
E2 = _load('ep02'); E7 = _load('ep07'); E8 = _load('ep08')
hero, forest_bg, temple, palace_bg = E2.hero, E2.forest_bg, E2.temple, E8.palace_bg
KRISHNA, BHEEM = E2.KRISHNA, E2.BHEEM
headpos, diya, halo = E7.headpos, E7.diya, E8.halo

HL = ['CHAWAL', 'DAANA', 'DAS', 'HAZAAR', 'RISHIYON', 'KAISE', 'KHAALI', 'BARTAN', 'AKSHAYA', 'PATRA', 'SURYA', 'DRAUPADI',
      'DURYODHAN', 'CHAAL', 'DURVASA', 'SHRAAP', 'KRISHNA', 'BHOOKH', 'SAAG', 'PATTA', 'SANSAAR', 'SHAANT', 'DAKAAR',
      'LEELA', 'ANN', 'BHEJO', 'KHATAM', 'FOLLOW', 'SNAAN', 'BHOJAN', 'PANDAVON']
WIDE = {}
NUDGE = None
CTA_TITLE = 'EK DAANA, POORA PET'
CTA_BUTTONS = [('BHEJO USS DOST KO', '#e0337a', 820, 'plane'), ('FOLLOW KARO', '#1f6fe5', 990, 'plus')]

DRAUPADI = dict(skin='#d99a6c', cloth='#8a2a9a', sash='#f2b731', longhair=True, hair='#1d1414', bindi=True, earring=True, legs='#8a2a9a')
DURVASA = dict(skin='#e8b98a', cloth='#e07a1f', beard=True, mala=True, earring=False)
DURYO = dict(skin='#e0a070', cloth='#1f3a6b', sash='#f2b731', crown=True, hair='#1d1414', earring=True, legs='#1f3a6b')
YUDH = dict(skin='#e0a070', cloth='#f3efe4', sash='#f2b731', hair='#1d1414', earring=True, legs='#f3efe4')
ARJUN = dict(skin='#c98a5e', cloth='#2e6bb8', sash='#f2b731', hair='#1d1414', earring=True, headband=True, legs='#2e6bb8')
TWINS = [dict(skin='#d99a6c', cloth=c, hair='#1d1414', earring=True, legs=c) for c in ('#2e8b6e', '#c2563a')]
DISC = [dict(skin=s, cloth=cl, shikha=True, mala=True) for s, cl in [('#e8b98a', '#f08a24'), ('#d99a6c', '#f3efe4'), ('#c98a5e', '#f2b731'), ('#e0a070', '#e86a3a')]]

def kchip(text, x, y, col, k=1.0): E.OVER.append(lambda c: chip(c, text, x, y, col, k))

# ---------------- characters ----------------
def draupadi(c, x, y, sc, T, **kw):
    h = person(c, DRAUPADI, x, y, sc, T, **kw)
    hy = headpos(y, sc, T, kw.get('seed', 0), kw.get('bob', True), kw.get('seated', False))
    # flower in hair + small maang tikka
    c.save(); c.translate(x, hy); c.scale(-sc if kw.get('flip') else sc, sc)
    for i in range(5):
        a = i*2*math.pi/5; c.drawCircle(62 + math.cos(a)*12, -52 + math.sin(a)*12, 9, fillp(Color=C('#ffffff')))
    c.drawCircle(62, -52, 7, fillp(Color=C('#f2b731')))
    c.drawLine(0, -76, 0, -50, strokep('#f2b731', 4)); c.drawCircle(0, -48, 7, fillp(Color=C('#d7263d'))); c.drawCircle(0, -48, 7, strokep(INK, 2.5))
    c.restore()
    return h

def durvasa(c, x, y, sc, T, angry=True, **kw):
    hy = headpos(y, sc, T, kw.get('seed', 0), kw.get('bob', True), kw.get('seated', False))
    flip = kw.get('flip', False); s = -1 if flip else 1
    # big matted hair bun behind the head
    shape(c, oval(x, hy - 40*sc, 100*sc, 80*sc), '#8a8a8a', outline=5*sc)
    shape(c, oval(x, hy - 120*sc, 52*sc, 46*sc), '#9a9a9a', outline=5*sc)
    if 'mood' not in kw: kw['mood'] = 'determined' if angry else 'normal'
    h = person(c, DURVASA, x, y, sc, T, **kw)
    c.save(); c.translate(x, hy); c.scale(sc, sc)
    for i in range(3): c.drawLine(-30, -46 + i*8, 30, -46 + i*8, strokep('#f5f5f5', 4))
    c.drawCircle(0, -38, 5, fillp(Color=C('#d7263d')))
    if angry:   # angry steam puffs
        for sd in (-1, 1):
            ph = (T*1.5 + (sd + 1)*0.3) % 1
            c.drawCircle(sd*(95 + 30*ph), -90 - 60*ph, 14 + 10*ph, fillp(Color=C('#ffffff', int(200*(1 - ph)))))
    c.restore()
    # staff + kamandal
    if 'L' in h:
        lx, ly = h['L']
        c.drawLine(lx, ly - 160*sc, lx, ly + 200*sc, strokep(INK, 16*sc)); c.drawLine(lx, ly - 160*sc, lx, ly + 200*sc, strokep('#9a5b2e', 9*sc))
    if 'R' in h:
        rx, ry = h['R']
        shape(c, oval(rx, ry + 40*sc, 34*sc, 30*sc), '#b8892a', outline=4*sc)
        c.drawPath(skia.Path().addArc(skia.Rect(rx - 26*sc, ry - 10*sc, rx + 26*sc, ry + 40*sc), 180, 180), strokep(INK, 5*sc))
    return h

def disciple(c, x, y, sc, T, i=0, **kw):
    return person(c, DISC[i % len(DISC)], x, y, sc, T, seed=i, **kw)

def krishna(c, x, y, sc, T, **kw):
    return hero(c, KRISHNA, x, y, sc, T, **kw)

def duryo(c, x, y, sc, T, **kw):
    h = person(c, DURYO, x, y, sc, T, **kw)
    hy = headpos(y, sc, T, kw.get('seed', 0), kw.get('bob', True), kw.get('seated', False))
    c.save(); c.translate(x, hy); c.scale(sc, sc)
    for sd in (-1, 1):   # curly moustache
        p = skia.Path(); p.moveTo(0, 30); p.quadTo(sd*30, 18, sd*50, 34); p.quadTo(sd*56, 22, sd*44, 20); p.quadTo(sd*28, 26, 0, 34)
        c.drawPath(p, fillp(Color=C('#1d1414'))); c.drawPath(p, strokep(INK, 2))
    c.restore()
    return h

# ---------------- props ----------------
def rice(c, x, y, L, ang=-15, a=255):
    c.save(); c.translate(x, y); c.rotate(ang)
    p = skia.Path(); p.moveTo(-L, 0); p.cubicTo(-L*0.6, -L*0.48, L*0.6, -L*0.48, L, 0); p.cubicTo(L*0.6, L*0.48, -L*0.6, L*0.48, -L, 0); p.close()
    c.drawPath(p, fillp(Color=C('#fffdf4', a))); c.drawPath(p, strokep(INK, max(2.5, L*0.09), a))
    c.drawLine(-L*0.45, -L*0.12, L*0.2, -L*0.2, strokep('#ffffff', max(2, L*0.08), a)); c.drawLine(-L*0.5, L*0.1, L*0.5, L*0.08, strokep('#e6dcc0', max(1.5, L*0.05), a))
    c.restore()

def patra(c, x, y, s, T, fill=1.0, glow=0.0, grain=False, grain_glow=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    if glow > 0: halo(c, 0, -40, 330, '#fff2b0', int(200*glow))
    # rice heap
    if fill > 0.02:
        hh = 150*fill
        p = skia.Path(); p.moveTo(-150, -70); p.cubicTo(-120, -70 - hh, 120, -70 - hh, 150, -70); p.close()
        shape(c, p, '#fbf6e8', outline=5, shade=False)
        rr = _rnd.Random(3)
        for _ in range(int(40*fill)):
            gx = rr.uniform(-110, 110); gy = -80 - rr.uniform(0, hh*0.7)*(1 - (gx/150)**2)
            c.drawPath(oval(gx, gy, 7, 3.5), fillp(Color=C('#e8dfc8')))
        steam_a = int(160*fill)
        for k in range(3):
            ph = (T*0.6 + k/3) % 1; sx = -60 + k*60 + 14*math.sin(T*2 + k)
            p = skia.Path(); p.moveTo(sx, -90 - hh*0.8 - ph*80); p.quadTo(sx + 20, -120 - hh*0.8 - ph*80, sx, -150 - hh*0.8 - ph*80)
            c.drawPath(p, strokep('#ffffff', 10, int(steam_a*(1 - ph))))
    # pot body (copper)
    body = skia.Path(); body.moveTo(-170, -80); body.cubicTo(-200, 40, -120, 110, 0, 110); body.cubicTo(120, 110, 200, 40, 170, -80); body.close()
    shape(c, body, '#c8743a', outline=7)
    c.drawLine(-130, 0, 130, 0, strokep('#a85a2a', 8)); c.drawLine(-110, 40, 110, 40, strokep('#a85a2a', 5))
    shape(c, oval(0, -80, 180, 30), '#d98a4a', outline=7, shade=False)
    if fill <= 0.02: c.drawPath(oval(0, -78, 150, 20), fillp(Color=C('#5a2e14')))
    # sun emblem
    c.drawCircle(0, 30, 26, fillp(Color=C('#f6c431'))); c.drawCircle(0, 30, 26, strokep(INK, 4))
    for i in range(8):
        a = i*math.pi/4; c.drawLine(math.cos(a)*32, 30 + math.sin(a)*32, math.cos(a)*44, 30 + math.sin(a)*44, strokep('#f6c431', 6))
    if grain:
        gx, gy = 120, -92
        if grain_glow: halo(c, gx, gy, 90, '#fff2b0', int(230*grain_glow))
        rice(c, gx, gy, 15)
        E2.leaf(c, gx - 40, gy - 6, 1.0, -30, '#3f9a3a')
    c.restore()

def hut(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    shape(c, rrect(-170, -190, 170, 0, 6), '#c9a06a', outline=6)
    for i in range(7): c.drawLine(-160 + i*53, -190, -160 + i*53, 0, strokep('#a8804a', 4))
    roof = poly([(-230, -170), (0, -330), (230, -170)]); shape(c, roof, '#d8b04a', outline=6)
    for i in range(9): c.drawLine(-200 + i*50, -175, -20 + i*5, -315, strokep('#b88a2a', 3))
    door = rrect(-50, -130, 50, 0, 10); c.drawPath(door, fillp(Color=C('#4a2e18'))); c.drawPath(door, strokep(INK, 5))
    c.restore()

def ashram_bg(c, T, mood='day'):
    forest_bg(c, T)
    if mood == 'dusk': tint(c, '#3a1a5a', 70)
    hut(c, 820, 900, 0.9)
    shape(c, oval(240, 935, 120, 20), '#8a6a4a', outline=4)   # chulha stones
    for i in range(3): shape(c, circle(190 + i*50, 925, 18), '#7a7a7a', outline=4)

def river_bg(c, T):
    sky(c, '#9fd3f2', '#ffe2bd'); sun(c, 820, 420, 90, '#fff1b8')
    for x, s in [(-20, 1.5), (160, 1.2), (930, 1.4), (1090, 1.6)]: pine(c, x, 860, s, '#3b8a58')
    ground(c, 840, near='#5ea24a', far='#8cc260', flowers=False)
    p = skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 900), skia.Point(0, 1500)], [C('#5ab8e6'), C('#2f86c8')]))
    c.drawRect(skia.Rect(-100, 900, 1200, 1500), p)
    for i in range(10):
        wy = 940 + i*55; ph = T*1.5 + i
        c.drawLine(80 + 60*math.sin(ph), wy, 260 + 60*math.sin(ph), wy, strokep('#bfe8ff', 5, 180))
        c.drawLine(640 + 60*math.cos(ph), wy + 20, 820 + 60*math.cos(ph), wy + 20, strokep('#bfe8ff', 5, 180))

def bather(c, x, y, sc, T, i, full=0.0):
    """sage standing waist-deep; belly grows with `full`"""
    P = dict(DISC[i % len(DISC)]); P['belly'] = full > 0.3
    c.save(); c.clipPath(skia.Path().addRect(skia.Rect(x - 300*sc, y - 600*sc, x + 300*sc, y - 70*sc)), doAntiAlias=True)
    person(c, P, x, y, sc, T, arms=('up', 'up') if full < 0.3 else ('hold', 'hold'), mood='happy' if full > 0.5 else 'normal', seed=i, bob=True)
    c.restore()
    c.drawPath(oval(x, y - 70*sc, 110*sc, 16*sc), strokep('#ffffff', 5, 200))
    if full > 0.3:
        hy = headpos(y, sc, T, i)
        for k in range(2):
            ang = T*3 + k*3.1; sparkle(c, x + math.cos(ang)*70*sc, hy - 110*sc + math.sin(ang)*14*sc, 10*sc, '#ffd23f', int(255*min(1, full)))

def bubble(c, x, y, text, k, col='#ffffff', size=70):
    if k <= 0: return
    f = skia.Font(LILITA, size); w = f.measureText(text) + 60
    c.save(); c.translate(x, y); c.scale(k, k)
    r = rrect(-w/2, -size*0.8, w/2, size*0.5, 30); c.drawPath(r, fillp(Color=C(col))); c.drawPath(r, strokep(INK, 6))
    tail = poly([(-20, size*0.5 - 2), (0, size*0.5 + 30), (20, size*0.5 - 2)]); c.drawPath(tail, fillp(Color=C(col))); c.drawPath(tail, strokep(INK, 6))
    c.drawRect(skia.Rect(-18, size*0.5 - 8, 18, size*0.5 - 1), fillp(Color=C(col)))
    c.drawString(text, -w/2 + 30, 0, f, fillp(Color=C('#2b1a12')))
    c.restore()

def counter(c, x, y, n, k):
    if k <= 0: return
    f = skia.Font(LILITA, 120); t = f'{n:,}'; w = f.measureText(t)
    c.save(); c.translate(x, y); c.scale(k, k)
    c.drawString(t, -w/2, 0, f, strokep(INK, 16)); c.drawString(t, -w/2, 0, f, fillp(Color=C('#ffd23f')))
    c.restore()

def sage_crowd(c, x0, y0, n, T, s=0.32, march=0.0, cols=7, alpha=255):
    for i in range(n):
        r, k = divmod(i, cols)
        x = x0 + k*120*s/0.32*0.9 + (r % 2)*40 + march; y = y0 + r*60
        person(c, DISC[i % 4], x, y, s, T, arms=('down', 'down'), mood='normal', seed=i)

# ---------------- shots ----------------
def shot(c, name, u, d, T, l):
    ws = l['words']; t0 = l['start']
    def at(prefix):
        m = [t for t, w in ws if w.lower().startswith(prefix.lower())]
        return (m[0] - t0) if m else 0
    if name == 'hook':
        river_bg(c, T); rays(c, 540, 760, T, '#fff2b0', 40)
        kd = at('das')
        # one glowing grain, then crowd of happy full sages
        if u < kd:
            z = lerp(2.4, 1.6, ease(u/max(kd, 0.3)))
            halo(c, 540, 760, 260, '#fff2b0', 220)
            c.save(); c.translate(540, 760); c.scale(z, z)
            rice(c, 0, 0, 44); c.restore()
            for i in range(4):
                a = T*2 + i*1.57; sparkle(c, 540 + math.cos(a)*170, 760 + math.sin(a)*90, 16, '#ffffff')
            kchip('1 DAANA', 540, 440, '#c98a1a', ease(u/0.15))
        else:
            k = ease((u - kd)/0.6)
            for j in range(5): bather(c, 140 + j*200, 1330 - (j % 2)*40, 0.62, T, j, full=k)
            halo(c, 540, 700, 160, '#fff2b0', 200)
            rice(c, 540, 700, 30)
            counter(c, 540, 600, int(10000*min(1, (u - kd)/0.8)), ease((u - kd)/0.2))
            kchip('RISHI', 540, 440, '#2e8b6e', k)
        if u > at('Kaise'): qmark(c, 900, 760, 2.2*ease((u - at('Kaise'))/0.18), skia.Font(LILITA, 110))
    elif name == 'twist':
        sky(c, '#2a1036', '#6a2a4a'); rays(c, 540, 820, T, '#ffd98a', 40)
        kk = at('khaali'); k = ease((u - kk)/0.3)
        c.save(); cam(c, lerp(1.0, 1.08, u/d), 540, 900)
        patra(c, 540, 960, 1.5, T, fill=0.0, grain=True, grain_glow=0.8 + 0.2*math.sin(T*5))
        c.restore()
        if u > kk: kchip('KHAALI BARTAN!', 540, 440, '#c0392b', k)
        else: kchip('WOH DAANA...', 540, 440, '#3a4a78', ease(u/0.2))
    elif name == 'patra':
        ks = at('Surya'); ka = at('Akshaya')
        ashram_bg(c, T)
        if u < ks:
            for i, (P, x) in enumerate([(YUDH, 200), (BHEEM, 400), (ARJUN, 600), (TWINS[0], 780), (TWINS[1], 940)]):
                hero(c, P, x, 1300, 0.62, T, arms=('down', 'down'), mood='normal', seed=i)
            kchip('VANVAAS', 540, 440, '#2e8b6e', ease(u/0.2))
        else:
            tint(c, '#ffb040', 60)
            k = ease((u - ks)/0.8)
            sun(c, 540, 420, 120, '#ffe27a'); rays(c, 540, 420, T, '#fff2b0', 70)
            yudh = hero(c, YUDH, 300, 1300, 0.95, T, arms=('up', 'up'), mood='happy', seed=1)
            patra(c, lerp(540, 620, k), lerp(480, 860, k), 0.9, T, fill=1.0, glow=0.6 + 0.3*math.sin(T*3))
            kchip('SURYA DEV KA VARDAAN', 540, 440, '#f28c28', ease((u - ks)/0.2)) if u < ka else kchip('AKSHAYA PATRA', 540, 440, '#c98a1a', ease((u - ka)/0.2))
    elif name == 'rule':
        ashram_bg(c, T)
        kp = at('par'); kd = at('Draupadi')
        patra(c, 540, 1020, 0.85, T, fill=1.0 if u < kp else lerp(1.0, 0.0, ease((u - kp)/max(0.6, d - kp - 0.4))), glow=0.4)
        if u < kp:
            for i, (P, x) in enumerate([(YUDH, 180), (BHEEM, 900)]):
                hero(c, P, x, 1320, 0.85, T, arms=('down', 'hold'), mood='happy', seed=i)
            kchip('ROZ BHARPET KHAANA', 540, 440, '#2e8b6e', ease(u/0.2))
        else:
            draupadi(c, 270, 1310, 1.0, T, arms=('down', 'hold'), mood='happy')
            if u > kd: kchip('DRAUPADI KE BAAD = KHAALI', 540, 440, '#8a2a9a', ease((u - kd)/0.2))
            else: kchip('PAR...', 540, 440, '#3a4a78', ease((u - kp)/0.2))
    elif name == 'duryo':
        palace_bg(c, T)
        kc = at('chaal')
        c.save(); cam(c, lerp(1.0, 1.08, ease(u/d)), 540, 1050)
        duryo(c, 540, 1320, 1.25, T, arms=('down', 'point') if u > kc else ('fold', 'fold'), mood='determined' if u > kc else 'happy')
        c.restore()
        kchip('DURYODHAN', 540, 440, '#1f3a6b', ease(u/0.2))
        if u > kc: kchip('EK CHAAL', 540, 550, '#c0392b', ease((u - kc)/0.2))
    elif name == 'durvasa':
        forest_bg(c, T)
        kd = at('Durvasa'); kn = at('das')
        if u > kn:
            k = ease((u - kn)/0.8)
            sage_crowd(c, 60 - 200*(1 - k), 1060, 14, T, 0.32, march=0)
        durvasa(c, 560, 1320, 1.15, T, arms=('hold', 'hold'), seed=2)
        if u > kn:
            counter(c, 540, 640, int(10000*min(1, (u - kn)/0.8)), ease((u - kn)/0.2)); kchip('SHISHYA', 540, 760, '#f08a24', ease((u - kn)/0.2))
        if u > kd - 0.2: kchip('GUSSAIL RISHI DURVASA', 540, 440, '#c0392b', ease((u - kd + 0.2)/0.2))
        else: kchip('USNE BHEJA...', 540, 440, '#1f3a6b', ease(u/0.2))
    elif name == 'empty':
        ashram_bg(c, T, 'dusk')
        k = ease(u/(d*0.7))
        patra(c, 720, 1080, 0.75, T, fill=max(0.0, 0.3 - k), glow=0.0)
        draupadi(c, 330, 1310, 1.05, T, arms=('down', 'hold'), mood='happy', seed=1)
        if u > at('chuki'): kchip('KHAANA HO CHUKA', 540, 440, '#8a2a9a', ease((u - at('chuki'))/0.2))
        else: kchip('THEEK USI SAMAY', 540, 440, '#3a4a78', ease(u/0.2))
    elif name == 'order':
        ashram_bg(c, T, 'dusk')
        sage_crowd(c, 40, 1040, 7, T, 0.3)
        draupadi(c, 220, 1310, 0.9, T, arms=('fold', 'fold'), mood='shock', seed=1)
        c.save(); cam(c, lerp(1.0, 1.05, u/d), 700, 1100)
        durvasa(c, 720, 1320, 1.2, T, talk=talk('DURVASA', T), arms=('hold', 'point'), flip=True, seed=2)
        c.restore()
        if u > at('Tab'): kchip('BHOJAN TAIYAAR RAKHNA!', 540, 440, '#c0392b', ease((u - at('Tab'))/0.2))
        else: kchip('SNAAN KARKE AATE HAIN', 540, 440, '#1f6fe5', ease(u/0.2))
    elif name == 'panic':
        ashram_bg(c, T, 'dusk'); tint(c, '#ff2020', 30 + int(15*math.sin(T*10)))
        ks = at('shraap')
        patra(c, 760, 1080, 0.8, T, fill=0.0)
        draupadi(c, 330, 1310, 1.1, T, arms=('fold', 'fold'), mood='shock', seed=1)
        for i in range(3):   # sweat drops
            xx = 430 + i*30; yy = 900 + ((T*1.2 + i*0.3) % 1)*80
            dp = skia.Path(); dp.moveTo(xx, yy); dp.quadTo(xx - 12, yy + 22, xx, yy + 26); dp.quadTo(xx + 12, yy + 22, xx, yy)
            c.drawPath(dp, fillp(Color=C('#8fd3ff'))); c.drawPath(dp, strokep(INK, 3))
        if u > ks: kchip('DURVASA KA SHRAAP!', 540, 440, '#c0392b', ease((u - ks)/0.2))
        else: kchip('BARTAN KHAALI', 540, 440, '#3a4a78', ease(u/0.2))
    elif name in ('pray', 'pray_line'):
        sky(c, '#141238', '#3a2a6a'); stars(c, T, 80)
        kk = at('Krishna'); k = ease((u - kk)/0.8) if name == 'pray' else 1.0
        if k > 0:
            halo(c, 540, 600, 300, '#8fd3ff', int(160*k))
            c.save(); c.translate(540, 600); c.scale(0.4 + 0.2*k, 0.4 + 0.2*k)
            E2.feather(c, 0, 60, 2.2); c.restore()
        diya(c, 820, 1230, 1.4, T)
        draupadi(c, 460, 1330, 1.2, T, arms=('fold', 'fold'), mood='sad' if name == 'pray' else 'normal',
                 talk=talk('DRAUPADI', T) if name == 'pray_line' else 0, seed=1)
        if name == 'pray': kchip('KRISHNA KO PUKAARA', 540, 440, '#1f6fe5', ease((u - kk)/0.2)) if u > kk else kchip('GHABRAAYI DRAUPADI', 540, 440, '#8a2a9a', ease(u/0.2))
        else: kchip('HEY KRISHNA!', 540, 440, '#1f6fe5', ease(u/0.2))
    elif name == 'arrive':
        ashram_bg(c, T, 'dusk')
        k = ease(u/0.7)
        halo(c, 700, 1000, 360, '#8fd3ff', int(200*(1 - 0.5*k)))
        for i in range(6):
            a = T*2 + i; sparkle(c, 700 + math.cos(a)*200, 950 + math.sin(a)*120, 14, '#ffffff', int(255*(1 - k*0.6)))
        krishna(c, 720, 1310, 1.0*k + 0.01, T, arms=('bless', 'down'), mood='happy', flip=True)
        draupadi(c, 300, 1310, 1.0, T, arms=('fold', 'fold'), mood='happy', seed=1)
        kchip('KRISHNA AA GAYE', 540, 440, '#1f6fe5', ease(u/0.2))
    elif name == 'hungry':
        ashram_bg(c, T, 'dusk')
        c.save(); cam(c, lerp(1.0, 1.06, u/d), 640, 1100)
        krishna(c, 700, 1320, 1.15, T, talk=talk('KRISHNA', T), arms=('down', 'hold'), mood='happy', flip=True)
        c.restore()
        draupadi(c, 280, 1310, 0.95, T, arms=('fold', 'fold'), mood='shock', seed=1)
        if u > at('bhookh'): kchip('BAHUT BHOOKH LAGI!', 540, 440, '#f28c28', ease((u - at('bhookh'))/0.2))
        else: kchip('SAKHI...', 540, 440, '#1f6fe5', ease(u/0.2))
    elif name == 'shock':
        ashram_bg(c, T, 'dusk')
        c.save(); cam(c, lerp(1.05, 1.15, ease(u/d)), 400, 1000)
        draupadi(c, 400, 1320, 1.2, T, arms=('up', 'up'), mood='shock', seed=1)
        c.restore()
        patra(c, 820, 1100, 0.6, T, fill=0.0)
        qmark(c, 640, 760, 1.6*ease(u/0.3), skia.Font(LILITA, 110))
        kchip('BARTAN TOH KHAALI HAI!', 540, 440, '#c0392b', ease(u/0.2))
    elif name == 'grain':
        sky(c, '#2a1036', '#6a2a4a'); rays(c, 540, 820, T, '#ffd98a', 35)
        kd = at('daana'); kp = at('patta')
        z = lerp(1.4, 3.4, ease((u - at('kinaare'))/1.2)) if u > at('kinaare') else 1.4
        c.save(); cam(c, z, 660, 888)
        patra(c, 540, 980, 1.0, T, fill=0.0, grain=True, grain_glow=ease((u - kd)/0.4) if u > kd else 0.0)
        c.restore()
        if u > kp: kchip('1 DAANA + 1 PATTA', 540, 440, '#2e8b4e', ease((u - kp)/0.2))
        elif u > kd: kchip('EK CHAWAL KA DAANA', 540, 440, '#c98a1a', ease((u - kd)/0.2))
        else: kchip('KRISHNA NE DEKHA', 540, 440, '#1f6fe5', ease(u/0.2))
    elif name == 'eat':
        ashram_bg(c, T, 'dusk')
        ks = at('sansaar'); k = ease((u - ks)/0.6)
        if u > ks: rays(c, 640, 1000, T, '#fff2b0', int(60*k)); halo(c, 640, 1000, 500, '#fff2b0', int(150*k))
        h = krishna(c, 640, 1320, 1.15, T, arms=('down', 'up') if u < ks else ('bless', 'bless'), mood='happy', flip=True)
        if u < at('aur') and 'R' in h:
            hx, hy = h['R']; rice(c, hx, hy - 22, 16)
        draupadi(c, 250, 1310, 0.9, T, arms=('fold', 'fold'), mood='normal', seed=1)
        if u > ks: kchip('SANSAAR KI BHOOKH SHAANT HO', 540, 440, '#2e8b4e', ease((u - ks)/0.2))
        else: kchip('WAHI KHAAYA', 540, 440, '#1f6fe5', ease(u/0.2))
    elif name == 'river':
        river_bg(c, T)
        ka = at('achaanak'); k = ease((u - ka)/0.5) if u > ka else 0
        for j in range(5): bather(c, 140 + j*200, 1330 - (j % 2)*40, 0.62, T, j, full=k)
        if u > ka: kchip('PET BHAR GAYA!', 540, 440, '#2e8b4e', ease((u - ka)/0.2))
        else: kchip('UDHAR NADI MEIN...', 540, 440, '#1f6fe5', ease(u/0.2))
    elif name == 'burp':
        river_bg(c, T)
        for j in range(5): bather(c, 140 + j*200, 1330 - (j % 2)*40, 0.62, T, j, full=1.0)
        kb = [t - t0 for t, w in ws if w.lower().startswith('dakaar')]
        for i, tb in enumerate(kb):
            if u > tb: bubble(c, [300, 760][i % 2], [700, 620][i % 2], 'BURRP!', ease((u - tb)/0.2))
        if u > at('Ab'): kchip('AB KHAANA KAUN KHAAYE?', 540, 440, '#f28c28', ease((u - at('Ab'))/0.2))
        else: kchip('DAKAAR!', 540, 440, '#c98a1a', ease(u/0.2))
    elif name == 'flee':
        forest_bg(c, T)
        kc = at('chupchaap'); k = ease((u - kc)/1.4) if u > kc else 0
        sage_crowd(c, 120 - 900*k, 1060, 14, T, 0.32)
        durvasa(c, 560 - 700*k, 1320, 1.1, T, angry=False, arms=('hold', 'hold'), mood='shock' if u < kc else 'happy', seed=2, flip=u > kc)
        kl = at('leela')
        if u > kc: kchip('CHUPCHAAP NIKLE', 540, 440, '#2e8b6e', ease((u - kc)/0.2))
        elif u > kl: kchip('KRISHNA KI LEELA!', 540, 440, '#1f6fe5', ease((u - kl)/0.2))
        else: kchip('DURVASA SAMAJH GAYE', 540, 440, '#c0392b', ease(u/0.2))
    elif name == 'moral':
        sky(c, '#3b2f6b', '#f0907a'); sun(c, 700, 820, 140, '#ffb46b')
        ground(c, 950, near='#4c7a3a', far='#7a8f55', flowers=False)
        shape(c, oval(540, 1060, 300, 60), '#c0c8c8', outline=6)    # thali
        shape(c, oval(540, 1050, 250, 42), '#dfe5e5', outline=4, shade=False)
        kd = at('daana')
        halo(c, 540, 1040, 200, '#fff2b0', int(200*ease((u - kd)/0.4)) if u > kd else 60)
        rice(c, 540, 1035, 34)
        diya(c, 250, 1040, 1.3, T); diya(c, 830, 1040, 1.3, T + 1)
        if u > at('chhota'): kchip('KABHI CHHOTA NAHI', 540, 550, '#2e8b4e', ease((u - at('chhota'))/0.2))
        kchip('ANN KA EK DAANA', 540, 440, '#c98a1a', ease(u/0.2))
    elif name == 'cta':
        ashram_bg(c, T, 'dusk')
        krishna(c, 780, 1320, 0.95, T, arms=('bless', 'down'), mood='happy', flip=True)
        draupadi(c, 300, 1320, 0.95, T, arms=('bless', 'down'), mood='happy', seed=1)
        tint(c, '#1b1030', 120)
        cta_cards(c, u, ease(u/0.35))
