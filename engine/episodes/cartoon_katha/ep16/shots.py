from engine import *
import engine as E
import os, importlib.util as _iu

_HERE = E.HERE
def _load(ep):
    sp = _iu.spec_from_file_location('shots_' + ep, os.path.join(_HERE, ep, 'shots.py')); m = _iu.module_from_spec(sp); sp.loader.exec_module(m); return m
E2 = _load('ep02'); E7 = _load('ep07'); E11 = _load('ep11'); E14 = _load('ep14')
headpos, diya, oil_pot, oil_stream = E7.headpos, E7.diya, E7.oil_pot, E7.oil_stream
bow = E2.bow
glow = E11.glow
heart, tear = E14.heart, E14.tear

HL = ['MANGALVAAR', 'HANUMAN', 'SINDOOR', 'KYUN', 'POORE', 'SHAREER', 'CHUTKI', 'BHOLA', 'SAWAAL', 'LANKA', 'RAM', 'AYODHYA',
      'SITA', 'MAANG', 'LAAL', 'RANG', 'UMR', 'LAMBI', 'PRASANN', 'FAAYDA', 'DIBBA', 'SIR', 'PAIR', 'NAARANGI', 'DARBAAR',
      'HANS', 'KYA', 'PRABHU', 'BHAKTI', 'AANKHEN', 'GALE', 'MUSHKIL', 'DOOR', 'SHANIVAAR', 'CHAMELI', 'CHOLA', 'HISAAB',
      'PYAAR', 'BHEJO', 'DOST', 'FOLLOW', 'MANDIR', 'BHAKT']
WIDE = {}
NUDGE = None
CTA_TITLE = 'SINDOORI BHAKTI'
CTA_BUTTONS = [('BHEJO HANUMAN BHAKT KO', '#e0337a', 820, 'plane'), ('FOLLOW KARO', '#1f6fe5', 990, 'plus')]

H_BROWN = '#c98a4a'; H_SIND = '#ff5a14'; SIND = '#e8231c'
H_BASE = dict(E7.HANUMAN)
SITA = dict(skin='#eaa77a', cloth='#e0337a', sash='#f2b731', longhair=True, hair='#1d1414', bindi=True, earring=True, legs='#e0337a')
SITA_Q = dict(SITA, crown=True)
RAM = dict(skin='#5f86c9', cloth='#f6c431', sash='#d7263d', crown=True, hair='#1d1414', earring=True, mala=True, legs='#f6c431')
DEVOTEE = dict(skin='#d99a6c', cloth='#f28c28', hair='#1d1414', legs='#f3efe4')
COURT = [dict(skin='#d99a6c', cloth='#2e8b6e', sash='#f2b731', hair='#1d1414', legs='#2e8b6e'),
         dict(skin='#e8b98a', cloth='#6b3fa0', sash='#f2b731', hair='#3a2418', beard=True, legs='#6b3fa0'),
         dict(skin='#c98a5e', cloth='#1f6fe5', sash='#f2b731', hair='#1d1414', legs='#1f6fe5'),
         dict(skin='#e0a070', cloth='#d7263d', sash='#f2b731', hair='#1d1414', legs='#d7263d')]

_NOW = [0.0]
def kchip(text, x, y, col, k=1.0):
    n = E.NUDGE
    if n and y < 420 and n[0] - 0.3 <= _NOW[0] <= n[1] + 0.3: y += 240
    E.OVER.append(lambda c: chip(c, text, x, y, col, k))

def mixc(a, b, k):
    k = max(0, min(1, k)); a = a.lstrip('#'); b = b.lstrip('#')
    return '#' + ''.join('%02x' % int(int(a[i:i+2], 16)*(1 - k) + int(b[i:i+2], 16)*k) for i in (0, 2, 4))

