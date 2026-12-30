import skia, math, random

def C(h, a=255):
    h = h.lstrip('#'); return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)

def darker(h, f=0.78):
    h = h.lstrip('#'); r, g, b = [int(h[i:i+2], 16) for i in (0, 2, 4)]
    return '#%02x%02x%02x' % (int(r*f), int(g*f), int(b*f))

INK = '#2b1a12'
def fillp(**k): return skia.Paint(AntiAlias=True, **k)
def strokep(col=INK, w=6, a=255):
    return skia.Paint(AntiAlias=True, Color=C(col, a), Style=skia.Paint.kStroke_Style, StrokeWidth=w,
                      StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)

def shape(c, path, col, shade=True, outline=6, sdx=-10, sdy=-8, alpha=255):
    """flat cel-shaded fill: dark base, lit copy offset up-left, clipped; then outline"""
    if shade:
        c.drawPath(path, fillp(Color=C(darker(col), alpha)))
        c.save(); c.clipPath(path, doAntiAlias=True)
        p2 = skia.Path(path); p2.offset(sdx, sdy)
        c.drawPath(p2, fillp(Color=C(col, alpha))); c.restore()
    else:
        c.drawPath(path, fillp(Color=C(col, alpha)))
    if outline: c.drawPath(path, strokep(w=outline, a=alpha))

def circle(x, y, r): p = skia.Path(); p.addCircle(x, y, r); return p
def oval(x, y, rx, ry): p = skia.Path(); p.addOval(skia.Rect(x-rx, y-ry, x+rx, y+ry)); return p
def rrect(x0, y0, x1, y1, r): p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), r, r)); return p
def poly(pts, close=True):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    if close: p.close()
    return p
def capsule(x0, y0, x1, y1, w, col, c, outline=6):
    c.drawLine(x0, y0, x1, y1, strokep(INK, w + outline*2))
    c.drawLine(x0, y0, x1, y1, strokep(col, w))

# ---------------- faces ----------------
def eyes(c, x, y, sep, r, t, mood='normal', look=0.0, seed=0):
    blink = ((t + seed * 1.37) % 3.7) < 0.12
    for s in (-1, 1):
        ex = x + s * sep
        if mood == 'happy' or blink:
            p = skia.Path(); p.moveTo(ex - r*0.9, y + r*0.1); p.quadTo(ex, y - r*0.9 if mood == 'happy' else y + r*0.3, ex + r*0.9, y + r*0.1)
            c.drawPath(p, strokep(INK, 6)); continue
        rr = r * (1.25 if mood == 'shock' else 1.0)
        c.drawPath(oval(ex, y, rr*0.85, rr), fillp(Color=C('#ffffff')))
        c.drawPath(oval(ex, y, rr*0.85, rr), strokep(INK, 4.5))
        pr = rr * (0.32 if mood == 'shock' else 0.5)
        c.drawCircle(ex + look * rr * 0.35, y + rr * 0.15, pr, fillp(Color=C('#1a120c')))
        c.drawCircle(ex + look * rr * 0.35 - pr*0.35, y + rr*0.15 - pr*0.4, pr*0.35, fillp(Color=C('#ffffff')))
        if mood == 'determined':
            c.drawLine(ex - rr, y - rr*1.25 - s*0, ex + rr, y - rr*1.25 + (8 if s < 0 else -8) * -1, strokep(INK, 7))
        else:
            c.drawLine(ex - rr*0.8, y - rr*1.35, ex + rr*0.8, y - rr*1.45, strokep(INK, 6))

def mouth(c, x, y, w, talk, mood='normal'):
    if talk > 0.06:
        h = 6 + talk * w * 0.9
        p = oval(x, y + h*0.3, w*0.42, h*0.5)
        c.drawPath(p, fillp(Color=C('#5a1e1a'))); c.drawPath(p, strokep(INK, 4.5))
        c.save(); c.clipPath(p, doAntiAlias=True); c.drawPath(oval(x, y + h*0.75, w*0.3, h*0.3), fillp(Color=C('#d9534f'))); c.restore()
    elif mood == 'shock':
        p = oval(x, y + 6, w*0.18, w*0.24); c.drawPath(p, fillp(Color=C('#5a1e1a'))); c.drawPath(p, strokep(INK, 4.5))
    elif mood == 'sad':
        p = skia.Path(); p.moveTo(x - w*0.35, y + 10); p.quadTo(x, y - 8, x + w*0.35, y + 10); c.drawPath(p, strokep(INK, 6))
    else:
        p = skia.Path(); p.moveTo(x - w*0.4, y); p.quadTo(x, y + w*0.35, x + w*0.4, y); c.drawPath(p, strokep(INK, 6))

