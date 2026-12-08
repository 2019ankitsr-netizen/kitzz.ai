from engine import *
import engine as E
import os, importlib.util as _iu

_HERE = E.HERE
def _load(ep):
    sp = _iu.spec_from_file_location('shots_' + ep, os.path.join(_HERE, ep, 'shots.py')); m = _iu.module_from_spec(sp); sp.loader.exec_module(m); return m
E2 = _load('ep02'); E3 = _load('ep03'); E7 = _load('ep07')
hero, temple, mace, bow, arrow, battlefield_bg, soldiers = E2.hero, E2.temple, E2.mace, E2.bow, E2.arrow, E2.battlefield_bg, E2.soldiers
KRISHNA = E2.KRISHNA
diya, cell_bg, bars, headpos, lanka_bg = E7.diya, E7.cell_bg, E7.bars, E7.headpos, E7.lanka_bg

HL = ['CHOTI', 'DIWALI', 'NARAK', 'CHATURDASHI', 'KYUN', 'ASUR', 'MAA', 'BHUDEVI', 'NARAKASUR', 'VARDAAN', 'SIRF',
      'SOLAH', 'HAZAAR', 'KAID', 'ADITI', 'KUNDAL', 'INDRA', 'KRISHNA', 'GARUD', 'SATYABHAMA', 'BAAN', 'MOORCHHIT',
      'GUSSA', 'DHANUSH', 'RAAZ', 'AVATAR', 'SACH', 'ICHCHHA', 'DIYE', 'AZAAD', 'MUMMY', 'BHEJO', 'SHAKTI', 'FOLLOW']
WIDE = {}
NUDGE = None
CTA_TITLE = 'MAA KI SHAKTI'
CTA_BUTTONS = [('MUMMY KO BHEJO', '#e0337a', 820, 'plane'), ('FOLLOW KARO', '#1f6fe5', 990, 'plus')]

BHUDEVI = dict(skin='#e0a070', cloth='#2e8b4e', sash='#f2b731', longhair=True, hair='#1d1414', crown=True, bindi=True, earring=True, mala=True, legs='#2e8b4e')
SATYA = dict(skin='#eaa77a', cloth='#e0337a', sash='#f2b731', longhair=True, hair='#1d1414', crown=True, bindi=True, earring=True, legs='#e0337a')
NARAKA = dict(skin='#8a4a6a', cloth='#2a1a3a', sash='#c0392b', crown=True, hair='#120c0a', earring=True, legs='#2a1a3a')
INDRA = dict(skin='#f0c08a', cloth='#f3efe4', sash='#f2b731', crown=True, hair='#1d1414', earring=True, mala=True, legs='#f3efe4')
PRINCESS = [dict(skin=s, cloth=cl, longhair=True, hair='#1d1414', bindi=True, earring=True, legs=cl)
            for s, cl in [('#e8b08a', '#f28c28'), ('#d99a6c', '#7a3ab8'), ('#eaa77a', '#1f9e8f'), ('#c98a5e', '#d7263d'), ('#e0a070', '#f2b731')]]
DEV = [dict(skin='#f0c08a', cloth=c, crown=True, hair='#1d1414', legs=c) for c in ('#f3efe4', '#f6c431', '#8fd3ff')]
FAMILY = dict(skin='#d99a6c', cloth='#e0337a', longhair=True, hair='#1d1414', bindi=True, earring=True, legs='#e0337a')

def kchip(text, x, y, col, k=1.0): E.OVER.append(lambda c: chip(c, text, x, y, col, k))

# ---------------- characters ----------------
def naraka(c, x, y, sc, T, **kw):
    hy = headpos(y, sc, T, kw.get('seed', 0), kw.get('bob', True), kw.get('seated', False))
    flip = kw.get('flip', False)
    for s in (-1, 1):   # cartoon horns behind crown
        p = skia.Path(); p.moveTo(x + s*50*sc, hy - 50*sc); p.quadTo(x + s*120*sc, hy - 90*sc, x + s*110*sc, hy - 170*sc)
        p.quadTo(x + s*90*sc, hy - 100*sc, x + s*30*sc, hy - 70*sc); p.close(); shape(c, p, '#f1ede4', outline=4*sc)
    h = person(c, NARAKA, x, y, sc, T, **kw)
    c.save(); c.translate(x, hy); c.scale(sc, sc)
    for s in (-1, 1):   # small tusks
        c.drawPath(poly([(s*16, 48), (s*26, 48), (s*21, 66)]), fillp(Color=C('#ffffff'))); c.drawPath(poly([(s*16, 48), (s*26, 48), (s*21, 66)]), strokep(INK, 2.5))
    c.restore()
    return h

