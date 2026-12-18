from engine import *
import engine as E
import os, importlib.util as _iu

_HERE = E.HERE
def _load(ep):
    sp = _iu.spec_from_file_location('shots_' + ep, os.path.join(_HERE, ep, 'shots.py')); m = _iu.module_from_spec(sp); sp.loader.exec_module(m); return m
E7 = _load('ep07'); E11 = _load('ep11'); E12 = _load('ep12')
headpos, diya = E7.headpos, E7.diya
glow = E11.glow
gold_temple, big_num = E12.gold_temple, E12.big_num

HL = ['PALANI', 'BHAKT', 'SIR', 'KYUN?', 'KARTIKEYA', 'SANYASI', 'GYAAN', 'PHAL', 'RACE?', 'GANESH', 'MATA-PITA', 'CHAKKAR', 'JEET',
      'NAAINSAAFI', 'KAILASH', 'MOR', 'DAKSHIN', 'PAHAADI', 'MUKUT', 'GEHNE', 'MUNDWA', 'LANGOTI', 'DANDA', 'DANDAYUDHAPANI',
      'PARVATI', 'BECHAIN', 'MANAANE', 'GUSSA?', 'PAZHAM', 'NEE', 'MANYATA', 'SANYASI', 'BAAL', 'PANCHAMRIT', 'PRASAD',
      'BHAI', 'BEHEN', 'BHAI-BEHEN', 'BHEJO', 'FOLLOW', 'BAANTNI']
WIDE = {}
NUDGE = None
CTA_TITLE = 'BHAI-BEHEN WALI KATHA'
CTA_BUTTONS = [('BHEJO SIBLING KO', '#e0337a', 820, 'plane'), ('FOLLOW KARO', '#1f6fe5', 990, 'plus')]

SAFFRON = '#f08a24'
CHANDAN = '#f7e2a6'
DEVOTEE = dict(skin='#d99a6c', cloth='#f28c28', hair='#1d1414', legs='#f3efe4')

_NOW = [0.0]
def kchip(text, x, y, col, k=1.0):
    n = E.NUDGE
    if n and y < 420 and n[0] - 0.3 <= _NOW[0] <= n[1] + 0.3: y += 120
    E.OVER.append(lambda c: chip(c, text, x, y, col, k))

def wt(shot, word):
    l = [x for x in TL if x['shot'] == shot][0]
    m = [t for t, x in l['words'] if x.lower().strip("'.,!?").startswith(word.lower())]
    return (m[0] if m else l['start']) - l['start'] + 0.05

# ---------------- characters (original cartoon designs) ----------------
def chandan_cap(c, x, hy, sc, a=230):
    c.save(); c.translate(x, hy); c.scale(sc, sc)
    c.save(); c.clipPath(circle(0, 0, 74), doAntiAlias=True)
    c.drawPath(oval(0, -78, 86, 44), fillp(Color=C(CHANDAN, a)))
    for i in range(3): c.drawPath(oval(-30 + i*30, -58 - (i % 2)*8, 9, 5), fillp(Color=C('#ffffff', int(a*0.5))))
    c.restore(); c.restore()

def loincloth(c, x, y, sc, T, seed=0, flip=False, bob=True):
    by = (math.sin(T*2.2 + seed)*3) if bob else 0
    c.save(); c.translate(x, y); c.scale(-sc if flip else sc, sc); c.translate(0, by)
    shape(c, rrect(-64, -86, 64, -44, 12), SAFFRON, outline=5, sdx=-6, sdy=0)
    shape(c, poly([(-18, -50), (18, -50), (12, -12), (-12, -12)]), SAFFRON, outline=5, sdx=-4, sdy=0)
    c.drawLine(-64, -80, 64, -80, strokep('#c25a10', 5))
    c.restore()

def staff(c, x, ytop, ybot, sc, glowk=1.0):
    if glowk < 1: c.saveLayerAlpha(None, int(255*max(0, glowk)))
    c.drawLine(x, ytop, x, ybot, strokep(INK, 22*sc))
    c.drawLine(x, ytop, x, ybot, strokep('#a8673a', 13*sc))
    for k in range(4): c.drawLine(x - 7*sc, ytop + (40 + k*90)*sc, x + 7*sc, ytop + (52 + k*90)*sc, strokep('#7a4626', 4*sc))
    shape(c, circle(x, ytop, 15*sc), '#c9894f', outline=4)
    if glowk < 1: c.restore()

