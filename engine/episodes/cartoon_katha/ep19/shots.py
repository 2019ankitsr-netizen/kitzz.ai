from engine import *
import engine as E
import os, importlib.util as _iu

_HERE = E.HERE
def _load(ep):
    sp = _iu.spec_from_file_location('shots_' + ep, os.path.join(_HERE, ep, 'shots.py')); m = _iu.module_from_spec(sp); sp.loader.exec_module(m); return m
E2 = _load('ep02'); E7 = _load('ep07'); E11 = _load('ep11'); E12 = _load('ep12'); E14 = _load('ep14'); E17 = _load('ep17'); E18 = _load('ep18')
diya = E7.diya
glow = E11.glow
lotus, big_num = E12.lotus, E12.big_num
temple_arch, durva, red_x, rock = E14.temple_arch, E14.durva, E14.red_x, E14.rock
kund, moon, tree = E17.kund, E17.moon, E17.tree
DEVA, DEVA2 = E17.DEVA, E17.DEVA2
heat_waves, steam, sweat_drop, offer_arm = E18.heat_waves, E18.steam, E18.sweat_drop, E18.offer_arm
OLD = E2.OLD

HL = ['GANESH', 'DOORVA', 'GHAAS', 'KYUN', 'IKKEES', 'AAG', 'ASUR', 'NIGAL', 'ANALASUR', 'AANKHON', 'SAANS', 'LAPTEN',
      'JUNGLE', 'GAON', 'RAAKH', 'DEVTA', 'GANPATI', 'BAPPA', 'BACHAIYE', 'KHUD', 'VISHAAL', 'ROOP', 'PET', 'CHANDRAMA',
      'THANDAK', 'KAMAL', 'JAL', 'BAUCHHAAR', 'JALAN', 'RISHI', 'HARI-HARI', 'SIR', 'CHAMATKAAR', 'SHAANT', 'MUSKURA',
      'PRIYA', 'PRASANN', 'MANYATA', 'SHEETALTA', 'BUJHAAYI', 'DOST', 'BHEJO', 'FOLLOW']
WIDE = {}
NUDGE = None
CTA_TITLE = 'DOORVA KYUN?'
CTA_BUTTONS = [('BHEJO GANPATI DOST KO', '#e0337a', 820, 'plane'), ('FOLLOW KARO', '#1f6fe5', 990, 'plus')]

ANALA = dict(skin='#d8452a', cloth='#2a1414', sash='#f28c28', earring=True, legs='#2a1414')
RISHI1 = dict(OLD); RISHI2 = dict(OLD, skin='#d9a070', cloth='#f28c28'); RISHI3 = dict(OLD, skin='#e0b080', cloth='#e9dcc0')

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

# ---------------- geometry of person() ----------------
def head_xy(x, y, sc, seated=False): return x, y - ((40 if seated else 45) + 105 + 64)*sc
def belly_xy(x, y, sc, seated=False): return x, y - ((40 if seated else 45) + 55)*sc
def gmouth_xy(x, y, sc, seated=False):
    hx, hy = head_xy(x, y, sc, seated); return hx - 22*sc, hy + 50*sc

# ---------------- characters ----------------
def ganesh(c, x, y, sc, T, seated=False, **kw):
    kw.setdefault('talk', talk('GANESH', T))
    soft_shadow(c, x, y + 4*sc, 130*sc, 22*sc, a=100)
    return person(c, GANESH, x, y, sc, T, seated=seated, bob=not seated, **kw)