def lying(c, fn, x, y, sc, T, ang=-82, **kw):
    c.save(); c.translate(x, y); c.rotate(ang)
    fn(c, 0, 0, sc, T, bob=False, **kw); c.restore()

def satya(c, x, y, sc, T, bowon=False, drawn=0.0, **kw):
    h = person(c, SATYA, x, y, sc, T, **kw)
    if bowon and 'R' in h:
        bow(c, h['R'][0] + 40*sc, h['R'][1] - 10*sc, 0.9*sc, drawn=drawn, flip=kw.get('flip', False))
    return h

def krishna(c, x, y, sc, T, **kw):
    return hero(c, KRISHNA, x, y, sc, T, **kw)

def halo(c, x, y, r, col='#fff2b0', a=200):
    g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), r, [C(col, a), C(col, 0)])); c.drawCircle(x, y, r, g)

def garuda(c, x, y, s, T):
    c.save(); c.translate(x, y); c.scale(s, s)
    fl = math.sin(T*6)
    for sd in (-1, 1):
        w = skia.Path(); w.moveTo(sd*60, -40)
        w.cubicTo(sd*220, -160 - 80*fl, sd*380, -120 - 60*fl, sd*430, -40 - 90*fl)
        w.cubicTo(sd*330, -30 - 30*fl, sd*240, 20, sd*60, 40); w.close(); shape(c, w, '#e07a1f', outline=6)
        for k in range(4): c.drawLine(sd*(140 + k*60), -40 - 40*fl - k*8, sd*(170 + k*60), 10 - 10*fl, strokep('#b85a12', 5))
    shape(c, oval(0, 0, 150, 70), '#f2a93a', outline=6)
    tail = poly([(-140, 10), (-260, -20), (-250, 50)]); shape(c, tail, '#d7263d', outline=5)
    shape(c, circle(150, -40, 60), '#f6c431', outline=6)
    crown(c, 150, -92, 70, 40)
    b = poly([(200, -50), (270, -30), (205, -15)]); shape(c, b, '#f2f2f2', outline=5, shade=False)
    eyes(c, 158, -50, 22, 12, T, 'determined', 0.6, 3)
    c.restore()

