from engine import *
import engine as E
import os, importlib.util as _iu

_HERE = E.HERE
def _load(ep):
    sp = _iu.spec_from_file_location('shots_' + ep, os.path.join(_HERE, ep, 'shots.py')); m = _iu.module_from_spec(sp); sp.loader.exec_module(m); return m
E2 = _load('ep02'); E3 = _load('ep03'); E7 = _load('ep07'); E11 = _load('ep11'); E12 = _load('ep12'); E14 = _load('ep14')
god, fire_pillar, cosmos, BRAHMA, VISHNU = E3.god, E3.fire_pillar, E3.cosmos, E3.BRAHMA, E3.VISHNU
temple, headpos, diya, glow, water = E2.temple, E7.headpos, E7.diya, E11.glow, E11.water
varaha = E12.varaha
red_x, heart, tear = E14.red_x, E14.heart, E14.tear

HL = ['SHIVLING', 'KEVDE', 'KEVDA', 'PHOOL', 'KYUN?', 'JHOOTHI', 'GAVAAHI', 'BRAHMA', 'VISHNU', 'SHIV', 'PURAAN', 'KAUN?',
      'AAG', 'ANANT', 'STAMBH', 'AADI', 'ANT.', 'SHART', 'CHHOR', 'VARAHA', 'HANS', 'YUGON', 'KETAKI', 'KETAKI,', 'SIR',
      'GAVAAH', 'HAAN', 'JHOOTH', 'POOJA', 'NAHI', 'MANYATA', 'MANDIR', 'PUSHKAR.', 'BELPATRA,', 'DHATURA', 'BAAHAR.',
      'DOST', 'BHEJO', 'ADJUST', 'FOLLOW']
WIDE = {}
NUDGE = None
CTA_TITLE = 'KEVDA KYUN NAHI?'
CTA_BUTTONS = [('BHEJO "ADJUST" WALE DOST KO', '#e0337a', 820, 'plane'), ('FOLLOW KARO', '#1f6fe5', 990, 'plus')]

_NOW = [0.0]
def kchip(text, x, y, col, k=1.0):
    n = E.NUDGE
    if n and y < 420 and n[0] - 0.3 <= _NOW[0] <= n[1] + 0.3: y += 120
    E.OVER.append(lambda c: chip(c, text, x, y, col, k))

def wt(shot, word):
    l = [x for x in TL if x['shot'] == shot][0]
    m = [t for t, x in l['words'] if x.lower().strip("'.,!?").startswith(word.lower())]
    return (m[0] if m else l['start']) - l['start'] + 0.05

# ---------------- original props / characters ----------------
CREAM, CREAM_D, LEAFG, LEAFD = '#fbefb8', '#e8cf7a', '#4f9d4a', '#2f7a36'