def crown(c, x, y, w, h):
    pts = [(x-w/2, y), (x-w/2, y-h*0.6), (x-w/4, y-h*0.35), (x, y-h), (x+w/4, y-h*0.35), (x+w/2, y-h*0.6), (x+w/2, y)]
    shape(c, poly(pts), '#f2b731', outline=5)
    c.drawCircle(x, y - h*0.38, h*0.14, fillp(Color=C('#d7263d'))); c.drawCircle(x, y - h*0.38, h*0.14, strokep(INK, 3))
    c.drawLine(x-w/2, y-4, x+w/2, y-4, strokep('#c0841a', 6))

# ---------------- characters (origin at feet, y up = negative) ----------------
def body_standing(c, P, t, arms, seated=False, belly=False):
    sk, cl = P['skin'], P['cloth']
    if seated:
        shape(c, oval(0, -30, 120, 42), P.get('legs', cl))
        base = -40
    else:
        for s in (-1, 1): capsule(s*24, -55, s*26, -8, 30, sk, c, 5)
        for s in (-1, 1): shape(c, oval(s*28, -4, 24, 11), sk, outline=5)
        base = -45
    # arms behind torso when hanging
    sh_y = base - 105
    def arm(s, a):
        ang = {'down': 18, 'up': 150, 'out': 70, 'fold': -30, 'hold': 55, 'wave': 140 + 20*math.sin(t*9), 'bless': 115, 'point': 95}[a]
        ang = math.radians(ang); L = 82
        ex, ey = s*50 + s*math.sin(ang)*L, sh_y + math.cos(ang)*L
        if a == 'fold': ex, ey = s*14, sh_y + 55
        capsule(s*46, sh_y + 8, ex, ey, 26, sk, c, 5)
        shape(c, circle(ex, ey, 16), sk, outline=5)
        return ex, ey
    hands = {}
    order = [('L', -1, arms[0]), ('R', 1, arms[1])]
    for k, s, a in order:
        if a != 'fold': hands[k] = arm(s, a)
    if belly:
        shape(c, oval(0, base - 50, 78, 72), cl)
        shape(c, oval(0, base - 70, 56, 52), P['skin'])
        shape(c, rrect(-76, base - 40, 76, base + 5, 22), cl)
    else:
        tp = poly([(-50, sh_y), (50, sh_y), (64, base), (-64, base)])
        shape(c, tp, cl)
    if 'sash' in P:
        p = skia.Path(); p.moveTo(-44, sh_y + 4); p.lineTo(52, base - 10)
        c.drawPath(p, strokep(INK, 26)); c.drawPath(p, strokep(P['sash'], 16))
    for k, s, a in order:
        if a == 'fold':
            hands[k] = arm(s, a)
    return hands, sh_y

def head_human(c, P, t, hx, hy, talk, mood, look, seed):
    r = 76
    if P.get('longhair'):
        hp = skia.Path(); hp.moveTo(hx - r*1.1, hy); hp.cubicTo(hx - r*1.2, hy - r*1.5, hx + r*1.2, hy - r*1.5, hx + r*1.1, hy)
        hp.lineTo(hx + r*1.0, hy + r*1.35); hp.quadTo(hx, hy + r*1.5, hx - r*1.0, hy + r*1.35); hp.close()
        shape(c, hp, '#1d1414', outline=5)
    if False:
        shape(c, oval(hx, hy - r*0.95, r*0.55, r*0.6), '#3a2418', outline=5)
        p = skia.Path(); p.moveTo(hx + 8, hy - r*1.45); p.quadTo(hx + 40, hy - r*1.2, hx + 18, hy - r*0.95)
        p.quadTo(hx + 30, hy - r*1.2, hx + 8, hy - r*1.45); c.drawPath(p, fillp(Color=C('#f7f3e3'))); c.drawPath(p, strokep(INK, 4))
    for s in (-1, 1): shape(c, oval(hx + s*r*0.95, hy + 8, 14, 20), P['skin'], outline=5)
    shape(c, circle(hx, hy, r), P['skin'])
    if P.get('jata'):
        shape(c, oval(hx, hy - r*1.05, r*0.5, r*0.48), '#3a2418', outline=5)
        c.drawLine(hx - r*0.4, hy - r*0.82, hx + r*0.4, hy - r*0.82, strokep('#3a2418', 14))
        p = skia.Path(); p.moveTo(hx - 6, hy - r*1.5); p.quadTo(hx + 44, hy - r*1.35, hx + 26, hy - r*1.0)
        p.quadTo(hx + 26, hy - r*1.3, hx - 6, hy - r*1.5); c.drawPath(p, fillp(Color=C('#f7f3e3'))); c.drawPath(p, strokep(INK, 4))
    if P.get('hair'):
        p = skia.Path(); p.moveTo(hx - r*0.98, hy - 4); p.cubicTo(hx - r*1.0, hy - r*1.3, hx + r*1.0, hy - r*1.3, hx + r*0.98, hy - 4)
        p.quadTo(hx + r*0.6, hy - r*0.55, hx, hy - r*0.6); p.quadTo(hx - r*0.6, hy - r*0.55, hx - r*0.98, hy - 4); p.close()
        shape(c, p, P['hair'], outline=5)
    if P.get('shikha'):
        shape(c, circle(hx + 10, hy - r*1.02, 16), '#e9e4da', outline=5)
    if P.get('beard'):
        p = skia.Path(); p.moveTo(hx - r*0.85, hy + 4); p.quadTo(hx - r*0.7, hy + r*1.9, hx, hy + r*2.2)
        p.quadTo(hx + r*0.7, hy + r*1.9, hx + r*0.85, hy + 4); p.quadTo(hx, hy + r*0.55, hx - r*0.85, hy + 4); p.close()
        shape(c, p, '#f1ede4', outline=5)
    if P.get('tripundra'):
        for i in range(3): c.drawLine(hx - 30, hy - 42 + i*8, hx + 30, hy - 42 + i*8, strokep('#f5f5f5', 4))
        c.drawCircle(hx, hy - 34, 5, fillp(Color=C('#d7263d')))
    if P.get('bindi'): c.drawCircle(hx, hy - 32, 7, fillp(Color=C('#d7263d')))
    eyes(c, hx, hy - 2, 30, 17, t, mood, look, seed)
    c.drawPath(oval(hx, hy + 22, 7, 5), fillp(Color=C(darker(P['skin'], 0.7))))
    mouth(c, hx, hy + 42, 46, talk, mood)
    for s in (-1, 1): c.drawCircle(hx + s*48, hy + 28, 10, fillp(Color=C('#ff7a7a', 70)))
    if P.get('crown'): crown(c, hx, hy - r*0.78, 96, 56)
    if P.get('earring'):
        for s in (-1, 1): shape(c, circle(hx + s*r*0.96, hy + 34, 9), '#f2b731', outline=3)