def analasura(c, x, y, sc, T, eyes_on=0.0, breath=0.0, flip=False, **kw):
    """original fire-demon: red skin, horns, hair of flames, glowing eyes, fire breath (no gore)"""
    hx, hy = head_xy(x, y, sc)
    hy += math.sin(T*2.2 + kw.get('seed', 0))*3*sc
    warm_glow(c, x, hy + 120*sc, 340*sc, '#ff6a1a', 110)
    for i in range(5):   # hair of flames behind the head
        a = math.radians(-70 + i*35)
        flame_tongue(c, hx + math.sin(a)*70*sc, hy - math.cos(a)*60*sc, 0.9*sc, T, seed=i + 3, glow=False)
    for s in (-1, 1):
        p = skia.Path(); p.moveTo(hx + s*50*sc, hy - 50*sc); p.quadTo(hx + s*120*sc, hy - 90*sc, hx + s*110*sc, hy - 170*sc)
        p.quadTo(hx + s*90*sc, hy - 100*sc, hx + s*30*sc, hy - 70*sc); p.close(); shape(c, p, '#3a2a22', outline=4*sc)
    kw.setdefault('mood', 'determined'); kw.setdefault('arms', ('out', 'out'))
    soft_shadow(c, x, y + 4*sc, 120*sc, 20*sc, a=110)
    person(c, ANALA, x, y, sc, T, flip=flip, **kw)
    if eyes_on > 0:
        for s in (-1, 1):
            warm_glow(c, hx + s*30*sc, hy - 2*sc, 60*sc*eyes_on, '#ffd23f', 230*eyes_on)
            c.drawCircle(hx + s*30*sc, hy - 2*sc, 12*sc, fillp(Color=C('#fff2a0', int(255*eyes_on))))
    if breath > 0:
        mx, my = hx, hy + 44*sc
        d = -1 if flip else 1
        for i in range(6):
            ph = (T*1.8 + i/6) % 1
            fx = mx + d*(40 + ph*360)*sc*breath; fy = my + math.sin(ph*6 + T*4)*20*sc
            c.save(); c.translate(fx, fy); c.rotate(d*90); flame_tongue(c, 0, 0, (0.5 + ph*0.8)*sc, T, seed=i, a=int(255*(1 - ph*0.6))); c.restore()

def rishi(c, x, y, sc, T, P, flip=False, carry=True, walk=False, seed=0):
    tt = T*(2.2 if walk else 1)
    hands = person(c, P, x, y, sc, tt, mood='happy', arms=('down', 'hold'), look=(-0.6 if flip else 0.6), flip=flip, seed=seed)
    soft_shadow(c, x, y + 4*sc, 90*sc, 16*sc, a=90)
    if carry and 'R' in hands:
        hx, hy = hands['R']; durva(c, hx, hy + 10*sc, 0.75*sc)
    return hands

def hut(c, x, y, s, burnt=0.0, T=0.0):
    wall = '#d9a066' if burnt < 0.5 else '#6a625c'
    roof = '#b5652a' if burnt < 0.5 else '#3a3634'
    c.save(); c.translate(x, y); c.scale(s, s)
    shape(c, rrect(-90, -120, 90, 0, 8), wall, outline=5)
    shape(c, poly([(-120, -110), (0, -210), (120, -110)]), roof, outline=5)
    shape(c, rrect(-26, -70, 26, 0, 20), '#5a3a22' if burnt < 0.5 else '#2a2624', outline=4, shade=False)
    c.restore()
    if burnt > 0:
        if burnt < 0.75: fire_patch(c, x, y - 120*s, 200*s, T, n=4, s=0.9*s, seed=int(x))
        steam(c, x, y - 220*s, T + x*0.01, a=int(170*min(1, burnt*1.5)), n=4)

def belly_fire(c, x, y, sc, T, k, seated=True):
    """burning inside the belly: pulsing orange glow, heat waves, sweat"""
    if k <= 0: return
    bx, by = belly_xy(x, y, sc, seated)
    pulse = 0.85 + 0.15*math.sin(T*7)
    warm_glow(c, bx, by, 230*sc*k*pulse, '#ff5a1a', 200*k)
    warm_glow(c, bx, by, 110*sc*k, '#ffd23f', 170*k)
    heat_waves(c, x, by - 40*sc, 360*sc, 300*sc, T, a=int(180*k))

def durva_crown(c, x, y, sc, n, T):
    """n blades of durva placed on Ganesha's head, fanning over the crown"""
    hx, hy = head_xy(x, y, sc, True)
    for i in range(int(n)):
        a = math.radians(-60 + (i % 21)*6)
        bx = hx + math.sin(a)*58*sc; byy = hy - 100*sc - math.cos(a)*16*sc
        p = skia.Path(); p.moveTo(bx, byy); p.quadTo(bx + math.sin(a)*18*sc, byy - 30*sc, bx + math.sin(a)*48*sc, byy - 62*sc + abs(math.sin(a))*14*sc)
        c.drawPath(p, strokep('#1f6a2a', 8*sc)); c.drawPath(p, strokep('#7cc860', 4*sc))