def ketaki(c, x, y, s, T, mood='normal', talkv=0.0, ang=0.0, droop=0.0, look=0.0, a=255, sweat=False):
    """original cartoon ketaki (screw-pine / kevda) flower: long serrated leaves, cream bracts, a little face"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    if a < 255: c.saveLayerAlpha(None, a)
    for k, la in enumerate((-70, -38, 38, 70)):       # long narrow leaves
        c.save(); c.rotate(la + droop*(1 if la > 0 else -1)*25 + math.sin(T*2 + k)*3)
        p = skia.Path(); p.moveTo(-14, 10); p.quadTo(-10, 120, 0, 230); p.quadTo(10, 120, 14, 10); p.close()
        c.drawPath(p, fillp(Color=C(LEAFG))); c.drawPath(p, strokep(INK, 4))
        c.drawLine(0, 20, 0, 215, strokep(LEAFD, 2.5))
        for j in range(6):
            yy = 40 + j*30; c.drawLine(12 - j*1.5, yy, 20 - j*1.5, yy + 8, strokep(INK, 2.5))
        c.restore()
    c.save(); c.rotate(droop*35)
    for bx, rot, sc2 in ((-38, -24, 0.9), (38, 24, 0.9), (0, 0, 1.0)):    # cream bracts (boat shaped)
        c.save(); c.translate(bx*0.6, 0); c.rotate(rot); c.scale(sc2, sc2)
        p = skia.Path(); p.moveTo(-42, 20); p.cubicTo(-60, -80, -20, -170, 0, -200); p.cubicTo(20, -170, 60, -80, 42, 20); p.close()
        shape(c, p, CREAM, outline=5, sdx=-6, sdy=-4)
        c.drawLine(0, 0, 0, -180, strokep(CREAM_D, 3))
        c.restore()
    shape(c, oval(0, -60, 46, 62), '#ffe27a', outline=5)      # spadix = face
    for i in range(10):
        c.drawCircle(-28 + (i % 5)*14, -112 + (i // 5)*10, 3.5, fillp(Color=C('#e0a628')))
    eyes(c, 0, -62, 17, 11, T, mood, look, 4)
    mouth(c, 0, -30, 34, talkv, mood)
    for sx in (-1, 1): c.drawPath(oval(sx*30, -40, 9, 6), fillp(Color=C('#ff8a8a', 150)))
    if sweat:
        d = skia.Path(); d.moveTo(44, -100); d.quadTo(30, -78, 44, -72); d.quadTo(58, -78, 44, -100)
        c.drawPath(d, fillp(Color=C('#8fd3ff'))); c.drawPath(d, strokep(INK, 3))
    c.restore()
    if a < 255: c.restore()
    c.restore()

def swan(c, x, y, s, T, flap=True, flip=False):
    """original cartoon hamsa (swan), (x, y) = centre of the body"""
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    tail = poly([(-110, -10), (-175, -70), (-150, 10)]); shape(c, tail, '#ffffff', outline=5)
    shape(c, oval(0, 0, 130, 58), '#ffffff', outline=6, sdx=-8, sdy=-6)
    nk = skia.Path(); nk.moveTo(80, -20); nk.cubicTo(150, -40, 90, -130, 120, -170)
    c.drawPath(nk, strokep(INK, 34)); c.drawPath(nk, strokep('#ffffff', 24))
    shape(c, circle(126, -178, 26), '#ffffff', outline=5)
    bk = poly([(146, -186), (190, -172), (146, -164)]); c.drawPath(bk, fillp(Color=C('#f28c28'))); c.drawPath(bk, strokep(INK, 4))
    c.drawCircle(130, -184, 5, fillp(Color=C('#1a120c')))
    c.drawPath(oval(-10, 30, 70, 10), fillp(Color=C('#e0e6f0')))
    fa = math.sin(T*9)*28 if flap else 0
    for sgn, al in ((1, 255), (-1, 140)):
        c.save(); c.translate(-10, -25); c.rotate(-20 - fa*sgn*0.6)
        w = skia.Path(); w.moveTo(0, 0); w.cubicTo(-60, -120, -170, -110, -200, -60); w.cubicTo(-150, -50, -80, -20, 0, 0)
        c.drawPath(w, fillp(Color=C('#ffffff', al))); c.drawPath(w, strokep(INK, 5, al))
        for k in range(3): c.drawLine(-60 - k*40, -40 - k*6, -40 - k*40, -15 - k*6, strokep('#c9d3e3', 3, al))
        c.restore()
    c.restore()

def brahma_on_swan(c, x, y, s, T, mood='determined', talkv=0.0, arms=('down', 'down'), sweat=False, toptalk=None):
    swan(c, x, y, s, T)
    god(c, BRAHMA, x - 10*s, y - 30*s, 0.62*s, T, seated=True, arms=arms, mood=mood, talk=0, bob=False,
        toptalk=talkv if toptalk is None else toptalk, topmood=mood, seed=1)
    if sweat:
        hy = y - 30*s + (-40 - 105 - 64)*0.62*s
        d = skia.Path(); d.moveTo(x + 50*s, hy - 30*s); d.quadTo(x + 38*s, hy - 10*s, x + 50*s, hy - 4*s); d.quadTo(x + 62*s, hy - 10*s, x + 50*s, hy - 30*s)
        c.drawPath(d, fillp(Color=C('#8fd3ff'))); c.drawPath(d, strokep(INK, 3))

def shivling(c, x, y, s, T, bel=0, dhatura=0, wet=True):
    """original cartoon Shivling on its pedestal; (x, y) = floor point"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawPath(oval(0, 4, 240, 26), fillp(Color=C('#000000', 50)))
    shape(c, rrect(-150, -70, 150, 0, 18), '#5b6170', outline=6)
    sp = poly([(140, -62), (270, -50), (270, -26), (140, -18)]); shape(c, sp, '#5b6170', outline=6)
    shape(c, oval(0, -76, 200, 40), '#6c7384', outline=6)
    shape(c, oval(0, -82, 150, 26), '#7b8396', outline=4)
    lg = skia.Path(); lg.moveTo(-82, -82); lg.lineTo(-82, -220); lg.cubicTo(-82, -320, 82, -320, 82, -220); lg.lineTo(82, -82); lg.close()
    shape(c, lg, '#4a505e', outline=6, sdx=-14, sdy=-6)
    for i in range(3): c.drawLine(-58, -210 + i*20, 58, -210 + i*20, strokep('#f4f1ea', 8))
    c.drawCircle(0, -200, 10, fillp(Color=C('#d7263d')))
    if wet:
        for i in range(3):
            ph = (T*0.7 + i/3) % 1
            c.drawCircle(-40 + i*40, -280 + ph*180, 6, fillp(Color=C('#bfe3f5', int(220*(1 - ph)))))
    if bel > 0: belpatra(c, -30, -110, 0.9*bel, -20)
    if bel > 0.5: belpatra(c, 50, -105, 0.8*bel, 25)
    if dhatura > 0: dhatura_flower(c, 0, -300, 0.8*dhatura, 0)
    c.restore()