def scroll(c, x, y, s, text='SIRF MAA', glow=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    if glow: halo(c, 0, 0, 360, '#fff2b0', int(200*glow))
    shape(c, rrect(-230, -130, 230, 130, 10), '#f6e7c1', outline=6)
    for sd in (-1, 1): shape(c, rrect(sd*230 - 22, -150, sd*230 + 22, 150, 20), '#b8892a', outline=5)
    f = skia.Font(LILITA, 84); w = f.measureText(text)
    c.drawString(text, -w/2, 30, f, fillp(Color=C('#c0392b')))
    c.restore()

def kundal(c, x, y, s, T, a=255):
    for sd in (-1, 1):
        cx = x + sd*80*s; cy = y + 8*math.sin(T*3 + sd)
        halo(c, cx, cy, 110*s, '#fff2b0', int(a*0.7))
        ring = skia.Path(); ring.addCircle(cx, cy, 46*s)
        c.drawPath(ring, strokep(INK, 26*s, a)); c.drawPath(ring, strokep('#f2b731', 16*s, a))
        shape(c, circle(cx, cy + 56*s, 18*s), '#d7263d', outline=4*s, alpha=a)
        sparkle(c, cx + 30*s, cy - 40*s, 14*s, '#ffffff', a)

def village(c, T, lit=1.0, mood='night'):
    if mood == 'night': sky(c, '#141238', '#3a2a6a'); stars(c, T, 70); sun(c, 820, 330, 55, '#fff4d0')
    else: sky(c, '#3b2f6b', '#f0907a'); sun(c, 700, 820, 140, '#ffb46b')
    for i, (x, w, h, col) in enumerate([(120, 230, 300, '#c2563a'), (370, 250, 360, '#d9a03a'), (640, 240, 320, '#2e8b6e'), (900, 250, 380, '#7a3ab8')]):
        base = 960
        shape(c, rrect(x - w/2, base - h, x + w/2, base, 4), col, outline=5, sdx=-8, sdy=0)
        shape(c, poly([(x - w/2 - 20, base - h), (x, base - h - 110), (x + w/2 + 20, base - h)]), '#7a3b1f', outline=5)
        for k in (-1, 1):
            wr = rrect(x + k*55 - 28, base - h + 70, x + k*55 + 28, base - h + 140, 6)
            c.drawPath(wr, fillp(Color=C('#ffe08a' if lit > 0.3 else '#1c1a30'))); c.drawPath(wr, strokep(INK, 4))
        d = rrect(x - 34, base - 120, x + 34, base, 30); c.drawPath(d, fillp(Color=C('#3a2418'))); c.drawPath(d, strokep(INK, 4))
        for j in range(9):   # toran / light string
            a = math.pi*j/8; cx = x - w/2 + w*j/8; cy = base - h + 20 + 22*math.sin(a)
            c.drawCircle(cx, cy, 9, fillp(Color=C(['#ffd23f', '#ff7a1a', '#ff3d7f'][j % 3], int(255*lit))))
    ground(c, 950, near='#4a3a5a', far='#6a5a7a', flowers=False)
    if lit > 0:
        n = int(9*lit + 0.5)
        for i in range(n): diya(c, 90 + i*112, 1010 + (i % 2)*18, 0.8, T + i)

def fireworks(c, T, x, y, r, col, a=255):
    for i in range(12):
        ang = i*math.pi/6 + T*0.3
        c.drawLine(x + math.cos(ang)*r*0.3, y + math.sin(ang)*r*0.3, x + math.cos(ang)*r, y + math.sin(ang)*r, strokep(col, 6, a))
        c.drawCircle(x + math.cos(ang)*r, y + math.sin(ang)*r, 7, fillp(Color=C('#ffffff', a)))

def palace_bg(c, T):
    sky(c, '#2a1036', '#6a2a4a')
    for i, (x, w, h) in enumerate([(110, 180, 520), (330, 170, 640), (560, 240, 720), (800, 180, 600), (1000, 170, 480)]):
        base = 960
        shape(c, rrect(x - w/2, base - h, x + w/2, base, 4), '#5a2a5a' if i % 2 else '#4a1f4a', outline=5, sdx=-8, sdy=0)
        dome = skia.Path(); dome.moveTo(x - w*0.42, base - h); dome.cubicTo(x - w*0.4, base - h - w*0.7, x, base - h - w*0.75, x, base - h - w*0.9)
        dome.cubicTo(x, base - h - w*0.75, x + w*0.4, base - h - w*0.7, x + w*0.42, base - h); dome.close(); shape(c, dome, '#7a3a6a', outline=5)
        for j in range(int(h/150)):
            c.drawRect(skia.Rect(x - 20, base - h + 60 + j*140, x + 20, base - h + 110 + j*140), fillp(Color=C('#ff7a5a')))
    ground(c, 950, near='#3a2a3a', far='#5a3a4a', flowers=False)

def dwarka_bg(c, T):
    sky(c, '#8ec9f0', '#ffe2bd'); sun(c, 800, 480, 90, '#fff1b8')
    for i, (x, y, s) in enumerate([(160, 300, 0.9), (880, 230, 0.7)]): cloud(c, ((x + T*12*(1 + i*0.3)) % 1400) - 160, y, s, 235)
    p = skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 820), skia.Point(0, 960)], [C('#3aa0d8'), C('#7fd0ff')]))
    c.drawRect(skia.Rect(-200, 820, 1300, 960), p)
    temple(c, 540, 900, 0.75, T)
    ground(c, 950, near='#d8c08a', far='#e8d4a8', flowers=False)

