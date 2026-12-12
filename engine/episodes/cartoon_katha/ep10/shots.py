from engine import *
import engine as E
import os, importlib.util as _iu

_HERE = E.HERE
def _load(ep):
    sp = _iu.spec_from_file_location('shots_' + ep, os.path.join(_HERE, ep, 'shots.py')); m = _iu.module_from_spec(sp); sp.loader.exec_module(m); return m
E2 = _load('ep02'); E7 = _load('ep07'); E9 = _load('ep09')
hero, bow, arrow, battlefield_bg, soldiers, temple = E2.hero, E2.bow, E2.arrow, E2.battlefield_bg, E2.soldiers, E2.temple
KRISHNA, ARJUN = E2.KRISHNA, E9.ARJUN
hanuman, headpos = E7.hanuman, E7.headpos

HL = ['ARJUN', 'RATH', 'JHANDE', 'HANUMAN', 'KYUN', 'RAAKH', 'RAMESHWARAM', 'RAM', 'SETU', 'GHAMAND', 'TEERON', 'PUL',
      'BANDAR', 'TOOT', 'KRISHNA', 'ZOR', 'NAHI', 'KACHHUA', 'VISHAAL', 'SHRI', 'ATHAARAH', 'DIVYA', 'ASTRA', 'UTRO',
      'ANTARDHAAN', 'DHOO-DHOO', 'JAL', 'RAKSHA', 'GITA', 'JAYANTI', 'DECEMBER', 'DOST', 'BHEJO', 'FOLLOW']
WIDE = {}
NUDGE = None
CTA_TITLE = 'ANDEKHI RAKSHA'
CTA_BUTTONS = [('BHEJO USS DOST KO', '#e0337a', 820, 'plane'), ('FOLLOW KARO', '#1f6fe5', 990, 'plus')]

VANAR = dict(skin='#b9875a', cloth='#8a6a4a', hair='#5a3a22', legs='#8a6a4a')

def kchip(text, x, y, col, k=1.0): E.OVER.append(lambda c: chip(c, text, x, y, col, k))

def halo(c, x, y, r, col='#fff2b0', a=200):
    g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), r, [C(col, a), C(col, 0)])); c.drawCircle(x, y, r, g)

# ---------------- characters ----------------
def krishna(c, x, y, sc, T, **kw): return hero(c, KRISHNA, x, y, sc, T, **kw)

def arjun(c, x, y, sc, T, bowon=True, drawn=0.0, **kw):
    h = hero(c, ARJUN, x, y, sc, T, **kw)
    if bowon and 'L' in h:
        hx, hy = h['L']; bow(c, hx - (10 if not kw.get('flip') else -10)*sc, hy - 10*sc, 0.7*sc, drawn=drawn, flip=not kw.get('flip', False))
    return h

def vanar(c, x, y, sc, T, mood='happy', talkv=0.0, **kw):
    """small old monkey (Hanuman in disguise): no crown, no gada, droopy tail"""
    flip = kw.get('flip', False); s = -1 if flip else 1
    p = skia.Path(); p.moveTo(x - s*30*sc, y - 80*sc)
    p.cubicTo(x - s*150*sc, y - 40*sc, x - s*170*sc, y - 200*sc, x - s*(120 + 12*math.sin(T*3))*sc, y - 230*sc)
    c.drawPath(p, strokep(INK, 26*sc)); c.drawPath(p, strokep(VANAR['skin'], 15*sc))
    h = person(c, VANAR, x, y, sc, T, mood=mood, talk=0, **kw)
    hy = headpos(y, sc, T, kw.get('seed', 0), kw.get('bob', True), kw.get('seated', False))
    for ex in (-1, 1):   # round monkey ears
        shape(c, circle(x + ex*70*sc, hy + 5*sc, 22*sc), '#d9a77a', outline=4*sc)
    mz = oval(x, hy + 40*sc, 48*sc, 34*sc); c.drawPath(mz, fillp(Color=C('#ecc9a0'))); c.drawPath(mz, strokep(INK, 4.5*sc))
    c.drawPath(oval(x, hy + 22*sc, 9*sc, 6*sc), fillp(Color=C('#5a3a22')))
    c.save(); c.translate(x, hy); c.scale(sc, sc)
    mouth(c, 0, 46, 42, talkv, mood)
    for i in range(3): c.drawLine(-30, -40 + i*9, 30, -40 + i*9, strokep('#e8e2d2', 3))   # grey brow tufts = old
    c.restore()
    return h