def belpatra(c, x, y, s, ang=0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    for la in (-55, 0, 55):
        c.save(); c.rotate(la); p = oval(0, -42, 20, 40)
        c.drawPath(p, fillp(Color=C('#5aa845'))); c.drawPath(p, strokep(INK, 4)); c.drawLine(0, -8, 0, -76, strokep('#2f7a36', 2.5)); c.restore()
    c.drawLine(0, 0, 0, 30, strokep('#3a5a22', 5))
    c.restore()

def dhatura_flower(c, x, y, s, ang=0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    p = skia.Path(); p.moveTo(-14, 40); p.lineTo(-44, -60); p.quadTo(0, -82, 44, -60); p.lineTo(14, 40); p.close()
    shape(c, p, '#f6f2ff', outline=5)
    for i in range(5): c.drawLine(-30 + i*15, -64, -8 + i*4, 30, strokep('#b9a6d9', 3))
    shape(c, rrect(-16, 30, 16, 70, 8), '#7ab84f', outline=4)
    c.restore()

def shrine_bg(c, T, warm=True):
    sky(c, '#3a1d12', '#8a4a22') if not warm else sky(c, '#ffcf7a', '#fff1cc')
    shape(c, rrect(-20, 1080, 1100, 2000, 0), '#b98a5a', outline=0, shade=False)
    for i in range(14): c.drawLine(0, 1120 + i*60, 1080, 1120 + i*60, strokep('#a37648', 4))
    shape(c, rrect(150, 380, 930, 1090, 50), '#c0392b', outline=8)
    shape(c, rrect(200, 440, 880, 1090, 36), '#ffe7b3' if warm else '#e7b56b', outline=6)
    for i in range(7): c.drawCircle(220 + i*107, 420, 16, fillp(Color=C('#f2b731')))
    for i in range(9):   # marigold toran
        xx = 210 + i*82; c.drawCircle(xx, 470 + 26*math.sin(i*math.pi/8), 15, fillp(Color=C('#f28c28' if i % 2 else '#ffd23f')))

def cosmic_flight(c, T, speed=1.0):
    cosmos(c, T)
    fire_pillar(c, 760, T*speed, w=110, a=220)

def falling_path(u, d, x0=760, y0=-120, x1=430, y1=820):
    k = ease(min(1, u/max(0.1, d)))
    return lerp(x0, x1, k) + math.sin(u*2.4)*50, lerp(y0, y1, k), math.sin(u*2.0)*25

# ---------------- shots ----------------
def shot(c, name, u, d, T, l):
    _NOW[0] = T
    if name == 'hook':
        shrine_bg(c, T)
        c.save(); cam(c, lerp(1.1, 1.0, ease(u/1.0)), 540, 900)
        glow(c, 540, 850, 330, '#fff2b0', 140)
        shivling(c, 520, 1080, 1.25, T, bel=1)
        c.restore()
        diya(c, 260, 1150, 0.8, T); diya(c, 800, 1150, 0.8, T)
        tk = wt('hook', 'kevde') - 0.25
        if u > tk:
            k = min(1, (u - tk)/0.8)
            ketaki(c, lerp(-150, 770, ease(k)), lerp(500, 820, ease(k)), 1.0, T, mood='happy' if u < wt('hook', 'nahi') else 'shock', ang=-10 + 20*k)
        tn = wt('hook', 'nahi')
        if u > tn:
            red_x(c, 880, 600, 75, ease((u - tn)/0.2)); kchip('KEVDA? NAHI!', 540, 330, '#d7263d', ease((u - tn)/0.2))
        tq = wt('hook', 'kyun')
        if u > tq: qmark(c, 290, 680, 2.4*ease((u - tq)/0.18), skia.Font(LILITA, 110))
    elif name == 'twist':
        cosmos(c, T); fire_pillar(c, 900, T, w=80, a=150)
        tj = wt('twist', 'jhoothi')
        c.save(); cam(c, lerp(1.0, 1.08, u/d), 540, 1000)
        god(c, BRAHMA, 360, 1310, 1.2, T, arms=('down', 'point'), mood='happy', seed=1, toptalk=0, topmood='happy')
        ketaki(c, 780, 980, 1.0, T, mood='happy' if u < tj else 'shock', sweat=u > tj, look=-0.6)
        c.restore()
        kchip('IS PHOOL NE...', 540, 330, '#6b8f2a', ease(u/0.25))
        if u > tj:
            kchip('JHOOTHI GAVAAHI!', 540, 450, '#d7263d', ease((u - tj)/0.2))
            if u < tj + 0.25: tint(c, '#ffffff', int(170*(1 - (u - tj)/0.25)))
    elif name == 'debate':
        cosmos(c, T)
        c.save(); cam(c, lerp(1.0, 1.05, u/d), 540, 1150)
        god(c, BRAHMA, 290, 1320, 1.25, T, arms=('down', 'point'), mood='determined', seed=1)
        god(c, VISHNU, 800, 1320, 1.25, T, arms=('point', 'down'), mood='determined', flip=True, seed=2)
        c.restore()
        kchip('SHIV PURAAN', 540, 330, '#6b3fa0', ease(u/0.25))
        ts = wt('debate', 'sabse')
        if u > ts:
            qmark(c, 540, 600, 2.6*ease((u - ts)/0.18), skia.Font(LILITA, 110))
            kchip('SABSE BADA KAUN?', 540, 450, '#3a2418', ease((u - ts)/0.2))
    elif name in ('pillar', 'bet'):
        cosmos(c, T)
        ta = wt('pillar', 'aag') if name == 'pillar' else -9
        k = ease((u - ta)/0.8) if name == 'pillar' else 1
        if k > 0: fire_pillar(c, 540, T, w=120, a=int(255*k))
        god(c, BRAHMA, 220, 1300, 1.05, T, arms=('down', 'down'), mood='shock' if name == 'pillar' else 'determined', seed=1)
        god(c, VISHNU, 860, 1300, 1.05, T, arms=('down', 'down'), mood='shock' if name == 'pillar' else 'determined', flip=True, seed=2)
        if name == 'bet':
            kchip('CHHOR DHOONDHO = JEET', 540, 330, '#3a2418', ease(u/0.25))
        else:
            if u > ta: kchip('ANANT STAMBH', 540, 330, '#f28c28', k)
            tad = wt('pillar', 'aadi')
            if u > tad: kchip('NA AADI, NA ANT', 540, 450, '#3a2418', ease((u - tad)/0.2))
    elif name == 'search':
        cosmos(c, T); fire_pillar(c, 540, T, w=110)
        tv = wt('search', 'Varaha'); th = wt('search', 'hans')
        kv = ease((u - tv + 0.2)/0.5) if u > tv - 0.2 else 0
        if kv > 0:
            yy = lerp(720, 1000, min(1, (u - tv)/max(0.5, d - tv)))
            c.save(); c.translate(820, yy); c.rotate(180*0); c.translate(-820, -yy)
            c.saveLayerAlpha(None, int(255*kv)); varaha(c, 820, yy + 220, 0.8, T, arms=('down', 'down'), mood='determined', talkv=0, bob=False); c.restore()
            c.restore()
            for i in range(4): c.drawLine(820, yy - 120 - i*40, 820, yy - 90 - i*40, strokep('#ffffff', 5, 150 - i*30))
            kchip('VARAHA', 820, 330, '#3a5bb8', kv)
        if u > th - 0.2:
            kh = ease((u - th + 0.2)/0.5)
            by = lerp(1000, 700, min(1, (u - th)/max(0.5, d - th)))
            c.saveLayerAlpha(None, int(255*kh)); brahma_on_swan(c, 250, by, 0.9, T, arms=('up', 'up')); c.restore()
            kchip('HANS', 250, 450, '#d24b2a', kh)
        else:
            god(c, BRAHMA, 250, 1300, 0.95, T, arms=('down', 'down'), mood='determined', seed=1)
    elif name == 'noend':
        cosmos(c, T)
        for i in range(12):   # stars streak down = rising fast
            yy = ((i*170 + u*900) % 2000) - 40; c.drawLine(80 + i*85, yy, 80 + i*85, yy + 60, strokep('#ffffff', 3, 120))
        fire_pillar(c, 780, T, w=110, a=230)
        tn = wt('noend', 'nahi')
        brahma_on_swan(c, 330, 950 + math.sin(T*2)*20, 1.05, T, mood='sad' if u > tn else 'determined', arms=('up', 'up') if u < tn else ('down', 'down'), sweat=u > tn)
        kchip('YUGON TAK...', 540, 330, '#3a2418', ease(u/0.25))
        if u > tn: kchip('KOI CHHOR NAHI', 540, 450, '#d7263d', ease((u - tn)/0.2))
    elif name == 'ketaki_fall':
        cosmic_flight(c, T)
        brahma_on_swan(c, 300, 980 + math.sin(T*2)*15, 1.0, T, mood='shock' if u > wt('ketaki_fall', 'phool') else 'sad', arms=('down', 'point'))
        fx, fy, fa = falling_path(u, d*0.8, 740, -150, 700, 720)
        glow(c, fx, fy - 60, 200, '#fff2b0', 150)
        ketaki(c, fx, fy, 0.85, T, mood='happy', ang=fa)
        tk = wt('ketaki_fall', 'Ketaki')
        if u > tk: kchip('KETAKI = KEVDA', 540, 330, '#6b8f2a', ease((u - tk)/0.2))
    elif name == 'ketaki_origin':
        cosmos(c, T)
        glow(c, 540, 200, 600, '#bfe0ff', 120)
        c.saveLayerAlpha(None, 150)
        god(c, SHIVA, 540, 1250, 2.2, T, arms=('down', 'down'), mood='happy', bob=False)
        c.restore()
        tint(c, '#0b0f2e', 90)
        ph = (u % 3.0)/3.0
        ketaki(c, 540 + math.sin(u*2)*80, lerp(150, 950, ph), 0.75, T, mood='happy', ang=math.sin(u*2)*25)
        kchip('SHIV JI KE SIR SE', 540, 330, '#3a5bb8', ease(u/0.25))
        kchip('YUGON SE GIR RAHA', 540, 450, '#3a2418', ease((u - 1.2)/0.2))
    elif name == 'deal':
        cosmic_flight(c, T)
        c.save(); cam(c, 1.1, 540, 950)
        brahma_on_swan(c, 330, 1000, 1.05, T, mood='happy', arms=('down', 'point'), talkv=talk('BRAHMA', T))
        tk = wt('deal', 'Keh')
        ketaki(c, 780, 880, 0.9, T, mood='normal' if u < tk else 'shock', look=-0.7, sweat=u > tk, ang=math.sin(T*3)*4)
        c.restore()
        kchip('EK KAAM KARO', 540, 330, '#d24b2a', ease(u/0.25))
        if u > tk: kchip('JHOOTH BOL DO!', 540, 450, '#d7263d', ease((u - tk)/0.2))
    elif name == 'vishnu_talk':
        cosmos(c, T); fire_pillar(c, 900, T, w=90, a=180)
        c.save(); cam(c, lerp(1.0, 1.06, u/d), 540, 1150)
        god(c, VISHNU, 480, 1330, 1.5, T, talk=talk('VISHNU', T), arms=('fold', 'fold'), mood='happy', seed=2)
        c.restore()
        kchip('VISHNU JI: SACH', 540, 330, '#3a5bb8', ease(u/0.25))
    elif name == 'brahma_lie':
        cosmos(c, T); fire_pillar(c, 540, T, w=90, a=160)
        c.save(); cam(c, lerp(1.0, 1.05, u/d), 540, 1100)
        god(c, BRAHMA, 360, 1320, 1.3, T, talk=0, arms=('down', 'up'), mood='happy', seed=1, toptalk=talk('BRAHMA', T), topmood='happy')
        tg = wt('brahma_lie', 'Ketaki')
        ketaki(c, 820, 940, 0.8, T, mood='happy' if u < tg else 'shock', look=-0.6, sweat=u > tg)
        c.restore()
        kchip('MAINE DEKH LIYA!', 540, 330, '#d24b2a', ease(u/0.25))
        if u > tg: kchip('GAVAAH: KETAKI', 540, 450, '#6b8f2a', ease((u - tg)/0.2))
    elif name == 'ketaki_nod':
        cosmos(c, T); fire_pillar(c, 540, T, w=90, a=140)
        c.save(); cam(c, lerp(1.05, 1.15, u/d), 540, 900)
        th = wt('ketaki_nod', 'haan')
        nod = math.sin((u - th)*14)*10 if u > th else 0
        ketaki(c, 560, 1020, 1.6, T, mood='happy', ang=nod, sweat=True, look=0.5)
        c.restore()
        if u > th: kchip('HAAN JI, HAAN JI!', 540, 330, '#6b8f2a', ease((u - th)/0.2))
    elif name == 'shiva_appear':
        cosmos(c, T)
        ts = wt('shiva_appear', 'stambh'); tj = wt('shiva_appear', 'jhooth')
        fire_pillar(c, 540, T, w=140)
        if u > ts:
            k = ease((u - ts)/0.8)
            c.save(); c.translate(540, 900); c.scale(k, k); c.translate(-540, -900)
            god(c, SHIVA, 540, 1060, 1.0, T, arms=('bless', 'down'), mood='determined', bob=False)
            c.restore()
        god(c, BRAHMA, 190, 1300, 0.75, T, arms=('down', 'down'), mood='shock', seed=1)
        ketaki(c, 330, 960, 0.55, T, mood='shock', sweat=True)
        god(c, VISHNU, 890, 1300, 0.75, T, arms=('fold', 'fold'), mood='happy', flip=True, seed=2)
        kchip('BAS!', 540, 330, '#c0392b', ease(u/0.2))
        if u > tj:
            kchip('JHOOTH PAKDA GAYA', 540, 450, '#d7263d', ease((u - tj)/0.2))
            if u < tj + 0.25: tint(c, '#ffffff', int(170*(1 - (u - tj)/0.25)))
    elif name == 'curse_brahma':
        cosmos(c, T); rays(c, 330, 800, T, '#ffb347', 40)
        c.save(); cam(c, lerp(1.0, 1.05, u/d), 540, 1150)
        god(c, SHIVA, 330, 1310, 1.3, T, talk=talk('SHIVA', T), arms=('bless', 'point'), mood='determined', seed=1)
        god(c, BRAHMA, 800, 1310, 1.05, T, arms=('fold', 'fold'), mood='sad', flip=True, seed=1, toptalk=0, topmood='sad')
        c.restore()
        tp = wt('curse_brahma', 'pooja')
        if u > tp: kchip('BRAHMA KI POOJA NAHI', 540, 330, '#d7263d', ease((u - tp)/0.2))
    elif name == 'curse_ketaki':
        cosmos(c, T); rays(c, 330, 800, T, '#ffb347', 40)
        tn = wt('curse_ketaki', 'nahi')
        c.save(); cam(c, lerp(1.0, 1.05, u/d), 540, 1150)
        god(c, SHIVA, 330, 1310, 1.3, T, talk=talk('SHIVA', T), arms=('bless', 'point'), mood='determined', seed=1)
        dr = ease((u - tn)/0.6) if u > tn else 0
        ketaki(c, 790, 1000, 0.95, T, mood='sad' if u > tn else 'shock', droop=dr, look=-0.6)
        if u > tn:
            for k2 in range(2): tear(c, 790 + (k2*2 - 1)*20, 1000 - 70*0.95 - 20, ((T*0.9 + k2*0.5) % 1))
        c.restore()
        if u > tn:
            red_x(c, 790, 700, 90, ease((u - tn)/0.2))
            kchip('SHIV PUJA MEIN NAHI', 540, 330, '#d7263d', ease((u - tn)/0.2))
    elif name == 'brahma_temple':
        sky(c, '#ffb38a', '#ffe8c8'); sun(c, 800, 520, 100, '#fff1c8')
        for x, sc2 in ((120, 1.2), (940, 1.1)): mountain(c, x, 1000, 380*sc2, 360*sc2, '#d9a77a', '#b88457', snow=False)
        temple(c, 540, 1000, 0.75, T)
        water(c, 1010, T, top='#6fb3d6', bot='#2f6f99')
        for i in range(5):
            xx = 160 + i*190; c.drawCircle(xx, 1060 + (i % 2)*30, 8, fillp(Color=C('#ffb347'))); glow(c, xx, 1060 + (i % 2)*30, 36, '#ffd98a', 140)
        kchip('MANYATA HAI', 540, 330, '#6b3fa0', ease(u/0.25))
        tp = wt('brahma_temple', 'Pushkar')
        if u > tp: kchip('PUSHKAR', 540, 450, '#d24b2a', ease((u - tp)/0.2))
        else: kchip('BRAHMA MANDIR: BAHUT KAM', 540, 450, '#3a2418', ease((u - 0.8)/0.2))
    elif name == 'today':
        shrine_bg(c, T)
        tb = wt('today', 'belpatra'); td = wt('today', 'dhatura'); tpar = wt('today', 'par'); tn = wt('today', 'nahi')
        bel = ease((u - tb)/0.3) if u > tb else 0
        dh = ease((u - td)/0.3) if u > td else 0
        c.save(); cam(c, 1.05, 540, 900)
        glow(c, 540, 850, 330, '#fff2b0', 130)
        shivling(c, 520, 1080, 1.25, T, bel=bel, dhatura=dh)
        c.restore()
        diya(c, 260, 1150, 0.8, T); diya(c, 800, 1150, 0.8, T)
        if u > tb: kchip('BELPATRA', 300, 330, '#2f8a3a', bel)
        if u > td: kchip('DHATURA', 780, 330, '#6b3fa0', dh)
        if u > tpar:
            k = ease((u - tpar)/0.5)
            ketaki(c, lerp(1250, 800, k), 720, 0.7, T, mood='sad', look=-0.5)
        if u > tn:
            red_x(c, 900, 580, 75, ease((u - tn)/0.2)); kchip('KEVDA NAHI', 540, 450, '#d7263d', ease((u - tn)/0.2))
    elif name == 'lesson':
        sky(c, '#1b1640', '#3a2a5a')
        shape(c, rrect(-20, 1080, 1100, 2000, 0), '#3a2a2a', outline=0, shade=False)
        temple(c, 760, 1090, 0.7, T)
        sp = skia.Paint(AntiAlias=True); sp.setShader(skia.GradientShader.MakeRadial(skia.Point(330, 1000), 330, [C('#fff2b0', 120), C('#fff2b0', 0)]))
        c.drawCircle(330, 1000, 330, sp)
        ketaki(c, 330, 1010, 1.0, T, mood='sad', droop=0.6, look=0.6)
        kchip('EK JHOOTHI GAVAAHI', 540, 330, '#3a2418', ease(u/0.25))
        ta = wt('lesson', 'hamesha')
        if u > ta: kchip('HAMESHA KE LIYE BAAHAR', 540, 450, '#d7263d', ease((u - ta)/0.2))
    elif name == 'cta':
        c.save(); cam(c, 1.0, 540, 900)
        shrine_bg(c, T); glow(c, 540, 850, 330, '#fff2b0', 140)
        shivling(c, 520, 1080, 1.1, T, bel=1, dhatura=1)
        ketaki(c, 860, 1000, 0.55, T, mood='sad', droop=0.4, look=-0.6)
        c.restore()
        tint(c, '#1b1030', 120)
        cta_cards(c, u, ease(u/0.35))
