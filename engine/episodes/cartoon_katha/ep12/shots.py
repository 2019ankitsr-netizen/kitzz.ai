from engine import *
import engine as E
import os, importlib.util as _iu

_HERE = E.HERE
def _load(ep):
    sp = _iu.spec_from_file_location('shots_' + ep, os.path.join(_HERE, ep, 'shots.py')); m = _iu.module_from_spec(sp); sp.loader.exec_module(m); return m
E2 = _load('ep02'); E3 = _load('ep03'); E7 = _load('ep07'); E11 = _load('ep11')
god, temple, headpos, diya = E3.god, E2.temple, E7.headpos, E7.diya
glow, water = E11.glow, E11.water
DEVOTEE = E11.DEVOTEE

HL = ['TIRUPATI', 'BALAJI', 'DARSHAN', 'KYUN?', 'VARAHA', 'BHAGWAN', 'HIRANYAKSH', 'DHARTI', 'SAMUDRA', 'DAANTON',
      'SAAT', 'PAHAADIYON', 'KALIYUG', 'SRINIVAS', 'LAKSHMI', 'VAIKUNTH', 'JAGAH', 'BADLE', 'VACHAN', 'PEHLA', 'BHOG',
      'MUSKURAAYE', 'PUSHKARINI', 'SHRI', 'BHU', 'MANDIR', 'ADHOORI', 'TIRUMALA', 'NAIVEDYA', 'DOST', 'BHEJO', 'FOLLOW']
WIDE = {}
NUDGE = None
CTA_TITLE = 'PEHLE VARAHA, PHIR BALAJI'
CTA_BUTTONS = [('BHEJO TIRUPATI WALE DOST', '#e0337a', 820, 'plane'), ('FOLLOW KARO', '#1f6fe5', 990, 'plus')]

VARAHA = dict(skin='#8796b8', cloth='#f6c431', sash='#d7263d', crown=True, earring=True, mala=True, legs='#f6c431')
SRINI = dict(skin='#3f63b8', cloth='#f6c431', sash='#d7263d', crown=True, hair='#1d1414', earring=True, mala=True, legs='#f6c431')
ASURA = dict(skin='#5f7a52', cloth='#3a1a2a', sash='#8a2a2a', crown=True, hair='#120c0a', earring=True, legs='#3a1a2a')

_NOW = [0.0]
def kchip(text, x, y, col, k=1.0):
    n = E.NUDGE
    if n and y < 420 and n[0] - 0.3 <= _NOW[0] <= n[1] + 0.3: y += 120
    E.OVER.append(lambda c: chip(c, text, x, y, col, k))

# ---------------- characters (original cartoon designs) ----------------
def varaha(c, x, y, sc, T, globe_on=False, **kw):
    """Varaha: four-armed-free simple cartoon, boar face on a crowned divine body"""
    h = person(c, VARAHA, x, y, sc, T, **{k: v for k, v in kw.items() if k != 'talkv'})
    hy = headpos(y, sc, T, kw.get('seed', 0), kw.get('bob', True), kw.get('seated', False))
    c.save(); c.translate(x, hy); c.scale(sc, sc)
    for s in (-1, 1):   # pointed ears
        e = poly([(s*48, -52), (s*96, -110), (s*82, -38)]); shape(c, e, VARAHA['skin'], outline=5)
        c.drawPath(poly([(s*58, -54), (s*88, -96), (s*78, -46)]), fillp(Color=C('#e7a6b8')))
    sn = rrect(-46, 8, 46, 70, 30); shape(c, sn, '#a7b4d2', outline=5, sdx=-5, sdy=-4)
    snf = oval(0, 50, 34, 18); c.drawPath(snf, fillp(Color=C('#c4cde3'))); c.drawPath(snf, strokep(INK, 4))
    for s in (-1, 1): c.drawPath(oval(s*12, 50, 6, 8), fillp(Color=C('#3a3050')))
    for s in (-1, 1):   # tusks curving up
        tk = skia.Path(); tk.moveTo(s*40, 62); tk.quadTo(s*70, 60, s*72, 22); tk.quadTo(s*58, 48, s*34, 50); tk.close()
        c.drawPath(tk, fillp(Color=C('#fffaf0'))); c.drawPath(tk, strokep(INK, 3.5))
    tv = kw.get('talkv', talk('VARAHA', T))
    mouth(c, 0, 82, 40, tv, kw.get('mood', 'normal'))
    c.restore()
    if globe_on:
        globe(c, x, hy - 40*sc, 62*sc, T)
    return h