def person(c, P, x, y, sc, t, talk=0, mood='normal', arms=('down', 'down'), look=0, seated=False, seed=0, flip=False, bob=True):
    c.save(); c.translate(x, y); c.scale(-sc if flip else sc, sc)
    by = (math.sin(t*2.2 + seed) * 3) if bob else 0
    c.drawPath(oval(0, 0, 80, 16), fillp(Color=C('#000000', 50)))
    c.translate(0, by)
    hands, sh_y = body_standing(c, P, t, arms, seated, P.get('belly', False))
    if P.get('snake'):
        p = skia.Path(); p.moveTo(-46, sh_y + 2); p.quadTo(0, sh_y + 40, 46, sh_y + 2)
        c.drawPath(p, strokep(INK, 22)); c.drawPath(p, strokep('#3f8f4a', 12))
    if P.get('mala'):
        for i in range(11):
            a = math.pi * (0.15 + 0.7 * i / 10); c.drawCircle(math.cos(a)*-40, sh_y + 4 + math.sin(a)*42, 5.5, fillp(Color=C('#7a3b1f')))
    if P.get('tiger'):
        c.save(); c.clipPath(poly([(-64, sh_y + 60), (64, sh_y + 60), (70, sh_y + 110), (-70, sh_y + 110)]))
        for i in range(-3, 4): c.drawLine(i*22, sh_y + 60, i*22 + 10, sh_y + 110, strokep('#1f1610', 6))
        c.restore()
    hx, hy = 0, sh_y - 64
    if P.get('ganesh'): head_ganesh(c, P, t, hx, hy, talk, mood, look, seed)
    else: head_human(c, P, t, hx, hy, talk, mood, look, seed)
    c.restore()
    # return hand positions in world coords
    out = {}
    for k, (hxx, hyy) in hands.items():
        out[k] = (x + (-hxx if flip else hxx) * sc, y + (hyy + by) * sc)
    return out

def head_ganesh(c, P, t, hx, hy, talk, mood, look, seed):
    sk = P['skin']; r = 80
    flap = math.sin(t * 3 + seed) * 4
    for s in (-1, 1):
        shape(c, oval(hx + s*(r*1.05 + flap*0.5), hy + 10, 54, 72), sk, outline=6)
        c.drawPath(oval(hx + s*(r*1.05 + flap*0.5), hy + 12, 34, 50), fillp(Color=C('#f2a6a0')))
    shape(c, circle(hx, hy, r), sk)
    # trunk
    p = skia.Path(); p.moveTo(hx, hy + 10)
    p.cubicTo(hx + 4, hy + 80, hx + 50, hy + 110, hx + 58 + talk*10, hy + 76 - talk*20)
    c.drawPath(p, strokep(INK, 48)); c.drawPath(p, strokep(sk, 36))
    c.drawCircle(hx + 58 + talk*10, hy + 76 - talk*20, 18, fillp(Color=C(sk)))
    c.drawCircle(hx + 58 + talk*10, hy + 76 - talk*20, 18, strokep(INK, 5))
    for i in range(3): c.drawLine(hx - 14 + i*3, hy + 40 + i*16, hx + 14 + i*5, hy + 42 + i*16, strokep(darker(sk, 0.7), 3))
    # tusk (one, broken on the other side)
    tp = skia.Path(); tp.moveTo(hx - 30, hy + 38); tp.quadTo(hx - 52, hy + 70, hx - 30, hy + 84); tp.quadTo(hx - 34, hy + 60, hx - 18, hy + 44); tp.close()
    shape(c, tp, '#fbf7ea', outline=4, shade=False)
    shape(c, oval(hx + 26, hy + 46, 8, 6), '#fbf7ea', outline=4, shade=False)
    # mouth under trunk
    if talk > 0.06:
        m = oval(hx - 22, hy + 50, 14, 6 + talk*14); c.drawPath(m, fillp(Color=C('#5a1e1a'))); c.drawPath(m, strokep(INK, 4))
    c.drawCircle(hx, hy - 40, 7, fillp(Color=C('#d7263d')))
    c.drawLine(hx - 10, hy - 30, hx + 10, hy - 30, strokep('#f5f5f5', 4))
    eyes(c, hx, hy - 8, 30, 14, t, mood, look, seed)
    crown(c, hx, hy - r*0.8, 100, 62)

