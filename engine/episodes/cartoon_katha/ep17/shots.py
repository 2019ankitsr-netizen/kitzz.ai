from engine import *
import engine as E
import os, importlib.util as _iu

_HERE = E.HERE
def _load(ep):
    sp = _iu.spec_from_file_location('shots_' + ep, os.path.join(_HERE, ep, 'shots.py')); m = _iu.module_from_spec(sp); sp.loader.exec_module(m); return m
E3 = _load('ep03'); E15 = _load('ep15')
god, cosmos = E3.god, E3.cosmos
shivling = E15.shivling

HL = ['NANDI', 'KAAN', 'KYUN', 'MAHADEV', 'SHILAD', 'PUTRA', 'AMAR', 'TAPASYA', 'BAALAK', 'AATH', 'JAAP', 'HAMESHA',
      'HAAR', 'VAHAN', 'SWAMI', 'DARWAAZE', 'DHYAAN', 'DEVTA', 'MANOKAAMNA', 'AARTI', 'DIYE', 'SHIV', 'SUBAH',
      'DOST', 'BHEJO', 'WISH', 'FOLLOW', 'MANYATA']
WIDE = {}
NUDGE = None
CTA_TITLE = 'NANDI KE KAAN MEIN?'
CTA_BUTTONS = [('BHEJO WISH WALE DOST KO', '#e0337a', 820, 'plane'), ('FOLLOW KARO', '#1f6fe5', 990, 'plus')]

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

# ---------------- original characters ----------------
NANDI_BOY = dict(skin='#eab489', cloth='#f6f1e1', sash='#f28c28', hair='#1d1414', earring=True, legs='#f6f1e1')
SHILAD = dict(skin='#e0a77a', cloth='#d9822b', beard=True, shikha=True, mala=True, legs='#d9822b')
RISHI_A = dict(skin='#d99a6c', cloth='#3a6fb8', beard=True, shikha=True, legs='#3a6fb8')
RISHI_B = dict(skin='#e6b07f', cloth='#f6f1e1', sash='#d7263d', beard=True, shikha=True, legs='#f6f1e1')
DEVA = dict(skin='#f0c08a', cloth='#3a5bb8', crown=True, earring=True, sash='#f2b731')
DEVA2 = dict(skin='#e9b48a', cloth='#8a2f8f', crown=True, earring=True, sash='#f2b731')
BHAKT_M = dict(skin='#d99a6c', cloth='#2e8b6e', hair='#1d1414', sash='#f2b731')
BHAKT_F = dict(skin='#e2a47a', cloth='#d7263d', longhair=True, bindi=True, earring=True, sash='#f2b731')
BODY, BODY_D = '#f4efe4', '#d9d0bf'

