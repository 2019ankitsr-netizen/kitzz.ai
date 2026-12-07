from engine import *
import engine as E
import os, importlib.util as _iu

_HERE = E.HERE
def _load(ep):
    sp = _iu.spec_from_file_location('shots_' + ep, os.path.join(_HERE, ep, 'shots.py')); m = _iu.module_from_spec(sp); sp.loader.exec_module(m); return m
E2 = _load('ep02'); E3 = _load('ep03')
god, temple, mace = E3.god, E2.temple, E2.mace

HL = ['SHANI', 'SHANIVAAR', 'TEL', 'KYUN', 'HANUMAN', 'RAAVAN', 'LANKA', 'NAVGRAHON', 'KAID', 'NAZAR', 'BURE', 'ANDHERI',
      'KOTHRI', 'RAM', 'DOOT', 'KARAAH', 'JHATKE', 'DARD', 'GHAAVON', 'SARSON', 'GAAYAB', 'PEEDA', 'BHAKTON', 'CHALISA',
      'SAADHE', 'SAATI', 'DOST', 'BHEJO', 'FOLLOW']
WIDE = dict(hook=1.05, ravan_court=1.0, steps=1.0, hanuman_arrive=1.0, today=1.05)
NUDGE = None
CTA_TITLE = 'SHANI + HANUMAN'
CTA_BUTTONS = [('BHEJO USS DOST KO', '#e0337a', 820, 'plane'), ('FOLLOW KARO', '#1f6fe5', 990, 'plus')]

HANUMAN = dict(skin='#e8783a', cloth='#d7263d', sash='#f2b731', crown=True, earring=True, mala=True, legs='#d7263d')
SHANI = dict(skin='#3a4a78', cloth='#1c2340', sash='#5b6fd6', crown=True, hair='#0d0d18', earring=True, legs='#1c2340')
RAVAN = dict(skin='#c98a5e', cloth='#5a1a6b', sash='#f2b731', crown=True, hair='#1d1414', earring=True, legs='#5a1a6b')
DEVOTEE = dict(skin='#d99a6c', cloth='#f28c28', hair='#1d1414', legs='#f3efe4')
GRAHA_COLS = ['#f28c28', '#f3efe4', '#d7263d', '#2e8b6e', '#f6c431', '#ffffff', '#3a4a78', '#6b6b7a', '#8a5a3a']

def kchip(text, x, y, col, k=1.0): E.OVER.append(lambda c: chip(c, text, x, y, col, k))

def headpos(y, sc, T, seed=0, bob=True, seated=False):
    by = math.sin(T*2.2 + seed)*3 if bob else 0
    return y + (by - (40 if seated else 45) - 105 - 64)*sc

# ---------------- characters ----------------
def hanuman(c, x, y, sc, T, gada=True, tail=True, nogada=False, **kw):
    flip = kw.get('flip', False); s = -1 if flip else 1
    if tail:
        p = skia.Path(); p.moveTo(x - s*40*sc, y - 90*sc)
        p.cubicTo(x - s*170*sc, y - 60*sc, x - s*200*sc, y - 260*sc, x - s*(140 + 15*math.sin(T*3))*sc, y - 330*sc)
        c.drawPath(p, strokep(INK, 30*sc)); c.drawPath(p, strokep(HANUMAN['skin'], 18*sc))
    h = person(c, HANUMAN, x, y, sc, T, **kw)
    hy = headpos(y, sc, T, kw.get('seed', 0), kw.get('bob', True), kw.get('seated', False))
    mz = oval(x, hy + 40*sc, 50*sc, 36*sc); c.drawPath(mz, fillp(Color=C('#f6d2a8'))); c.drawPath(mz, strokep(INK, 4.5*sc))
    c.drawPath(oval(x, hy + 22*sc, 9*sc, 6*sc), fillp(Color=C('#7a3b1f')))
    c.save(); c.translate(x, hy); c.scale(sc, sc)
    mouth(c, 0, 46, 46, talk('HANUMAN', T) if kw.get('talk') is None else kw.get('talk', 0), kw.get('mood', 'normal'))
    c.drawLine(-8, -48, -8, -26, strokep('#d7263d', 6)); c.drawLine(8, -48, 8, -26, strokep('#d7263d', 6))
    c.restore()
    if gada and 'R' in h and not nogada:
        hx, hy2 = h['R']; gx, gy = hx + s*95*sc, hy2 - 190*sc
        capsule(hx, hy2 + 20*sc, gx, gy, 14*sc, '#9a5b2e', c, 4*sc)
        shape(c, circle(gx, gy - 10*sc, 44*sc), '#f2b731', outline=5*sc)
        for k in range(3): c.drawLine(gx - 40*sc, gy - 30*sc + k*20*sc, gx + 40*sc, gy - 30*sc + k*20*sc, strokep('#c0841a', 4*sc))
        shape(c, circle(gx, gy - 60*sc, 10*sc), '#f2b731', outline=3*sc)
    return h