def mouse(c, x, y, sc, t, talk=0, mood='normal', flip=False, sweat=False):
    c.save(); c.translate(x, y); c.scale(-sc if flip else sc, sc)
    c.drawPath(oval(0, 0, 70, 12), fillp(Color=C('#000000', 50)))
    tail = skia.Path(); tail.moveTo(-50, -20); tail.cubicTo(-110, -10, -120, -70, -90 + math.sin(t*4)*10, -90)
    c.drawPath(tail, strokep(INK, 14)); c.drawPath(tail, strokep('#e6a3a8', 7))
    shape(c, oval(-5, -42, 62, 42), '#8b8f9b')
    for s in (-1, 1): shape(c, oval(s*20 - 10, -4, 14, 8), '#e6a3a8', outline=4)
    hx, hy = 48, -78
    for s in (-1, 1):
        shape(c, circle(hx + s*30, hy - 36, 26), '#8b8f9b'); c.drawCircle(hx + s*30, hy - 36, 15, fillp(Color=C('#e6a3a8')))
    shape(c, oval(hx, hy, 44, 38), '#9ca0ac')
    nose = oval(hx + 42, hy + 8, 9, 8); c.drawPath(nose, fillp(Color=C('#e05a73'))); c.drawPath(nose, strokep(INK, 3))
    for s in (-1, 1):
        c.drawLine(hx + 30, hy + 14, hx + 70, hy + 10 + s*12, strokep(INK, 2.5))
    eyes(c, hx + 4, hy - 6, 16, 11, t, mood, 0.3, 3)
    mouth(c, hx + 14, hy + 20, 28, talk, mood)
    if sweat:
        d = skia.Path(); d.moveTo(hx - 40, hy - 40); d.quadTo(hx - 54, hy - 18, hx - 40, hy - 14); d.quadTo(hx - 26, hy - 18, hx - 40, hy - 40)
        c.drawPath(d, fillp(Color=C('#8fd3ff'))); c.drawPath(d, strokep(INK, 3))
    c.restore()

def peacock(c, x, y, sc, t, flying=False, flip=False, tail_open=1.0):
    c.save(); c.translate(x, y); c.scale(-sc if flip else sc, sc)
    if not flying: c.drawPath(oval(0, 0, 110, 18), fillp(Color=C('#000000', 50)))
    # tail fan behind (to the left)
    n = 11
    for i in range(n):
        a = math.radians(200 + (i / (n-1)) * 80 * tail_open - 40 * (1 - tail_open))
        L = 190 if flying else 170
        ex, ey = -40 + math.cos(a) * L, -70 + math.sin(a) * L * (0.55 if flying else 1)
        p = skia.Path(); p.moveTo(-40, -70); p.lineTo(ex, ey); c.drawPath(p, strokep(INK, 26)); c.drawPath(p, strokep('#2f8f5b', 16))
        shape(c, oval(ex, ey, 22, 18), '#2f8f5b', outline=4)
        c.drawPath(oval(ex, ey, 12, 10), fillp(Color=C('#1aa3a3'))); c.drawCircle(ex, ey, 5, fillp(Color=C('#132b6b')))
    if not flying:
        for s in (-1, 1): c.drawLine(s*14, -40, s*16, -2, strokep('#c98a2c', 7))
    wing = math.sin(t * 14) * 30 if flying else 0
    shape(c, oval(0, -70, 72, 48), '#1f5fbf')
    w = skia.Path(); w.moveTo(-20, -80); w.quadTo(10, -150 - wing, 50, -96 - wing*0.5); w.quadTo(20, -70, -20, -80)
    shape(c, w, '#2b74d6', outline=5)
    nk = skia.Path(); nk.moveTo(30, -100); nk.quadTo(60, -150, 56, -190); nk.lineTo(80, -186); nk.quadTo(84, -140, 62, -84); nk.close()
    shape(c, nk, '#1f5fbf', outline=5)
    shape(c, circle(68, -196, 26), '#1f5fbf')
    for i in range(3):
        c.drawLine(64, -218, 54 + i*10, -246, strokep(INK, 3)); c.drawCircle(54 + i*10, -248, 5, fillp(Color=C('#2f8f5b')))
    b = poly([(90, -200), (114, -192), (90, -186)]); c.drawPath(b, fillp(Color=C('#f2b731'))); c.drawPath(b, strokep(INK, 3))
    c.drawPath(oval(70, -202, 10, 6), fillp(Color=C('#ffffff')))
    c.drawCircle(74, -202, 4, fillp(Color=C('#111111')))
    c.restore()