def nandi(c, x, y, s, T, mood='normal', talkv=0.0, look=0.0, flip=False, ear_glow=0.0, garland=True, a=255, seed=3):
    """original cartoon seated bull (vahan), front-facing head; (x, y) = floor point. Head centre is about (x+200s, y-240s)."""
    soft_shadow(c, x + (20 if not flip else -20)*s, y, 260*s, 30*s, a=int(90*a/255))
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    if a < 255: c.saveLayerAlpha(None, a)
    tl = skia.Path(); tl.moveTo(-170, -120); tl.cubicTo(-240, -110 + 6*math.sin(T*3), -220, -40, -205, -20)
    c.drawPath(tl, strokep(INK, 14)); c.drawPath(tl, strokep(BODY, 7))
    shape(c, oval(-205, -14, 16, 22), '#5a4636', outline=4)
    shape(c, oval(-115, -32, 78, 34), BODY, outline=6)                           # folded back leg
    shape(c, oval(0, -108, 190, 92), BODY, outline=6, sdx=-14, sdy=-10)          # body
    jh = skia.Path(); jh.moveTo(-120, -170); jh.cubicTo(-60, -205, 40, -205, 90, -175); jh.lineTo(80, -86); jh.cubicTo(20, -70, -60, -70, -112, -86); jh.close()
    shape(c, jh, '#c0392b', outline=5)
    c.drawPath(jh, strokep('#f2b731', 7))
    for i in range(6): c.drawCircle(-90 + i*32, -95 + 6*math.sin(i), 6, fillp(Color=C('#f2b731')))
    for i in range(4):
        rp = poly([(-70 + i*45, -150), (-55 + i*45, -128), (-70 + i*45, -106), (-85 + i*45, -128)]); c.drawPath(rp, fillp(Color=C('#f2b731'))); c.drawPath(rp, strokep(INK, 3))
    shape(c, oval(85, -190, 58, 42), BODY, outline=6)                             # hump
    for lx in (105, 165):                                                          # folded front legs
        shape(c, rrect(lx - 32, -52, lx + 52, -6, 22), BODY, outline=5)
        shape(c, rrect(lx + 30, -40, lx + 60, -6, 8), '#5a4636', outline=4)
    nk = poly([(110, -175), (165, -235), (245, -230), (250, -150), (170, -95)]); shape(c, nk, BODY, outline=0, shade=False)
    hx, hy = 205, -240
    for sd in (-1, 1):                                                             # horns
        hp = skia.Path(); hp.moveTo(hx + sd*30, hy - 62); hp.quadTo(hx + sd*62, hy - 82, hx + sd*68, hy - 118)
        hp.quadTo(hx + sd*46, hy - 90, hx + sd*14, hy - 56); hp.close(); shape(c, hp, '#9a8a78', outline=4, shade=False)
    for sd in (-1, 1):                                                             # ears
        c.save(); c.translate(hx + sd*82, hy - 22); c.rotate(sd*22)
        if sd > 0 and ear_glow > 0:
            c.restore(); warm_glow(c, hx + sd*86, hy - 22, 120, '#ffd98a', 200*ear_glow); c.save(); c.translate(hx + sd*82, hy - 22); c.rotate(sd*22)
        shape(c, oval(0, 0, 44, 18), BODY, outline=5); c.drawPath(oval(sd*6, 0, 30, 9), fillp(Color=C('#f2b6a8')))
        c.restore()
    shape(c, oval(hx, hy, 66, 80), BODY, outline=6)                                # head
    shape(c, oval(hx, hy + 50, 50, 34), '#f2c6b8', outline=5)                      # muzzle
    for sd in (-1, 1): c.drawPath(oval(hx + sd*18, hy + 50, 7, 9), fillp(Color=C('#7a4a3a')))
    for i in range(3): c.drawLine(hx - 24, hy - 52 + i*9, hx + 24, hy - 52 + i*9, strokep('#f5f5f5', 4))
    c.drawLine(hx - 24, hy - 52, hx + 24, hy - 52, strokep('#b9b0a0', 1))
    c.drawCircle(hx, hy - 34, 6, fillp(Color=C('#d7263d')))
    eyes(c, hx, hy - 6, 26, 13, T, mood, look, seed)
    mouth(c, hx, hy + 72, 30, talkv, mood)
    if garland:
        for i in range(9):
            ang = math.pi*(0.08 + 0.84*i/8); gx = hx + math.cos(ang)*-70; gy = hy + 95 + math.sin(ang)*40
            c.drawCircle(gx, gy, 13, fillp(Color=C('#f28c28' if i % 2 else '#ffd23f'))); c.drawCircle(gx, gy, 13, strokep(INK, 2.5))
    shape(c, circle(hx, hy + 150, 17), '#f2b731', outline=4)                       # bell
    if ear_glow > 0:
        ex2, ey2 = hx + 86, hy - 22
        warm_glow(c, ex2, ey2, 80, '#fff2b0', 150*ear_glow)
        for i in range(4): sparkle(c, ex2 + math.cos(T*2 + i*1.6)*70, ey2 + math.sin(T*2 + i*1.6)*50, 11, '#fff6c4', int(230*ear_glow))
    c.drawLine(hx - 10, hy + 160, hx + 10, hy + 160, strokep(INK, 3))
    if a < 255: c.restore()
    c.restore()

def nandi_ear(x, y, s, flip=False):
    return (x + (-1 if flip else 1)*(205 + 86)*s, y - 262*s)

def message_trail(c, p0, p1, u, T, n=9, col='#fff2b0', lift=160):
    """glowing dots travelling from p0 to p1 on an arc (a wish carried to Mahadev)"""
    for i in range(n):
        f = ((u*0.6 + i/n) % 1.0)
        x = lerp(p0[0], p1[0], f); y = lerp(p0[1], p1[1], f) - math.sin(f*math.pi)*lift
        warm_glow(c, x, y, 34, col, 200*(1 - abs(f - 0.5)))
        sparkle(c, x, y, 12, '#fffbe6', int(230*(1 - abs(f - 0.5))))