# ---------------- characters ----------------
def hanu(c, x, y, sc, T, orange=0.0, **kw):
    """Hanuman: natural golden-brown, or covered in sindoor (orange=1)"""
    E7.HANUMAN = dict(H_BASE, skin=mixc(H_BROWN, H_SIND, orange))
    h = E7.hanuman(c, x, y, sc, T, **kw)
    if orange > 0.05:   # sindoor sheen dots
        hy = headpos(y, sc, T, kw.get('seed', 0), kw.get('bob', True), kw.get('seated', False))
        for i in range(5):
            a = i*1.3 + T*0.4
            c.drawCircle(x + math.cos(a)*55*sc, hy - 30*sc + math.sin(a*1.7)*25*sc, 5*sc, fillp(Color=C('#ffd2a0', int(150*orange))))
    return h

def sita(c, x, y, sc, T, queen=False, maang=1.0, **kw):
    if 'talk' not in kw: kw['talk'] = talk('SITA', T)
    h = person(c, SITA_Q if queen else SITA, x, y, sc, T, **kw)
    if maang > 0 and not queen:
        hy = headpos(y, sc, T, kw.get('seed', 0), kw.get('bob', True), kw.get('seated', False))
        r = 76*sc; top = hy - r*1.02; bot = hy - r*0.5
        c.drawLine(x, top, x, lerp(top, bot, maang), strokep(SIND, 15*sc))
    return h

def ram(c, x, y, sc, T, bowon=True, **kw):
    if 'talk' not in kw: kw['talk'] = talk('RAM', T)
    flip = kw.get('flip', False); s = -1 if flip else 1
    if bowon:   # bow across the back
        hy = headpos(y, sc, T, kw.get('seed', 0), kw.get('bob', True), kw.get('seated', False))
        bow(c, x - s*70*sc, hy + 200*sc, 0.75*sc, flip=flip)
    h = person(c, RAM, x, y, sc, T, **kw)
    hy = headpos(y, sc, T, kw.get('seed', 0), kw.get('bob', True), kw.get('seated', False))
    c.drawLine(x, hy - 40*sc, x, hy - 22*sc, strokep('#d7263d', 6*sc))   # tilak
    return h

# ---------------- props / places (original art) ----------------
def dibbi(c, x, y, s, open_=1.0, a=255):
    """round sindoor box"""
    c.save(); c.translate(x, y); c.scale(s, s)
    shape(c, oval(0, 0, 90, 34), '#c9ccd6', outline=5, alpha=a)
    shape(c, rrect(-90, -60, 90, 0, 10), '#dfe2ea', outline=5, alpha=a)
    c.drawPath(oval(0, -60, 90, 30), fillp(Color=C('#b8bcc8', a))); c.drawPath(oval(0, -60, 90, 30), strokep(INK, 5, a))
    mound = skia.Path(); mound.moveTo(-78, -60); mound.quadTo(0, -60 - 70*open_, 78, -60); mound.close()
    c.drawPath(mound, fillp(Color=C(SIND, a))); c.drawPath(mound, strokep(INK, 4, a))
    for i in range(4): c.drawCircle(-40 + i*27, -22, 6, fillp(Color=C('#f2b731', a)))
    if open_ < 0.99:
        c.save(); c.translate(110, -120); c.rotate(-30 + 30*open_)
        shape(c, oval(0, 0, 92, 24), '#dfe2ea', outline=5, alpha=a); c.restore()
    c.restore()

def big_dibba(c, x, y, s, tilt=0):
    """large box held upside down for pouring"""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s)
    shape(c, rrect(-110, -90, 110, 90, 24), '#dfe2ea', outline=7)
    c.drawLine(-110, -40, 110, -40, strokep('#f2b731', 10)); c.drawLine(-110, 40, 110, 40, strokep('#f2b731', 10))
    c.drawPath(oval(0, 90, 100, 26), fillp(Color=C(SIND))); c.drawPath(oval(0, 90, 100, 26), strokep(INK, 5))
    c.restore()

def powder(c, x, y, w, h, T, dens=40, a=255, col=SIND):
    for i in range(dens):
        ph = (T*1.4 + i*0.6180339) % 1
        px = x + math.sin(i*12.9898)*w*0.5*(0.3 + ph)
        c.drawCircle(px, y + ph*h, 5 + (i % 4)*2, fillp(Color=C(col if i % 3 else '#ff8a3a', int(a*(1 - ph*0.6)))))

