from engine import *
import engine as E
import random as _r

HL = ['BARBAREEK', 'MAHABHARAT', 'KRISHNA', 'BHEEM', 'GHATOTKACH', 'SHIV', 'TEEN', 'BAAN', 'SIR', 'PEEPAL', 'PATTA', 'PAIR',
      'HAAR', 'VACHAN', 'MAA', 'PRABHU', 'SHYAM', 'KHATU', 'SAHAARA', 'ATHARAH', 'KHATRA', 'EK', 'MINUTE', 'DOST', 'BHEJO', 'KALIYUG']
WIDE = dict(hook=1.25, meet=1.2, arrow_tree=1.15, seesaw=1.0, hilltop=1.1, temple=1.15, tree_challenge=1.15, hide_leaf=1.2)
NUDGE = None
CTA_TITLE = 'HAARE KA SAHAARA'
CTA_BUTTONS = [('BHEJO USS DOST KO', '#e0337a', 820, 'plane'), ('FOLLOW KARO', '#1f6fe5', 990, 'plus')]

BARB = dict(skin='#c98a5e', cloth='#9b2335', sash='#f2b731', hair='#1d1414', earring=True, headband=True, legs='#9b2335')
OLD = dict(skin='#e8b98a', cloth='#f3efe4', beard=True, shikha=True, mala=True, tilak=True)
KRISHNA = dict(skin='#4f7fd6', cloth='#f6c431', sash='#d7263d', crown=True, feather=True, hair='#1d1414', earring=True, mala=True, legs='#f6c431')
BHEEM = dict(skin='#b97a4f', cloth='#7a4a2a', sash='#f2b731', crown=True, hair='#1d1414', earring=True)
GHATOT = dict(skin='#6b4a3a', cloth='#3d5a40', hair='#120c0a', earring=True, mala=True)

# ---------------- extra art ----------------
def feather(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(18)
    c.drawLine(0, 0, 0, -90, strokep(INK, 7)); c.drawLine(0, 0, 0, -90, strokep('#2f8f5b', 3))
    shape(c, oval(0, -80, 22, 40), '#2f8f5b', outline=4)
    c.drawPath(oval(0, -76, 13, 22), fillp(Color=C('#1aa3a3'))); c.drawCircle(0, -74, 8, fillp(Color=C('#132b6b')))
    c.restore()

def hero(c, P, x, y, sc, T, **kw):
    """person + per-character extras drawn in world coords"""
    h = person(c, P, x, y, sc, T, **kw)
    flip = kw.get('flip', False); seated = kw.get('seated', False)
    by = math.sin(T*2.2 + kw.get('seed', 0)) * 3 if kw.get('bob', True) else 0
    hy = y + (by - (40 if seated else 45) - 105 - 64) * sc
    if P.get('feather'): feather(c, x + (18 if not flip else -18)*sc, hy - 70*sc, sc)
    if P.get('headband'):
        c.drawLine(x - 70*sc, hy - 40*sc, x + 70*sc, hy - 40*sc, strokep(INK, 16*sc)); c.drawLine(x - 70*sc, hy - 40*sc, x + 70*sc, hy - 40*sc, strokep('#f2b731', 9*sc))
    if P.get('tilak'):
        c.drawLine(x - 6*sc, hy - 50*sc, x - 6*sc, hy - 28*sc, strokep('#f5f5f5', 4*sc)); c.drawLine(x + 6*sc, hy - 50*sc, x + 6*sc, hy - 28*sc, strokep('#f5f5f5', 4*sc))
        c.drawLine(x, hy - 46*sc, x, hy - 30*sc, strokep('#d7263d', 4*sc))
    return h

def quiver(c, x, y, sc, glow=1.0, n=3, T=0):
    c.save(); c.translate(x, y); c.scale(sc, sc); c.rotate(-20)
    for i in range(n):
        ax = -14 + i*14
        c.drawLine(ax, -40, ax, -120, strokep(INK, 8)); c.drawLine(ax, -40, ax, -120, strokep('#d9a441', 4))
        g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeRadial(skia.Point(ax, -128), 30, [C('#7fe7ff', int(200*glow)), C('#7fe7ff', 0)]))
        c.drawCircle(ax, -128, 30, g)
        shape(c, poly([(ax - 8, -118), (ax, -142), (ax + 8, -118)]), '#bfefff', outline=3, shade=False)
    shape(c, rrect(-26, -60, 26, 40, 10), '#7a4a2a', outline=5)
    c.restore()