def cage_row(c, x0, y0, n, T, open_k=0.0, sc=0.42):
    for i in range(n):
        P = PRINCESS[i % len(PRINCESS)]
        dx = open_k*(i - n/2)*90
        person(c, P, x0 + i*120 + dx, y0 + (i % 2)*20 + open_k*120, sc, T, arms=('fold', 'fold') if open_k < 0.5 else ('up', 'up'),
               mood='sad' if open_k < 0.5 else 'happy', seed=i)
    if open_k < 1:
        a = int(255*(1 - open_k))
        for k in range(n*2 + 2):
            x = x0 - 70 + k*62
            c.drawLine(x, y0 - 260 - open_k*500, x, y0 + 30 - open_k*500, strokep('#4a4e5a', 16, a)); c.drawLine(x, y0 - 260 - open_k*500, x, y0 + 30 - open_k*500, strokep('#8a8e9a', 8, a))
        c.drawLine(x0 - 90, y0 - 260 - open_k*500, x0 - 70 + (n*2 + 1)*62 + 20, y0 - 260 - open_k*500, strokep('#4a4e5a', 22, a))

# ---------------- shots ----------------
def shot(c, name, u, d, T, l):
    ws = l['words']; t0 = l['start']
    def at(prefix):
        m = [t for t, w in ws if w.lower().startswith(prefix.lower())]
        return (m[0] - t0) if m else 0
    if name == 'hook':
        c.save(); cam(c, lerp(1.12, 1.0, ease(u/0.8)), 540, 1000)
        village(c, T, 1.0)
        fireworks(c, T, 260, 470, 120 + 20*math.sin(T*3), '#ffd23f', 200); fireworks(c, T + 1, 820, 560, 100, '#ff7aa2', 200)
        person(c, FAMILY, 540, 1310, 1.15, T, arms=('down', 'out'), mood='happy', seed=2)
        diya(c, 720, 1170, 1.4, T)
        c.restore()
        kchip('CHOTI DIWALI', 540, 340, '#e0337a', ease(u/0.15))
        if u > at('kyun'): qmark(c, 880, 700, 2.4*ease((u - at('kyun'))/0.18), skia.Font(LILITA, 110))
    elif name == 'twist':
        palace_bg(c, T); rays(c, 540, 820, T, '#ff7a5a', 40)
        km = at('maa'); k = ease((u - km)/0.5)
        c.save(); cam(c, lerp(1.0, 1.06, u/d), 540, 1100)
        naraka(c, 540 - 200*k, 1320, 1.3 - 0.25*k, T, arms=('down', 'out'), mood='happy' if u < km else 'shock')
        if u > km:
            halo(c, 820, 900, 300, '#c8ffb0', int(160*k))
            person(c, BHUDEVI, 820, 1320, 1.05*k + 0.01, T, arms=('down', 'bless'), mood='normal', seed=3)
        c.restore()
        if u > km: kchip('SIRF MAA!', 540, 440, '#2e8b4e', k)
        else: kchip('EK ASUR', 540, 440, '#5a1a6b', ease((u - at('asur'))/0.2))
    elif name == 'bhudevi':
        sky(c, '#0d1030', '#2a3a7a'); stars(c, T, 90)
        globe(c, 540, 1550, 520, T)
        halo(c, 540, 900, 420, '#c8ffb0', 120)
        kn = at('Narakasur')
        person(c, BHUDEVI, 440, 1320, 1.15, T, arms=('down', 'hold'), mood='happy', seed=3)
        if u > at('beta'):
            k = ease((u - at('beta'))/0.4)
            naraka(c, 720, 1320, 0.62*k + 0.01, T, arms=('up', 'down'), mood='happy')
        kchip('BHUDEVI', 540, 440, '#2e8b4e', ease(u/0.2))
        if u > kn: kchip('NARAKASUR', 540, 550, '#5a1a6b', ease((u - kn)/0.2))
    elif name == 'boon':
        sky(c, '#2a1036', '#6a2a4a'); rays(c, 540, 700, T, '#fff2b0', 40)
        kv = at('vardaan'); k = ease((u - kv)/0.4)
        naraka(c, 300, 1320, 1.1, T, arms=('up', 'up') if u > kv else ('down', 'down'), mood='happy')
        if u > kv:
            halo(c, 300, 1000, 360, '#ffd98a', int(150*k))
            scroll(c, 720, 720, 0.9*k + 0.01, 'SIRF MAA', glow=k*0.6)
        kchip('VARDAAN', 540, 440, '#c98a1a', k)
    elif name == 'rampage':
        kk = at('solah')
        if u < kk:
            battlefield_bg(c, T, 'sunset')
            for i, P in enumerate(DEV):
                person(c, P, 700 + i*130 + u*120, 1240 - i*20, 0.55, T, arms=('up', 'up'), mood='shock', seed=i, flip=True)
            h = naraka(c, 330, 1320, 1.15, T, arms=('down', 'up'), mood='happy')
            if 'R' in h: mace(c, h['R'][0], h['R'][1], 1.0)
            kchip('DEVTA HAARE', 540, 440, '#5a1a6b', ease(u/0.2))
        else:
            cell_bg(c, T)
            cage_row(c, 300, 1120, 5, T, 0.0, 0.62)
            k = ease((u - kk)/0.3)
            kchip('16,000 KAID', 540, 440, '#c0392b', k)
    elif name == 'kundal':
        palace_bg(c, T); tint(c, '#000000', 60)
        kc = at('chheen'); k = ease((u - kc)/0.6)
        kundal(c, lerp(540, 380, k), lerp(760, 820, k), 1.2, T)
        naraka(c, 820, 1320, 1.05, T, arms=('down', 'out' if u > kc else 'down'), mood='happy', flip=True)
        kchip('ADITI KE KUNDAL', 540, 440, '#c98a1a', ease(u/0.2))
    elif name == 'indra':
        dwarka_bg(c, T)
        c.save(); cam(c, lerp(1.0, 1.05, u/d), 540, 1150)
        krishna(c, 700, 1320, 1.1, T, arms=('bless', 'down'), mood='normal', flip=True)
        person(c, INDRA, 330, 1320, 1.0, T, arms=('fold', 'fold'), mood='sad', seed=2)
        c.restore()
        kchip('INDRA DEV', 540, 440, '#1f6fe5', ease(u/0.2))
        if u > at('Shri'): kchip('SHRI KRISHNA', 540, 550, '#f2a93a', ease((u - at('Shri'))/0.2))
    elif name == 'garuda':
        sky(c, '#6fb6ef', '#ffe2bd')
        for i, (x, y, s) in enumerate([(160, 500, 1.0), (880, 380, 0.8), (500, 1150, 1.2)]):
            cloud(c, ((x - T*200*(1 + i*0.3)) % 1500) - 200, y, s, 235)
        k = ease(u/d); gx = lerp(380, 640, k); gy = 1000 + 20*math.sin(T*3)
        speedlines(c, gx - 300, gy, math.pi, L=260)
        krishna(c, gx + 30, gy - 30, 0.55, T, seated=True, arms=('bless', 'down'), mood='determined', bob=False)
        satya(c, gx - 80, gy - 25, 0.52, T, seated=True, arms=('down', 'down'), mood='determined', bob=False)
        garuda(c, gx, gy, 0.95, T)
        kchip('GARUD', 540, 440, '#e07a1f', ease(u/0.2))
        if u > at('Satyabhama'): kchip('+ SATYABHAMA', 540, 550, '#e0337a', ease((u - at('Satyabhama'))/0.2))
    elif name == 'krishna_fall':
        battlefield_bg(c, T, 'sunset')
        kb = at('baan'); kf = at('moorchhit')
        if u < kb + 0.4:
            ak = ease((u - kb + 0.4)/0.4) if u > kb - 0.4 else 0
            naraka(c, 860, 1320, 0.95, T, arms=('down', 'point'), mood='determined', flip=True)
            krishna(c, 300, 1320, 1.0, T, arms=('down', 'down'), mood='normal')
            if 0 < ak < 1: arrow(c, lerp(780, 340, ak), 1060, 1.0, 180, glow=False, trail=200)
        else:
            k = ease((u - kb - 0.4)/0.6)
            naraka(c, 860, 1320, 0.95, T, arms=('up', 'up'), mood='happy', flip=True)
            c.save(); c.translate(320, 1320); c.rotate(-28*k)
            krishna(c, 0, 0, 1.0, T, arms=('down', 'down'), mood='shock', bob=False, seated=k > 0.3); c.restore()
            for i in range(3):
                ang = T*3 + i*2.1; sparkle(c, 250 + math.cos(ang)*80, 900 + math.sin(ang)*20, 16, '#ffd23f', int(255*k))
            if u > kf: kchip('MOORCHHIT!', 540, 440, '#c0392b', ease((u - kf)/0.2))
    elif name == 'satya_angry':
        battlefield_bg(c, T, 'sunset'); tint(c, '#ff2020', 40 + int(20*math.sin(T*10))); rays(c, 540, 900, T, '#ffd23f', 50)
        c.save(); cam(c, lerp(1.0, 1.1, ease(u/d)), 540, 1100)
        satya(c, 540, 1330, 1.4, T, arms=('down', 'down'), mood='determined', talk=0)
        c.restore()
        if u > at('gussa'): kchip('SATYABHAMA KA GUSSA', 540, 440, '#e0337a', ease((u - at('gussa'))/0.2))
        else: kchip('SATYABHAMA', 540, 440, '#e0337a', ease(u/0.2))
    elif name == 'satya_line':
        battlefield_bg(c, T, 'sunset'); tint(c, '#ff2020', 30)
        c.save(); cam(c, lerp(1.0, 1.05, u/d), 540, 1150)
        satya(c, 470, 1330, 1.3, T, bowon=True, drawn=ease(u/d), talk=talk('SATYA', T), arms=('down', 'out'), mood='determined')
        c.restore()
        if u > at('baan'): kchip('AB MERA BAAN!', 540, 440, '#e0337a', ease((u - at('baan'))/0.2))
    elif name == 'arrow':
        battlefield_bg(c, T, 'sunset')
        ks = at('ek'); kg = at('gira')
        ak = ease((u - ks)/0.5) if u > ks else 0
        satya(c, 260, 1320, 0.95, T, bowon=True, drawn=0.0 if u > ks else ease(u/max(ks, 0.3)), arms=('down', 'out'), mood='determined')
        if 0 < ak < 1: arrow(c, lerp(380, 800, ak), 1060, 1.0, 0, glow=True, trail=260)
        if u < ks + 0.5:
            naraka(c, 850, 1320, 1.0, T, arms=('down', 'up'), mood='shock' if u > ks else 'happy', flip=True)
        else:
            k = ease((u - ks - 0.5)/0.6)
            c.save(); c.translate(800, 1320); c.rotate(30*k); naraka(c, 0, 0, 1.0, T, arms=('up', 'up'), mood='shock', bob=False, flip=True, seated=k > 0.3); c.restore()
            for i in range(3):
                ang = T*3 + i*2.1; sparkle(c, 860 + math.cos(ang)*80, 900 + math.sin(ang)*20, 16, '#ffd23f', int(255*k))
        if abs(u - ks - 0.5) < 0.2: tint(c, '#ffffff', int(200*(1 - abs(u - ks - 0.5)/0.2)))
        kchip('DHANUSH', 540, 440, '#e0337a', ease(u/0.2)) if u < ks else kchip('EK BAAN!', 540, 440, '#c0392b', ease((u - ks)/0.2))
    elif name == 'reveal':
        sky(c, '#0d1030', '#2a3a7a'); stars(c, T, 90); rays(c, 540, 900, T, '#c8ffb0', 45)
        kr = at('raaz'); ka = at('avatar'); k = ease((u - kr)/1.0)
        halo(c, 540, 900, 500, '#c8ffb0', int(200*k))
        if u > kr:
            c.saveLayerAlpha(None, int(255*k))
            person(c, BHUDEVI, 540, 960, 1.3, T, arms=('bless', 'bless'), mood='happy', seed=3)
            c.restore()
        satya(c, 540, 1330, 0.95, T, arms=('down', 'down'), mood='happy')
        if u > ka: kchip('BHUDEVI KA AVATAR', 540, 440, '#2e8b4e', ease((u - ka)/0.2))
        elif u > kr: kchip('RAAZ...', 540, 440, '#3a4a78', ease((u - kr)/0.2))
    elif name == 'boon_true':
        sky(c, '#2a1036', '#6a2a4a'); rays(c, 540, 760, T, '#fff2b0', 40)
        km = at('maa'); k = ease((u - km)/0.4)
        scroll(c, 540, 700, 1.0, 'SIRF MAA', glow=0.5 + 0.5*k)
        if u > km:
            c.save(); c.translate(780, 640); c.scale(k, k)
            c.drawCircle(0, 0, 70, fillp(Color=C('#2e8b4e'))); c.drawCircle(0, 0, 70, strokep(INK, 6))
            p = skia.Path(); p.moveTo(-32, 0); p.lineTo(-8, 26); p.lineTo(36, -24); c.drawPath(p, strokep('#ffffff', 14)); c.restore()
        satya(c, 380, 1320, 1.0, T, arms=('down', 'down'), mood='normal')
        kchip('VARDAAN SACH HUA', 540, 440, '#2e8b4e', ease(u/0.2))
    elif name in ('wish1', 'wish2'):
        village(c, T, 0.0 if name == 'wish1' else ease(u/(d*0.7)), mood='dusk'); tint(c, '#000000', 50)
        naraka(c, 720, 1320, 1.1, T, seated=True, talk=talk('NARAKA', T), arms=('fold', 'fold'), mood='sad', bob=False, flip=True)
        satya(c, 300, 1320, 1.0, T, arms=('down', 'bless'), mood='sad')
        if name == 'wish1': kchip('AAKHIRI ICHCHHA', 540, 440, '#5a1a6b', ease(u/0.2))
        elif u > at('diye'): kchip('DIYE JALAO', 540, 440, '#f28c28', ease((u - at('diye'))/0.2))
    elif name == 'freed':
        ka = at('azaad'); kd = at('diye'); k = ease((u - ka)/0.8)
        if u < kd:
            cell_bg(c, T, light=k)
            cage_row(c, 300, 1120, 5, T, k, 0.62)
            if u > ka: kchip('16,000 AZAAD', 540, 440, '#2e8b6e', ease((u - ka)/0.2))
        else:
            village(c, T, ease((u - kd)/0.6))
            for i in range(3): person(c, PRINCESS[i], 260 + i*280, 1320, 0.8, T, arms=('up', 'up'), mood='happy', seed=i)
            kchip('HAR GHAR DIYE', 540, 440, '#f28c28', ease((u - kd)/0.2))
    elif name == 'today':
        c.save(); cam(c, lerp(1.0, 1.06, u/d), 540, 1100)
        village(c, T, 1.0)
        fireworks(c, T, 260, 480, 110, '#ffd23f', 200); fireworks(c, T + 2, 840, 600, 90, '#8fd3ff', 200)
        person(c, FAMILY, 380, 1320, 1.05, T, arms=('down', 'out'), mood='happy', seed=2)
        diya(c, 720, 1190, 1.5, T)
        c.restore()
        kn = at('Narak'); kc = at('Choti')
        if u > kc: kchip('= CHOTI DIWALI', 540, 550, '#e0337a', ease((u - kc)/0.2))
        if u > kn: kchip('NARAK CHATURDASHI', 540, 440, '#5a1a6b', ease((u - kn)/0.2))
        else: kchip('DIWALI SE 1 DIN PEHLE', 540, 440, '#f28c28', ease(u/0.2))
    elif name == 'cta':
        village(c, T, 1.0)
        krishna(c, 780, 1320, 0.95, T, arms=('bless', 'down'), mood='happy', flip=True)
        satya(c, 300, 1320, 0.95, T, arms=('bless', 'down'), mood='happy')
        tint(c, '#1b1030', 120)
        cta_cards(c, u, ease(u/0.35))