def srini(c, x, y, sc, T, **kw):
    kk = {k: v for k, v in kw.items() if k != 'talkv'}
    if 'talk' not in kk: kk['talk'] = kw.get('talkv', talk('SRINI', T))
    h = person(c, SRINI, x, y, sc, T, **kk)
    hy = headpos(y, sc, T, kw.get('seed', 0), kw.get('bob', True), kw.get('seated', False))
    c.save(); c.translate(x, hy); c.scale(sc, sc)
    u = skia.Path(); u.moveTo(-16, -50); u.lineTo(-12, -18); u.quadTo(0, -10, 12, -18); u.lineTo(16, -50)   # white namam
    c.drawPath(u, strokep('#ffffff', 7)); c.drawLine(0, -48, 0, -20, strokep('#e0402a', 5))
    c.restore()
    return h

def asura(c, x, y, sc, T, **kw):
    hy = headpos(y, sc, T, kw.get('seed', 0), kw.get('bob', True), kw.get('seated', False))
    for s in (-1, 1):
        p = skia.Path(); p.moveTo(x + s*50*sc, hy - 50*sc); p.quadTo(x + s*120*sc, hy - 90*sc, x + s*110*sc, hy - 170*sc)
        p.quadTo(x + s*90*sc, hy - 100*sc, x + s*30*sc, hy - 70*sc); p.close(); shape(c, p, '#f1ede4', outline=4*sc)
    return person(c, ASURA, x, y, sc, T, **kw)

# ---------------- places / props ----------------
def lotus(c, x, y, s, a=255):
    c.save(); c.translate(x, y); c.scale(s, s)
    for ang in (-60, -30, 0, 30, 60):
        c.save(); c.rotate(ang); p = oval(0, -40, 18, 42)
        c.drawPath(p, fillp(Color=C('#f48fb1', a))); c.drawPath(p, strokep(INK, 4, a)); c.restore()
    c.drawPath(oval(0, 4, 50, 12), fillp(Color=C('#4caf50', a))); c.restore()

def gold_temple(c, x, y, s, T, glowk=1.0):
    """original cartoon of a hilltop temple with a golden vimana"""
    if glowk > 0: glow(c, x, y - 260*s, 420*s, '#ffd98a', 150*glowk)
    c.save(); c.translate(x, y); c.scale(s, s)
    shape(c, rrect(-300, -90, 300, 0, 6), '#efe2c4', outline=6)
    for i in range(9): c.drawRect(skia.Rect(-280 + i*66, -70, -262 + i*66, -20), fillp(Color=C('#c9a77a')))
    shape(c, rrect(-170, -210, 170, -90, 6), '#f2b731', outline=6, sdx=-8, sdy=0)
    for k in range(3):
        w = 150 - k*36; yb = -210 - k*62
        shape(c, rrect(-w, yb - 62, w, yb, 6), '#f6c431' if k % 2 == 0 else '#f2b731', outline=5, sdx=-6, sdy=0)
    dm = skia.Path(); dm.moveTo(-70, -396); dm.cubicTo(-70, -480, 70, -480, 70, -396); dm.close()
    shape(c, dm, '#ffd23f', outline=6)
    shape(c, rrect(-12, -500, 12, -450, 6), '#f2b731', outline=4)
    shape(c, circle(0, -510, 16), '#ffd23f', outline=4)
    door = rrect(-50, -170, 50, -90, 40); c.drawPath(door, fillp(Color=C('#3a2418'))); c.drawPath(door, strokep(INK, 5))
    for i in range(6): sparkle(c, -120 + i*48 + 10*math.sin(T*2 + i), -260 - (i % 3)*70, 10, '#ffffff', 200)
    c.restore()