def bow(c, x, y, sc, drawn=0.0, flip=False):
    c.save(); c.translate(x, y); c.scale(-sc if flip else sc, sc)
    p = skia.Path(); p.moveTo(0, -150); p.quadTo(70, 0, 0, 150)
    c.drawPath(p, strokep(INK, 18)); c.drawPath(p, strokep('#9a5b2e', 10))
    pull = -50 * drawn
    c.drawLine(0, -150, pull, 0, strokep('#efe6cf', 3)); c.drawLine(pull, 0, 0, 150, strokep('#efe6cf', 3))
    if drawn > 0.2: arrow(c, pull + 100, 0, 1.0, 0)
    c.restore()

def arrow(c, x, y, sc, ang, glow=True, trail=0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(sc, sc)
    if trail:
        p = skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeLinear([skia.Point(-trail, 0), skia.Point(-60, 0)], [C('#7fe7ff', 0), C('#7fe7ff', 200)]))
        c.drawRect(skia.Rect(-trail, -8, -60, 8), p)
    if glow:
        g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeRadial(skia.Point(40, 0), 50, [C('#7fe7ff', 200), C('#7fe7ff', 0)]))
        c.drawCircle(40, 0, 50, g)
    c.drawLine(-70, 0, 50, 0, strokep(INK, 9)); c.drawLine(-70, 0, 50, 0, strokep('#d9a441', 5))
    shape(c, poly([(44, -12), (76, 0), (44, 12)]), '#bfefff', outline=3, shade=False)
    for s in (-1, 1): shape(c, poly([(-70, 0), (-56, s*14), (-46, 0)]), '#e94f4f', outline=3, shade=False)
    c.restore()

def mace(c, x, y, sc):
    c.save(); c.translate(x, y); c.scale(sc, sc); c.rotate(-25)
    c.drawLine(0, 30, 0, -120, strokep(INK, 16)); c.drawLine(0, 30, 0, -120, strokep('#c0841a', 9))
    shape(c, circle(0, -150, 42), '#f2b731', outline=5)
    for i in range(4): c.drawLine(-40, -165 + i*12, 40, -165 + i*12, strokep('#c0841a', 3))
    c.restore()

_lr = _r.Random(4)
LEAVES = [(_lr.uniform(-1, 1), _lr.uniform(-1, 1), _lr.uniform(0, 360)) for _ in range(60)]
LEAVES = [(a, b, r) for a, b, r in LEAVES if a*a + b*b < 1]