def havan(c, x, y, s, T, k=1.0):
    warm_glow(c, x, y - 120*s, 420*s, '#ffb347', 150*k)
    c.save(); c.translate(x, y); c.scale(s, s)
    shape(c, poly([(-170, 0), (170, 0), (130, -90), (-130, -90)]), '#b0573a', outline=6)
    for i in range(4): c.drawLine(-150 + i*12, -22 - i*22, 150 - i*12, -22 - i*22, strokep('#8a3f28', 4))
    for i, (fx, fh) in enumerate([(-70, 150), (0, 230), (70, 160), (-30, 120), (35, 130)]):
        hh = fh*k*(0.9 + 0.12*math.sin(T*9 + i*1.9))
        p = skia.Path(); p.moveTo(fx - 42, -88); p.quadTo(fx - 30, -88 - hh*0.6, fx + 6*math.sin(T*7 + i), -88 - hh); p.quadTo(fx + 30, -88 - hh*0.6, fx + 42, -88); p.close()
        c.drawPath(p, fillp(Color=C('#ff7a1a' if i < 3 else '#ffcf4a'))); c.drawPath(p, strokep(INK, 4))
    c.restore()
    for i in range(6):
        ph = (T*0.8 + i/6) % 1
        sparkle(c, x + math.sin(i*2.1 + T)*90*s, y - 200*s - ph*300*s, 8, '#fff2b0', int(220*(1 - ph)))

def moon(c, x, y, r):
    warm_glow(c, x, y, r*3.2, '#cfe3ff', 110)
    c.drawCircle(x, y, r, fillp(Color=C('#fbf6e3'))); c.drawCircle(x, y, r, strokep(INK, 5))
    for dx, dy, rr in ((-20, -10, 12), (18, 16, 8), (8, -26, 6)): c.drawCircle(x + dx, y + dy, rr, fillp(Color=C('#e8dfc4')))

def tree(c, x, y, s, col='#3f8f4a'):
    c.save(); c.translate(x, y); c.scale(s, s)
    shape(c, rrect(-18, -160, 18, 0, 8), '#7a4a2a', outline=5)
    for dx, dy, r in ((-60, -200, 80), (60, -210, 85), (0, -280, 100)): shape(c, circle(dx, dy, r), col, outline=5)
    c.restore()