def gopuram(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(6):
        w = 220 - k*30; shape(c, rrect(-w/2, -90 - k*80, w/2, -k*80, 4), '#e8c58a' if k % 2 else '#f2d49a', outline=5)
    shape(c, circle(0, -580, 26), '#f2b731', outline=5)
    c.restore()

def hills_bg(c, T, mood='day', temple_k=0.0, z=1.0):
    if mood == 'day': sky(c, '#86c8f0', '#ffe8c4'); sun(c, 830, 430, 80, '#fff4c8')
    elif mood == 'dusk': sky(c, '#5b4a8a', '#f7a67a'); sun(c, 760, 760, 120, '#ffcf8a')
    elif mood == 'night': sky(c, '#141a3a', '#3a2f66'); stars(c, T, 60)
    elif mood == 'gold': sky(c, '#ffcf7a', '#fff1cc'); rays(c, 540, 640, T, '#ffffff', 40)
    for i, (x, y, s) in enumerate([(180, 330, 0.8), (900, 280, 0.65)]):
        cloud(c, ((x + T*14*(1 + i*0.3)) % 1400) - 160, y, s, 220)
    c.save(); cam(c, z, 540, 900)
    lit, sh = ('#6fae5a', '#4f8a44') if mood != 'night' else ('#3f5a52', '#2c4038')
    lit2, sh2 = ('#86c06a', '#5f9a50') if mood != 'night' else ('#4c6a5e', '#34483f')
    for i, (cx, w, h) in enumerate([(-40, 420, 380), (170, 440, 470), (380, 420, 420), (720, 440, 480), (930, 420, 400), (1120, 400, 360)]):
        mountain(c, cx, 1000, w, h, lit, sh, snow=False)
    mountain(c, 540, 1000, 560, 560, lit2, sh2, snow=False)    # 7th, central hill
    if temple_k > 0:
        c.save(); c.translate(540, 900); c.scale(temple_k, temple_k); gold_temple(c, 0, 0, 0.95, T); c.restore()
    for x in (60, 200, 880, 1020): pine(c, x, 1000, 1.1, '#2f6f45' if mood != 'night' else '#1f3a2c')
    ground(c, 995, near='#7ab84f' if mood != 'night' else '#2f4a34', far='#a2cd62' if mood != 'night' else '#3c5a40', flowers=mood != 'night')
    c.restore()

def deep_sea(c, T):
    sky(c, '#0d3a66', '#061a33')
    for i in range(7):
        x = 80 + i*150; c.drawPath(poly([(x, -50), (x + 90, -50), (x + 220, 1900), (x + 160, 1900)]), fillp(Color=C('#4fa8d8', 22)))
    for i in range(24):
        bx = (i*97) % 1080; by = 1900 - ((T*120 + i*170) % 2000)
        c.drawCircle(bx + 10*math.sin(T*2 + i), by, 6 + (i % 4)*3, strokep('#bfe6ff', 3, 150))
    for x in (60, 180, 900, 1020):
        p = skia.Path(); p.moveTo(x, 1950)
        for k in range(6): p.quadTo(x + 30*math.sin(T*1.5 + k + x), 1950 - k*80 - 40, x + 10*math.sin(T + k), 1950 - (k + 1)*80)
        c.drawPath(p, strokep('#2e8b6e', 14, 200))

def pushkarini(c, x, y, w, h, T):
    c.save(); c.translate(x, y)
    shape(c, rrect(-w/2, -h/2, w/2, h/2, 8), '#d9c39a', outline=6, shade=False)
    for i in range(1, 4):
        d = i*26; c.drawPath(rrect(-w/2 + d, -h/2 + d, w/2 - d, h/2 - d, 6), strokep('#b89a6a', 4))
    d = 4*26
    wr = rrect(-w/2 + d, -h/2 + d, w/2 - d, h/2 - d, 6)
    g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -h/2), skia.Point(0, h/2)], [C('#5fb0dc'), C('#2f7fb0')]))
    c.drawPath(wr, g); c.drawPath(wr, strokep(INK, 5))
    c.save(); c.clipPath(wr, doAntiAlias=True)
    for i in range(8):
        yy = -h/2 + d + 20 + i*((h - 2*d)/8); off = (T*30 + i*40) % 120
        for k in range(-1, 8): c.drawLine(-w/2 + k*120 + off, yy, -w/2 + k*120 + off + 50, yy, strokep('#d8f1ff', 3, 150))
    c.restore()
    shape(c, rrect(-34, -80, 34, -10, 4), '#f3e6c8', outline=4)    # small central mandapam
    shape(c, poly([(-46, -80), (0, -120), (46, -80)]), '#f2b731', outline=4)
    c.restore()