def bell(c, x, y, s, T, ph=0):
    sw = math.sin(T*3 + ph)*12
    c.save(); c.translate(x, y); c.rotate(sw); c.scale(s, s)
    c.drawLine(0, -120, 0, -40, strokep(INK, 6))
    p = skia.Path(); p.moveTo(-40, 30); p.quadTo(-38, -45, 0, -45); p.quadTo(38, -45, 40, 30); p.close()
    shape(c, p, '#f2b731', outline=5)
    c.drawCircle(0, 38, 10, fillp(Color=C('#c0841a'))); c.restore()

def shrine(c, T):
    """temple sanctum arch with bells"""
    sky(c, '#ffb070', '#ffe6c0'); rays(c, 540, 820, T, '#ffffff', 40)
    shape(c, rrect(-20, 1150, 1100, 2000, 0), '#b8463a', outline=0, shade=False)
    for i in range(12): c.drawLine(i*100, 1150, i*100 - 40, 1300, strokep('#9a3a30', 5))
    arch = skia.Path(); arch.moveTo(150, 1160); arch.lineTo(150, 700); arch.cubicTo(150, 420, 930, 420, 930, 700); arch.lineTo(930, 1160); arch.close()
    shape(c, arch, '#c0392b', outline=8)
    inner = skia.Path(); inner.moveTo(210, 1160); inner.lineTo(210, 720); inner.cubicTo(210, 500, 870, 500, 870, 720); inner.lineTo(870, 1160); inner.close()
    shape(c, inner, '#ffe2b0', outline=6)
    for i in range(9): c.drawCircle(190 + i*87.5, 660 - math.sin(i/8*math.pi)*190 + 10, 14, fillp(Color=C('#f2b731')))
    for i in range(7):   # marigold toran
        c.drawCircle(260 + i*93, 560 + abs(i - 3)*22, 26, fillp(Color=C('#f28c28' if i % 2 else '#ffd23f'))); c.drawCircle(260 + i*93, 560 + abs(i - 3)*22, 26, strokep(INK, 4))
    bell(c, 110, 540, 1.0, T); bell(c, 970, 540, 1.0, T, 1.4)

def palace_bg(c, T, warm=False):
    if warm: sky(c, '#ffb070', '#ffe8c4')
    else: sky(c, '#8fd0f5', '#fff1d6')
    sun(c, 860, 360, 80, '#fff4c8'); cloud(c, 230, 360, 0.8, 200)
    for i, (x, w, h) in enumerate([(120, 200, 420), (540, 330, 560), (960, 200, 420)]):
        base = 980
        shape(c, rrect(x - w/2, base - h, x + w/2, base, 4), '#fbf3e2', outline=5, sdx=-8, sdy=0)
        dome = skia.Path(); dome.moveTo(x - w*0.42, base - h); dome.cubicTo(x - w*0.4, base - h - w*0.7, x, base - h - w*0.72, x, base - h - w*0.9)
        dome.cubicTo(x, base - h - w*0.72, x + w*0.4, base - h - w*0.7, x + w*0.42, base - h); dome.close(); shape(c, dome, '#f28c28', outline=5)
        fx = x; fy = base - h - w*0.9
        c.drawLine(fx, fy, fx, fy - 90, strokep(INK, 5))
        fl = skia.Path(); fl.moveTo(fx, fy - 90); fl.lineTo(fx + 70, fy - 70 + 6*math.sin(T*4 + i)); fl.lineTo(fx, fy - 50); fl.close()
        c.drawPath(fl, fillp(Color=C('#f28c28'))); c.drawPath(fl, strokep(INK, 4))
        for k in range(3):
            ax = x - w/2 + w*(k + 0.5)/3
            ar = skia.Path(); ar.moveTo(ax - 22, base - 40); ar.lineTo(ax - 22, base - h*0.55); ar.quadTo(ax, base - h*0.68, ax + 22, base - h*0.55); ar.lineTo(ax + 22, base - 40); ar.close()
            c.drawPath(ar, fillp(Color=C('#e0a050'))); c.drawPath(ar, strokep(INK, 4))
    ground(c, 960, near='#d9b98a', far='#ead2a6', flowers=False)