def hut(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    shape(c, rrect(-130, -170, 130, 0, 6), '#d9b27a', outline=6)
    shape(c, poly([(-170, -160), (0, -300), (170, -160)]), '#b98a3e', outline=6)
    for i in range(6): c.drawLine(-140 + i*56, -170, -20 + i*20, -280, strokep('#9a6f2e', 4))
    c.drawPath(rrect(-40, -110, 40, 0, 30), fillp(Color=C('#3a2418'))); c.drawPath(rrect(-40, -110, 40, 0, 30), strokep(INK, 5))
    c.restore()

def ashram_bg(c, T, mood='day'):
    if mood == 'day': sky(c, '#8ec9f0', '#ffe2bd'); sun(c, 820, 420, 80, '#fff1b8')
    elif mood == 'dusk': sky(c, '#3b2f6b', '#f0907a'); sun(c, 760, 760, 110, '#ffb46b')
    else: sky(c, '#2a1d4a', '#c86a4a')
    for x, y, s in ((170, 300, 0.9), (760, 250, 0.7)): cloud(c, ((x + T*10) % 1400) - 160, y, s, 220 if mood == 'day' else 120)
    mountain(c, 200, 880, 620, 380, '#a6a7cf', '#8180ad', snow=False); mountain(c, 900, 880, 640, 430, '#a6a7cf', '#8180ad', snow=False)
    ground(c, 880, near='#6fb046' if mood == 'day' else '#4c7a3a', far='#9cc95a' if mood == 'day' else '#7a8f55')
    tree(c, 70, 960, 1.0); tree(c, 1010, 940, 0.9, '#2f7d4f'); hut(c, 860, 900, 0.8)

# ---------------- temple set ----------------
def temple_bg(c, T, mode='day', floor_y=1120, door=1.0):
    """original temple mandapa: stone wall, pillars, garbhagriha door with glowing Shivling, bells; mode day/night/dawn"""
    if mode == 'night': sky(c, '#0d1030', '#2b1f4a'); stars(c, T, 60)
    elif mode == 'dawn': sky(c, '#f6a6b2', '#ffd8b0'); sun(c, 540, 330, 110, '#fff1c8')
    else: sky(c, '#ffcf7a', '#fff1cc')
    wall = '#e7cfa3' if mode == 'day' else ('#d9b98a' if mode == 'dawn' else '#5a4636')
    wall_d = darker(wall, 0.85)
    shape(c, rrect(-40, 420, 1120, floor_y + 4, 0), wall, outline=0, shade=False)
    for i in range(6): c.drawLine(-40, 470 + i*110, 1120, 470 + i*110, strokep(wall_d, 3))
    # shikhara band on top
    shape(c, poly([(-40, 430), (1120, 430), (1120, 380), (540, 300), (-40, 380)]), darker(wall, 0.92), outline=6)
    for i in range(11): c.drawCircle(40 + i*100, 410, 12, fillp(Color=C('#f2b731')))
    # door frame + glowing garbhagriha
    shape(c, rrect(355, 520, 725, floor_y + 4, 160), '#b0573a' if mode != 'night' else '#7a3a28', outline=7)
    lit_doorway(c, 395, 570, 685, floor_y, door, floor_y=floor_y)
    ip = floor_y - 330                                   # raised sanctum floor + steps so the Shivling is seen above Nandi
    for k in range(7): shape(c, rrect(430 - k*14, ip + k*48, 650 + k*14, ip + (k + 1)*48, 6), '#b9a58a' if mode != 'night' else '#6a5a48', outline=4, shade=False)
    shivling(c, 540, ip, 0.5, T, bel=1, wet=False)
    for i in range(9):   # marigold toran
        xx = 395 + i*36; c.drawCircle(xx, 600 + 20*math.sin(i*math.pi/8), 12, fillp(Color=C('#f28c28' if i % 2 else '#ffd23f')))
    # pillars
    for px in (150, 930):
        shape(c, rrect(px - 55, 440, px + 55, floor_y, 10), darker(wall, 0.95), outline=6)
        for k in range(4): c.drawLine(px - 55, 520 + k*150, px + 55, 520 + k*150, strokep(INK, 4))
        shape(c, rrect(px - 75, floor_y - 40, px + 75, floor_y, 8), darker(wall, 0.9), outline=5)
    # bells
    for bx in (300, 780):
        c.drawLine(bx, 430, bx, 530 + 4*math.sin(T*2 + bx), strokep(INK, 4))
        b = skia.Path(); b.moveTo(bx - 26, 580); b.quadTo(bx - 24, 530, bx, 528); b.quadTo(bx + 24, 530, bx + 26, 580); b.close()
        shape(c, b, '#f2b731', outline=4)
    # floor
    fl = '#c9a77a' if mode != 'night' else '#4a3a2e'
    shape(c, rrect(-40, floor_y, 1120, 2000, 0), fl, outline=0, shade=False)
    for i in range(8): c.drawLine(-40, floor_y + 30 + i*i*14, 1120, floor_y + 30 + i*i*14, strokep(darker(fl, 0.85), 4))
    if mode == 'night': tint(c, '#0b0c2a', 70)

def kund(c, y0, T, col_top='#2a3f6a', col_bot='#0f1a33'):
    shape(c, rrect(-40, y0 - 18, 1120, y0 + 6, 0), '#8a7a66', outline=5, shade=False)
    g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, 1920)], [C(col_top), C(col_bot)]))
    c.drawRect(skia.Rect(0, y0 + 6, 1080, 1920), g)

# ---------------- night river set ----------------
def river_far(c, T):
    sky(c, '#0b0f2e', '#2a2a5a'); stars(c, T, 90); moon(c, 790, 640, 64)
    mountain(c, 160, 1010, 560, 300, '#3a3a6a', '#2a2a55', snow=False); mountain(c, 920, 1010, 620, 360, '#3a3a6a', '#2a2a55', snow=False)

def river_bank(c, T, boy=True, boy_mood='happy', talkv=0.0, lamp=True):
    shape(c, poly([(-40, 1000), (420, 1000), (520, 1030), (480, 1120), (-40, 1150)]), '#4a5a3a', outline=6, shade=False)
    shape(c, oval(250, 1000, 150, 40), '#6a6a7a', outline=5)
    if lamp: diya_lit(c, 420, 990, 0.7, T, 1.0)
    if boy:
        soft_shadow(c, 250, 990, 110, 16, a=110)
        person(c, NANDI_BOY, 250, 985, 0.78, T, talk=talkv, seated=True, arms=('fold', 'fold'), mood=boy_mood, seed=5)