def kartik(c, x, y, sc, T, stage=0, staffk=0.0, seated=False, **kw):
    """stage 0 prince, 1 no crown, 2 no jewels, 3 shaven + chandan, 4 sanyasi loincloth"""
    P = dict(KARTIK)
    if stage >= 1: P.pop('crown', None)
    if stage >= 2: P.pop('earring', None); P.pop('sash', None)
    if stage >= 3: P.pop('hair', None)
    if stage >= 4: P['cloth'] = P['skin']; P['mala'] = True; P['legs'] = SAFFRON
    if 'talk' not in kw: kw['talk'] = talk('KARTIK', T)
    arms = kw.pop('arms', ('down', 'hold'))
    h = person(c, P, x, y, sc, T, arms=arms, seated=seated, **kw)
    if stage >= 4 and not seated: loincloth(c, x, y, sc, T, kw.get('seed', 0), kw.get('flip', False), kw.get('bob', True))
    hy = headpos(y, sc, T, kw.get('seed', 0), kw.get('bob', True), seated)
    if stage >= 3: chandan_cap(c, x, hy, sc)
    if staffk > 0 and 'R' in h:
        hx, hyy = h['R']
        staff(c, hx, hyy - 150*sc, (y if not seated else y - 10*sc), sc, staffk)
        shape(c, circle(hx, hyy, 16*sc), P['skin'], outline=5)
    return h

def devotee(c, x, y, sc, T, bald=True, seed=0, flip=False, arms=('fold', 'fold'), mood='happy'):
    P = dict(DEVOTEE)
    if bald: P.pop('hair')
    person(c, P, x, y, sc, T, seed=seed, flip=flip, arms=arms, mood=mood)
    if bald: chandan_cap(c, x, headpos(y, sc, T, seed), sc)

def hair_bits(c, x, y, k, n=10):
    for i in range(n):
        a = i * 2.4; dx = math.cos(a)*60*k + (i - n/2)*6; dy = k*220 + math.sin(a)*20
        c.drawLine(x + dx, y + dy, x + dx + 10, y + dy + 14, strokep('#1d1414', 5, int(255*(1 - k))))

def bowl(c, x, y, s, fill=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-70, -10); p.quadTo(0, 80, 70, -10); p.close(); shape(c, p, '#d9a23a', outline=5)
    if fill > 0: c.drawPath(oval(0, -10, 66*min(1, fill + 0.2), 12), fillp(Color=C('#f0d08a')))
    c.drawPath(oval(0, -10, 70, 14), strokep(INK, 5))
    c.restore()

INGR = [('#ffd23f', 'banana'), ('#d98a1a', 'honey'), ('#7a4a22', 'gur'), ('#fff1b8', 'ghee'), ('#ffffff', 'mishri')]
def ingredient(c, x, y, i, s=1.0):
    col, kind = INGR[i]
    c.save(); c.translate(x, y); c.scale(s, s)
    if kind == 'banana':
        p = skia.Path(); p.moveTo(-34, -6); p.quadTo(0, 34, 36, -14); p.quadTo(0, 14, -34, -6); shape(c, p, col, outline=4)
    elif kind == 'honey':
        shape(c, rrect(-20, -30, 20, 24, 8), col, outline=4); c.drawLine(-20, -18, 20, -18, strokep('#8a4a10', 4))
    elif kind == 'gur':
        shape(c, rrect(-22, -20, 22, 20, 6), col, outline=4)
    elif kind == 'ghee':
        shape(c, oval(0, 0, 26, 20), col, outline=4)
    else:
        for k in range(3): shape(c, poly([(-14 + k*14, -10), (-4 + k*14, -22), (6 + k*14, -10), (-4 + k*14, 2)]), col, outline=3, shade=False)
    c.restore()