def ganesh_shrine_night(c, T, u, t_on, FL=1060, offer=0.0):
    """evening home-temple: arch with lit doorway, Ganpati inside, diyas lighting one by one"""
    sky(c, '#0d1030', '#2b1f4a'); stars(c, T, 70); moon(c, 860, 360, 46)
    shape(c, rrect(-40, 440, 1120, FL + 4, 0), '#5a4636', outline=0, shade=False)
    for i in range(6): c.drawLine(-40, 490 + i*100, 1120, 490 + i*100, strokep('#4a3a2c', 3))
    shape(c, poly([(-40, 450), (1120, 450), (1120, 400), (540, 320), (-40, 400)]), '#6a5240', outline=6)
    for i in range(11): c.drawCircle(40 + i*100, 432, 12, fillp(Color=C('#f2b731')))
    shape(c, rrect(345, 520, 735, FL + 4, 170), '#7a3a28', outline=7)
    lit_doorway(c, 385, 570, 695, FL, 1.0, floor_y=FL)
    glow(c, 540, 820, 230, '#fff2b0', 150 + 30*math.sin(T*2))
    ganesh(c, 540, FL - 40, 0.82, T, seated=True, mood='happy', arms=('bless', 'fold'), talk=0)
    durva_crown(c, 540, FL - 40, 0.82, 21, T)
    if offer > 0: durva(c, 650, FL - 30, 0.9)
    for i in range(9):
        xx = 385 + i*39; c.drawCircle(xx, 600 + 20*math.sin(i*math.pi/8), 12, fillp(Color=C('#f28c28' if i % 2 else '#ffd23f')))
    for px in (150, 930):
        shape(c, rrect(px - 55, 460, px + 55, FL, 10), '#6a5240', outline=6)
        for k in range(3): c.drawLine(px - 55, 540 + k*150, px + 55, 540 + k*150, strokep(INK, 4))
    shape(c, rrect(-40, FL - 6, 1120, FL + 30, 0), '#8a7a66', outline=5, shade=False)
    lamp_row(c, [(150, 990), (930, 990), (150, 800), (930, 800), (150, 610), (930, 610)], u, T, t_on=t_on + 0.5, gap=0.3, s=0.6)
    lamp_row(c, [(70 + i*118, FL - 2) for i in range(9)], u, T, t_on=t_on, gap=0.16, s=0.7)

def day_shrine(c, T, z=1.0):
    sky(c, '#ffcf7a', '#fff1cc'); rays(c, 540, 820, T, '#ffffff', 45)
    c.save(); cam(c, z, 540, 900)
    temple_arch(c)
    glow(c, 540, 900, 330, '#fff2b0', 150)
    ganesh(c, 540, 1110, 1.0, T, seated=True, mood='happy', talk=0)
    c.restore()

def fire_sky(c, T):
    sky(c, '#3a0f12', '#c2401a')
    for i in range(14):
        ph = (T*0.25 + i/14) % 1
        c.drawCircle((i*137 + T*20) % 1080, 1200 - ph*900, 4 + 3*(1 - ph), fillp(Color=C('#ffb347', int(220*(1 - ph)))))