def fruit(c, x, y, r, t, glow=1.0):
    g = skia.Paint(AntiAlias=True)
    g.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), r*3.2, [C('#ffe27a', int(150*glow)), C('#ffe27a', 0)]))
    c.drawCircle(x, y, r*3.2, g)
    p = skia.Path(); p.moveTo(x, y - r); p.cubicTo(x + r*1.3, y - r*1.1, x + r*1.1, y + r*1.2, x, y + r)
    p.cubicTo(x - r*1.2, y + r*1.0, x - r*1.2, y - r*0.9, x, y - r); p.close()
    shape(c, p, '#f5b81c', outline=5)
    lf = skia.Path(); lf.moveTo(x, y - r); lf.quadTo(x + r*0.9, y - r*1.6, x + r*1.2, y - r*1.1); lf.quadTo(x + r*0.5, y - r*0.8, x, y - r)
    shape(c, lf, '#3f9b4a', outline=4, shade=False)
    for i in range(6):
        a = t * 1.5 + i * math.pi / 3; d = r * (1.8 + 0.3 * math.sin(t*5 + i))
        sparkle(c, x + math.cos(a)*d, y + math.sin(a)*d, 9 + 4*math.sin(t*6 + i), '#fff6c4')

def sparkle(c, x, y, s, col='#ffffff', a=255):
    p = skia.Path(); p.moveTo(x, y - s); p.quadTo(x, y, x + s, y); p.quadTo(x, y, x, y + s); p.quadTo(x, y, x - s, y); p.quadTo(x, y, x, y - s)
    c.drawPath(p, fillp(Color=C(col, a)))

def tanpura(c, x, y, sc):
    c.save(); c.translate(x, y); c.scale(sc, sc); c.rotate(-25)
    c.drawLine(0, 0, 0, -190, strokep(INK, 22)); c.drawLine(0, 0, 0, -190, strokep('#9a5b2e', 12))
    shape(c, circle(0, 20, 42), '#c57a3c', outline=5)
    for i in range(3): c.drawLine(-6 + i*6, -180, -6 + i*6, 20, strokep('#f1e6c8', 1.5))
    c.restore()

def trishul(c, x, y, sc):
    c.save(); c.translate(x, y); c.scale(sc, sc)
    c.drawLine(0, 0, 0, -330, strokep(INK, 16)); c.drawLine(0, 0, 0, -330, strokep('#8a8f98', 8))
    p = skia.Path(); p.moveTo(-40, -380); p.quadTo(-40, -330, 0, -330); p.quadTo(40, -330, 40, -380)
    c.drawPath(p, strokep(INK, 14)); c.drawPath(p, strokep('#c9ced6', 7))
    for xx in (-40, 0, 40):
        tip = poly([(xx - 10, -372 if xx else -340), (xx, -410), (xx + 10, -372 if xx else -340)]); shape(c, tip, '#d9dde3', outline=4, shade=False)
    c.drawLine(-40, -345, 40, -345, strokep('#d7263d', 6))
    c.restore()

def vel(c, x, y, sc, ang=0):
    c.save(); c.translate(x, y); c.scale(sc, sc); c.rotate(ang)
    c.drawLine(0, 80, 0, -200, strokep(INK, 14)); c.drawLine(0, 80, 0, -200, strokep('#9a5b2e', 7))
    p = skia.Path(); p.moveTo(0, -300); p.quadTo(32, -240, 0, -196); p.quadTo(-32, -240, 0, -300)
    shape(c, p, '#d9dde3', outline=4); c.restore()

def cloud(c, x, y, s, a=255):
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path()
    for dx, dy, r in [(-60, 0, 40), (-15, -25, 52), (40, -10, 44), (75, 8, 30), (0, 10, 45)]: p.addCircle(dx, dy, r)
    p.setFillType(skia.PathFillType.kWinding)
    c.drawPath(p, fillp(Color=C('#eae6f0', a)))
    p2 = skia.Path(p); p2.offset(-4, -10)
    c.save(); c.clipPath(p, doAntiAlias=True); c.drawPath(p2, fillp(Color=C('#ffffff', a))); c.restore()
    c.restore()

# ---------------- environment ----------------
def sky(c, top, bot, H=1920):
    p = skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -200), skia.Point(0, 1000)], [C(top), C(bot)]))
    c.drawRect(skia.Rect(-600, -600, 1700, 2600), p)