def ravan(c, x, y, sc, T, mood='determined', talkv=0, **kw):
    hy = headpos(y, sc, T, kw.get('seed', 0), kw.get('bob', True), kw.get('seated', False))
    for i, s in enumerate([-1, 1, -1, 1, -1, 1, -1, 1, -1]):
        k = i // 2 + 1
        if i == 8: k = 5
        hx = x + s*(70 + 62*k)*sc*0.92; r = (52 - k*3)*sc
        shape(c, circle(hx, hy + 6*sc + k*4*sc, r), RAVAN['skin'], outline=4*sc)
        crown(c, hx, hy - r*0.7 + k*4*sc, r*1.2, r*0.7)
        eyes(c, hx, hy + k*4*sc, r*0.38, r*0.2, T + i, mood, 0, i)
        c.drawLine(hx - r*0.4, hy + r*0.45 + k*4*sc, hx + r*0.4, hy + r*0.45 + k*4*sc, strokep(INK, 4*sc))
    h = person(c, RAVAN, x, y, sc, T, talk=talkv, mood=mood, **kw)
    c.save(); c.translate(x, hy); c.scale(sc, sc)
    for s in (-1, 1):
        p = skia.Path(); p.moveTo(0, 30); p.quadTo(s*30, 18, s*56, 40); p.quadTo(s*30, 30, 0, 36); p.close()
        c.drawPath(p, fillp(Color=C('#1d1414'))); c.drawPath(p, strokep(INK, 2))
    c.restore()
    return h

def crow(c, x, y, s, T, flip=False):
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    shape(c, oval(0, -40, 46, 30), '#22232b', outline=4)
    w = skia.Path(); w.moveTo(-20, -50); w.quadTo(-10, -95 - 20*math.sin(T*8), 30, -55); w.close(); shape(c, w, '#34353f', outline=4)
    shape(c, circle(38, -70, 22), '#22232b', outline=4)
    c.drawPath(poly([(56, -76), (84, -68), (56, -62)]), fillp(Color=C('#f2b731'))); c.drawPath(poly([(56, -76), (84, -68), (56, -62)]), strokep(INK, 3))
    c.drawCircle(44, -74, 5, fillp(Color=C('#ffffff'))); c.drawCircle(45, -74, 2.5, fillp(Color=C('#111111')))
    c.drawPath(poly([(-40, -40), (-80, -30), (-44, -26)]), fillp(Color=C('#22232b')))
    for sx in (-8, 10): c.drawLine(sx, -12, sx, 4, strokep('#f2b731', 4))
    c.restore()