# ---------------- shots ----------------
def shot(c, name, u, d, T, l):
    _NOW[0] = T
    if name == 'hook':
        day_shrine(c, T, lerp(1.12, 1.0, ease(u/1.0)))
        diya(c, 280, 1185, 0.8, T); diya(c, 800, 1185, 0.8, T)
        k = ease(min(1, (u - 0.15)/0.6))
        if k > 0: durva(c, lerp(1180, 760, k), lerp(600, 1020, k), 1.3)
        td = wt('hook', 'doorva')
        if u > td: kchip('DOORVA HI KYUN?', 540, 400, '#2f8a3a', after(u, td))
        ti = wt('hook', 'ikkees')
        if u > ti:
            kk = after(u, ti, 0.25)
            c.save(); c.translate(830, 760); c.scale(kk, kk); big_num(c, '21', 0, 0, 1.3, '#7cc860'); c.restore()
        tq = wt('hook', 'aakhir')
        if u > tq: qmark(c, 260, 720, 2.4*after(u, tq, 0.18), skia.Font(LILITA, 110))
    elif name == 'twist':
        fire_sky(c, T)
        ground(c, 1150, flowers=False, near='#4a2a1a', far='#5a3420')
        tn = wt('twist', 'nigal')
        c.save(); cam(c, lerp(1.0, 1.06, u/d), 540, 1000)
        ganesh(c, 400, 1300, 1.45, T, mood='determined', arms=('down', 'bless'), talk=0)
        mx, my = gmouth_xy(400, 1300, 1.45)
        if u < tn:
            analasura(c, 850, 1250, 0.75, T, eyes_on=1.0, breath=0.0, flip=True)
        else:
            f = min(1, (u - tn)/0.7)
            ax, ay = lerp(850, mx, ease(f)), lerp(1050, my, ease(f)) - math.sin(f*math.pi)*200
            if f < 1:
                c.save(); c.translate(ax, ay); c.scale(1 - f*0.9, 1 - f*0.9); c.rotate(f*540)
                analasura(c, 0, 200, 0.75, T, eyes_on=1.0, flip=True); c.restore()
        c.restore()
        ta = wt('twist', 'aag')
        if u > ta: kchip('AAG WAALA ASUR!', 540, 400, '#d7263d', after(u, ta))
        if u > tn: kchip('NIGAL LIYA!', 540, 520, '#f08a24', after(u, tn))
        if tn + 0.6 < u < tn + 0.95: tint(c, '#ffffff', int(200*(1 - (u - tn - 0.6)/0.35)))
    elif name == 'anala':
        fire_sky(c, T)
        ground(c, 1150, flowers=False, near='#3a1a12', far='#4a2418')
        fire_patch(c, 160, 1150, 300, T, n=4, s=1.0, seed=1); fire_patch(c, 920, 1150, 300, T, n=4, s=1.0, seed=7)
        te = wt('anala', 'aankhon'); ts = wt('anala', 'saans')
        c.save(); cam(c, lerp(1.0, 1.12, ease(u/d)), 540, 900)
        analasura(c, 540, 1300, 1.35, T, eyes_on=after(u, te, 0.3), breath=after(u, ts, 0.4), flip=False)
        c.restore()
        tnm = wt('anala', 'Analasur')
        if u > tnm: kchip('ANALASUR', 540, 400, '#d7263d', after(u, tnm))
        if u > ts: kchip('SAANS SE LAPTEN', 540, 520, '#f08a24', after(u, ts))
    elif name == 'burning':
        sky(c, '#5a1a1a', '#f08a3a'); sun(c, 820, 520, 90, '#ffcf8a')
        ground(c, 1000, flowers=False, near='#5a4a2a', far='#7a5a32')
        tj = wt('burning', 'jungle'); tg = wt('burning', 'gaon'); td = wt('burning', 'Devta')
        for i, x in enumerate((80, 230, 380)):
            tree(c, x, 1000, 0.9)
            if u > tj + i*0.2: fire_patch(c, x, 820, 160, T, n=3, s=0.9, seed=i*3)
        for i, x in enumerate((600, 800, 990)):
            hut(c, x, 1010, 0.75, burnt=min(1, after(u, tg + i*0.25, 0.8)*1.0 + (0.5 if u > tg + 1.2 + i*0.2 else 0)), T=T)
        k = u/d
        analasura(c, lerp(-120, 520, k), 1180, 0.7, T*2, eyes_on=1.0, breath=0.6, flip=False, seed=1)
        if u > td:
            f = after(u, td, 1.5)
            for i, P in enumerate((DEVA, DEVA2)):
                person(c, P, lerp(780 + i*90, 1180 + i*90, f), 1190, 0.55, T*3, mood='shock', arms=('up', 'up'), seed=i)
        if u > tj: kchip('JUNGLE JAL GAYE', 540, 400, '#d7263d', after(u, tj))
        if u > tg: kchip('GAON RAAKH', 540, 520, '#6b5a50', after(u, tg))
    elif name == 'plea':
        kailash_bg(c, T, 'dusk')
        for i in range(4): steam(c, 120 + i*280, 900, T + i, a=110, n=3)
        warm_glow(c, 540, 900, 600, '#ff6a1a', 60)
        c.save(); cam(c, 1.08, 540, 1000)
        ganesh(c, 760, 1180, 1.0, T, mood='normal', arms=('down', 'bless'), look=-0.8)
        for i, (x, P) in enumerate(((210, DEVA), (390, DEVA2))):
            soft_shadow(c, x, 1240, 80, 14)
            person(c, P, x, 1235, 0.85, T, talk=talk('DEVA', T), mood='shock', arms=('fold', 'fold'), look=0.8, seed=i)
        c.restore()
        tb = wt('plea', 'bachaiye')
        if u > tb: kchip('BACHAIYE!', 540, 400, '#d7263d', after(u, tb))
    elif name == 'ganesh_says':
        kailash_bg(c, T, 'dusk')
        warm_glow(c, 540, 900, 500, '#ff6a1a', 50)
        c.save(); cam(c, lerp(1.1, 1.25, u/d), 540, 900)
        glow(c, 540, 820, 300, '#fff2b0', 120)
        ganesh(c, 540, 1180, 1.05, T, mood='determined' if u > wt('ganesh_says', 'Is') else 'happy', arms=('bless', 'down'))
        c.restore()
        tk = wt('ganesh_says', 'khud')
        if u > tk: kchip('MAIN KHUD SAMBHALOONGA', 540, 400, '#f08a24', after(u, tk))
    elif name == 'swallow':
        fire_sky(c, T)
        ground(c, 1150, flowers=False, near='#4a2a1a', far='#5a3420')
        fire_patch(c, 950, 1150, 200, T, n=3, seed=4)
        tv = wt('swallow', 'vishaal'); tn = wt('swallow', 'nigal')
        g = after(u, tv, 0.9)
        sc = lerp(0.8, 1.55, g)
        gx, gy = 380, 1330
        rays(c, gx, gy - 300*sc, T, '#ffe9a0', int(60*g))
        ganesh(c, gx, gy, sc, T, mood='determined', arms=('down', 'bless'), talk=0)
        mx, my = gmouth_xy(gx, gy, sc)
        f = min(1, max(0, (u - tn)/0.8))
        if f < 1:
            ax, ay = lerp(860, mx, ease(f)), lerp(1200, my + 100, ease(f)) - math.sin(f*math.pi)*160
            c.save(); c.translate(ax, ay); c.scale(1 - f*0.92, 1 - f*0.92); c.rotate(-f*400)
            analasura(c, 0, 0, 0.62, T, eyes_on=1.0, breath=0.5*(1 - f), flip=True); c.restore()
        else:
            for i in range(8):
                a = T*2 + i*0.8; sparkle(c, mx + math.cos(a)*90, my + math.sin(a)*60, 12, '#fff1a8')
        if u > tv: kchip('VISHAAL ROOP', 540, 400, '#f08a24', after(u, tv))
        if u > tn: kchip('EK HI BAAR MEIN!', 540, 520, '#d7263d', after(u, tn))
        if tn + 0.75 < u < tn + 1.1: tint(c, '#ffffff', int(190*(1 - (u - tn - 0.75)/0.35)))
    elif name in ('belly', 'tries', 'cool'):
        if name == 'cool':
            tc = wt('cool', 'chamatkaar'); kc = after(u, tc, 1.2)
            sky(c, '#2b2a5a' if kc < 0.5 else '#8ec9f0', '#f0907a' if kc < 0.5 else '#ffe2bd')
        else:
            kailash_bg(c, T, 'sunset' if name == 'belly' else 'dusk')
        if name != 'cool' or True:
            ground(c, 1150, flowers=True, near='#6fb046', far='#9cc95a')
        x, y, sc = 540, 1150, 1.1
        if name == 'belly':
            tp = wt('belly', 'pet'); kf = after(u, tp, 0.6)
            mood = 'sad' if u > tp else 'happy'
        elif name == 'tries':
            kf = 1.0; mood = 'sad'
        else:
            tc = wt('cool', 'chamatkaar'); kf = 1 - after(u, tc, 1.0)
            mood = 'happy' if u > wt('cool', 'muskura') else 'sad'
        c.save(); cam(c, 1.05 + (0.08*u/d if name == 'belly' else 0), 540, 1000)
        belly_fire(c, x, y, sc, T, kf)
        ganesh(c, x, y, sc, T, seated=True, mood=mood, arms=('down', 'fold') if name != 'cool' else ('bless', 'fold'), talk=0)
        hx, hy = head_xy(x, y, sc, True)
        if kf > 0.3:
            for k2 in range(2): sweat_drop(c, hx + (k2*2 - 1)*70 + 4*math.sin(T*3 + k2), hy - 30 + ((T*0.8 + k2*0.5) % 1)*60, 1.2)
        if name == 'cool':
            durva_crown(c, x, y, sc, 21, T)
            bx, by = belly_xy(x, y, sc, True)
            kk = after(u, wt('cool', 'chamatkaar'), 0.6)
            warm_glow(c, bx, by - 60, 380*kk, '#bfe8ff', 120*kk)
            for i in range(10): sparkle(c, bx + math.cos(T*1.5 + i*0.63)*300, by - 120 + math.sin(T*2 + i)*160, 12, '#e6f7ff', int(230*kk))
            if u > wt('cool', 'chamatkaar'): kchip('CHAMATKAAR!', 540, 400, '#1f6fe5', after(u, wt('cool', 'chamatkaar')))
            if u > wt('cool', 'shaant'): kchip('AAG SHAANT', 540, 520, '#2f8a3a', after(u, wt('cool', 'shaant')))
        c.restore()
        if name == 'belly':
            tdun = wt('belly', 'bach')
            if u < wt('belly', 'par'): kchip('DUNIYA BACH GAYI', 540, 400, '#2f8a3a', after(u, tdun))
            else: kchip('PET MEIN AAG!', 540, 400, '#d7263d', after(u, wt('belly', 'pet')))
        if name == 'tries':
            tch = wt('tries', 'Chandrama'); tk = wt('tries', 'kamal'); tj = wt('tries', 'jal'); tn = wt('tries', 'par')
            if u > tch:
                kk = after(u, tch, 0.4); moon(c, hx + 150, hy - 200, 44*kk)
            if u > tk:
                kk = after(u, tk, 0.3); c.save(); c.translate(250, 980); c.scale(kk, kk); lotus(c, 0, 0, 1.1); c.restore()
            if u > tj:
                cloud(c, 540, 600, 1.2, 240)
                for i in range(18):
                    rx = 330 + (i*53) % 420; ry = 640 + ((T*700 + i*97) % 380)
                    c.drawLine(rx, ry, rx - 6, ry + 34, strokep('#7cc8f0', 5, 210))
                steam(c, 540, 1000, T, a=150, n=5)
            lab = 'CHANDRAMA' if u < tk else ('KAMAL' if u < tj else ('JAL' if u < tn else 'JALAN NAHI RUKI'))
            kchip(lab, 540, 400, '#d7263d' if u > tn else '#1f6fe5', 1.0 if u > tch else after(u, 0.0))
            if u > tn: red_x(c, 840, 760, 90, after(u, tn))
    elif name == 'rishis':
        sky(c, '#86c8f0', '#ffe8c4'); sun(c, 860, 420, 80, '#fff4c8')
        ground(c, 1100, flowers=True, near='#7ab84f', far='#a2cd62')
        tree(c, 980, 1100, 1.0)
        belly_fire(c, 840, 1140, 0.7, T, 0.8)
        ganesh(c, 840, 1140, 0.7, T, seated=True, mood='sad', talk=0)
        f = ease(min(1, u/2.2)); walk = u < 2.2
        for i, P in enumerate((RISHI1, RISHI2, RISHI3)):
            rishi(c, lerp(-200, 170 + i*170, f) , 1240 - (i % 2)*30, 0.85, T, P, walk=walk, seed=i)
        tr = wt('rishis', 'rishi'); td = wt('rishis', 'doorva')
        if u > tr: kchip('RISHI AAYE', 540, 400, '#f08a24', after(u, tr))
        if u > td: kchip('HARI-HARI DOORVA', 540, 520, '#2f8a3a', after(u, td))
    elif name == 'place':
        sky(c, '#2b2a5a', '#f0907a')
        ground(c, 1150, flowers=True, near='#5a8a3a', far='#7a9a4a')
        x, y, sc = 540, 1180, 1.25
        hx, hy = head_xy(x, y, sc, True)
        c.save(); cam(c, lerp(1.0, 1.08, u/d), hx, hy)
        belly_fire(c, x, y, sc, T, 1.0)
        ganesh(c, x, y, sc, T, seated=True, mood='sad', talk=0)
        t0 = wt('place', 'ikkees'); t1 = max(t0 + 1.0, d - 0.4)
        n = 0 if u < t0 else min(21, 1 + int(20*(u - t0)/(t1 - t0)))
        durva_crown(c, x, y, sc, n, T)
        offer_arm(c, -60, 700, hx - 120, hy - 150, skin='#e8b98a', sleeve='#f3efe4')
        c.restore()
        if n:
            f = skia.Font(LILITA, 150); s = str(n); w = f.measureText(s)
            c.drawString(s, 880 - w/2, 760, f, strokep(INK, 16)); c.drawString(s, 880 - w/2, 760, f, fillp(Color=C('#7cc860')))
            kchip('21 DOORVA', 540, 400, '#2f8a3a', after(u, t0))
    elif name == 'boon':
        sky(c, '#86c8f0', '#ffe8c4'); rays(c, 540, 760, T, '#ffffff', 45)
        ground(c, 1150, flowers=True, near='#7ab84f', far='#a2cd62')
        glow(c, 540, 820, 420, '#fff2b0', 150)
        ganesh(c, 540, 1200, 1.15, T, mood='happy', arms=('bless', 'hold'))
        durva(c, 250, 1150, 1.3); durva(c, 840, 1150, 1.3)
        for i in range(8): sparkle(c, 540 + math.cos(T*1.6 + i*0.8)*360, 700 + math.sin(T*2 + i*1.3)*120, 10 + 4*math.sin(T*5 + i), '#fff1a8')
        tp = wt('boon', 'priya'); tpr = wt('boon', 'prasann')
        if u > tp: kchip('DOORVA = SABSE PRIYA', 540, 400, '#2f8a3a', after(u, tp))
        if u > tpr: kchip('PRASANN', 540, 520, '#f08a24', after(u, tpr))
    elif name == 'today':
        FL = 1060
        def scene(cc): ganesh_shrine_night(cc, T, u, 0.3, FL, offer=after(u, wt('today', 'ikkees'), 0.3))
        c.save(); cam(c, lerp(1.06, 1.0, ease(u/2.5)), 540, 900)
        scene(c)
        kund(c, FL + 30, T)
        reflect(c, scene, FL + 30, T, depth=560, alpha=150, amp=7)
        c.restore()
        ti = wt('today', 'ikkees'); ts = wt('today', 'sheetalta')
        if u < ts: kchip('MANYATA HAI', 540, 400, '#6b3fa0', after(u, 0.1))
        if u > ti: kchip('21 DOORVA', 540, 520, '#2f8a3a', after(u, ti))
        if u > ts: kchip('SHEETALTA KE LIYE', 540, 400, '#1f6fe5', after(u, ts))
    elif name == 'thanks':
        sky(c, '#ffd2a0', '#fff1dc'); sun(c, 820, 460, 90, '#fff4c8')
        shape(c, rrect(-20, 960, 1100, 1400, 0), '#e8c79a', outline=0, shade=False)
        for i in range(6): c.drawLine(0, 1000 + i*70, 1080, 1000 + i*70, strokep('#d4b07e', 4))
        c.save(); cam(c, lerp(1.0, 1.12, u/d), 540, 900)
        glow(c, 540, 820, 320, '#fff2b0', 150)
        ganesh(c, 540, 1080, 1.0, T, seated=True, mood='happy', talk=0)
        durva_crown(c, 540, 1080, 1.0, 21, T)
        diya_lit(c, 300, 1090, 0.9, T, 1.0); diya_lit(c, 780, 1090, 0.9, T, 1.0, seed=2)
        k = ease(min(1, u/1.2))
        offer_arm(c, 1160, 820, lerp(1000, 720, k), lerp(820, 960, k))
        durva(c, lerp(1000, 720, k), lerp(840, 980, k), 1.0)
        c.restore()
        tc = wt('thanks', 'chhoti'); tb = wt('thanks', 'Bappa')
        if u > tc: kchip('CHHOTI SI GHAAS', 540, 400, '#2f8a3a', after(u, tc))
        if u > tb: kchip('BAPPA KI AAG BUJHAAYI', 540, 520, '#f08a24', after(u, tb))
    elif name == 'cta':
        c.save(); cam(c, 1.15, 540, 900)
        sky(c, '#ffcf7a', '#fff1cc'); rays(c, 540, 820, T, '#ffffff', 40)
        ground(c, 1150, flowers=True, near='#8fc15a', far='#b5d77a')
        ganesh(c, 420, 1180, 0.95, T, mood='happy', arms=('down', 'wave'), talk=0)
        durva(c, 720, 1170, 1.4)
        c.restore()
        tint(c, '#1b1030', 120)
        cta_cards(c, u, ease(u/0.35))