def sun(c, x, y, r, col='#ffd98a', a=255):
    g = skia.Paint(AntiAlias=True)
    g.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), r*2.4, [C(col, int(a*0.5)), C(col, 0)]))
    c.drawCircle(x, y, r*2.4, g); c.drawCircle(x, y, r, fillp(Color=C(col, a)))

def mountain(c, cx, base, w, h, lit, sh, snow=True, snow_frac=0.32, skew=0.0):
    px = cx + skew * w
    L = poly([(cx - w/2, base), (px, base - h), (px + w*0.06, base)]); R = poly([(px, base - h), (cx + w/2, base), (px + w*0.06, base)])
    c.drawPath(L, fillp(Color=C(lit))); c.drawPath(R, fillp(Color=C(sh)))
    if snow:
        f = snow_frac; sy = base - h + h*f
        lx = px + (cx - w/2 - px) * f; rx = px + (cx + w/2 - px) * f
        c.drawPath(poly([(lx, sy), (px, base - h), (px + w*0.02, sy + 18), (lx + (px - lx)*0.5, sy - 6)]), fillp(Color=C('#ffffff')))
        c.drawPath(poly([(px, base - h), (rx, sy), (px + (rx - px)*0.5, sy + 8), (px + w*0.02, sy + 18)]), fillp(Color=C('#d8dcef')))

def kailash(c, cx, base, s=1.0):
    # iconic pyramid-ish peak with horizontal snow bands
    w, h = 560*s, 520*s
    L = poly([(cx - w/2, base), (cx - w*0.12, base - h), (cx + w*0.02, base - h*1.02), (cx, base)])
    R = poly([(cx + w*0.02, base - h*1.02), (cx + w/2, base), (cx, base)])
    c.drawPath(L, fillp(Color=C('#b9b3d6'))); c.drawPath(R, fillp(Color=C('#8f88b5')))
    cap = poly([(cx - w*0.28, base - h*0.58), (cx - w*0.12, base - h), (cx + w*0.02, base - h*1.02), (cx + w*0.3, base - h*0.55), (cx + w*0.1, base - h*0.62), (cx - w*0.1, base - h*0.52)])
    c.drawPath(cap, fillp(Color=C('#ffffff')))
    c.save(); c.clipPath(R); c.drawPath(cap, fillp(Color=C('#dfe2f3'))); c.restore()

def pine(c, x, y, s, col='#2f7d4f'):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRect(skia.Rect(-8, -30, 8, 0), fillp(Color=C('#6b4128')))
    for i, (w, yy) in enumerate([(70, -20), (56, -70), (40, -115)]):
        c.drawPath(poly([(-w, yy), (0, yy - 85), (0, yy)]), fillp(Color=C(col)))
        c.drawPath(poly([(0, yy - 85), (w, yy), (0, yy)]), fillp(Color=C(darker(col, 0.75))))
    c.restore()

_rng = random.Random(7)
FLOWERS = [(_rng.uniform(-300, 1380), _rng.uniform(0, 1), _rng.choice(['#ffffff', '#ffd23f', '#ff7aa2', '#f28c28'])) for _ in range(160)]
ROCKS = [(_rng.uniform(-200, 1280), _rng.uniform(0.1, 1)) for _ in range(14)]

def ground(c, hy, near='#6fb046', far='#9cc95a', flowers=True):
    p = skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, hy), skia.Point(0, hy + 900)], [C(far), C(near)]))
    c.drawRect(skia.Rect(-600, hy, 1700, 2600), p)
    if flowers:
        for fx, d, col in FLOWERS:
            yy = hy + 20 + (d**1.6) * 1000; s = 2 + d * 7
            c.drawCircle(fx, yy, s, fillp(Color=C(col, 230)))
        for rx, d in ROCKS:
            yy = hy + 30 + (d**1.6) * 900; s = 8 + d * 26
            c.drawPath(poly([(rx - s, yy), (rx - s*0.4, yy - s*0.8), (rx + s*0.6, yy - s*0.6), (rx + s, yy)]), fillp(Color=C('#9a9aa8')))
            c.drawPath(poly([(rx - s*0.4, yy - s*0.8), (rx + s*0.6, yy - s*0.6), (rx + s, yy), (rx, yy)]), fillp(Color=C('#7b7b8a')))

def platform(c, cx, cy, w=520, h=120):
    top = oval(cx, cy, w/2, h/2)
    side = skia.Path(); side.addRect(skia.Rect(cx - w/2, cy, cx + w/2, cy + 50)); side.addOval(skia.Rect(cx - w/2, cy + 50 - h/2, cx + w/2, cy + 50 + h/2))
    c.drawPath(side, fillp(Color=C('#6e6a80'))); c.drawPath(side, strokep(INK, 5))
    shape(c, top, '#a7a2bc', outline=5, sdx=0, sdy=-10)
    for i in range(5):
        a = i * 1.3; c.drawLine(cx + math.cos(a)*w*0.3, cy + math.sin(a)*h*0.25, cx + math.cos(a)*w*0.38, cy + math.sin(a)*h*0.3, strokep('#8c87a3', 4))