def turtle(c, x, y, s, T, glow=0.0, a=255):
    c.save(); c.translate(x, y); c.scale(s, s)
    if glow > 0: halo(c, 0, -40, 520, '#bfe8ff', int(200*glow))
    for fx, fy in [(-230, 40), (230, 40), (-170, 110), (170, 110)]:   # flippers
        shape(c, oval(fx, fy, 70, 34), '#7fbf8a', outline=5, alpha=a)
    shape(c, oval(330, 10, 80, 60), '#7fbf8a', outline=5, alpha=a)   # head
    c.drawCircle(350, -5, 12, fillp(Color=C('#ffffff', a))); c.drawCircle(354, -5, 6, fillp(Color=C('#111111', a)))
    p = skia.Path(); p.moveTo(380, 30); p.quadTo(395, 40, 405, 26); c.drawPath(p, strokep(INK, 4, a))
    sh = skia.Path(); sh.moveTo(-300, 60); sh.cubicTo(-300, -170, 300, -170, 300, 60); sh.close()
    shape(c, sh, '#3f8f6a', outline=7, alpha=a)
    for i in range(-2, 3):   # gold hex pattern
        hx = i*105; hy = -30 + abs(i)*18
        hexp = poly([(hx + 42*math.cos(k*math.pi/3), hy + 34*math.sin(k*math.pi/3)) for k in range(6)])
        c.drawPath(hexp, fillp(Color=C('#5fb08a', a))); c.drawPath(hexp, strokep('#f2b731', 5, a))
    c.drawPath(oval(0, 60, 300, 22), fillp(Color=C('#e8d8a0', a))); c.drawPath(oval(0, 60, 300, 22), strokep(INK, 5, a))
    c.restore()

def flag_icon(c, x, y, r, a=255):
    """small Hanuman face on the flag"""
    shape(c, circle(x, y, r), '#e8783a', outline=max(2, r*0.08), alpha=a)
    c.drawPath(oval(x, y + r*0.35, r*0.55, r*0.4), fillp(Color=C('#f6d2a8', a)))
    for s in (-1, 1): c.drawCircle(x + s*r*0.3, y - r*0.15, r*0.11, fillp(Color=C('#1d1414', a)))
    c.drawLine(x, y - r*0.75, x, y - r*0.45, strokep('#d7263d', r*0.1, a))

def horse(c, x, y, s, T, run=1.0, flip=False):
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    ph = T*9*run
    for i, (lx, o) in enumerate([(-80, 0), (-60, 1.5), (60, 3), (80, 4.5)]):
        sw = math.sin(ph + o)*28*run
        capsule(lx, -110, lx + sw, -10, 16, '#e9e4da' if i % 2 else '#f6f2ea', c, 4)
    shape(c, oval(0, -150, 130, 60), '#f6f2ea', outline=6)
    nk = poly([(90, -190), (150, -300), (190, -280), (130, -150)]); shape(c, nk, '#f6f2ea', outline=6)
    shape(c, oval(185, -295, 55, 32), '#f6f2ea', outline=6)
    c.drawCircle(190, -305, 7, fillp(Color=C('#111111')))
    for k in range(4): c.drawLine(120 + k*14, -260 + k*24, 100 + k*14, -230 + k*24, strokep('#c9a24a', 12))
    c.drawPath(poly([(160, -330), (170, -360), (182, -325)]), fillp(Color=C('#f6f2ea'))); c.drawPath(poly([(160, -330), (170, -360), (182, -325)]), strokep(INK, 4))
    t = skia.Path(); t.moveTo(-125, -170); t.quadTo(-190, -150 + 10*math.sin(ph), -175, -80); c.drawPath(t, strokep(INK, 20)); c.drawPath(t, strokep('#d8cfc0', 12))
    c.drawLine(80, -230, 200, -270, strokep('#d7263d', 6))
    c.restore()

def flames(c, x, y, w, h, T, a=255):
    for layer, (col, k) in enumerate([('#d7263d', 1.0), ('#f28c28', 0.75), ('#ffd23f', 0.48)]):
        p = skia.Path(); n = 7; p.moveTo(x - w/2*k, y)
        for i in range(n):
            fx = x - w/2*k + (i + 0.5)*w*k/n
            fh = h*k*(0.6 + 0.4*math.sin(T*11 + i*1.7 + layer)) * (1 - abs(i - n/2 + 0.5)/n*0.9)
            p.lineTo(fx - w*k/n*0.25, y - fh*0.5); p.lineTo(fx, y - fh); p.lineTo(fx + w*k/n*0.25, y - fh*0.5)
        p.lineTo(x + w/2*k, y); p.close()
        c.drawPath(p, fillp(Color=C(col, a)))
        if layer == 0: c.drawPath(p, strokep(INK, 4, a))

def smoke(c, x, y, T, a=200):
    for i in range(6):
        ph = (T*0.5 + i/6) % 1
        c.drawCircle(x + math.sin(i*2.1 + T)*60*ph, y - ph*520, 40 + 70*ph, fillp(Color=C('#6b6470', int(a*(1 - ph)))))