def leaf(c, x, y, s, rot, col='#4fae4a', hole=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    p = skia.Path(); p.moveTo(0, 20); p.cubicTo(-22, 4, -18, -16, 0, -10); p.cubicTo(18, -16, 22, 4, 0, 20); p.lineTo(0, 34)
    c.drawPath(p, fillp(Color=C(col))); c.drawPath(p, strokep('#2e6b2b', 2.5))
    if hole > 0: c.drawCircle(0, 2, 5*hole, fillp(Color=C('#fff6c4'))); c.drawCircle(0, 2, 5*hole, strokep(INK, 1.5))
    c.restore()

def peepal(c, x, y, sc, T, holes=0.0, hidden_gone=True):
    c.save(); c.translate(x, y); c.scale(sc, sc)
    c.drawPath(oval(0, 0, 200, 30), fillp(Color=C('#000000', 50)))
    tr = skia.Path(); tr.moveTo(-50, 0); tr.cubicTo(-40, -150, -70, -250, -30, -330); tr.lineTo(30, -330); tr.cubicTo(60, -250, 40, -150, 60, 0); tr.close()
    shape(c, tr, '#7a4a2a', outline=6)
    for dx, dy, r in [(-150, -420, 130), (130, -430, 140), (0, -540, 170), (-60, -380, 120), (90, -370, 120)]:
        shape(c, circle(dx, dy, r), '#3f8f4a', outline=6, sdx=14, sdy=14)
    for i, (a, b, rot) in enumerate(LEAVES):
        lx, ly = a*230, -450 + b*170
        sway = math.sin(T*2 + i) * 6
        leaf(c, lx, ly, 1.3, rot + sway, '#6cc25a' if i % 3 else '#58b04c', hole=holes)
    c.restore()

def soldiers(c, x0, y0, n, col, flag, T, s=0.5, cols=8, flip=False, alpha=255):
    for i in range(n):
        r, k = divmod(i, cols)
        x = x0 + k*46*s*2 + (r % 2)*20*s; y = y0 + r*42*s*2
        bob = math.sin(T*6 + i) * 3
        c.save(); c.translate(x, y + bob); c.scale(-s if flip else s, s)
        c.drawPath(oval(0, 0, 26, 7), fillp(Color=C('#000000', 40)))
        shape(c, rrect(-18, -64, 18, -8, 10), col, outline=4, alpha=alpha)
        shape(c, circle(0, -82, 20), '#e0a77a', outline=4, alpha=alpha)
        c.drawPath(oval(0, -96, 20, 9), fillp(Color=C('#555a66', alpha)))
        c.drawLine(24, -4, 24, -110, strokep(INK, 4))
        if i % 4 == 0:
            c.drawPath(poly([(24, -110), (62, -100), (24, -88)]), fillp(Color=C(flag, alpha))); c.drawPath(poly([(24, -110), (62, -100), (24, -88)]), strokep(INK, 3))
        c.restore()

def battlefield_bg(c, T, mood='sunset'):
    if mood == 'sunset': sky(c, '#f19a7a', '#ffd6a0'); sun(c, 760, 600, 150, '#ffe2a8')
    else: sky(c, '#8ec9f0', '#ffe2bd'); sun(c, 800, 480, 90, '#fff1b8')
    for i, (x, y, s) in enumerate([(160, 330, 0.9), (880, 260, 0.7)]):
        cloud(c, ((x + T*12*(1 + i*0.3)) % 1400) - 160, y, s, 235)
    mountain(c, 200, 900, 640, 330, '#c9a37a', '#a8825a', snow=False); mountain(c, 880, 900, 700, 380, '#c9a37a', '#a8825a', snow=False)
    ground(c, 890, near='#c9a85a', far='#ddc27a')

def forest_bg(c, T):
    sky(c, '#9fd3f2', '#e8f6e0'); sun(c, 820, 420, 80, '#fff4c0')
    for x, s in [(-20, 1.6), (180, 1.3), (900, 1.5), (1080, 1.7), (700, 1.1)]: pine(c, x, 900, s, '#3b8a58')
    ground(c, 880, near='#5ea24a', far='#8cc260')
    p = skia.Path(); p.moveTo(380, 2000); p.quadTo(520, 1200, 560, 890); p.lineTo(600, 890); p.quadTo(700, 1200, 860, 2000); p.close()
    c.drawPath(p, fillp(Color=C('#d8c08a')))

def head_on_pedestal(c, x, y, sc, T, glow=0.0):
    c.save(); c.translate(x, y); c.scale(sc, sc)
    if glow:
        g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeRadial(skia.Point(0, -200), 300, [C('#fff2b0', int(160*glow)), C('#fff2b0', 0)]))
        c.drawCircle(0, -200, 300, g)
    for r in range(3):
        for k in range(4 - r):
            bx = -150 + r*50 + k*100; byy = -r*50
            shape(c, rrect(bx, byy - 50, bx + 100, byy, 6), '#c2563a', outline=4, sdx=-4, sdy=-4)
    c.restore()
    c.save(); c.translate(x, y - 150*sc); c.scale(sc, sc)
    head_human(c, BARB, T, 0, -70, 0, 'happy', 0, 2)
    c.drawLine(-70, -110, 70, -110, strokep(INK, 16)); c.drawLine(-70, -110, 70, -110, strokep('#f2b731', 9))
    for i in range(15):
        a = math.pi * (0.05 + 0.9 * i / 14); c.drawCircle(math.cos(a)*90, -10 + math.sin(a)*40, 14, fillp(Color=C('#f28c28' if i % 2 else '#ffd23f'))); c.drawCircle(math.cos(a)*90, -10 + math.sin(a)*40, 14, strokep(INK, 3))
    c.restore()