def shani(c, x, y, sc, T, crowon=True, hurt=0.0, **kw):
    flip = kw.get('flip', False)
    h = person(c, SHANI, x, y, sc, T, **kw)
    hy = headpos(y, sc, T, kw.get('seed', 0), kw.get('bob', True), kw.get('seated', False))
    c.save(); c.translate(x, hy); c.scale(sc, sc)
    c.drawLine(-24, -36, 24, -36, strokep('#f5f5f5', 4)); c.drawCircle(0, -30, 5, fillp(Color=C('#5b6fd6')))
    c.restore()
    if hurt > 0:   # cartoon bruises (non-gory): purple patches + plasters
        a = int(255*hurt)
        for bx, byy in [(-36, 40), (30, 120), (-20, 170)]:
            c.drawPath(oval(x + bx*sc, hy + byy*sc, 18*sc, 12*sc), fillp(Color=C('#8a4fa8', int(a*0.8))))
        for bx, byy, ang in [(40, -10, 30), (-40, 150, -20)]:
            c.save(); c.translate(x + bx*sc, hy + byy*sc); c.rotate(ang)
            r = rrect(-26*sc, -9*sc, 26*sc, 9*sc, 6*sc); c.drawPath(r, fillp(Color=C('#f3d9b1', a))); c.drawPath(r, strokep(INK, 3*sc, a))
            c.drawLine(-6*sc, 0, 6*sc, 0, strokep('#c9a87a', 3*sc, a)); c.restore()
        for i in range(3):   # dizzy stars
            ang = T*3 + i*2.1; sparkle(c, x + math.cos(ang)*80*sc, hy - 100*sc + math.sin(ang)*20*sc, 14*sc, '#ffd23f', a)
    if crowon: crow(c, x + (-150 if not flip else 150)*sc, y, 0.9*sc, T, flip=flip)
    return h

def graha(c, x, y, r, col, T, i, mood='sad'):
    shape(c, circle(x, y, r), col, outline=4)
    eyes(c, x, y - r*0.05, r*0.35, r*0.18, T + i, mood, 0, i)
    mouth(c, x, y + r*0.45, r*0.5, 0, mood)

# ---------------- places ----------------
def lanka_bg(c, T, mood='night'):
    if mood == 'night': sky(c, '#141238', '#4a2a6a'); stars(c, T, 70); sun(c, 820, 330, 60, '#fff4d0')
    else: sky(c, '#ff9b6a', '#ffd8a8'); sun(c, 760, 560, 120, '#fff1c8')
    for i, (x, w, h) in enumerate([(90, 170, 420), (260, 150, 560), (440, 210, 660), (640, 170, 500), (820, 180, 600), (1000, 150, 430)]):
        base = 960
        shape(c, rrect(x - w/2, base - h, x + w/2, base, 4), '#e8b53a' if i % 2 else '#d99a2a', outline=5, sdx=-8, sdy=0)
        dome = skia.Path(); dome.moveTo(x - w*0.42, base - h); dome.cubicTo(x - w*0.4, base - h - w*0.7, x, base - h - w*0.75, x, base - h - w*0.9)
        dome.cubicTo(x, base - h - w*0.75, x + w*0.4, base - h - w*0.7, x + w*0.42, base - h); dome.close(); shape(c, dome, '#f6cf4a', outline=5)
        for k in range(3):
            for j in range(int(h/140)):
                c.drawRect(skia.Rect(x - w/2 + 22 + k*(w - 44)/3, base - h + 50 + j*130, x - w/2 + 22 + k*(w - 44)/3 + 22, base - h + 95 + j*130),
                           fillp(Color=C('#ffe9a0' if mood == 'night' else '#7a4a2a')))
    ground(c, 950, near='#5a4a6a' if mood == 'night' else '#b98a5a', far='#7a6a8a' if mood == 'night' else '#d7b07a', flowers=False)

def court_bg(c, T):
    sky(c, '#3a1240', '#7a2a4a')
    for x in (90, 300, 780, 990):
        shape(c, rrect(x - 40, 200, x + 40, 1300, 8), '#d9a53a', outline=5, sdx=-6, sdy=0)
        shape(c, rrect(x - 60, 180, x + 60, 230, 8), '#f2c94c', outline=5)
    for i in range(8):
        c.drawPath(oval(540, 250 + i*6, 520 - i*10, 70), fillp(Color=C('#9b2335', 40)))
    p = skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 1100), skia.Point(0, 1920)], [C('#5a2a3a'), C('#2a1020')]))
    c.drawRect(skia.Rect(-200, 1100, 1300, 2600), p)