def chariot(c, x, y, s, T, riders=None, flag=1.0, burn=0.0, horses=True, run=1.0, ash=0.0):
    """side view, facing right. y = ground line under the wheels."""
    if horses:
        for hx, hy in [(x + 330*s, y + 10*s), (x + 420*s, y - 10*s)]: horse(c, hx, hy, 0.7*s, T, run)
        c.drawLine(x + 120*s, y - 150*s, x + 330*s, y - 150*s, strokep(INK, 14*s)); c.drawLine(x + 120*s, y - 150*s, x + 330*s, y - 150*s, strokep('#9a5b2e', 8*s))
    if ash > 0.99:
        for i in range(9): c.drawPath(oval(x - 160*s + i*38*s, y - 8*s, 40*s, 14*s), fillp(Color=C('#4a4450')))
        c.drawPath(oval(x, y - 4*s, 240*s, 26*s), fillp(Color=C('#3a343f'))); return
    pole_top = y - 700*s
    c.drawLine(x - 150*s, y - 200*s, x - 150*s, pole_top, strokep(INK, 16*s)); c.drawLine(x - 150*s, y - 200*s, x - 150*s, pole_top, strokep('#c9a24a', 9*s))
    if flag > 0:
        wv = math.sin(T*5)*16*s
        fp = skia.Path(); fp.moveTo(x - 150*s, pole_top); fp.quadTo(x + 10*s, pole_top + 10*s + wv, x + 120*s, pole_top + 70*s)
        fp.quadTo(x + 10*s, pole_top + 120*s - wv, x - 150*s, pole_top + 150*s); fp.close()
        c.drawPath(fp, fillp(Color=C('#f28c28', int(255*flag)))); c.drawPath(fp, strokep(INK, 5*s, int(255*flag)))
        flag_icon(c, x - 40*s, pole_top + 72*s + wv*0.3, 42*s, int(255*flag))
    if riders: riders(c)
    body = skia.Path(); body.moveTo(x - 240*s, y - 330*s); body.lineTo(x + 140*s, y - 300*s); body.lineTo(x + 170*s, y - 140*s); body.lineTo(x - 240*s, y - 140*s); body.close()
    shape(c, body, '#c9892a', outline=7*s)
    for i in range(4): c.drawCircle(x - 190*s + i*105*s, y - 235*s, 18*s, fillp(Color=C('#f2c94c'))); c.drawCircle(x - 190*s + i*105*s, y - 235*s, 18*s, strokep(INK, 4*s))
    c.drawLine(x - 240*s, y - 300*s, x + 150*s, y - 280*s, strokep('#f2c94c', 8*s))
    for wx in (x - 150*s, x + 60*s):
        shape(c, circle(wx, y - 115*s, 115*s), '#7a4a2a', outline=8*s, shade=False)
        c.drawCircle(wx, y - 115*s, 85*s, fillp(Color=C('#00000000'))); c.drawCircle(wx, y - 115*s, 88*s, strokep('#c9a24a', 10*s))
        ang = T*4*run
        for k in range(8):
            a2 = ang + k*math.pi/4
            c.drawLine(wx, y - 115*s, wx + math.cos(a2)*88*s, y - 115*s + math.sin(a2)*88*s, strokep('#c9a24a', 7*s))
        shape(c, circle(wx, y - 115*s, 20*s), '#f2c94c', outline=4*s, shade=False)
    if burn > 0:
        a = int(255*min(1, burn*2))
        smoke(c, x - 40*s, y - 500*s, T, int(180*min(1, burn*2)))
        flames(c, x - 40*s, y - 60*s, 560*s*min(1, 0.4 + burn), 620*s*min(1, 0.3 + burn), T, a)

def riders_two(T, ks=0.0, ka=0.0, kmood='happy', amood='normal', ktalk=0.0, aarms=('down', 'down'), karms=('hold', 'hold'), x=540, y=1250, s=1.0, arjun_on=True, krishna_on=True):
    def f(c):
        if arjun_on: arjun(c, x - 110*s, y - 290*s, 0.72*s, T, mood=amood, arms=aarms, seed=3)
        if krishna_on: krishna(c, x + 70*s, y - 290*s, 0.72*s, T, mood=kmood, arms=karms, talk=ktalk, seed=1)
    return f