def temple(c, x, y, sc, T):
    c.save(); c.translate(x, y); c.scale(sc, sc)
    shape(c, rrect(-260, -60, 260, 0, 6), '#e9d8b4', outline=6)
    shape(c, rrect(-200, -300, 200, -60, 6), '#f3e6c8', outline=6)
    sh = skia.Path(); sh.moveTo(-170, -300); sh.cubicTo(-160, -520, -60, -640, 0, -680); sh.cubicTo(60, -640, 160, -520, 170, -300); sh.close()
    shape(c, sh, '#f6efe0', outline=6)
    for i in range(5): c.drawLine(-150 + i*15, -330 - i*60, 150 - i*15, -330 - i*60, strokep('#d8c7a0', 5))
    shape(c, circle(0, -690, 22), '#f2b731', outline=5)
    c.drawLine(0, -710, 0, -800, strokep(INK, 5))
    fl = poly([(0, -800), (90 + 10*math.sin(T*4), -780), (0, -750)]); c.drawPath(fl, fillp(Color=C('#f28c28'))); c.drawPath(fl, strokep(INK, 4))
    door = rrect(-70, -230, 70, -60, 60); c.drawPath(door, fillp(Color=C('#3a2418'))); c.drawPath(door, strokep(INK, 5))
    g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeRadial(skia.Point(0, -140), 80, [C('#ffd98a', 230), C('#ffd98a', 0)]))
    c.drawCircle(0, -140, 80, g)
    for i in range(13):
        a = math.pi * i / 12; c.drawCircle(-200 + 400*i/12, -300 + 30*math.sin(a), 13, fillp(Color=C('#f28c28' if i % 2 else '#ffd23f')))
    c.restore()

def chipO(text, x, y, col, k=1.0):
    E.OVER.append(lambda c: chip(c, text, x, y, col, k))

def vanish(c, x, y, k):
    for i in range(6):
        a = i * math.pi / 3; c.drawCircle(x + math.cos(a)*30*k, y - 40 + math.sin(a)*30*k, 22*(1 - k) + 4, fillp(Color=C('#efe6d8', int(220*(1 - k)))))