def throne_steps(c, T, n=4):
    for k in range(n):
        y = 1180 - k*70; w = 900 - k*150
        shape(c, rrect(540 - w/2, y - 70, 540 + w/2, y, 6), '#c9a24a' if k % 2 else '#e0b85a', outline=5, sdx=0, sdy=-6)
    th = skia.Path(); th.moveTo(380, 900); th.lineTo(380, 520); th.cubicTo(380, 420, 700, 420, 700, 520); th.lineTo(700, 900); th.close()
    shape(c, th, '#b8892a', outline=6)
    c.drawPath(oval(540, 560, 110, 90), fillp(Color=C('#d7263d')))

def cell_bg(c, T, light=0.0):
    c.drawRect(skia.Rect(-200, -200, 1300, 2200), fillp(Color=C('#17141f')))
    for row in range(14):
        for k in range(6):
            x0 = -80 + k*220 + (110 if row % 2 else 0); y0 = 120 + row*90
            r = rrect(x0, y0, x0 + 210, y0 + 84, 10); c.drawPath(r, fillp(Color=C('#2a2636'))); c.drawPath(r, strokep('#0e0c14', 4))
    c.drawRect(skia.Rect(-200, 1150, 1300, 2200), fillp(Color=C('#221e2c')))
    if light > 0:
        g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeRadial(skia.Point(540, 800), 700, [C('#ffd98a', int(160*light)), C('#ffd98a', 0)]))
        c.drawCircle(540, 800, 700, g)

def bars(c, broken=0.0, T=0):
    for i in range(7):
        x = 150 + i*130
        if broken > 0:
            ang = (i - 3)*25*broken; dx = (i - 3)*160*broken; dy = -300*broken*(1 - abs(i - 3)/4) + 900*broken*broken
            c.save(); c.translate(x + dx, 900 + dy); c.rotate(ang)
            capsule(0, -620, 0, 620, 22, '#6b6f7c', c, 5); c.restore()
        else:
            capsule(x, 280, x, 1520, 22, '#6b6f7c', c, 5)
    if broken == 0:
        for y in (300, 1500): capsule(100, y, 980, y, 26, '#5a5e6a', c, 5)

def oil_pot(c, x, y, s, tilt=0):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(tilt)
    shape(c, oval(0, 0, 60, 50), '#c98a2a', outline=5)
    shape(c, rrect(-34, -70, 34, -36, 10), '#d9a03a', outline=5)
    c.drawPath(oval(0, -70, 34, 10), fillp(Color=C('#f2c94c'))); c.drawPath(oval(0, -70, 34, 10), strokep(INK, 4))
    c.restore()

def oil_stream(c, x0, y0, x1, y1, T, a=255):
    p = skia.Path(); p.moveTo(x0, y0); p.quadTo(x0 + 30, (y0 + y1)/2, x1, y1)
    c.drawPath(p, strokep('#c98a1a', 16, a)); c.drawPath(p, strokep('#ffd23f', 9, a))
    for i in range(4):
        k = ((T*1.6 + i*0.25) % 1)
        c.drawCircle(lerp(x0, x1, k) + 10, lerp(y0, y1, k) + 20, 7, fillp(Color=C('#ffd23f', a)))

def shani_shila(c, x, y, s, T, oiled=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    shape(c, rrect(-140, -40, 140, 0, 8), '#8a8a96', outline=5)
    st = skia.Path(); st.moveTo(-80, -40); st.lineTo(-80, -260); st.cubicTo(-80, -330, 80, -330, 80, -260); st.lineTo(80, -40); st.close()
    shape(c, st, '#22232b', outline=6)
    c.save(); c.clipPath(st, doAntiAlias=True)
    g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeLinear([skia.Point(-60, 0), skia.Point(40, 0)], [C('#ffffff', 0), C('#ffffff', int(90*oiled)), C('#ffffff', 0)]))
    c.drawRect(skia.Rect(-80, -330, 80, -40), g); c.restore()
    for i in range(3): c.drawLine(-36, -230 + i*14, 36, -230 + i*14, strokep('#f5f5f5', 5))
    c.drawCircle(0, -200, 8, fillp(Color=C('#d7263d')))
    c.restore()