# ---------------- places ----------------
def sea_bg(c, T, mood='day', gopuram=True):
    if mood == 'day': sky(c, '#7fc6ee', '#fde9c4'); sun(c, 820, 470, 80, '#fff4c8')
    else: sky(c, '#f19a7a', '#ffd6a0'); sun(c, 540, 820, 130, '#ffe2a8')
    for i, (cx, cy, cs) in enumerate([(180, 330, 0.9), (900, 270, 0.7)]): cloud(c, ((cx + T*14*(1 + i*0.3)) % 1400) - 160, cy, cs, 235)
    p = skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 860), skia.Point(0, 1500)], [C('#4fa8d8'), C('#1f6fa8')]))
    c.drawRect(skia.Rect(-600, 860, 1700, 2600), p)
    for i in range(9):
        yy = 900 + i*70; off = (T*40*(1 + i*0.2)) % 160
        for k in range(-1, 9):
            xx = k*160 + off - 80
            w = skia.Path(); w.moveTo(xx, yy); w.quadTo(xx + 40, yy - 14, xx + 80, yy); c.drawPath(w, strokep('#bfe6ff', 4, 160))
    if gopuram:
        c.save(); c.translate(120, 880); c.scale(0.8, 0.8)
        for k in range(6):
            w = 220 - k*30; shape(c, rrect(-w/2, -90 - k*80, w/2, -k*80, 4), '#e8c58a' if k % 2 else '#f2d49a', outline=5)
        shape(c, circle(0, -580, 26), '#f2b731', outline=5)
        c.restore()

def shore(c, y=1280):
    p = skia.Path(); p.moveTo(-200, y); p.quadTo(540, y - 70, 1300, y); p.lineTo(1300, 2200); p.lineTo(-200, 2200); p.close()
    c.drawPath(p, fillp(Color=C('#ead2a0'))); c.drawPath(p, strokep(INK, 5))

def setu_stones(c, T, n=14):
    for i in range(n):
        k = i/(n - 1); x = lerp(560, 960, k); y = lerp(1160, 880, k); r = lerp(46, 14, k)
        shape(c, oval(x, y, r*1.4, r*0.8), '#9a9aa8', outline=max(2, r*0.12))
        f = skia.Font(LILITA, r*0.9); w = f.measureText('RAM')
        if r > 24: c.drawString('RAM', x - w/2, y + r*0.3, f, fillp(Color=C('#d7263d')))

def arrow_bridge(c, x0, x1, y, T, k=1.0, glow=0.0, broken=0.0, bend=0.0):
    """lattice of arrows spanning x0..x1 at deck height y; k = build progress"""
    n = 12; seg = (x1 - x0)/n
    if glow > 0: halo(c, (x0 + x1)/2, y, (x1 - x0)*0.6, '#bfe8ff', int(120*glow))
    for i in range(n):
        if i/n > k: break
        cx = x0 + (i + 0.5)*seg
        sag = bend*math.sin(math.pi*(i + 0.5)/n)*30
        c.save()
        if broken > 0:
            mid = abs(i - n/2 + 0.5) < 2.6
            if mid:
                c.translate(0, broken*broken*900); c.rotate((i - n/2)*30*broken)
        for row, (dy, ang) in enumerate([(-14, -8), (14, 8), (0, 0)]):
            ax = cx; ay = y + dy + sag
            c.save(); c.translate(ax, ay); c.rotate(ang)
            c.drawLine(-seg*0.62, 0, seg*0.62, 0, strokep(INK, 9)); c.drawLine(-seg*0.62, 0, seg*0.62, 0, strokep('#d9a441', 5))
            shape(c, poly([(seg*0.55, -8), (seg*0.72, 0), (seg*0.55, 8)]), '#bfefff', outline=3, shade=False)
            c.restore()
        c.restore()

def splash(c, x, y, k):
    for i in range(9):
        a = math.pi*(0.1 + 0.8*i/8); r = 160*k
        c.drawCircle(x + math.cos(a)*r, y - math.sin(a)*r*1.3, 16*(1 - k) + 4, fillp(Color=C('#d8f1ff', int(255*(1 - k)))))

def thought(c, x, y, k):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k)
    for dx, dy, r in [(-120, 160, 14), (-90, 120, 22)]: c.drawCircle(dx, dy, r, fillp(Color=C('#ffffff'))); c.drawCircle(dx, dy, r, strokep(INK, 4))
    shape(c, oval(0, 0, 130, 95), '#ffffff', outline=6, shade=False)
    E2.feather(c, 0, 60, 1.3)
    c.restore()

def astra(c, x, y, ang, T, col='#ff7a3a'):
    c.save(); c.translate(x, y); c.rotate(ang)
    g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeLinear([skia.Point(-220, 0), skia.Point(0, 0)], [C(col, 0), C(col, 220)]))
    c.drawRect(skia.Rect(-220, -10, 0, 10), g); halo(c, 0, 0, 50, col, 220)
    c.drawLine(-60, 0, 30, 0, strokep(INK, 8)); c.drawLine(-60, 0, 30, 0, strokep('#ffd23f', 4))
    c.restore()

def shield(c, x, y, r, T, a=150):
    p = skia.Path(); p.addArc(skia.Rect(x - r, y - r, x + r, y + r), 180, 180)
    c.drawPath(p, strokep('#bfe8ff', 14, a)); c.drawPath(p, strokep('#ffffff', 4, a))

def gita_book(c, x, y, s, glow=1.0):
    halo(c, x, y - 60*s, 260*s, '#fff2b0', int(220*glow))
    E7.book(c, x, y, s, label='GITA')