def room_bg(c, T):
    sky(c, '#ffe6c8', '#fff4e4')
    shape(c, rrect(-20, 1120, 1100, 2000, 0), '#d9a066', outline=0, shade=False)
    for i in range(8): c.drawLine(0, 1160 + i*60, 1080, 1160 + i*60, strokep('#c48a52', 4))
    win = skia.Path(); win.moveTo(110, 900); win.lineTo(110, 520); win.quadTo(250, 380, 390, 520); win.lineTo(390, 900); win.close()
    shape(c, win, '#9fd8f5', outline=7); c.drawLine(250, 440, 250, 900, strokep(INK, 6)); sun(c, 320, 560, 40, '#fff4c8')
    for i in range(6): c.drawCircle(130 + i*52, 380 + abs(i - 2.5)*14, 16, fillp(Color=C('#f28c28' if i % 2 else '#ffd23f')))

def mirror(c, x, y, s, T):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawLine(0, 0, 0, 340, strokep(INK, 22)); c.drawLine(0, 0, 0, 340, strokep('#c0841a', 12))
    shape(c, rrect(-110, 330, 110, 370, 12), '#c0841a', outline=5)
    shape(c, oval(0, -100, 170, 220), '#f2b731', outline=7)
    g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeLinear([skia.Point(-140, -300), skia.Point(140, 100)], [C('#e8f6ff'), C('#9fc8e0')]))
    c.drawPath(oval(0, -100, 140, 190), g); c.drawPath(oval(0, -100, 140, 190), strokep(INK, 5))
    c.drawLine(-60, -200, 20, -260, strokep('#ffffff', 12)); c.drawLine(-70, -150, -30, -180, strokep('#ffffff', 8))
    c.restore()

def throne(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    shape(c, rrect(-200, -470, 200, -20, 40), '#f2b731', outline=7)
    shape(c, rrect(-160, -430, 160, -60, 30), '#d7263d', outline=5)
    shape(c, rrect(-240, -60, 240, 20, 14), '#c0841a', outline=6)
    for k in (-1, 1): shape(c, circle(k*200, -470, 34), '#f2b731', outline=5)
    c.restore()

def chhatra(c, x, y, s, T):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawLine(0, 0, 0, 160, strokep(INK, 10))
    p = skia.Path(); p.moveTo(-200, 60); p.quadTo(0, -120, 200, 60); p.close(); shape(c, p, '#ffffff', outline=6)
    for i in range(9): c.drawCircle(-180 + i*45, 66, 10, fillp(Color=C('#f2b731')))
    c.restore()

def darbar_bg(c, T):
    sky(c, '#ffd9a8', '#fff1d8')
    for x in (70, 270, 810, 1010):
        shape(c, rrect(x - 40, 160, x + 40, 1180, 8), '#c0392b', outline=5, sdx=-6, sdy=0)
        for k in range(5): c.drawLine(x - 40, 300 + k*190, x + 40, 300 + k*190, strokep('#f2b731', 10))
        shape(c, rrect(x - 60, 140, x + 60, 190, 8), '#f2b731', outline=5)
    for i in range(10): c.drawCircle(60 + i*107, 230 + abs(i - 4.5)*10, 22, fillp(Color=C('#f28c28' if i % 2 else '#ffd23f')))
    p = skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 1150), skia.Point(0, 1920)], [C('#c98a5a'), C('#8a5a3a')]))
    c.drawRect(skia.Rect(-200, 1150, 1300, 2600), p)
    shape(c, rrect(330, 1150, 750, 2000, 0), '#b8263a', outline=0, shade=False)   # red carpet

def shrine_murti(c, x, y, sc, T):
    """temple idol: Hanuman covered in sindoor, with silver eyes"""
    glow(c, x, y - 260*sc, 300*sc, '#ffd2a0', 150)
    hanu(c, x, y, sc, T, orange=1.0, arms=('bless', 'down'), mood='happy', talk=0, bob=False)