def globe(c, x, y, r, t):
    g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), r*1.35, [C('#7fd0ff', 140), C('#7fd0ff', 0)]))
    c.drawCircle(x, y, r*1.35, g)
    body = circle(x, y, r); c.drawPath(body, fillp(Color=C('#2b7fd1')))
    c.save(); c.clipPath(body, doAntiAlias=True)
    rng = random.Random(3)
    off = (t * 120) % (r * 4)
    for i in range(9):
        bx = rng.uniform(-2*r, 2*r); by = rng.uniform(-r, r); s = rng.uniform(0.25, 0.5) * r
        for k in (-4*r, 0, 4*r):
            px = x + ((bx + off + k + 2*r) % (4*r)) - 2*r
            blob = skia.Path(); blob.moveTo(px - s, y + by)
            blob.cubicTo(px - s, y + by - s*0.8, px + s*0.2, y + by - s, px + s, y + by - s*0.2)
            blob.cubicTo(px + s*1.2, y + by + s*0.6, px - s*0.3, y + by + s*0.9, px - s, y + by); blob.close()
            c.drawPath(blob, fillp(Color=C('#4caf50'))); c.drawPath(blob, strokep('#2e7d32', 4))
    sh = skia.Paint(AntiAlias=True); sh.setShader(skia.GradientShader.MakeRadial(skia.Point(x - r*0.4, y - r*0.4), r*1.6, [C('#000000', 0), C('#000000', 0), C('#0a1a40', 150)], [0, 0.55, 1]))
    c.drawCircle(x, y, r, sh); c.restore()
    c.drawPath(body, strokep(INK, 6))

def stars(c, t, n=90):
    rng = random.Random(11)
    for i in range(n):
        x, y = rng.uniform(-100, 1180), rng.uniform(-100, 2000); s = rng.uniform(1.5, 4)
        c.drawCircle(x, y, s * (0.7 + 0.3*math.sin(t*3 + i)), fillp(Color=C('#ffffff', 200)))

def rays(c, x, y, t, col='#fff2b0', a=60):
    for i in range(14):
        ang = t * 0.15 + i * math.pi / 7
        p = poly([(x, y), (x + math.cos(ang - 0.08)*1600, y + math.sin(ang - 0.08)*1600), (x + math.cos(ang + 0.08)*1600, y + math.sin(ang + 0.08)*1600)])
        c.drawPath(p, fillp(Color=C(col, a)))

def qmark(c, x, y, s, font):
    paint = fillp(Color=C('#ffd23f'))
    c.drawString('?', x - font.measureText('?')*s/2, y, font, strokep(INK, 10)) if False else None
    c.save(); c.translate(x, y); c.scale(s, s)
    w = font.measureText('?')
    c.drawString('?', -w/2, 0, font, strokep(INK, 12)); c.drawString('?', -w/2, 0, font, paint)
    c.restore()

# ---------------- cinematic LOOK helpers (25 Dec 2026 style upgrade, flat 2D) ----------------
# New names only, so earlier episodes are unchanged. Use: warm_glow around flames/doors, soft_shadow under
# characters, lamp_row for diyas lighting one by one, lit_doorway for a glowing shrine door, reflect for rippling water.
def warm_glow(c, x, y, r, col='#ffb347', a=160):
    g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), max(1, r), [C(col, int(max(0, min(255, a)))), C(col, 0)]))
    c.drawCircle(x, y, r, g)

def soft_shadow(c, x, y, rx, ry=None, a=80, blur=14, col='#000000'):
    p = skia.Paint(AntiAlias=True, Color=C(col, a)); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    c.drawOval(skia.Rect(x - rx, y - (ry or rx*0.18), x + rx, y + (ry or rx*0.18)), p)

def diya_lit(c, x, y, s, T, k=1.0, seed=0):
    """clay diya; k = 0 unlit ... 1 fully lit (flame grows, glow blooms)"""
    if k > 0:
        warm_glow(c, x, y - 34*s, 150*s*(0.5 + 0.5*k), '#ffb347', 120*k)
        warm_glow(c, x, y - 34*s, 60*s, '#fff2b0', 170*k)
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-40, -10); p.quadTo(0, 40, 40, -10); p.close(); shape(c, p, '#c2563a', outline=4)
    c.drawPath(oval(0, -10, 40, 7), fillp(Color=C('#7a2e1a')))
    if k > 0:
        fh = (50 + 6*math.sin(T*9 + seed*1.7))*k
        fl = skia.Path(); fl.moveTo(0, -12 - fh); fl.quadTo(14, -24, 0, -12); fl.quadTo(-14, -24, 0, -12 - fh)
        c.drawPath(fl, fillp(Color=C('#ffb347'))); c.drawPath(fl, strokep(INK, 3))
        c.drawPath(oval(0, -22 - fh*0.25, 4, fh*0.22), fillp(Color=C('#fff6d0')))
    c.restore()