# ---------------- places ----------------
def palani_bg(c, T, mood='day', z=1.0, fx=540, fy=760, temple_s=0.42):
    if mood == 'day': sky(c, '#86c8f0', '#ffe8c4'); sun(c, 840, 420, 80, '#fff4c8')
    elif mood == 'dusk': sky(c, '#5b4a8a', '#f7a67a'); sun(c, 800, 820, 120, '#ffcf8a')
    elif mood == 'night': sky(c, '#141a3a', '#3a2f66'); stars(c, T, 60)
    elif mood == 'gold': sky(c, '#ffcf7a', '#fff1cc'); rays(c, 540, 520, T, '#ffffff', 40)
    for i, (x, y, s) in enumerate([(160, 300, 0.8), (920, 250, 0.6)]):
        cloud(c, ((x + T*14*(1 + i*0.3)) % 1400) - 160, y, s, 220)
    night = mood == 'night'
    c.save(); cam(c, z, fx, fy)
    for cx, w, h in [(-60, 520, 330), (1140, 520, 360), (200, 420, 260), (900, 440, 280)]:
        mountain(c, cx, 1060, w, h, '#7d9a6a' if not night else '#33483f', '#5f7d52' if not night else '#26372f', snow=False)
    mountain(c, 540, 1060, 900, 600, '#8bbd62' if not night else '#46634f', '#68984a' if not night else '#34503d', snow=False)
    # winding steps up the hill
    p = skia.Path(); p.moveTo(470, 1060)
    for k, (xx, yy) in enumerate([(720, 960), (430, 860), (680, 760), (500, 660), (560, 560)]): p.lineTo(xx, yy)
    c.drawPath(p, strokep('#f1e2bf' if not night else '#8a8070', 16)); c.drawPath(p, strokep('#c9b48a' if not night else '#6a6050', 4))
    if temple_s > 0: gold_temple(c, 540, 500, temple_s, T, glowk=1.4 if night else 0.8)
    for x in (80, 990): pine(c, x, 1070, 1.0, '#2f6f45' if not night else '#1f3a2c')
    ground(c, 1060, near='#7ab84f' if not night else '#2f4a34', far='#a2cd62' if not night else '#3c5a40', flowers=not night)
    c.restore()

def text_big(c, txt, x, y, s, k, col='#ffd23f'):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k); big_num(c, txt, 0, 0, s, col); c.restore()