# ---------------- shots ----------------
def shot(c, name, u, d, T, l):
    _NOW[0] = T
    ws = l['words']; t0 = l['start']
    def at(prefix):
        m = [t for t, w in ws if w.lower().strip("'.,!?").startswith(prefix.lower())]
        return (m[0] - t0) if m else 0
    if name == 'hook':
        shrine(c, T)
        c.save(); cam(c, lerp(1.15, 1.0, ease(u/1.0)), 540, 1000)
        shrine_murti(c, 600, 1200, 1.05, T)
        h = person(c, DEVOTEE, 250, 1260, 0.9, T, arms=('down', 'out'), mood='happy', seed=2, talk=0)
        dibbi(c, h['R'][0] + 30, h['R'][1] - 10, 0.55)
        powder(c, h['R'][0] + 90, h['R'][1] - 40, 80, 220, T, 14)
        diya(c, 820, 1170, 0.9, T)
        c.restore()
        kchip('MANGALVAAR', 540, 400, '#d7263d', ease(u/0.15))
        if u > at('kyun'): qmark(c, 880, 700, 2.2*ease((u - at('kyun'))/0.18), skia.Font(LILITA, 110))
        tp = at('poore')
        if u > tp: kchip('POORE SHAREER PAR?', 540, 520, '#f28c28', ease((u - tp)/0.2))
    elif name == 'twist':
        sky(c, '#2a1240', '#7a2a4a'); rays(c, 540, 760, T, '#ffb070', 40)
        tc = at('chutki'); th = at('Hanuman')
        k = ease((u - tc)/0.3) if u > tc else 0.3
        glow(c, 540, 700, 320, '#ffb070', 160*k)
        dibbi(c, 540, 820, 1.6*(0.6 + 0.4*k), 1.0)
        for i in range(8): sparkle(c, 540 + math.cos(T*1.5 + i*0.8)*280, 720 + math.sin(T*2 + i)*110, 12, '#ffe2a8', int(255*k))
        kchip('EK CHUTKI SINDOOR', 540, 400, '#d7263d', k if u > tc else 0)
        if u > th:
            kh = ease((u - th)/0.35)
            c.saveLayerAlpha(None, int(255*kh))
            hanu(c, 740, 1300, 0.85, T, arms=('down', 'point'), mood='shock', talk=0, gada=False, flip=True)
            c.restore()
            qmark(c, 740, 900, 1.4*kh, skia.Font(LILITA, 110))
            kchip('BHOLA SA SAWAAL', 540, 520, '#f28c28', kh)
    elif name == 'ayodhya':
        palace_bg(c, T)
        c.save(); cam(c, lerp(1.0, 1.08, u/d), 540, 1100)
        ram(c, 470, 1260, 1.0, T, mood='happy', arms=('bless', 'down'), talk=0)
        sita(c, 680, 1260, 0.95, T, queen=True, mood='happy', arms=('fold', 'fold'), talk=0, seed=2)
        th = at('Hanuman')
        if u > th:
            kh = ease((u - th)/0.5)
            hanu(c, lerp(-150, 210, kh), 1280, 0.95, T*(1 + 1.5*(1 - kh)), arms=('fold', 'fold'), mood='happy', talk=0, gada=False)
        c.restore()
        kchip('AYODHYA', 540, 400, '#f28c28', ease(u/0.2))
        if u > at('Lanka') and u < th: kchip('LANKA VIJAY KE BAAD', 540, 520, '#1f6fe5', ease((u - at('Lanka'))/0.2))
        if u > th: kchip('HANUMAN JI BHI', 540, 520, '#d7263d', ease((u - th)/0.2))
    elif name == 'mirror':
        room_bg(c, T)
        ts = at('sindoor')
        mirror(c, 860, 880, 0.95, T)
        sita(c, 640, 1270, 1.05, T, mood='happy', arms=('down', 'up'), look=1.0, talk=0, maang=ease((u - ts)/0.6) if u > ts else 0)
        dibbi(c, 860, 1250, 0.55)
        tsi = at('Sita')
        kp = ease(u/0.8)
        hanu(c, lerp(-200, 160, kp), 1290, 0.95, T, arms=('down', 'down'), mood='shock' if u > ts else 'normal', look=1.0, talk=0, gada=False)
        kchip('EK SUBAH', 540, 400, '#1f6fe5', ease(u/0.2))
        if u > tsi: kchip('SITA MAA', 540, 520, '#e0337a', ease((u - tsi)/0.2))
        if u > ts: kchip('MAANG MEIN SINDOOR', 540, 400, '#d7263d', ease((u - ts)/0.2))
    elif name == 'ask':
        room_bg(c, T)
        c.save(); cam(c, 1.1, 540, 1000)
        mirror(c, 900, 880, 0.9, T)
        sita(c, 700, 1270, 1.0, T, mood='happy', arms=('down', 'down'), look=-1.0, talk=0, flip=True)
        hanu(c, 290, 1290, 1.05, T, arms=('down', 'point'), mood='normal', look=1.0, gada=False)
        c.restore()
        tl = at('laal')
        if u > tl: kchip('YE LAAL RANG KYUN?', 540, 400, '#d7263d', ease((u - tl)/0.2))
    elif name == 'answer':
        room_bg(c, T)
        c.save(); cam(c, 1.12, 640, 1000)
        sita(c, 690, 1270, 1.05, T, mood='happy', arms=('down', 'bless'), look=-1.0, flip=True)
        hanu(c, 280, 1290, 1.0, T, arms=('fold', 'fold'), mood='normal', look=1.0, talk=0, gada=False)
        c.restore()
        tu = at('umr'); tp = at('prasann')
        if u > tu:
            kchip('PRABHU KI LAMBI UMR', 540, 400, '#e0337a', ease((u - tu)/0.2))
            heart(c, 690, 760 + math.sin(T*3)*10, 1.0*ease((u - tu)/0.3))
        if u > tp: kchip('AUR KHUSHI', 540, 520, '#2e8b6e', ease((u - tp)/0.2))
    elif name == 'think':
        sky(c, '#ffe6c8', '#fff4e4')
        c.save(); cam(c, lerp(1.05, 1.2, u/d), 540, 1050)
        hanu(c, 540, 1320, 1.25, T, arms=('down', 'fold'), mood='normal', look=0.6, talk=0, gada=False)
        c.restore()
        for i, (bx, by, br) in enumerate([(700, 860, 18), (750, 790, 26)]): c.drawCircle(bx, by, br, fillp(Color=C('#ffffff'))); c.drawCircle(bx, by, br, strokep(INK, 4))
        b = oval(800, 640, 190, 110); c.drawPath(b, fillp(Color=C('#ffffff'))); c.drawPath(b, strokep(INK, 5))
        dibbi(c, 720, 690, 0.45)
        tc = at('chutki')
        if u > tc:
            f = skia.Font(LILITA, 90); k = ease((u - tc)/0.3)
            c.drawString('= ?!', 800, 690, f, strokep(INK, 10)); c.drawString('= ?!', 800, 690, f, fillp(Color=C('#ffd23f', int(255*k))))
            kchip('CHUTKI BHAR = ITNA?', 540, 400, '#f28c28', k)
        else: kchip('SOCH MEIN', 540, 400, '#6b3fa0', ease(u/0.2))
    elif name == 'idea':
        sky(c, '#ffd28a', '#fff1cc'); rays(c, 540, 900, T, '#ffffff', 55)
        c.save(); cam(c, lerp(1.2, 1.05, ease(u/0.6)), 540, 1050)
        hanu(c, 540, 1320, 1.25, T, arms=('up', 'down'), mood='happy', gada=False)
        c.restore()
        for i in range(8): sparkle(c, 540 + math.cos(T*2 + i*0.785)*330, 820 + math.sin(T*2 + i*0.785)*160, 14, '#fff1a8')
        tp = at('poore')
        if u > tp: kchip('POORE SHAREER PAR!', 540, 400, '#d7263d', ease((u - tp)/0.2))
        tl = at('lambi')
        if u > tl: kchip('AUR LAMBI UMR!', 540, 520, '#1f6fe5', ease((u - tl)/0.2))
    elif name == 'cover':
        room_bg(c, T)
        td = at('dibba'); tu = at('udel')
        pour = ease((u - td)/0.4) if u > td else 0
        orange = ease((u - td)/(max(0.6, d - td - 0.3))) if u > td else 0
        c.save(); cam(c, 1.05, 540, 1000)
        hy = headpos(1320, 1.15, T)
        hanu(c, 540, 1320, 1.15, T, orange=orange, arms=('up', 'up'), mood='happy', talk=0, gada=False)
        big_dibba(c, 540 + 30*math.sin(T*3)*pour, hy - 280 - (1 - pour)*200, 0.85, 40*(1 - pour))
        if pour > 0: powder(c, 540, hy - 190, 340, 820, T, 110, int(255*pour))
        c.restore()
        kchip('POORA DIBBA!', 540, 400, '#d7263d', ease((u - td)/0.2) if u > td else 0)
        if u > at('sir'): kchip('SIR SE PAIR TAK', 540, 520, '#f28c28', ease((u - at('sir'))/0.2))
    elif name == 'arrive':
        darbar_bg(c, T)
        chhatra(c, 720, 560, 0.9, T)
        throne(c, 720, 1180, 0.85)
        ram(c, 720, 1150, 0.9, T, seated=True, mood='happy', arms=('down', 'down'), talk=0, bob=False, bowon=False)
        sita(c, 960, 1260, 0.8, T, queen=True, mood='happy', arms=('fold', 'fold'), talk=0, seed=2)
        k = ease(min(1, u/2.2))
        hanu(c, lerp(-160, 300, k), 1300, 1.0, T*(1 + (1 - k)*1.6), orange=1.0, arms=('down', 'down'), mood='happy', talk=0, gada=False)
        tn = at('naarangi')
        if u > tn: kchip('POORE NAARANGI!', 540, 400, '#f28c28', ease((u - tn)/0.2))
        tr = at('Ram')
        if u > tr: kchip('RAM DARBAAR', 540, 520, '#d7263d', ease((u - tr)/0.2))
    elif name == 'laugh':
        darbar_bg(c, T)
        tpar = at('Par')
        for i, (cx, cy) in enumerate([(150, 1170), (360, 1150), (720, 1150), (930, 1170)]):
            person(c, COURT[i], cx, cy, 0.72, T, mood='happy', arms=('down', 'out' if i % 2 else 'down'), seed=i,
                   talk=(0.6*abs(math.sin(T*9 + i)) if u < tpar + 0.4 else 0), flip=i >= 2)
        hanu(c, 540, 1320, 1.0, T, orange=1.0, arms=('fold', 'fold'), mood='happy', talk=0, gada=False)
        if u < tpar:
            f = skia.Font(LILITA, 80)
            for i, (hx, hy) in enumerate([(130, 760), (720, 740)]):
                yy = hy - 20*abs(math.sin(T*6 + i)); c.drawString('HA HA!', hx, yy, f, strokep(INK, 10)); c.drawString('HA HA!', hx, yy, f, fillp(Color=C('#ffd23f')))
            kchip('DARBAAR HANS PADA', 540, 400, '#6b3fa0', ease(u/0.2))
        else:
            kchip('SHRI RAM: YE KYA?', 540, 400, '#1f6fe5', ease((u - tpar)/0.2))
    elif name == 'reply':
        darbar_bg(c, T)
        c.save(); cam(c, 1.12, 540, 1000)
        ram(c, 790, 1270, 0.95, T, mood='happy', arms=('down', 'down'), look=-1.0, talk=0, flip=True)
        hanu(c, 330, 1300, 1.05, T, orange=1.0, arms=('fold', 'fold'), mood='happy', look=1.0, gada=False)
        c.restore()
        tc = at('chutki'); tm = at('maine')
        if u > tc and u < tm: kchip('MAA: CHUTKI BHAR', 540, 400, '#e0337a', ease((u - tc)/0.2))
        if u > tm: kchip('MAIN: POORA!', 540, 400, '#f28c28', ease((u - tm)/0.2)); kchip('AAPKE LIYE', 540, 520, '#d7263d', ease((u - tm)/0.2))
    elif name == 'hug':
        darbar_bg(c, T)
        tg = at('gale')
        g = ease((u - tg)/0.5) if u > tg else 0
        c.save(); cam(c, lerp(1.08, 1.2, u/d), 540, 1050)
        hanu(c, lerp(330, 450, g), 1300, 1.0, T, orange=1.0, arms=('fold', 'fold') if g < 0.5 else ('out', 'out'), mood='happy', look=1.0, talk=0, gada=False)
        ram(c, lerp(790, 640, g), 1270, 0.95, T, mood='happy' if u > tg else 'sad', arms=('out', 'out') if g > 0.3 else ('down', 'down'), look=-1.0, talk=0, flip=True, bowon=False)
        ta = at('aankhen')
        if u > ta:
            for k in range(2): tear(c, lerp(790, 640, g) + (k*2 - 1)*30, headpos(1270, 0.95, T) - 10, ((T*0.9 + k*0.5) % 1))
        c.restore()
        kchip('BHOLI BHAKTI', 540, 400, '#e0337a', ease(u/0.2))
        if u > tg:
            for i in range(4):
                ph = (T*0.7 + i/4) % 1
                heart(c, 440 + i*70, 820 - ph*260, 0.9, int(255*(1 - ph)))
            kchip('GALE LAGA LIYA', 540, 520, '#d7263d', ease((u - tg)/0.2))
    elif name == 'bless':
        palace_bg(c, T, warm=True); rays(c, 720, 800, T, '#fff2b0', 60)
        glow(c, 330, 950, 300, '#fff2b0', 170)
        hanu(c, 330, 1300, 1.0, T, orange=1.0, arms=('fold', 'fold'), mood='happy', look=1.0, talk=0, gada=False)
        ram(c, 760, 1270, 1.0, T, mood='happy', arms=('down', 'bless'), look=-1.0, flip=True)
        for i in range(8): sparkle(c, 330 + math.cos(T*2 + i*0.785)*220, 880 + math.sin(T*2.4 + i)*150, 12, '#fff1a8')
        kchip('VARDAAN', 540, 400, '#f2b731', ease(u/0.2))
        tm = at('mushkil')
        if u > tm: kchip('HAR MUSHKIL DOOR', 540, 520, '#2e8b6e', ease((u - tm)/0.2))
    elif name == 'today':
        shrine(c, T)
        tm = at('Mangalvaar'); tc = at('chameli')
        shrine_murti(c, 600, 1200, 0.95, T)
        h = person(c, DEVOTEE, 250, 1260, 0.9, T, arms=('down', 'out'), mood='happy', seed=2, talk=0)
        if u > tc:
            oil_pot(c, h['R'][0] + 30, h['R'][1] - 20, 0.7, tilt=55)
            oil_stream(c, h['R'][0] + 80, h['R'][1] - 10, 560, 900, T)
        else:
            dibbi(c, h['R'][0] + 30, h['R'][1] - 10, 0.55)
        diya(c, 840, 1170, 0.9, T)
        if u < tm: kchip('MANYATA HAI', 540, 400, '#6b3fa0', ease(u/0.2))
        else: kchip('MANGALVAAR + SHANIVAAR', 540, 400, '#d7263d', ease((u - tm)/0.2))
        if u > tc: kchip('CHAMELI TEL + SINDOOR', 540, 520, '#f28c28', ease((u - tc)/0.2))
    elif name == 'moral':
        sky(c, '#ffcf7a', '#fff1cc'); rays(c, 540, 820, T, '#ffffff', 50)
        ground(c, 1150, flowers=True, near='#8fc15a', far='#b5d77a')
        glow(c, 540, 900, 380, '#fff2b0', 150)
        hanu(c, 540, 1300, 1.2, T, orange=1.0, arms=('fold', 'fold'), mood='happy', talk=0)
        tb = at('bas')
        heart(c, 540, 600 + math.sin(T*3)*10, 1.4*(ease((u - tb)/0.3) if u > tb else 0.001))
        kchip('BHAKTI MEIN HISAAB NAHI', 540, 400, '#6b3fa0', ease(u/0.2))
        if u > tb: kchip('BAS PYAAR', 540, 520, '#e0337a', ease((u - tb)/0.2))
    elif name == 'cta':
        c.save(); cam(c, 1.15, 540, 900)
        shrine(c, T)
        shrine_murti(c, 540, 1200, 0.95, T)
        c.restore()
        tint(c, '#1b1030', 120)
        cta_cards(c, u, ease(u/0.35))