def diya(c, x, y, s, T):
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-40, -10); p.quadTo(0, 40, 40, -10); p.close(); shape(c, p, '#c2563a', outline=4)
    g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeRadial(skia.Point(0, -30), 60, [C('#ffd98a', 180), C('#ffd98a', 0)])); c.drawCircle(0, -30, 60, g)
    fl = skia.Path(); fl.moveTo(0, -60 - 4*math.sin(T*9)); fl.quadTo(14, -24, 0, -14); fl.quadTo(-14, -24, 0, -60 - 4*math.sin(T*9))
    c.drawPath(fl, fillp(Color=C('#ffb347'))); c.drawPath(fl, strokep(INK, 3))
    c.restore()

def book(c, x, y, s, label='CHALISA'):
    c.save(); c.translate(x, y); c.scale(s, s)
    for sd in (-1, 1):
        p = poly([(0, 0), (sd*170, -20), (sd*170, 190), (0, 210)]); shape(c, p, '#fff4dc', outline=5, shade=False)
        for i in range(5): c.drawLine(sd*25, 30 + i*32, sd*145, 18 + i*32, strokep('#c9a87a', 5))
    c.drawPath(poly([(-180, 200), (0, 222), (180, 200), (180, 214), (0, 236), (-180, 214)]), fillp(Color=C('#d7263d')))
    f = skia.Font(LILITA, 40); w = f.measureText(label)
    c.drawString(label, -w/2, -40, f, strokep(INK, 8)); c.drawString(label, -w/2, -40, f, fillp(Color=C('#ffd23f')))
    c.restore()

def saturn_icon(c, x, y, r, T):
    c.save(); c.translate(x, y); c.rotate(-18)
    back = skia.Path(); back.addOval(skia.Rect(-r*1.9, -r*0.45, r*1.9, r*0.45))
    c.drawPath(back, strokep(INK, 16)); c.drawPath(back, strokep('#c9b37a', 9))
    shape(c, circle(0, 0, r), '#3a4a78', outline=5)
    c.save(); c.clipRect(skia.Rect(-r*2, 0, r*2, r*0.6))
    c.drawPath(back, strokep(INK, 16)); c.drawPath(back, strokep('#c9b37a', 9)); c.restore()
    c.restore()