# ---------------- shots ----------------
def shot(c, name, u, d, T, l):
    ws = l['words']; t0 = l['start']
    def at(prefix):
        m = [t for t, w in ws if w.lower().startswith(prefix.lower())]
        return (m[0] - t0) if m else 0
    if name == 'hook':
        battlefield_bg(c, T, 'day')
        z = lerp(1.0, 1.35, ease(u/(d*0.9)))
        c.save(); cam(c, z, 390, 620)
        chariot(c, 470, 1300, 1.0, T, riders=riders_two(T, x=470, y=1300), run=0.6)
        if u > at('Hanuman'):
            halo(c, 430, 672, 170, '#fff2b0', int(200*ease((u - at('Hanuman'))/0.3)))
        c.restore()
        kchip('ARJUN KA RATH', 540, 330, '#2e6bb8', ease(u/0.15))
        if u > at('kyun'): qmark(c, 860, 640, 2.2*ease((u - at('kyun'))/0.18), skia.Font(LILITA, 110))
    elif name == 'twist':
        battlefield_bg(c, T, 'sunset'); tint(c, '#2a0a0a', 60)
        kb = at('jalkar'); k = ease((u - kb)/0.6)
        chariot(c, 470, 1300, 1.0, T, flag=0.0, burn=k if u > kb else 0.0, horses=False, run=0)
        kchip('YUDDH KHATAM...', 540, 330, '#5a1a6b', ease(u/0.2))
        if u > at('raakh'): kchip('RAAKH?!', 540, 460, '#c0392b', ease((u - at('raakh'))/0.2))
    elif name == 'rameshwaram':
        sea_bg(c, T); shore(c)
        k = ease(u/(d*0.7))
        arjun(c, lerp(-100, 380, k), 1250, 1.0, T, arms=('down', 'down'), mood='happy', look=0.6, seed=3)
        if u > at('Rameshwaram'): kchip('RAMESHWARAM', 540, 440, '#2e8b6e', ease((u - at('Rameshwaram'))/0.2))
        else: kchip('KATHA KE ANUSAAR', 540, 440, '#5a1a6b', ease(u/0.2))
    elif name == 'setu':
        sea_bg(c, T); setu_stones(c, T); shore(c)
        kg = at('ghamand')
        arjun(c, 330, 1250, 1.0, T, arms=('down', 'out') if u > kg else ('down', 'down'), mood='happy', look=0.8, seed=3)
        if u > kg: kchip('GHAMAND!', 540, 440, '#c0392b', ease((u - kg)/0.2))
        else: kchip('RAM SETU', 540, 440, '#9a6a3a', ease(u/0.2))
    elif name == 'arjun_boast':
        sea_bg(c, T, gopuram=False); setu_stones(c, T); shore(c)
        c.save(); cam(c, lerp(1.0, 1.06, u/d), 540, 1100)
        arjun(c, 470, 1290, 1.25, T, arms=('down', 'point'), mood='happy', talk=talk('ARJUN', T), look=0.3, seed=3)
        c.restore()
        if u > at('teeron'): kchip('TEERON SE PUL!', 540, 440, '#2e6bb8', ease((u - at('teeron'))/0.2))
        else: kchip('PATTHARON KA PUL?', 540, 440, '#9a6a3a', ease(u/0.2))
    elif name == 'monkey':
        sea_bg(c, T, gopuram=False); shore(c)
        shape(c, oval(720, 1180, 170, 60), '#8a8a96', outline=5)
        c.save(); cam(c, lerp(1.08, 1.0, ease(u/0.8)), 720, 1100)
        vanar(c, 720, 1170, 0.95, T, mood='happy', arms=('down', 'down'), seated=True, flip=True, look=-0.5)
        c.restore()
        arjun(c, 210, 1250, 0.95, T, arms=('down', 'down'), mood='normal', seed=3, look=0.6)
        kchip('EK CHHOTA BANDAR', 540, 440, '#9a6a3a', ease(u/0.2))
    elif name == 'challenge':
        sea_bg(c, T, gopuram=False); shore(c)
        shape(c, oval(700, 1180, 170, 60), '#8a8a96', outline=5)
        vanar(c, 700, 1170, 1.05, T, mood='happy', talkv=talk('VANAR', T), arms=('down', 'point'), seated=True, flip=True)
        arjun(c, 240, 1250, 0.95, T, arms=('down', 'down'), mood='shock' if u < 1.2 else 'determined', seed=3, look=0.6)
        if u > at('toot'): kchip('TOOTA TOH TUM HAARE', 540, 440, '#c0392b', ease((u - at('toot'))/0.2))
        else: kchip('TOH BANAAO!', 540, 440, '#9a6a3a', ease(u/0.2))
    elif name == 'build':
        sea_bg(c, T, gopuram=False)
        k = ease((u - 0.3)/(d*0.75))
        arrow_bridge(c, 120, 1100, 1060, T, k=k)
        for i in range(3):
            ph = (u*2.2 + i/3) % 1
            if k < 0.98: arrow(c, lerp(200, 1000, ph), 1000 - math.sin(ph*math.pi)*160, 0.8, -20 + 40*ph, trail=120)
        shore(c, 1250)
        arjun(c, 160, 1240, 0.9, T, arms=('out', 'out'), mood='determined', drawn=0.8 if (u*3) % 1 < 0.6 else 0.2, seed=3)
        kchip('PAL BHAR MEIN!', 540, 440, '#2e6bb8', ease(u/0.2))
    elif name == 'break':
        sea_bg(c, T, gopuram=False)
        kb = at('toot'); kk = ease((u - kb + 0.1)/0.9) if u > kb - 0.1 else 0
        arrow_bridge(c, 120, 1100, 1060, T, broken=kk)
        if kk <= 0:
            st = ease(u/0.8)
            vanar(c, 600, 1050 - 80*(1 - st), 0.7, T, mood='happy', arms=('down', 'down'))
        else:
            vanar(c, 600, 1050 + 900*kk*kk, 0.7, T, mood='shock', arms=('up', 'up'))
            splash(c, 600, 1250, ease((u - kb)/0.8))
        shore(c, 1250)
        arjun(c, 160, 1240, 0.9, T, arms=('down', 'down'), mood='shock' if u > kb else 'happy', seed=3)
        if u > kb: kchip('TOOT GAYA!', 540, 440, '#c0392b', ease((u - kb)/0.2))
        else: kchip('BAS EK PAIR', 540, 440, '#9a6a3a', ease(u/0.2))
    elif name == 'rebuild':
        sea_bg(c, T, gopuram=False)
        kp = at('phir'); k = ease((u - kp)/(max(0.5, d - kp)*0.8))
        if u > kp: arrow_bridge(c, 120, 1100, 1060, T, k=k, glow=k)
        shore(c, 1250)
        arjun(c, 330, 1270, 1.15, T, arms=('fold', 'fold'), mood='sad' if u < kp else 'determined', seed=3, bowon=False)
        thought(c, 700, 640, ease((u - at('Krishna'))/0.3) * (1 - ease((u - kp)/0.4)))
        if u > kp: kchip('PHIR SE PUL', 540, 440, '#2e6bb8', ease((u - kp)/0.2))
        else: kchip('KRISHNA KO YAAD KIYA', 540, 440, '#1f6fe5', ease(u/0.2))
    elif name == 'hold':
        sea_bg(c, T, gopuram=False)
        arrow_bridge(c, 120, 1100, 1060, T, glow=0.6, bend=0.25 + 0.15*math.sin(T*14))
        sh = math.sin(T*40)*4
        vanar(c, 600 + sh, 1050, 0.75, T, mood='determined', arms=('up', 'up'), bob=False)
        for i in range(3): c.drawCircle(660 + i*14, 800 - ((T*80 + i*30) % 60), 7, fillp(Color=C('#8fd3ff')))
        shore(c, 1250)
        arjun(c, 160, 1240, 0.9, T, arms=('down', 'down'), mood='happy', seed=3)
        if u > at('hila'): kchip('HILA TAK NAHI!', 540, 440, '#2e8b6e', ease((u - at('hila'))/0.2))
        else: kchip('POORA ZOR', 540, 440, '#9a6a3a', ease(u/0.2))
    elif name == 'turtle':
        pan = ease(u/1.2)
        c.save(); c.translate(0, -560*pan)
        sea_bg(c, T, gopuram=False)
        p = skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 1100), skia.Point(0, 2600)], [C('#1f6fa8'), C('#0b2a4a')]))
        c.drawRect(skia.Rect(-600, 1100, 1700, 2700), p)
        for i in range(10):
            bx = 100 + i*97; by = 2400 - ((T*90 + i*170) % 900)
            c.drawCircle(bx, by, 8 + i % 3*4, strokep('#bfe6ff', 3, 160))
        kv = at('vishaal'); k = ease((u - kv)/0.6)
        turtle(c, 560, 1660 - 40*(1 - k), 1.15, T, glow=0.3*k, a=int(255*max(0.25, k)))
        for x in (330, 790): capsule(x, 1090, x, 1560, 18, '#c9a24a', c, 4)
        arrow_bridge(c, 120, 1100, 1060, T, glow=0.4)
        vanar(c, 600, 1050, 0.75, T, mood='shock', arms=('down', 'down'))
        c.restore()
        if u > kv: kchip('VISHAAL KACHHUA!', 540, 440, '#2e8b6e', k)
        else: kchip('NEECHE JHAANKA...', 540, 440, '#1f3a6b', ease(u/0.2))
    elif name == 'reveal':
        sky(c, '#3a5fb0', '#ffd6a0'); rays(c, 540, 820, T, '#fff2b0', 45)
        ground(c, 1150, near='#ead2a0', far='#f2dfb6', flowers=False)
        kh = at('Hanuman'); kb = at('bandar')
        k1 = ease(u/0.8)
        halo(c, 300, 850, 330, '#bfe8ff', int(200*k1))
        krishna(c, 300, 1250, 1.0, T, arms=('bless', 'down'), mood='happy', talk=0, seed=1)
        if u < kh:
            vanar(c, 780, 1250, 0.75, T, mood='happy', arms=('down', 'down'), flip=True)
        else:
            kg = ease((u - kh)/0.7)
            halo(c, 780, 850, 330*kg, '#ffd98a', 200)
            hanuman(c, 780, 1250, lerp(0.75, 1.0, kg), T, arms=('bless', 'down'), mood='happy', talk=0, flip=True)
        kchip('SHRI KRISHNA', 540, 440, '#1f6fe5', k1)
        if u > kh: kchip('HANUMAN JI!', 540, 560, '#d7263d', ease((u - kh)/0.2))
    elif name == 'promise':
        sky(c, '#ffb38a', '#ffe8c8'); sun(c, 540, 700, 110, '#fff1c8')
        ground(c, 1150, near='#ead2a0', far='#f2dfb6', flowers=False)
        c.save(); cam(c, lerp(1.0, 1.05, u/d), 540, 1150)
        hanuman(c, 720, 1270, 1.15, T, arms=('bless', 'down'), mood='happy', talk=talk('HANUMAN', T), flip=True)
        arjun(c, 270, 1250, 1.0, T, arms=('fold', 'fold'), mood='happy', seed=3, bowon=False)
        c.restore()
        if u > at('jhande'):
            k = ease((u - at('jhande'))/0.3)
            c.save(); c.translate(320, 560); c.scale(k, k)
            c.drawLine(-120, -40, -120, 200, strokep(INK, 10)); fp = poly([(-120, -40), (120, 30), (-120, 110)])
            c.drawPath(fp, fillp(Color=C('#f28c28'))); c.drawPath(fp, strokep(INK, 5)); flag_icon(c, -40, 35, 34)
            c.restore()
            kchip('JHANDE PAR HANUMAN', 640, 440, '#d7263d', k)
        else: kchip('VACHAN', 540, 440, '#d7263d', ease(u/0.2))
    elif name == 'war':
        battlefield_bg(c, T, 'sunset')
        soldiers(c, 40, 1240, 14, '#9b2335', '#9b2335', T, s=0.42, cols=7)
        chariot(c, 450, 1290, 0.95, T, riders=riders_two(T, x=450, y=1290, s=0.95, amood='determined', kmood='determined', aarms=('out', 'down')), run=1.0)
        for i in range(4):
            ph = (u*0.9 + i*0.27) % 1
            sx, sy = 1150, 300 + i*120
            ex, ey = 520, 640 + i*40
            if ph < 0.75:
                kph = ph/0.75; astra(c, lerp(sx, ex, kph), lerp(sy, ey, kph), math.degrees(math.atan2(ey - sy, ex - sx)), T, ['#ff7a3a', '#8fd3ff', '#ffd23f', '#ff5a8a'][i])
            else:
                kk = (ph - 0.75)/0.25; sparkle(c, ex, ey, 40*(1 - kk) + 10, '#ffffff', int(255*(1 - kk)))
        shield(c, 420, 1000, 520, T, 120 + int(40*math.sin(T*6)))
        if u > at('data'): kchip('RATH DATA RAHA', 540, 440, '#2e8b6e', ease((u - at('data'))/0.2))
        else: kchip('18 DIN, DIVYA ASTRA', 540, 440, '#c0392b', ease(u/0.2))
    elif name == 'krishna_ask':
        battlefield_bg(c, T, 'sunset'); tint(c, '#000000', 30)
        c.save(); cam(c, lerp(1.15, 1.25, u/d), 470, 900)
        chariot(c, 470, 1300, 1.0, T, riders=riders_two(T, x=470, y=1300, ktalk=talk('N', T) if u > at('Arjun') else 0, karms=('down', 'point'), amood='normal'), run=0)
        c.restore()
        if u > at('pehle'): kchip('PEHLE TUM UTRO', 540, 440, '#1f6fe5', ease((u - at('pehle'))/0.2))
        else: kchip('YUDDH KE BAAD', 540, 440, '#5a1a6b', ease(u/0.2))
    elif name == 'dismount':
        battlefield_bg(c, T, 'sunset'); tint(c, '#000000', 30)
        kk = at('phir'); kh = at('Hanuman')
        fl = 1 - ease((u - kh)/0.8) if u > kh else 1.0
        chariot(c, 330, 1300, 0.9, T, riders=riders_two(T, x=330, y=1300, s=0.9, krishna_on=u < kk, arjun_on=False), run=0, flag=fl, horses=False)
        arjun(c, 900, 1240, 0.92, T, arms=('down', 'down'), mood='normal', seed=3, flip=True)
        if u > kk: krishna(c, lerp(560, 720, ease((u - kk)/0.6)), 1240, 0.92, T, arms=('down', 'down'), mood='happy', talk=0, seed=1, flip=True)
        if u > kh:
            k = ease((u - kh)/0.8)
            for i in range(10): sparkle(c, 190 + math.cos(i*0.6 + T)*90, 700 + 120*(1 - k) - i*18*k, 16, '#fff6c4', int(255*(1 - k*0.6)))
            kchip('ANTARDHAAN', 540, 560, '#d7263d', ease((u - kh)/0.2))
        kchip('PEHLE ARJUN, PHIR KRISHNA', 540, 440, '#1f6fe5', ease(u/0.2))
    elif name == 'burn':
        battlefield_bg(c, T, 'sunset'); tint(c, '#3a0a00', int(80*ease(u/0.5)))
        sh = math.sin(T*50)*6*(1 - ease(u/1.0))
        chariot(c, 430 + sh, 1300, 0.95, T, flag=0, run=0, burn=ease(u/0.5), horses=False)
        arjun(c, 900, 1240, 0.9, T, arms=('up', 'up'), mood='shock', seed=3, flip=True, bowon=False)
        krishna(c, 730, 1240, 0.9, T, arms=('down', 'down'), mood='happy', talk=0, seed=1, flip=True)
        kchip('DHOO-DHOO!', 540, 440, '#c0392b', ease((u - at('dhoo'))/0.2))
    elif name == 'explain':
        battlefield_bg(c, T, 'sunset'); tint(c, '#000000', 50)
        chariot(c, 300, 1150, 0.55, T, horses=False, ash=1.0 if u > 0.8 else 0.0, burn=0.0 if u > 0.8 else 0.5, flag=0, run=0)
        c.save(); cam(c, lerp(1.0, 1.05, u/d), 540, 1150)
        krishna(c, 720, 1270, 1.15, T, arms=('bless', 'down'), mood='happy', talk=talk('KRISHNA', T), flip=True, seed=1)
        arjun(c, 300, 1250, 1.0, T, arms=('fold', 'fold'), mood='normal', seed=3, bowon=False)
        c.restore()
        if u > at('hamare'): kchip('HAMARI WAJAH SE TIKA THA', 540, 440, '#1f6fe5', ease((u - at('hamare'))/0.2))
        else: kchip('PEHLE HI JAL CHUKA THA', 540, 440, '#c0392b', ease(u/0.2))
    elif name == 'moral':
        sky(c, '#f19a7a', '#ffd6a0'); sun(c, 540, 820, 160, '#ffe2a8'); rays(c, 540, 820, T, '#fff2b0', 40)
        ground(c, 1100, near='#c9a85a', far='#ddc27a', flowers=False)
        c.save(); cam(c, lerp(1.0, 1.08, u/d), 540, 900)
        c.drawLine(540, 1150, 540, 520, strokep(INK, 16)); c.drawLine(540, 1150, 540, 520, strokep('#c9a24a', 9))
        wv = math.sin(T*5)*14
        fp = skia.Path(); fp.moveTo(540, 520); fp.quadTo(720, 540 + wv, 820, 600); fp.quadTo(720, 650 - wv, 540, 680); fp.close()
        c.drawPath(fp, fillp(Color=C('#f28c28'))); c.drawPath(fp, strokep(INK, 6)); flag_icon(c, 650, 600, 52)
        c.restore()
        kchip('ANDEKHI RAKSHA', 540, 440, '#d7263d', ease(u/0.2))
    elif name == 'gita':
        sky(c, '#ffcf7a', '#fff1cc'); rays(c, 540, 700, T, '#ffffff', 50)
        ground(c, 1150, near='#c9a85a', far='#ddc27a', flowers=False)
        krishna(c, 700, 1260, 1.1, T, arms=('bless', 'down'), mood='happy', talk=0, flip=True, seed=1)
        arjun(c, 330, 1240, 0.95, T, arms=('fold', 'fold'), mood='happy', seed=3, bowon=False)
        kg = at('Gita'); kd = at('bees')
        if u > kg: gita_book(c, 520, 700, 0.8, ease((u - kg)/0.4))
        if u > kd: kchip('20 DEC: GITA JAYANTI', 540, 440, '#d7263d', ease((u - kd)/0.2))
        else: kchip('KURUKSHETRA', 540, 440, '#9a6a3a', ease(u/0.2))
    elif name == 'cta':
        battlefield_bg(c, T, 'sunset')
        chariot(c, 470, 1300, 1.0, T, riders=riders_two(T, x=470, y=1300), run=0.6)
        tint(c, '#1b1030', 120)
        cta_cards(c, u, ease(u/0.35))