# ---------------- shots ----------------
def shot(c, name, u, d, T, l):
    if name == 'hook':
        battlefield_bg(c, T)
        soldiers(c, 60, 920, 16, '#3a5bb8', '#3a5bb8', T, s=0.6, cols=6)
        soldiers(c, 620, 920, 16, '#8a2f8f', '#8a2f8f', T, s=0.6, cols=6, flip=True)
        c.save(); cam(c, lerp(1.0, 1.1, u/d), 540, 1100)
        quiver(c, 470, 1050, 1.0, T=T)
        h = hero(c, BARB, 540, 1260, 1.25, T, mood='determined', arms=('out', 'down'))
        bow(c, h['L'][0], h['L'][1], 0.9, drawn=min(1, u/1.5), flip=True)
        c.restore()
        if u > 4.0:
            k = ease((u - 4.0) / 1.5)
            g = skia.Paint(); g.setShader(skia.GradientShader.MakeRadial(skia.Point(540, 800), 900, [C('#ffffff', int(120*k)), C('#ffffff', 0)])); c.drawRect(skia.Rect(0, 0, W, H), g)
    elif name == 'who':
        battlefield_bg(c, T); c.save(); cam(c, 1.0 + 0.05*u/d, 540, 1100)
        quiver(c, 450, 1080, 1.3, T=T)
        hero(c, BARB, 540, 1360, 1.6, T, mood='normal', arms=('down', 'down'), look=0.4)
        c.restore()
        if u > 0.4: qmark(c, 540, 470, 3.0*ease((u - 0.4)/0.18), skia.Font(LILITA, 110))
    elif name == 'family':
        forest_bg(c, T)
        ws = l['words']; t1 = ws[1][0] - l['start']; t2 = ws[4][0] - l['start']
        hero(c, GHATOT, 820, 1150, 1.15, T, mood='happy', arms=('down', 'down'), seed=3) if u > t2 - 0.2 else None
        if u > t1 - 0.2:
            hero(c, BHEEM, 250, 1150, 1.15, T, mood='happy', arms=('down', 'hold'), seed=2); mace(c, 340, 980, 0.9)
        hero(c, BARB, 540, 1230, 1.05, T, mood='happy', arms=('down', 'down'))
        if u > t1: chipO('BHEEM', 250, 520, '#7a4a2a', ease((u - t1)/0.2))
        if u > t2: chipO('GHATOTKACH', 820, 470, '#3d5a40', ease((u - t2)/0.2))
        chipO('BARBAREEK', 540, 640, '#9b2335')
    elif name == 'boon':
        sky(c, '#2a2350', '#7a5fa8'); stars(c, T, 60)
        mountain(c, 540, 1000, 900, 520, '#8f88b5', '#6d6694')
        ground(c, 1000, near='#4a5a7a', far='#6a7a9a', flowers=False)
        rays(c, 540, 520, T, '#fff2b0', 40 if u > 1.5 else 0)
        if u > 1.0:
            k = ease((u - 1.0)/0.8)
            c.save(); c.translate(540, 700); c.scale(k, k); c.translate(-540, -700)
            hero(c, SHIVA, 540, 860, 1.2, T, arms=('bless', 'down'), bob=False)
            c.restore()
        hero(c, BARB, 540, 1320, 1.25, T, seated=True, mood='happy', arms=('fold', 'fold'))
        if u > d - 1.6:
            k = ease((u - (d - 1.6))/1.0)
            for i in range(3): arrow(c, 440 + i*100, lerp(500, 980, k), 1.1, 90, trail=0)
    elif name == 'arrows':
        battlefield_bg(c, T)
        mid = (l['words'][3][0] - l['start'])
        n_alive = 24
        cols = ['#8a2f8f'] * n_alive
        for i in range(n_alive):
            r, k2 = divmod(i, 6); x = 200 + k2*130 + (r % 2)*40; y = 960 + r*95
            if u > mid + 0.4 + i*0.03:
                vanish(c, x, y, min(1, (u - mid - 0.4 - i*0.03)/0.5)); continue
            soldiers(c, x, y, 1, '#8a2f8f', '#8a2f8f', T, s=0.8)
            if u > 0.5 + i*0.05:
                c.drawCircle(x, y - 150, 14, fillp(Color=C('#ff3b3b'))); c.drawCircle(x, y - 150, 14, strokep(INK, 3))
        if u < mid:
            k = (u % 1.4) / 1.4; arrow(c, lerp(-100, 1200, k), 760 + math.sin(k*6)*40, 1.0, 0, trail=260)
            E.OVER.append(lambda c: chip(c, 'BAAN 1: NISHAAN', 540, 400, '#d7263d'))
        else:
            k = min(1, (u - mid)/1.2); arrow(c, lerp(-100, 1200, k), 760, 1.2, 0, trail=320)
            E.OVER.append(lambda c: chip(c, 'BAAN 2: KHATAM', 540, 400, '#1f6fe5'))
    elif name in ('meet', 'tree_challenge', 'hide_leaf'):
        forest_bg(c, T)
        peepal(c, 540, 1000, 0.95 if name != 'meet' else 0.8, T)
        if name == 'meet':
            k = ease(u / 2.0)
            hero(c, BARB, lerp(-100, 300, k), 1180, 1.0, T*1.5, mood='normal', arms=('down', 'down'))
            quiver(c, lerp(-150, 250, k), 980, 0.8, T=T)
            hero(c, OLD, 790, 1180, 1.0, T, mood='normal', arms=('hold', 'down'), flip=True, seed=5, look=-0.5)
            c.drawLine(735, 1180, 700, 900, strokep(INK, 12)); c.drawLine(735, 1180, 700, 900, strokep('#9a5b2e', 6))
            ws = l['words']; tk = [w for w in ws if w[1].startswith('Krishna')][0][0] - l['start']
            if u > tk:
                kk = ease((u - tk)/0.3)
                g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeRadial(skia.Point(790, 900), 260, [C('#6fa8ff', int(150*kk)), C('#6fa8ff', 0)])); c.drawCircle(790, 900, 260, g)
                for i in range(6): sparkle(c, 790 + math.cos(T*2 + i)*170, 900 + math.sin(T*2 + i)*170, 12, '#cfe3ff')
        else:
            hero(c, BARB, 280, 1200, 1.0, T, mood='happy' if name == 'hide_leaf' and u < 2.6 else 'normal', arms=('down', 'down'),
                 look=0.5) if name != 'hide_leaf' else hero(c, BARB, 280, 1200, 1.0, T, mood='happy', arms=('fold', 'fold'))
            h = hero(c, OLD, 800, 1200, 1.0, T, talk=talk('OLD', T), mood='normal', arms=('down', 'point') if name == 'tree_challenge' else ('down', 'down'), flip=True, seed=5)
            if name == 'hide_leaf':
                tk = l['words'][5][0] - l['start']
                if u > tk:
                    k = ease((u - tk)/1.5)
                    fx, fy = lerp(700, 830, k), lerp(820, 1195, k)
                    leaf(c, fx, fy, 2.0, k*200, '#6cc25a')
                    if k > 0.95:
                        E.OVER.append(lambda c: chip(c, 'SHHH...', 800, 520, '#3a2418'))
    elif name == 'arrow_tree':
        forest_bg(c, T)
        ts = l['words'][2][0] - l['start']
        peepal(c, 540, 1000, 0.95, T, holes=min(1, max(0, (u - 0.6)/1.5)))
        hero(c, BARB, 220, 1230, 0.95, T, mood='determined', arms=('out', 'down'))
        hero(c, OLD, 830, 1230, 0.95, T, mood='shock' if u > ts + 1.2 else 'normal', arms=('down', 'down'), flip=True, seed=5)
        if u < ts + 1.0:
            k = u / (ts + 1.0); a = k * 2.4 * math.pi
            arrow(c, 540 + math.cos(a)*230, 560 + math.sin(a)*150, 0.8, math.degrees(a) + 90, trail=180)
        else:
            a = (u - ts) * 6
            arrow(c, 830 + math.cos(a)*90, 1215 + math.sin(a)*24, 0.6, math.degrees(a) + 90, trail=120)
    elif name in ('barb_conf', 'barb_warn', 'barb_vow', 'barb_offer'):
        bg = forest_bg if name != 'barb_offer' else (lambda c, T: (sky(c, '#3b2f6b', '#f0907a'), ground(c, 1100, flowers=False, near='#4c7a3a', far='#7a8f55')))
        bg(c, T)
        c.save(); cam(c, lerp(1.0, 1.06, u/d), 540, 1150)
        if name == 'barb_offer':
            rays(c, 540, 700, T, '#cfe3ff', 40)
            hero(c, BARB, 540, 1330, 1.6, T, talk=talk('BARB', T), seated=True, mood='happy', arms=('fold', 'fold'))
        else:
            quiver(c, 450, 1020, 1.3, T=T)
            mood = {'barb_conf': 'determined', 'barb_warn': 'normal', 'barb_vow': 'normal'}[name]
            arms = {'barb_conf': ('down', 'up'), 'barb_warn': ('down', 'point'), 'barb_vow': ('down', 'down')}[name]
            hero(c, BARB, 540, 1320, 1.6, T, talk=talk('BARB', T), mood=mood, arms=arms, look=0.6)
        c.restore()
        if name == 'barb_vow' and u > 2.2:
            E.OVER.append(lambda c: chip(c, 'VACHAN: HAARNE WALE KA SAATH', 540, 420, '#d7263d', ease((u - 2.2)/0.2)))
    elif name in ('old_laugh', 'old_ask'):
        forest_bg(c, T); c.save(); cam(c, lerp(1.0, 1.06, u/d), 540, 1150)
        hero(c, OLD, 540, 1300, 1.5, T, talk=talk('OLD', T), mood='happy' if name == 'old_laugh' and u > 1.6 else 'normal', arms=('down', 'down'), seed=5, look=-0.5)
        c.restore()
    elif name == 'seesaw':
        battlefield_bg(c, T)
        ws = l['words']; base = l['start']
        swaps = [w[0] - base for w in ws if w[1].startswith(('jeetne', 'badlega', 'baar-baar', 'senayein'))]
        side = 0; nL, nR = 18, 18
        for i, ts in enumerate(swaps):
            if u > ts: side = 1 - side; (nL, nR) = (nL - 5, nR) if side == 1 else (nL, nR - 5)
        if u > d - 1.2: nL, nR = 0, 0
        soldiers(c, 70, 1000, max(0, nL), '#3a5bb8', '#3a5bb8', T, s=0.62, cols=5)
        soldiers(c, 600, 1000, max(0, nR), '#8a2f8f', '#8a2f8f', T, s=0.62, cols=5, flip=True)
        bx = 300 if side == 0 else 780
        quiver(c, bx - 40, 770, 0.9, T=T)
        hero(c, BARB, bx, 860, 0.9, T, mood='determined', arms=('down', 'down'))
        E.OVER.append(lambda c: chip(c, 'PAALA BADLO = SAB KHATAM', 540, 400, '#3a2418'))
    elif name == 'reveal':
        forest_bg(c, T)
        k = ease((u - 0.3)/1.2)
        rays(c, 540, 820, T, '#cfe3ff', int(60*k))
        g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeRadial(skia.Point(540, 900), 500, [C('#bcd6ff', int(200*k)), C('#bcd6ff', 0)])); c.drawCircle(540, 900, 500, g)
        c.save(); cam(c, lerp(1.0, 1.08, u/d), 540, 1150)
        if k < 0.5: hero(c, OLD, 540, 1400, 1.6, T, mood='normal', arms=('down', 'down'), seed=5)
        else: hero(c, KRISHNA, 540, 1400, 1.6, T, mood='happy' if u < d - 1.5 else 'normal', arms=('bless', 'down'), seed=6)
        c.restore()
        if 0.4 < k < 0.6: c.drawRect(skia.Rect(0, 0, W, H), fillp(Color=C('#ffffff', int(255*(1 - abs(k - 0.5)*10)))))
    elif name == 'hilltop':
        battlefield_bg(c, T, 'sunset')
        soldiers(c, 120, 1100, 24, '#3a5bb8', '#3a5bb8', T*2, s=0.3, cols=8)
        soldiers(c, 600, 1100, 24, '#8a2f8f', '#8a2f8f', T*2, s=0.3, cols=8, flip=True)
        for i in range(5): c.drawCircle(300 + i*130 + math.sin(T + i)*20, 1080, 40 + 10*math.sin(T*2 + i), fillp(Color=C('#e9dcc4', 120)))
        hill = skia.Path(); hill.moveTo(-100, 1100); hill.quadTo(540, 560, 1180, 1100); hill.close()
        c.drawPath(hill, fillp(Color=C('#8a9a52'))); c.drawPath(hill, strokep(INK, 6))
        head_on_pedestal(c, 540, 900, 1.15, T, glow=0.6)
        n = min(18, int(u / d * 22) + 1)
        E.OVER.append(lambda c: chip(c, f'DIN {n}/18', 540, 400, '#9b2335'))
    elif name == 'boon2':
        sky(c, '#ffcf7a', '#fff1cc'); rays(c, 540, 820, T, '#ffffff', 50)
        ground(c, 1150, flowers=False, near='#8fc15a', far='#b5d77a')
        c.save(); cam(c, lerp(1.0, 1.05, u/d), 540, 1150)
        hero(c, KRISHNA, 540, 1420, 1.6, T, talk=0, mood='happy', arms=('bless', 'down'), seed=6)
        c.restore()
        ts = [w for w in l['words'] if w[1].startswith('Shyam')][0][0] - l['start']
        if u > ts: E.OVER.append(lambda c: chip(c, 'SHYAM', 540, 420, '#1f4fa8', 1.4*ease((u - ts)/0.2)))
    elif name == 'temple':
        sky(c, '#ffb68a', '#ffe6c4'); sun(c, 820, 560, 110, '#fff1c8')
        mountain(c, 140, 960, 600, 260, '#d9a87a', '#b88860', snow=False); mountain(c, 960, 960, 560, 300, '#d9a87a', '#b88860', snow=False)
        ground(c, 950, near='#e0c08a', far='#ecd6a6', flowers=False)
        c.save(); cam(c, lerp(1.0, 1.08, u/d), 540, 1100)
        temple(c, 540, 1140, 1.0, T)
        for i in range(10):
            x = 140 + i*85; hero(c, dict(skin='#d99a6c', cloth=['#d7263d', '#f28c28', '#2e8b6e', '#f6c431'][i % 4]), x, 1250 + (i % 2)*30, 0.32, T, mood='happy', arms=('fold', 'fold'), seed=i, bob=True)
        c.restore()
        ts = [w for w in l['words'] if w[1].startswith('haare')][0][0] - l['start']
        E.OVER.append(lambda c: chip(c, 'KHATU SHYAM, RAJASTHAN', 540, 400, '#9b2335'))
        if u > ts: E.OVER.append(lambda c: chip(c, 'HAARE KA SAHAARA', 540, 520, '#f28c28', ease((u - ts)/0.2)))
    elif name == 'cta':
        c.save(); cam(c, 1.1, 540, 900)
        sky(c, '#ffb68a', '#ffe6c4'); ground(c, 950, near='#e0c08a', far='#ecd6a6', flowers=False)
        temple(c, 540, 1140, 1.0, T)
        c.restore()
        tint(c, '#1b1030', 120)
        cta_cards(c, u, ease(u/0.35))