def thali(c, x, y, s, T, glowk=0.0):
    if glowk > 0: glow(c, x, y - 20*s, 200*s, '#ffd98a', 200*glowk)
    c.save(); c.translate(x, y); c.scale(s, s)
    shape(c, oval(0, 0, 150, 46), '#f2b731', outline=6)
    c.drawPath(oval(0, -4, 120, 34), fillp(Color=C('#ffd23f')))
    lf = oval(0, -10, 110, 28); c.drawPath(lf, fillp(Color=C('#4caf50'))); c.drawPath(lf, strokep(INK, 3))
    for i, (dx, dy) in enumerate([(-50, -24), (-10, -30), (30, -24), (-30, -50), (10, -52)]):
        shape(c, circle(dx, dy, 20), '#f28c28', outline=4, shade=False)
        for k in range(3): c.drawCircle(dx - 8 + k*8, dy - 4 + (k % 2)*6, 2.5, fillp(Color=C('#c25a10')))
    c.restore()
    diya(c, x + 105*s, y - 30*s, 0.7*s, T)

def big_num(c, txt, x, y, s, col='#ffd23f'):
    f = skia.Font(LILITA, 150*s); w = f.measureText(txt)
    c.drawString(txt, x - w/2, y, f, strokep(INK, 14*s)); c.drawString(txt, x - w/2, y, f, fillp(Color=C(col)))