# ---------------- shots ----------------
def shot(c, name, u, d, T, l):
    _NOW[0] = T
    if name == 'hook':
        palani_bg(c, T, 'day', lerp(1.15, 1.0, ease(u/1.2)))
        for i in range(5):
            x = 1200 - ((u*90 + i*230) % 1500)
            devotee(c, x, 1215 - (i % 2)*20, 0.62, T*2, bald=True, seed=i, flip=True, arms=('fold', 'fold'))
        tq = wt('hook', 'Kyun')
        if u > tq: qmark(c, 830, 640, 2.6*ease((u - tq)/0.18), skia.Font(LILITA, 110))
    elif name == 'twist':
        sky(c, '#ffcf7a', '#fff1cc'); rays(c, 540, 820, T, '#ffffff', 50)
        ground(c, 1150, flowers=False, near='#8fc15a', far='#b5d77a')
        ts = wt('twist', 'sanyasi')
        st = 4 if u > ts else 0
        c.save(); cam(c, lerp(1.0, 1.06, u/d), 540, 1100)
        kartik(c, 540, 1300, 1.6, T, stage=st, staffk=1.0 if st else 0, mood='normal' if st else 'happy', talk=0)
        c.restore()
        if ts - 0.05 < u < ts + 0.3: tint(c, '#ffffff', int(230*(1 - abs(u - ts - 0.08)/0.25)))
        if u > ts: kchip('SANYASI', 540, 400, SAFFRON, ease((u - ts)/0.2))
    elif name == 'recap':
        kailash_bg(c, T, 'sunset', 1.0)
        family_platform(c, T, kids=False, fruit_on=False)
        tj = wt('recap', 'jeet'); tc = wt('recap', 'Ganesh')
        if u < tj:
            ph = -math.pi/2 + max(0, u - tc)*2.6
            gx, gy = 540 + math.cos(ph)*330, 1060 + math.sin(ph)*130
            person(c, GANESH, gx, gy + 60, 0.62 + 0.1*math.sin(ph), T*3, mood='happy', arms=('fold', 'fold'))
            fruit(c, 540, 690 + math.sin(T*2)*10, 34, T)
        else:
            g = person(c, GANESH, 540, 1200, 0.95, T, mood='happy', arms=('down', 'hold'))
            fruit(c, g['R'][0], g['R'][1] - 30, 38, T)
            b = min(1, (u - tj)/0.8)
            for i in range(10):
                a = i*math.pi/5; sparkle(c, g['R'][0] + math.cos(a)*b*170, g['R'][1] + math.sin(a)*b*170, 16*(1 - b) + 4, '#fff1a8')
        kchip('PICHHLI KATHA', 540, 400, '#6b3fa0')
    elif name == 'upset':
        kailash_bg(c, T, 'sunset', 1.0)
        g = person(c, GANESH, 250, 1190, 0.8, T, mood='happy', arms=('down', 'hold'))
        fruit(c, g['R'][0], g['R'][1] - 24, 26, T)
        k = ease(u / 1.3); x, y = lerp(1300, 760, k), lerp(200, 1190, k)
        if u < 1.3: speedlines(c, x + 60, y - 60, -math.pi*0.3, L=240)
        tl = wt('upset', 'laga')
        if u < 1.4:
            kartik_on_peacock(c, x, y, 0.8, T, flying=u < 1.2, flip=True, mood='normal', sweat=u > 1.2)
        else:
            peacock(c, 900, 1190, 0.55, T, flip=True)
            kartik(c, 720, 1190, 0.95, T, stage=0, mood='sad' if u > tl else 'shock', arms=('down', 'down'), look=-1.0, talk=0)
        if u > tl:
            tint(c, '#2a1a4a', int(60*ease((u - tl)/0.5)))
            kchip('NAAINSAAFI?', 540, 400, '#d7263d', ease((u - tl)/0.2))
    elif name == 'kartik_angry':
        kailash_bg(c, T, 'dusk', 1.3)
        c.save(); cam(c, lerp(1.0, 1.1, u/d), 540, 1100)
        rays(c, 540, 900, T, '#ff8a6a', 40)
        kartik(c, 540, 1320, 1.7, T, stage=0, mood='determined', arms=('down', 'point'))
        c.restore()
        tint(c, '#d7263d', 30)
    elif name == 'fly_south':
        half = d*0.45
        if u < half:
            kailash_bg(c, T, 'day', 1.0)
            k = ease(u/half); x, y = lerp(540, 1250, k), lerp(1100, 500, k)
            speedlines(c, x - 80, y + 80, math.pi*0.8, L=260)
            kartik_on_peacock(c, x, y, lerp(0.95, 0.5, k), T, flying=True, mood='determined')
            kchip('KAILASH', 540, 400, '#4a6fb5')
        else:
            v = (u - half)/(d - half)
            palani_bg(c, T, 'day', lerp(1.0, 1.25, v), 540, 560)
            k = ease(min(1, v*1.4)); x, y = lerp(-150, 640, k), lerp(380, 640, k)
            if k < 1: speedlines(c, x - 80, y - 40, math.pi*1.1, L=240)
            kartik_on_peacock(c, x, y, 0.6, T, flying=k < 1, mood='normal')
            kchip('DAKSHIN KI PAHAADI', 540, 400, '#2e8b6e', ease(v/0.15))
    elif name == 'renounce':
        sky(c, '#86c8f0', '#ffe8c4'); sun(c, 840, 420, 80, '#fff4c8')
        for cx, w, h in [(-60, 520, 330), (1140, 520, 360)]: mountain(c, cx, 1000, w, h, '#7d9a6a', '#5f7d52', snow=False)
        ground(c, 1000, flowers=True, near='#7ab84f', far='#a2cd62')
        tm, tg, ts, tl_, td = [wt('renounce', w) for w in ('mukut', 'gehne', 'mundwa', 'langoti', 'danda')]
        st = 0 + (u > tm) + (u > tg) + (u > ts) + (u > tl_)
        sc = 1.55; x, y = 540, 1310
        c.save(); cam(c, lerp(1.0, 1.05, u/d), 540, 1100)
        kartik(c, x, y, sc, T, stage=st, staffk=ease((u - td)/0.3) if u > td else 0, mood='normal', talk=0,
               arms=('down', 'hold') if u > td else ('down', 'down'))
        hy = headpos(y, sc, T)
        if u > tm:   # crown flies away
            k = min(1, (u - tm)/0.9)
            if k < 1:
                c.save(); c.translate(x + 300*k, hy - 60*sc - 500*k + 400*k*k); c.rotate(220*k); crown(c, 0, 0, 96*sc, 56*sc); c.restore()
        if u > tg:
            k = min(1, (u - tg)/0.9)
            if k < 1:
                for s in (-1, 1): shape(c, circle(x + s*(73*sc + 260*k), hy + 34*sc + 300*k*k, 12), '#f2b731', outline=3)
        if u > ts:
            k = min(1, (u - ts)/0.9)
            if k < 1: hair_bits(c, x, hy - 60*sc, k)
        if tl_ < u < tl_ + 0.5:
            b = (u - tl_)/0.5
            for i in range(10):
                a = i*math.pi/5; sparkle(c, x + math.cos(a)*b*200, y - 110*sc + math.sin(a)*b*120, 14*(1 - b) + 4, '#fff1a8')
        c.restore()
        labels = [(tm, 'MUKUT'), (tg, 'GEHNE'), (ts, 'BAAL'), (tl_, 'LANGOTI'), (td, 'DANDA')]
        cur = [t for t in labels if u > t[0]]
        if cur and cur[-1][1] != 'DANDA':
            kchip(cur[-1][1] + ' TYAAG', 540, 400, '#6b3fa0', ease((u - cur[-1][0])/0.15))
        elif cur:
            kchip('BAS EK DANDA', 540, 400, SAFFRON, ease((u - td)/0.15))
    elif name == 'name':
        sky(c, '#ffcf7a', '#fff1cc'); rays(c, 540, 780, T, '#ffffff', 55)
        ground(c, 1150, flowers=False, near='#8fc15a', far='#b5d77a')
        glow(c, 540, 860, 420, '#fff2b0', 160)
        c.save(); cam(c, lerp(1.08, 1.0, u/d), 540, 1100)
        kartik(c, 540, 1300, 1.55, T, stage=4, staffk=1.0, mood='normal', talk=0)
        c.restore()
        tn = wt('name', 'Dandayudhapani')
        if u > tn: kchip('DANDAYUDHAPANI', 540, 400, SAFFRON, ease((u - tn)/0.2))
    elif name == 'parents_follow':
        sky(c, '#f6a6b2', '#ffd8b0'); sun(c, 800, 600, 110)
        kailash(c, 860, 980, 0.7)
        mountain(c, 120, 1000, 500, 300, '#7d9a6a', '#5f7d52', snow=False)
        ground(c, 990, near='#6fb046', far='#9cc95a')
        k = u/d; x0 = lerp(900, 460, k)
        person(c, SHIVA, x0 + 150, 1240, 1.0, T*2.2, arms=('bless', 'down'), seed=1, flip=True, look=-0.6)
        person(c, PARVATI, x0 - 80, 1250, 1.0, T*2.2, arms=('down', 'point'), seed=2, flip=True, look=-0.8,
               mood='sad' if u < wt('parents_follow', 'Shiv') else 'determined')
        trishul(c, x0 + 250, 1240, 0.85)
        kchip('MAA KA DIL', 540, 400, '#e0337a')
    elif name == 'parvati_talk':
        palani_bg(c, T, 'dusk', 1.0)
        tint(c, '#000000', 40)
        c.save(); cam(c, lerp(1.0, 1.06, u/d), 540, 1150)
        platform(c, 640, 1240, 760, 120)
        person(c, SHIVA, 140, 1235, 0.95, T, arms=('bless', 'down'), seed=1, look=0.8, mood='happy')
        person(c, PARVATI, 360, 1270, 1.25, T, talk=talk('PARVATI', T), arms=('down', 'bless'), seed=2, look=0.9,
               mood='normal')
        tp = wt('parvati_talk', 'Tum')
        turned = u > tp
        kartik(c, 780, 1240, 1.2, T, stage=4, seated=True, staffk=0, talk=0, arms=('fold', 'fold'),
               flip=not turned, look=-0.8 if turned else 0.8, mood='happy' if u > wt('parvati_talk', 'phal', ) and turned else 'sad')
        c.restore()
        if turned:
            fruit(c, 780, 760 + math.sin(T*2)*8, 30, T, glow=ease((u - tp)/0.4))
            kchip('TUM HI PHAL HO', 540, 400, '#e0337a', ease((u - tp)/0.2))
    elif name == 'palani_name':
        palani_bg(c, T, 'gold', 1.0)
        tint(c, '#2a1a10', 70)
        tp = wt('palani_name', 'Pazham'); tq = wt('palani_name', 'Palani')
        k1 = ease((u - tp)/0.25) if u > tp else 0
        text_big(c, 'PAZHAM NEE', 540, 700, 0.85, k1)
        if u > tp:
            f = skia.Font(LILITA, 56); t = '(TUM HI PHAL HO)'; w = f.measureText(t)
            c.drawString(t, 540 - w/2, 790, f, strokep(INK, 10)); c.drawString(t, 540 - w/2, 790, f, fillp(Color=C('#ffffff')))
        if u > tq:
            k = ease((u - tq)/0.3)
            c.drawLine(540, 830, 540, 830 + 70*k, strokep('#ffffff', 10))
            text_big(c, 'PALANI', 540, 1030, 1.0, k, '#ff9a3a')
        kchip('MANYATA HAI', 540, 400, '#6b3fa0')
    elif name == 'temple_now':
        k = ease(u/d)
        palani_bg(c, T, 'night', lerp(1.0, 1.15, k), 540, 700, temple_s=0)
        glow(c, 540, 650, 460, '#ffd98a', 120)
        gold_temple(c, 540, 840, lerp(0.7, 0.78, k), T, glowk=1.0)
        tv = wt('temple_now', 'Woh')
        if u > tv:
            a = ease((u - tv)/0.6)
            glow(c, 540, 850, 380, '#ffd98a', 200*a)
            c.saveLayerAlpha(None, int(255*a))
            kartik(c, 540, 1240, 1.25, T, stage=4, staffk=1.0, talk=0, mood='happy', bob=False)
            c.restore()
            for i in range(6): diya(c, 200 + i*136, 1250 + (i % 2)*10, 0.6, T + i)
        kchip('AAJ BHI PALANI MEIN', 540, 400, SAFFRON)
    elif name == 'tonsure':
        palani_bg(c, T, 'day', 1.35, 540, 420)
        tb = wt('tonsure', 'baal')
        for i in range(4):
            x = 170 + i*245; t0 = tb + i*0.35
            bald = u > t0
            devotee(c, x, 1215, 0.72, T, bald=bald, seed=i, arms=('fold', 'fold'), mood='happy' if bald else 'normal')
            if bald and u < t0 + 0.9: hair_bits(c, x, headpos(1215, 0.72, T, i) - 50, (u - t0)/0.9, 8)
        if u > tb: kchip('BAAL CHADHANA', 540, 400, '#2e8b6e', ease((u - tb)/0.2))
    elif name == 'panchamrit':
        palani_bg(c, T, 'day', 1.45, 540, 420)
        tint(c, '#ffffff', 30)
        tp = wt('panchamrit', 'panchamrit')
        g = person(c, GANESH, 300, 1240, 1.05, T, mood='happy', arms=('down', 'hold'), look=1.0)
        happy = u > wt('panchamrit', 'manaane')
        kartik(c, 790, 1240, 1.05, T, stage=4, staffk=1.0, talk=0, mood='happy' if happy else 'sad', look=-1.0)
        bx, by = g['R'][0] + 40, g['R'][1] - 20
        for i in range(5):
            t0 = tp + i*0.3
            if u > t0:
                k = min(1, (u - t0)/0.6)
                if k < 1: ingredient(c, lerp(200 + i*170, bx, k), lerp(600, by - 20, k) - math.sin(k*math.pi)*120, i, 2.0)
        bowl(c, bx, by, 1.1, fill=min(1, max(0, (u - tp)/1.8)))
        if u > tp: kchip('PANCHAMRIT', 540, 400, '#d98a1a', ease((u - tp)/0.2))
        if happy:
            for i in range(6): sparkle(c, 540 + math.cos(T*2 + i)*260, 760 + math.sin(T*2.5 + i*2)*90, 10 + 4*math.sin(T*5 + i), '#fff1a8')
    elif name == 'cta':
        c.save(); cam(c, 1.3, 540, 760)
        kailash_bg(c, T, 'sunset', 1.1)
        person(c, GANESH, 400, 1150, 0.9, T, mood='happy', arms=('down', 'wave'))
        kartik(c, 680, 1150, 0.9, T, stage=0, mood='happy', arms=('wave', 'down'), talk=0)
        c.restore()
        tint(c, '#1b1030', 120)
        cta_cards(c, u, ease(u/0.35))