# ---------------- shots ----------------
def shot(c, name, u, d, T, l):
    ws = l['words']; t0 = l['start']
    def at(prefix):
        m = [t for t, w in ws if w.lower().startswith(prefix.lower())]
        return (m[0] - t0) if m else 0
    if name == 'hook':
        sky(c, '#ffb38a', '#ffe8c8'); sun(c, 800, 520, 90, '#fff1c8')
        temple(c, 540, 960, 0.85, T)
        ground(c, 950, near='#c9a87a', far='#e0c49a', flowers=False)
        c.save(); cam(c, lerp(1.12, 1.0, ease(u/0.8)), 540, 1050)
        shani_shila(c, 600, 1180, 1.25, T)
        h = person(c, DEVOTEE, 290, 1250, 0.95, T, arms=('down', 'out'), mood='normal', seed=2)
        oil_pot(c, h['R'][0] + 30, h['R'][1] - 20, 0.75, tilt=55)
        oil_stream(c, h['R'][0] + 80, h['R'][1] - 10, 590, 880, T)
        diya(c, 820, 1170, 1.0, T)
        c.restore()
        kchip('SHANIVAAR', 540, 440, '#3a4a78', ease(u/0.15))
        if u > at('kyun'): qmark(c, 860, 620, 2.4*ease((u - at('kyun'))/0.18), skia.Font(LILITA, 110))
    elif name == 'twist':
        lanka_bg(c, T, 'dusk'); rays(c, 540, 820, T, '#ffffff', 40)
        kh = at('Hanuman'); k = ease((u - kh)/0.5)
        if u < kh:
            shani_shila(c, 540, 1200, 1.3, T)
            c.drawLine(380, 560, 700, 900, strokep('#d7263d', 22)); c.drawLine(700, 560, 380, 900, strokep('#d7263d', 22))
        else:
            c.save(); c.translate(540, 1300); c.scale(0.5 + 0.5*k, 0.5 + 0.5*k); c.translate(-540, -1300)
            hanuman(c, 540, 1300, 1.45, T, arms=('bless', 'down'), mood='happy', talk=0)
            c.restore()
            kchip('HANUMAN JI', 540, 400, '#d7263d', k)
    elif name == 'ravan_court':
        court_bg(c, T); throne_steps(c, T)
        c.save(); cam(c, lerp(1.0, 1.05, u/d), 540, 900)
        ravan(c, 540, 900, 1.0, T, seated=True, arms=('down', 'out'), mood='happy')
        c.restore()
        kchip('RAAVAN', 540, 330, '#5a1a6b', ease(u/0.2))
        if u > at('navgrah'):
            k = ease((u - at('navgrah'))/0.4)
            for i in range(9):
                graha(c, 150 + i*97, 1090, 34*k, GRAHA_COLS[i], T, i)
            kchip('9 GRAH KAID', 540, 1230 - 1230 + 470, '#2a1840', k)
    elif name == 'steps':
        court_bg(c, T); throne_steps(c, T)
        c.save(); cam(c, lerp(1.0, 1.1, u/d), 540, 900)
        ravan(c, 540, 900, 1.0, T, seated=True, arms=('down', 'out'), mood='happy')
        for i in range(9):
            row = i // 5; j = i % 5
            x = 240 + j*150 + row*75; y = 1150 - row*70
            graha(c, x, y - 30, 36, GRAHA_COLS[i], T, i)
        c.restore()
        if u > at('pairon'): kchip('PAIRON KE NEECHE', 540, 330, '#2a1840', ease((u - at('pairon'))/0.2))
    elif name == 'gaze':
        court_bg(c, T)
        kn = at('nazar'); k = ease((u - kn)/0.4)
        shani(c, 300, 1330, 1.05, T, crowon=False, arms=('down', 'down'), mood='determined', seed=1)
        ravan(c, 800, 1330, 0.75, T, arms=('down', 'down'), mood='shock' if u > kn else 'happy', flip=True)
        if u > kn:
            hy = headpos(1330, 1.05, T, 1)
            for s in (-1, 1):
                c.drawLine(300 + s*30, hy, lerp(300, 790, k), lerp(hy, 780, k), strokep('#6f8cff', 10, 200))
            if u > at('bure'):
                kk = ease((u - at('bure'))/0.4)
                cloud(c, 800, 560, 1.1*kk, 235); c.drawRect(skia.Rect(0, 0, W, H), fillp(Color=C('#20183a', int(80*kk))))
                for i in range(5): c.drawLine(760 + i*20, 610, 750 + i*20, 680 + (T*300 + i*40) % 60, strokep('#8fb8ff', 4))
                kchip('BURE DIN SHURU', 540, 440, '#3a4a78', kk)
            else: kchip('SHANI KI NAZAR', 540, 440, '#3a4a78', k)
    elif name == 'ravan_angry':
        court_bg(c, T); c.drawRect(skia.Rect(0, 0, W, H), fillp(Color=C('#ff2020', 30 + int(20*math.sin(T*10)))))
        c.save(); cam(c, lerp(1.0, 1.08, u/d), 540, 1100)
        ravan(c, 540, 1330, 1.35, T, talkv=talk('RAVAN', T), arms=('down', 'point'), mood='determined')
        c.restore()
        kchip('KAID KARO!', 540, 360, '#c0392b', ease(u/0.2))
    elif name == 'prison':
        cell_bg(c, T)
        c.save(); cam(c, lerp(1.0, 1.06, u/d), 540, 1100)
        shani(c, 540, 1290, 1.45, T, crowon=False, hurt=ease(u/d)*0.8, seated=True, arms=('fold', 'fold'), mood='sad', bob=False)
        c.restore()
        bars(c)
        kchip('BARSON TAK...', 540, 440, '#2a1840', ease(u/0.2))
    elif name == 'hanuman_arrive':
        lanka_bg(c, T, 'night')
        k = ease(u/(d*0.8))
        x = lerp(-150, 540, k); y = lerp(500, 1300, k) - math.sin(k*math.pi)*350
        if k < 0.98: speedlines(c, x, y - 250, math.radians(-30), L=260)
        hanuman(c, x, y, 1.1, T, arms=('up' if k < 0.98 else 'bless', 'down'), mood='determined' if k < 0.98 else 'happy', talk=0, bob=k > 0.98)
        if u > at('doot'): kchip('RAM KE DOOT', 540, 440, '#d7263d', ease((u - at('doot'))/0.2))
        else: kchip('LANKA', 540, 440, '#d99a2a')
    elif name == 'hear':
        lanka_bg(c, T, 'night')
        kk = at('karaah')
        hanuman(c, 420, 1300, 1.2, T, arms=('down', 'up') if u > kk else ('down', 'down'), mood='shock' if u > kk else 'normal', talk=0, look=0.8)
        if u > kk:
            for i in range(3):
                r = ((u - kk)*200 + i*70) % 210 + 40
                p = skia.Path(); p.addArc(skia.Rect(900 - r, 820 - r, 900 + r, 820 + r), 150, 60)
                c.drawPath(p, strokep('#ffffff', 8, int(220*(1 - r/250))))
            kchip('AAH...', 800, 560, '#3a4a78', ease((u - kk)/0.2))
        else: kchip('SITA MAA KI KHOJ', 540, 440, '#d7263d')
    elif name == 'break':
        kb = at('jhatke'); k = ease((u - kb - 0.15)/0.5)
        cell_bg(c, T, light=k)
        shani(c, 760, 1260, 0.8, T, crowon=False, hurt=0.8, seated=True, arms=('fold', 'fold'), mood='shock' if u > kb else 'sad', bob=False)
        hanuman(c, 330, 1310, 1.15, T, arms=('down', 'out' if u > kb else 'up'), mood='determined', talk=0)
        bars(c, broken=k)
        if abs(u - kb - 0.15) < 0.2: c.drawRect(skia.Rect(0, 0, W, H), fillp(Color=C('#ffffff', int(220*(1 - abs(u - kb - 0.15)/0.2)))))
        if u > kb: kchip('EK JHATKA!', 540, 440, '#d7263d', ease((u - kb)/0.2))
    elif name == 'wounded':
        lanka_bg(c, T, 'night'); tint(c, '#000000', 60)
        c.save(); cam(c, lerp(1.0, 1.08, u/d), 540, 1100)
        shani(c, 540, 1290, 1.3, T, crowon=False, hurt=1.0, seated=True, arms=('fold', 'fold'), mood='sad', bob=False)
        c.restore()
        if u > at('dard'): kchip('DARD + GHAAV', 540, 440, '#8a4fa8', ease((u - at('dard'))/0.2))
    elif name == 'oil':
        lanka_bg(c, T, 'night')
        ks = at('sarson')
        shani(c, 700, 1290, 1.05, T, crowon=False, hurt=1.0 - 0.3*ease((u - ks)/1.5), seated=True, arms=('fold', 'fold'), mood='sad', bob=False)
        h = hanuman(c, 330, 1300, 1.05, T, arms=('down', 'out'), mood='happy', talk=0, nogada=True)
        oil_pot(c, h['R'][0] + 20, h['R'][1] - 40, 0.8, tilt=60 if u > ks else 10)
        if u > ks:
            hy = headpos(1290, 1.05, T, 0, False, True)
            oil_stream(c, h['R'][0] + 70, h['R'][1] - 30, 650, hy + 120, T)
            kchip('SARSON KA TEL', 540, 440, '#c98a1a', ease((u - ks)/0.2))
    elif name == 'healed':
        lanka_bg(c, T, 'night'); rays(c, 700, 950, T, '#ffd98a', 50)
        kg = at('gaayab'); k = ease((u - kg)/0.5)
        shani(c, 700, 1290, 1.05, T, crowon=u > kg, hurt=max(0, 0.7*(1 - ease(u/max(kg, 0.3)))), seated=True, arms=('fold', 'bless') if u > kg else ('fold', 'fold'), mood='happy' if u > kg else 'normal', bob=False)
        hanuman(c, 330, 1300, 1.05, T, arms=('down', 'down'), mood='happy', talk=0)
        for i in range(8): sparkle(c, 700 + math.cos(T*2 + i)*180, 950 + math.sin(T*2 + i)*140, 14, '#fff6c4')
        if u > kg: kchip('DARD GAAYAB!', 540, 440, '#2e8b6e', k)
    elif name in ('shani_promise', 'shani_promise2'):
        lanka_bg(c, T, 'dusk'); rays(c, 540, 760, T, '#ffffff', 35)
        c.save(); cam(c, lerp(1.0, 1.05, u/d), 540, 1150)
        shani(c, 720, 1320, 1.25, T, talk=talk('SHANI', T), arms=('bless', 'down'), mood='happy', flip=True, seed=1)
        hanuman(c, 300, 1320, 1.1, T, arms=('fold', 'fold'), mood='happy', talk=0, gada=False)
        c.restore()
        if name == 'shani_promise':
            if u > at('tel'): kchip('TEL = PEEDA KAM', 540, 440, '#3a4a78', ease((u - at('tel'))/0.2))
        else:
            kchip('HANUMAN BHAKT = SAFE', 540, 440, '#d7263d', ease(u/0.2))
    elif name == 'today':
        sky(c, '#ffcf7a', '#fff1cc'); sun(c, 540, 600, 140, '#fff6d8')
        ground(c, 950, near='#c9a87a', far='#e0c49a', flowers=False)
        kc = at('Hanuman')
        if u < kc:
            shani_shila(c, 600, 1200, 1.2, T)
            h = person(c, DEVOTEE, 290, 1250, 0.95, T, arms=('down', 'out'), mood='happy', seed=2)
            oil_pot(c, h['R'][0] + 30, h['R'][1] - 20, 0.75, tilt=55); oil_stream(c, h['R'][0] + 80, h['R'][1] - 10, 590, 900, T)
            kchip('SHANI DEV PAR TEL', 540, 440, '#3a4a78')
        else:
            temple(c, 540, 980, 0.7, T)
            hanuman(c, 760, 1300, 0.95, T, arms=('bless', 'down'), mood='happy', talk=0)
            person(c, DEVOTEE, 300, 1300, 0.85, T, arms=('fold', 'fold'), mood='happy', seed=2, talk=0.3*abs(math.sin(T*7)))
            book(c, 300, 980, 0.75)
            kchip('+ HANUMAN CHALISA', 540, 440, '#d7263d', ease((u - kc)/0.2))
    elif name == 'sadesati':
        sky(c, '#141238', '#3a2a6a'); stars(c, T, 90)
        kh = at('halka'); k = ease((u - kh)/0.8)
        saturn_icon(c, 540, 760, 120, T)
        cloud(c, 540, 1000, 1.6*(1 - k) + 0.01, int(235*(1 - k)))
        if u > kh:
            for i in range(10): sparkle(c, 540 + math.cos(T + i*0.63)*260, 760 + math.sin(T + i*0.63)*200, 14, '#fff6c4', int(255*k))
        kchip('SAADHE SAATI', 540, 440, '#3a4a78', ease(u/0.2))
        if u > kh: kchip('ASAR HALKA (MANYATA)', 540, 1090, '#2e8b6e', k)
    elif name == 'cta':
        lanka_bg(c, T, 'dusk')
        shani(c, 780, 1320, 1.0, T, arms=('bless', 'down'), mood='happy', flip=True, seed=1)
        hanuman(c, 300, 1320, 1.0, T, arms=('bless', 'down'), mood='happy', talk=0)
        tint(c, '#1b1030', 120)
        cta_cards(c, u, ease(u/0.35))