# ---------------- shots ----------------
def shot(c, name, u, d, T, l):
    _NOW[0] = T
    ws = l['words']; t0 = l['start']
    def at(prefix):
        m = [t for t, w in ws if w.lower().startswith(prefix.lower())]
        return (m[0] - t0) if m else 0
    if name == 'hook':
        c.save(); cam(c, lerp(1.12, 1.0, ease(u/1.2)), 540, 700)
        hills_bg(c, T, 'day', temple_k=1.0)
        c.restore()
        for i in range(6):
            god(c, DEVOTEE(i), 110 + i*170, 1070, 0.55, T + i*0.6, arms=('fold', 'fold'), mood='happy', seed=i)
        if u < at('ek'): kchip('TIRUPATI BALAJI', 540, 360, '#c0392b', ease(u/0.12))
        else: kchip('PEHLE EK AUR DARSHAN', 540, 360, '#7a4a2a', ease((u - at('ek'))/0.15))
        if u > at('Kyun'): qmark(c, 880, 700, 2.2*ease((u - at('Kyun'))/0.18), skia.Font(LILITA, 110))
    elif name == 'twist':
        k = ease((u - at('Varaha') + 0.4)/1.0) if u > at('Varaha') - 0.4 else 0
        hills_bg(c, T, 'gold' if k > 0.5 else 'day', temple_k=1.0 - k)
        if k > 0:
            glow(c, 540, 700, 520, '#fff2b0', 200*k)
            varaha(c, 540, lerp(1500, 1180, k), 1.35, T, arms=('bless', 'down'), mood='happy', talkv=0)
        if u < at('ye'): kchip('KATHA KE ANUSAAR...', 540, 360, '#3a2418', ease(u/0.2))
        elif u < at('Varaha') - 0.3: kchip('YE PAHAADI ASAL MEIN...', 540, 360, '#3a5bb8', ease((u - at('ye'))/0.2))
        else: kchip('VARAHA BHAGWAN KI!', 540, 360, '#c0392b', ease((u - at('Varaha') + 0.3)/0.2))
    elif name == 'ocean_earth':
        deep_sea(c, T)
        ky = lerp(700, 850, ease(u/d))
        h = asura(c, 600, ky + 300, 1.15, T, arms=('down', 'up'), mood='determined', seed=2)
        gx, gy = h['R'][0] + 20, h['R'][1] - 90
        globe(c, gx, gy, 95, T)
        kchip('HIRANYAKSH', 540, 360, '#3a1a2a', ease(u/0.2))
        if u > at('samudra'): kchip('SAMUDRA KI GEHRAAI', 540, 470, '#14304d', ease((u - at('samudra'))/0.2))
    elif name == 'varaha_lift':
        kr = ease((u - at('aur'))/1.6) if u > at('aur') else 0
        deep_sea(c, T)
        if kr > 0: tint(c, '#ffe6a8', int(110*kr))
        rays(c, 540, 700, T, '#fff2b0', int(25 + 40*kr))
        k0 = ease(u/0.8)
        y = lerp(1500, 1250, k0) - 380*kr
        glow(c, 540, y - 260, 420, '#fff2b0', 180)
        varaha(c, 540, y, 1.4, T, globe_on=kr > 0, arms=('up', 'up') if kr > 0 else ('bless', 'down'), mood='determined', talkv=0)
        if kr <= 0: kchip('VARAHA ROOP', 540, 360, '#3a5bb8', k0)
        else: kchip('DHARTI UPAR!', 540, 360, '#2e8b6e', ease(kr/0.3))
    elif name == 'seven_hills':
        hills_bg(c, T, 'day', z=lerp(1.0, 1.06, u/d))
        glow(c, 540, 560, 260, '#fff2b0', 200)
        varaha(c, 540, 640, 0.7, T, seated=True, arms=('bless', 'down'), mood='happy', talkv=0)
        for i in range(7):
            xs = [70, 230, 390, 540, 690, 850, 1010][i]
            if u > 0.3 + i*0.15: big_num(c, str(i + 1), xs, 860, 0.45, '#ffffff')
        if u < at('bas'): kchip('SAAT PAHAADIYAN', 540, 360, '#2e8b6e', ease(u/0.2))
        else: kchip('ADI VARAHA KSHETRA', 540, 360, '#c0392b', ease((u - at('bas'))/0.2))
    elif name == 'srinivasa_arrive':
        hills_bg(c, T, 'dusk')
        x = lerp(160, 540, ease(u/(d*0.8)))
        glow(c, x, 1000, 260, '#9fd3ff', 120)
        srini(c, x, 1300, 1.2, T, arms=('down', 'down'), mood='normal', talkv=0)
        if u < at('Vishnu'): kchip('KALIYUG', 540, 360, '#3a2418', ease(u/0.2))
        else: kchip('SHRINIVAS', 540, 360, '#3a5bb8', ease((u - at('Vishnu'))/0.2))
    elif name == 'search':
        hills_bg(c, T, 'dusk')
        srini(c, 420, 1300, 1.2, T, arms=('down', 'down'), mood='sad', look=math.sin(T*1.5)*0.8, talkv=0)
        kt = ease(u/0.5)
        if kt > 0:
            c.save(); c.translate(760, 660); c.scale(kt, kt)
            for dx, dy, r in [(-150, 220, 14), (-115, 170, 22)]: c.drawCircle(dx, dy, r, fillp(Color=C('#ffffff'))); c.drawCircle(dx, dy, r, strokep(INK, 4))
            shape(c, oval(0, 0, 160, 120), '#ffffff', outline=6, shade=False)
            lotus(c, 0, 30, 1.3)
            c.restore()
        if u < at('aur'): kchip('LAKSHMI KI KHOJ', 540, 360, '#e0337a', ease(u/0.2))
        else: kchip('RAHNE KO JAGAH?', 540, 360, '#7a4a2a', ease((u - at('aur'))/0.2))
    elif name in ('ask_land', 'varaha_price', 'no_money', 'vow', 'grant'):
        gold = name == 'grant'
        hills_bg(c, T, 'gold' if gold else 'day', temple_k=ease((u - 0.6)/1.5) if gold else 0.0)
        glow(c, 780, 900, 300, '#fff2b0', 160)
        shape(c, oval(780, 1300, 230, 50), '#a58a64', outline=5)
        vt = talk('VARAHA', T)
        vmood = 'happy' if name in ('varaha_price', 'grant') else 'normal'
        varaha(c, 780, 1290, 1.15, T, seated=True, arms=('bless', 'down') if name != 'grant' else ('out', 'bless'), mood=vmood, talkv=vt)
        sarms = {'ask_land': ('fold', 'fold'), 'varaha_price': ('fold', 'fold'), 'no_money': ('out', 'out'), 'vow': ('bless', 'down'), 'grant': ('fold', 'fold')}[name]
        srini(c, 300, 1310, 1.15, T, arms=sarms, mood='sad' if name == 'no_money' else 'happy', seed=3)
        if name == 'ask_land': kchip('THODI SI JAGAH', 540, 360, '#2e8b6e', ease(u/0.2))
        elif name == 'varaha_price': kchip('BADLE MEIN KYA?', 540, 360, '#c0392b', ease(u/0.2))
        elif name == 'no_money':
            if u < at('to'): kchip('KUCH NAHI THA...', 540, 360, '#3a2418', ease(u/0.2))
            else: kchip('EK VACHAN', 540, 360, '#f28c28', ease((u - at('to'))/0.2))
        elif name == 'vow':
            kchip('1. PEHLA DARSHAN', 540, 360, '#3a5bb8', ease((u - at('darshan') + 0.2)/0.2) if u > at('darshan') - 0.2 else 0)
            if u > at('bhog') - 0.2: kchip('2. PEHLA BHOG', 540, 470, '#f28c28', ease((u - at('bhog') + 0.2)/0.2))
        else:
            kchip('JAGAH MIL GAYI', 540, 360, '#2e8b6e', ease((u - at('aur'))/0.2) if u > at('aur') else 0)
    elif name in ('temple_now', 'incomplete', 'naivedya'):
        hills_bg(c, T, 'day')
        gold_temple(c, 760, 900, 0.55, T)
        pushkarini(c, 540, 1060, 900, 230, T)
        temple(c, 200, 960, 0.38, T)
        glow(c, 200, 860, 160, '#fff2b0', 130)
        if name == 'temple_now':
            if u < at('Shri'): kchip('SWAMI PUSHKARINI', 540, 360, '#1f6fe5', ease(u/0.2))
            else:
                kchip('SHRI BHU VARAHA SWAMI', 540, 360, '#c0392b', ease((u - at('Shri'))/0.2))
                big_num(c, '↓', 200, 620 + 10*math.sin(T*6), 0.0, '#ffffff') if False else None
                c.drawPath(poly([(170, 560 + 12*math.sin(T*6)), (230, 560 + 12*math.sin(T*6)), (200, 610 + 12*math.sin(T*6))]), fillp(Color=C('#ffd23f')))
        elif name == 'incomplete':
            k = ease(u/(d*0.7))
            for i in range(4):
                p = max(0.0, min(1.0, k*1.4 - i*0.13))
                px = lerp(300, 640, p); py = 975
                god(c, DEVOTEE(i), px - i*70, py, 0.42, T + i, arms=('fold', 'fold'), mood='happy', seed=i)
            kchip('1. VARAHA SWAMI', 340, 360, '#c0392b', ease(u/0.2))
            kchip('2. BALAJI', 720, 470, '#3a5bb8', ease((u - 0.5)/0.2))
            if u > at('adhoori') - 0.1: kchip('VARNA YATRA ADHOORI', 540, 580, '#3a2418', ease((u - at('adhoori') + 0.1)/0.2))
        else:
            k = ease((u - 0.3)/(d*0.6))
            thali(c, lerp(700, 300, k), lerp(1000, 960, k), 0.8, T, glowk=1.0)
            if u < at('aaj'): kchip('PEHLA NAIVEDYA', 540, 360, '#f28c28', ease(u/0.2))
            else: kchip('VARAHA SWAMI KO', 540, 360, '#c0392b', ease((u - at('aaj'))/0.2))
    elif name == 'cta':
        hills_bg(c, T, 'night', temple_k=1.0)
        tint(c, '#1b1030', 120)
        cta_cards(c, u, ease(u/0.35))