def river_scene(c, T, u, above_extra=None, **kw):
    WL = 1010
    def above(cc):
        river_far(cc, T)
        if above_extra: above_extra(cc)
    above(c)
    g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeLinear([skia.Point(0, WL), skia.Point(0, 1920)], [C('#1d2c55'), C('#0a1230')]))
    c.drawRect(skia.Rect(0, WL, 1080, 1920), g)
    reflect(c, above, WL, T, depth=520, alpha=190, amp=8)
    for i in range(16):   # moonlight path on the water
        yy = WL + 25 + i*34; ww = 30 + i*9 + 14*math.sin(T*3 + i)
        c.drawLine(790 - ww + 10*math.sin(T*2 + i), yy, 790 + ww + 10*math.sin(T*2 + i), yy, strokep('#fbf3d0', 5, int(170*(1 - i/18))))
    def bank(cc): river_bank(cc, T, **kw)
    reflect(c, bank, 1150, T, depth=200, alpha=90, amp=6)
    bank(c)
    for i in range(9):   # fireflies
        fx = (i*137 + math.sin(T*0.7 + i)*60) % 1080; fy = 760 + (i*71) % 220 + math.sin(T*1.3 + i*2)*25
        warm_glow(c, fx, fy, 22, '#e8ff9a', 170*(0.5 + 0.5*math.sin(T*3 + i)))

def kailash_set(c, T, mood='dusk'):
    kailash_bg(c, T, mood)