def lamp_row(c, pts, u, T, t_on=0.0, gap=0.35, s=0.7, ramp=0.3):
    """diyas at pts light up one by one from local time t_on; returns how many are lit"""
    n = 0
    for i, (x, y) in enumerate(pts):
        k = max(0.0, min(1.0, (u - t_on - i*gap)/ramp))
        k = k*k*(3 - 2*k)
        diya_lit(c, x, y, s, T, k, seed=i); n += k > 0.5
    return n

def lit_doorway(c, x0, y0, x1, y1, a=1.0, col='#ffd98a', floor_y=None):
    """warm light spilling out of an arched doorway: inner glow, halo around the frame, light pool on the floor"""
    cx, w = (x0 + x1)/2, x1 - x0
    warm_glow(c, cx, (y0 + y1)/2, max(w, y1 - y0)*0.95, col, 120*a)
    door = rrect(x0, y0, x1, y1, w/2)
    g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [C('#fff6d8', int(255*a)), C(col, int(235*a))]))
    c.drawPath(door, g)
    fy = y1 if floor_y is None else floor_y
    pool = poly([(x0 + 10, fy), (x1 - 10, fy), (x1 + w*0.9, fy + 260), (x0 - w*0.9, fy + 260)])
    g2 = skia.Paint(AntiAlias=True); g2.setShader(skia.GradientShader.MakeLinear([skia.Point(0, fy), skia.Point(0, fy + 260)], [C(col, int(110*a)), C(col, 0)]))
    c.drawPath(pool, g2)

def reflect(c, draw_fn, line_y, T, depth=520, alpha=120, amp=7, band=8, tint=None, W=1080):
    """rippling mirror image of whatever draw_fn(canvas) paints above line_y, drawn below line_y.
    draw_fn must draw in world coordinates; only the strip [line_y - depth, line_y] is mirrored."""
    surf = skia.Surface(W, int(depth)); sc = surf.getCanvas(); sc.translate(0, -(line_y - depth)); draw_fn(sc)
    img = surf.makeImageSnapshot()
    c.save(); c.clipRect(skia.Rect(0, line_y, W, line_y + depth)); c.translate(0, 2*line_y); c.scale(1, -1)
    for by in range(0, int(depth), band):
        f = by/depth
        dx = amp*(0.4 + 1.6*f)*math.sin(T*2.6 + by*0.045) + amp*0.5*math.sin(T*1.3 - by*0.11)
        p = skia.Paint(AntiAlias=True); p.setAlphaf(max(0.0, alpha/255*(1 - 0.7*f)))
        src = skia.Rect(0, depth - by - band, W, depth - by)
        dst = skia.Rect(dx, line_y - by - band, W + dx, line_y - by)
        c.drawImageRect(img, src, dst, skia.SamplingOptions(skia.FilterMode.kLinear), p)
    c.restore()
    if tint: c.drawRect(skia.Rect(0, line_y, W, line_y + depth), fillp(Color=C(tint, 70)))
    for i in range(10):   # glints on the ripples
        gy = line_y + 20 + i*depth/11; gx = (i*173 + T*40*(1 if i % 2 else -1)) % (W + 200) - 100
        c.drawLine(gx, gy, gx + 60 + 30*math.sin(i), gy, strokep('#fff2c8', 3, 90))

# ---------------- fire helpers (added for ep19, new names only) ----------------
def flame_tongue(c, x, y, s, T, seed=0, a=255, glow=True):
    """one cartoon flame standing on (x, y): orange body, yellow core, flicker + sway, warm glow"""
    h = (90 + 16*math.sin(T*8 + seed*2.3))*s; w = 34*s; sway = 10*s*math.sin(T*6 + seed)
    if glow: warm_glow(c, x, y - h*0.4, h*0.95, '#ff8a2a', 90*a/255)
    def tongue(hh, ww, col, outline):
        p = skia.Path(); p.moveTo(x, y)
        p.cubicTo(x - ww*1.25, y - hh*0.3, x - ww*0.35 + sway, y - hh*0.72, x + sway*1.5, y - hh)
        p.cubicTo(x + ww*0.55 + sway, y - hh*0.62, x + ww*1.25, y - hh*0.3, x, y); p.close()
        c.drawPath(p, fillp(Color=C(col, a)))
        if outline: c.drawPath(p, strokep(INK, 3*s + 1, a))
    tongue(h, w, '#ff6a1a', True); tongue(h*0.62, w*0.6, '#ffd23f', False)

def fire_patch(c, x, y, w, T, n=5, s=1.0, seed=0, a=255):
    """a row of n flames spread over width w centred at x"""
    for i in range(n):
        fx = x - w/2 + (i + 0.5)*w/n
        flame_tongue(c, fx, y + 6*math.sin(i*1.7), s*(0.75 + 0.35*((i*7 + seed) % 5)/4), T, seed=seed + i, a=a, glow=(i % 2 == 0))