# ---------------- shots ----------------
def shot(c, name, u, d, T, l):
    _NOW[0] = T
    if name == 'hook':
        c.save(); cam(c, lerp(1.12, 1.0, ease(u/1.2)), 560, 900)
        temple_bg(c, T, 'day')
        ex, ey = nandi_ear(300, 1250, 1.22)
        tk = wt('hook', 'kaan')
        nandi(c, 300, 1250, 1.22, T, look=0.7, ear_glow=after(u, tk, 0.3))
        soft_shadow(c, 880, 1245, 90, 16, a=90)
        person(c, BHAKT_F, 830, 1245, 1.0, T, arms=('bless', 'down'), mood='happy', flip=True, seed=2)
        c.restore()
        kchip('SHIV MANDIR', 540, 330, '#c0392b', ease(u/0.2))
        if u > tk: kchip('NANDI KE KAAN MEIN?', 540, 450, '#3a2418', after(u, tk))
        tq = wt('hook', 'kyun')
        if u > tq: qmark(c, 820, 700, 2.4*after(u, tq, 0.18), skia.Font(LILITA, 110))
    elif name == 'twist':
        c.save(); cam(c, lerp(1.35, 1.5, u/d), 470, 980)
        temple_bg(c, T, 'day')
        nandi(c, 300, 1250, 1.22, T, mood='happy', ear_glow=1.0)
        ts = wt('twist', 'seedhe')
        if u > ts: message_trail(c, nandi_ear(300, 1250, 1.22), (540, 700), u - ts, T, lift=90)
        c.restore()
        kchip('MANYATA HAI', 540, 330, '#6b3fa0', ease(u/0.2))
        if u > ts: kchip('SEEDHE MAHADEV TAK!', 540, 450, '#c0392b', after(u, ts))
    elif name == 'shilad':
        ashram_bg(c, T, 'day')
        c.save(); cam(c, lerp(1.0, 1.08, u/d), 480, 1000)
        soft_shadow(c, 460, 1050, 150, 22)
        person(c, SHILAD, 460, 1050, 1.15, T, seated=True, arms=('fold', 'fold'), mood='happy', seed=1)
        c.restore()
        kchip('SHILAD RISHI', 540, 330, '#d9822b', ease(u/0.2))
        tk = wt('shilad', 'kabhi')
        if u > tk: kchip('AMAR PUTRA?', 540, 450, '#3a2418', after(u, tk))
    elif name == 'tapas':
        ashram_bg(c, T, 'dusk')
        tb = wt('tapas', 'bole')
        k = after(u, 0.3, 0.8)
        soft_shadow(c, 330, 1060, 140, 20)
        person(c, SHILAD, 330, 1060, 1.0, T, seated=True, arms=('fold', 'fold'), mood='happy' if u < tb else 'shock', look=0.8, seed=1)
        if k > 0:
            warm_glow(c, 760, 760, 420*k, '#bfe0ff', 160)
            rays(c, 760, 760, T, '#fff2b0', int(50*k))
            c.saveLayerAlpha(None, int(255*k))
            god(c, SHIVA, 760, 1080, 1.0, T, arms=('bless', 'down'), mood='happy', talk=0, seed=2)
            c.restore()
        kchip('KATHOR TAPASYA', 540, 330, '#6b3fa0', ease(u/0.2))
        tp = wt('tapas', 'putra')
        if u > tp: kchip('MAIN PUTRA BANOONGA', 540, 450, '#3a5bb8', after(u, tp))
    elif name == 'yagya':
        ashram_bg(c, T, 'night'); tint(c, '#140c24', 90)
        tb = wt('yagya', 'baalak')
        c.save(); cam(c, lerp(1.0, 1.1, u/d), 540, 950)
        soft_shadow(c, 200, 1150, 130, 20, a=120)
        person(c, SHILAD, 200, 1150, 0.95, T, seated=True, arms=('fold', 'fold') if u < tb else ('out', 'out'), mood='happy' if u < tb else 'shock', look=0.8, seed=1)
        havan(c, 600, 1160, 1.0, T)
        if u > tb:
            k = after(u, tb, 0.9)
            warm_glow(c, 600, 820, 300*k, '#fff2b0', 200)
            c.save(); c.translate(600, 1000); c.scale(k, k); c.translate(-600, -1000)
            person(c, NANDI_BOY, 600, 1000, 0.85, T, arms=('down', 'down'), mood='happy', seed=5)
            c.restore()
        c.restore()
        kchip('YAGYA KI AGNI', 540, 330, '#d24b2a', ease(u/0.2))
        tn = wt('yagya', 'Nandi')
        if u > tn: kchip('NANDI', 540, 450, '#c0392b', after(u, tn))
    elif name == 'prophecy':
        ashram_bg(c, T, 'day')
        ta = wt('prophecy', 'aath')
        c.save(); cam(c, lerp(1.0, 1.06, u/d), 540, 1050)
        for (px, P, sd) in ((140, SHILAD, 1), (330, NANDI_BOY, 5)):
            soft_shadow(c, px, 1240, 90, 15)
        person(c, SHILAD, 150, 1240, 0.95, T, arms=('down', 'down'), mood='shock' if u > ta else 'normal', look=0.8, seed=1)
        person(c, NANDI_BOY, 330, 1240, 0.72, T, arms=('down', 'down'), mood='shock' if u > ta else 'happy', look=0.8, seed=5)
        for (px, P, sd) in ((740, RISHI_A, 7), (930, RISHI_B, 8)):
            soft_shadow(c, px, 1240, 90, 15)
            person(c, P, px, 1240, 0.95, T, arms=('down', 'point'), mood='sad', flip=True, seed=sd)
        c.restore()
        kchip('DO RISHI AAYE', 540, 330, '#3a6fb8', ease(u/0.2))
        if u > ta:
            kchip('SIRF 8 SAAL!', 540, 450, '#d7263d', after(u, ta))
            if u < ta + 0.25: tint(c, '#ffffff', int(150*(1 - (u - ta)/0.25)))
    elif name == 'river':
        c.save(); cam(c, lerp(1.0, 1.07, u/d), 400, 1000)
        river_scene(c, T, u)
        c.restore()
        kchip('RAAT BHAR...', 540, 330, '#3a5bb8', ease(u/0.2))
        tj = wt('river', 'jaap')
        if u > tj: kchip('OM NAMAH SHIVAAYA', 540, 450, '#6b3fa0', after(u, tj))
    elif name == 'plea':
        c.save(); cam(c, lerp(1.45, 1.55, u/d), 300, 880)
        river_scene(c, T, u, boy_mood='sad', talkv=talk('NANDI', T))
        c.restore()
        kchip('BAS AAPKE PAAS', 540, 330, '#c0392b', ease(u/0.25))
    elif name == 'shiva_appear':
        k = after(u, 0.0, 0.8)
        def shiva_glow(cc):
            warm_glow(cc, 760, 720, 460*k, '#bfe0ff', 170)
            rays(cc, 760, 720, T, '#fff2b0', int(45*k))
        c.save(); cam(c, 1.0, 540, 960)
        river_scene(c, T, u, above_extra=shiva_glow, boy_mood='shock' if u < 1.0 else 'happy')
        c.saveLayerAlpha(None, int(255*k))
        god(c, SHIVA, 760, 1000, 1.05, T, arms=('bless', 'down'), mood='happy', talk=talk('SHIVA', T), seed=2)
        c.restore()
        c.restore()
        tk = wt('shiva_appear', 'koi'); th = wt('shiva_appear', 'hamesha')
        if u > tk: kchip('KOI NAHI CHHOO SAKTA', 540, 330, '#3a5bb8', after(u, tk))
        if u > th: kchip('AMAR!', 540, 450, '#c0392b', after(u, th))
    elif name == 'transform':
        kailash_bg(c, T, 'gold')
        tb = wt('transform', 'ban'); tv = wt('transform', 'vahan'); tg = wt('transform', 'ganon')
        warm_glow(c, 540, 900, 520, '#fff2b0', 120)
        god(c, SHIVA, 260, 1250, 1.0, T, arms=('down', 'bless'), mood='happy', seed=2)
        if u < tb:
            person(c, NANDI_BOY, 700, 1240, 0.8, T, arms=('fold', 'fold'), mood='happy', look=-0.8, seed=5)
            th = after(u, 0.6, 0.6)                      # garland settles on the boy
            for i in range(9):
                ang = math.pi*(0.08 + 0.84*i/8); gx = 700 + math.cos(ang)*-60; gy = lerp(700, 1240 - 175*0.8 + 25, th) + math.sin(ang)*40
                c.drawCircle(gx, gy, 12, fillp(Color=C('#f28c28' if i % 2 else '#ffd23f'))); c.drawCircle(gx, gy, 12, strokep(INK, 2.5))
        else:
            k = after(u, tb, 0.6)
            c.save(); c.translate(720, 1240); c.scale(lerp(0.6, 1, k), lerp(0.6, 1, k)); c.translate(-720, -1240)
            nandi(c, 560, 1250, 1.0, T, mood='happy', a=int(255*k))
            c.restore()
            if u < tb + 0.3: tint(c, '#ffffff', int(200*(1 - (u - tb)/0.3)))
            for i in range(8): sparkle(c, 720 + math.cos(i + T)*240, 1000 + math.sin(i*1.3 + T)*160, 14, '#fff6c4', 220)
        kchip('SHIV JI KA HAAR', 540, 330, '#f28c28', ease(u/0.2))
        if u > tv: kchip('SHIV KA VAHAN', 540, 450, '#c0392b', after(u, tv))
        if u > tg: kchip('GANON KE SWAMI', 540, 570, '#3a5bb8', after(u, tg))
    elif name == 'facing':
        c.save(); cam(c, lerp(1.0, 1.12, u/d), 540, 900)
        temple_bg(c, T, 'day')
        nandi(c, 300, 1250, 1.22, T, look=0.9, mood='normal')
        c.restore()
        kchip('DARWAAZE PAR NANDI', 540, 330, '#c0392b', ease(u/0.2))
        ta = wt('facing', 'aankhen')
        if u > ta: kchip('NAZAR: SIRF MAHADEV', 540, 450, '#3a5bb8', after(u, ta))
    elif name == 'dhyan':
        kailash_bg(c, T, 'dusk')
        c.save(); cam(c, lerp(1.0, 1.08, u/d), 540, 900)
        warm_glow(c, 600, 800, 420, '#bfe0ff', 130)
        god(c, SHIVA, 600, 1050, 1.15, T, seated=True, arms=('fold', 'fold'), mood='happy', bob=False, seed=2)
        nandi(c, 120, 1270, 0.78, T, look=0.9, mood='happy')
        c.restore()
        kchip('GEHRA DHYAAN', 540, 330, '#6b3fa0', ease(u/0.2))
        tj = wt('dhyan', 'jaga')
        if u > tj: kchip('KOI JAGA NAHI SAKTA', 540, 450, '#3a2418', after(u, tj))
    elif name == 'devas':
        kailash_bg(c, T, 'dusk')
        tk = wt('devas', 'khulte'); tm = wt('devas', 'Mahadev')
        awake = u > tk
        warm_glow(c, 780, 760, 360, '#bfe0ff', 120)
        god(c, SHIVA, 800, 1000, 0.9, T, seated=True, arms=('fold', 'fold') if not awake else ('bless', 'down'), mood='happy' if not awake else 'normal', look=-0.8, bob=False, seed=2)
        nandi(c, 330, 1250, 0.95, T, look=0.0 if not awake else 0.9, ear_glow=0.0 if awake else 0.8, flip=False)
        ex, ey = nandi_ear(330, 1250, 0.95)
        person(c, DEVA, 110, 1250, 0.8, T, arms=('down', 'bless'), mood='happy', seed=3)
        if awake: message_trail(c, (ex, ey), (760, 760), u - tk, T, lift=140)
        kchip('DEVTA BHI NANDI SE', 540, 330, '#3a5bb8', ease(u/0.2))
        if u > tm: kchip('...MAHADEV TAK', 540, 450, '#c0392b', after(u, tm))
    elif name == 'today':
        c.save(); cam(c, lerp(1.0, 1.06, u/d), 600, 950)
        temple_bg(c, T, 'day')
        tk = wt('today', 'manokaamna')
        nandi(c, 300, 1250, 1.22, T, look=0.6, ear_glow=after(u, tk - 0.4, 0.4))
        soft_shadow(c, 860, 1245, 90, 16)
        person(c, BHAKT_M, 860, 1245, 1.05, T, arms=('bless', 'down'), mood='happy', flip=True, seed=4)
        c.restore()
        kchip('AAJ BHI', 540, 330, '#6b3fa0', ease(u/0.2))
        if u > tk: kchip('MANOKAAMNA', 540, 450, '#c0392b', after(u, tk))
    elif name in ('aarti', 'cta'):
        FL = 1180
        ta = wt('aarti', 'diye') if name == 'aarti' else -9
        tn = wt('aarti', 'Nandi') if name == 'aarti' else -9
        lamps = [(70 + i*118, FL - 6) for i in range(9)]
        def scene(cc):
            temple_bg(cc, T, 'night', floor_y=FL, door=1.0)
            lamp_row(cc, [(150, 1050), (930, 1050), (150, 850), (930, 850), (150, 650), (930, 650)], u if name == 'aarti' else 99, T, t_on=ta + 0.2, gap=0.3, s=0.6)
            nandi(cc, 260, FL + 40, 1.0, T, look=0.9, ear_glow=after(u, tn, 0.3) if name == 'aarti' else 0.6)
            lamp_row(cc, lamps, u if name == 'aarti' else 99, T, t_on=ta - 0.3, gap=0.18, s=0.7)
        c.save(); cam(c, lerp(1.06, 1.0, ease(u/2.0)) if name == 'aarti' else 1.0, 540, 1000)
        scene(c)
        kund(c, FL + 70, T)
        reflect(c, scene, FL + 70, T, depth=700, alpha=150, amp=7)
        c.restore()
        if name == 'aarti':
            if u > tn: message_trail(c, nandi_ear(260, FL + 40, 1.0), (540, 640), u - tn, T, lift=120)
            kchip('SHAAM KI AARTI', 540, 330, '#f28c28', ease(u/0.2))
            if u > tn: kchip('NANDI SE SHIV TAK', 540, 450, '#c0392b', after(u, tn))
        else:
            tint(c, '#1b1030', 120)
            cta_cards(c, u, ease(u/0.35))
    elif name == 'newyear':
        c.save(); cam(c, lerp(1.0, 1.08, u/d), 560, 900)
        temple_bg(c, T, 'dawn')
        lamp_row(c, [(150, 1050), (930, 1050)], 99, T, s=0.6)
        tq = wt('newyear', 'kya')
        nandi(c, 300, 1250, 1.22, T, look=0.7, ear_glow=0.6 + 0.4*math.sin(T*3))
        soft_shadow(c, 880, 1245, 90, 16)
        person(c, BHAKT_F, 880, 1245, 1.05, T, arms=('bless', 'down'), mood='happy', flip=True, seed=2)
        c.restore()
        kchip('2027', 540, 330, '#f2a20c', ease(u/0.2))
        kchip('PEHLI SUBAH', 540, 450, '#3a2418', after(u, 0.6))
        if u > tq: qmark(c, 820, 700, 2.4*after(u, tq, 0.18), skia.Font(LILITA, 110))
