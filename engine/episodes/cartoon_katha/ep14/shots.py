from engine import *
import engine as E
import os, importlib.util as _iu

_HERE = E.HERE
def _load(ep):
    sp = _iu.spec_from_file_location('shots_' + ep, os.path.join(_HERE, ep, 'shots.py')); m = _iu.module_from_spec(sp); sp.loader.exec_module(m); return m
E3 = _load('ep03'); E7 = _load('ep07'); E9 = _load('ep09'); E11 = _load('ep11'); E12 = _load('ep12')
headpos, diya = E7.headpos, E7.diya
river_bg = E9.river_bg
glow = E11.glow
asura, lotus, big_num = E12.asura, E12.lotus, E12.big_num
VISHNU = E3.VISHNU

HL = ['GANESH', 'POOJA', 'TULSI', 'KYUN?', 'SHRAAP', 'GANGA', 'DHYAAN', 'SUNDAR', 'KANYA', 'VIVAAH', 'KSHAMA', 'BRAHMACHARI',
      'GUSSA', 'DO-DO', 'RIDDHI', 'SIDDHI', 'MANYATA', 'ASUR', 'PAUDHA', 'MAAFI', 'DIL', 'PIGHAL', 'VISHNU', 'PRIYA', 'NAHI',
      'AANGAN', 'GANPATI', 'DOORVA', 'BHEJO', 'FOLLOW', 'DOST']
WIDE = {}
NUDGE = None
CTA_TITLE = 'TULSI KYUN NAHI?'
CTA_BUTTONS = [('BHEJO GANPATI DOST KO', '#e0337a', 820, 'plane'), ('FOLLOW KARO', '#1f6fe5', 990, 'plus')]

TULSI = dict(skin='#e0a070', cloth='#2f9a5a', sash='#f2b731', longhair=True, hair='#1d1414', bindi=True, earring=True, mala=True, legs='#2f9a5a')
RIDDHI = dict(skin='#eaa77a', cloth='#e0337a', sash='#f2b731', longhair=True, hair='#1d1414', crown=True, bindi=True, earring=True, legs='#e0337a')
SIDDHI = dict(skin='#e0a070', cloth='#f08a24', sash='#d7263d', longhair=True, hair='#1d1414', crown=True, bindi=True, earring=True, legs='#f08a24')
LEAF = '#3f9b48'; LEAF_D = '#2b7a36'

_NOW = [0.0]
def kchip(text, x, y, col, k=1.0):
    n = E.NUDGE
    if n and y < 420 and n[0] - 0.3 <= _NOW[0] <= n[1] + 0.3: y += 120
    E.OVER.append(lambda c: chip(c, text, x, y, col, k))

def wt(shot, word):
    l = [x for x in TL if x['shot'] == shot][0]
    m = [t for t, x in l['words'] if x.lower().strip("'.,!?").startswith(word.lower())]
    return (m[0] if m else l['start']) - l['start'] + 0.05

# ---------------- props (original art) ----------------
def tulsi_leaf(c, x, y, s, ang=0, a=255):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    p = skia.Path(); p.moveTo(0, -40); p.quadTo(30, -10, 0, 40); p.quadTo(-30, -10, 0, -40)
    c.drawPath(p, fillp(Color=C(LEAF, a))); c.drawPath(p, strokep(INK, 4, a))
    c.drawLine(0, -34, 0, 34, strokep(LEAF_D, 3, a))
    c.restore()

def tulsi_plant(c, x, y, s, T, grow=1.0, a=255):
    """small holy-basil bush growing up from (x, y)"""
    if grow <= 0: return
    c.save(); c.translate(x, y); c.scale(s*grow, s*grow)
    sw = math.sin(T*1.6)*3
    for k, (dx, h) in enumerate([(0, 230), (-50, 170), (50, 180), (-25, 130), (28, 140)]):
        top = (dx + sw, -h)
        c.drawLine(dx*0.3, 0, top[0], top[1], strokep('#5a3a22', 8, a))
        for j in range(4):
            yy = -h*(0.35 + j*0.18); xx = dx*0.3 + (top[0] - dx*0.3)*(0.35 + j*0.18)
            tulsi_leaf(c, xx - 22, yy, 0.55, -55, a); tulsi_leaf(c, xx + 22, yy, 0.55, 55, a)
        for j in range(3):   # purple flower spike
            c.drawCircle(top[0], top[1] - j*12, 7 - j, fillp(Color=C('#8a4a9a', a)))
    c.restore()

def tulsi_chaura(c, x, y, s, T):
    """courtyard tulsi pedestal (plain folk design, no text)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    shape(c, poly([(-120, 0), (120, 0), (100, -200), (-100, -200)]), '#e8743a', outline=6)
    shape(c, rrect(-130, -240, 130, -196, 10), '#f2b731', outline=6)
    for i in range(4): c.drawCircle(-66 + i*44, -110, 12, fillp(Color=C('#ffffff', 220)))
    c.drawPath(oval(0, -60, 34, 22), fillp(Color=C('#d7263d')))
    c.restore()
    tulsi_plant(c, x, y - 240*s, 1.05*s, T)

def durva(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(9):
        ang = -0.5 + i*0.125
        p = skia.Path(); p.moveTo(0, 0); p.quadTo(math.sin(ang)*40, -70, math.sin(ang)*90, -150 + abs(i - 4)*10)
        c.drawPath(p, strokep('#2f8a3a', 7)); c.drawPath(p, strokep('#7cc860', 3))
    c.drawLine(-22, -10, 22, -10, strokep('#d7263d', 8))
    c.restore()

def red_x(c, x, y, r, k=1.0):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k)
    c.drawCircle(0, 0, r, fillp(Color=C('#ffffff', 200))); c.drawCircle(0, 0, r, strokep('#d7263d', 14))
    c.drawLine(-r*0.6, -r*0.6, r*0.6, r*0.6, strokep('#d7263d', 16)); c.drawLine(-r*0.6, r*0.6, r*0.6, -r*0.6, strokep('#d7263d', 16))
    c.restore()

def bolt(c, x, y, s, a=255):
    p = poly([(x, y), (x + 40*s, y + 110*s), (x + 10*s, y + 110*s), (x + 50*s, y + 240*s), (x - 30*s, y + 90*s), (x, y + 90*s), (x - 30*s, y)])
    c.drawPath(p, fillp(Color=C('#fff36b', a))); c.drawPath(p, strokep(INK, 5, a))

def heart(c, x, y, s, a=255):
    p = skia.Path(); p.moveTo(x, y + 30*s); p.cubicTo(x - 60*s, y - 10*s, x - 30*s, y - 50*s, x, y - 20*s)
    p.cubicTo(x + 30*s, y - 50*s, x + 60*s, y - 10*s, x, y + 30*s)
    c.drawPath(p, fillp(Color=C('#ff5a8a', a))); c.drawPath(p, strokep(INK, 4, a))

def rock(c, x, y, w):
    shape(c, poly([(x - w, y), (x - w*0.8, y - 70), (x - w*0.2, y - 100), (x + w*0.6, y - 80), (x + w, y)]), '#9a8f86', outline=6)

def tear(c, x, y, k):
    d = skia.Path(); yy = y + 60*k; d.moveTo(x, yy); d.quadTo(x - 10, yy + 18, x, yy + 22); d.quadTo(x + 10, yy + 18, x, yy)
    c.drawPath(d, fillp(Color=C('#8fd3ff'))); c.drawPath(d, strokep(INK, 3))

def ganesh_seated(c, x, y, sc, T, mood='happy', talkv=0.0, arms=('fold', 'fold'), look=0):
    return person(c, GANESH, x, y, sc, T, talk=talkv, mood=mood, seated=True, arms=arms, look=look, bob=False)

def tulsi(c, x, y, sc, T, **kw):
    if 'talk' not in kw: kw['talk'] = talk('TULSI', T)
    return person(c, TULSI, x, y, sc, T, **kw)

def bank(c, T):
    river_bg(c, T)
    rock(c, 700, 1060, 210)

def temple_arch(c):
    shape(c, rrect(150, 560, 930, 1180, 40), '#c0392b', outline=8)
    shape(c, rrect(200, 620, 880, 1180, 30), '#ffe7b3', outline=6)
    for i in range(7): c.drawCircle(220 + i*107, 600, 16, fillp(Color=C('#f2b731')))

# ---------------- shots ----------------
def shot(c, name, u, d, T, l):
    _NOW[0] = T
    gt = talk('GANESH', T)
    if name == 'hook':
        sky(c, '#ffcf7a', '#fff1cc'); rays(c, 540, 820, T, '#ffffff', 45)
        c.save(); cam(c, lerp(1.12, 1.0, ease(u/1.0)), 540, 900)
        temple_arch(c)
        glow(c, 540, 900, 330, '#fff2b0', 150)
        ganesh_seated(c, 540, 1120, 1.05, T, mood='happy')
        c.restore()
        diya(c, 300, 1190, 0.8, T); diya(c, 780, 1190, 0.8, T)
        tt = wt('hook', 'Tulsi')
        if u > tt - 0.3:
            k = min(1, (u - tt + 0.3)/0.7)
            lx, ly = lerp(-80, 760, ease(k)), lerp(560, 760, ease(k)) + math.sin(k*6)*20
            tulsi_leaf(c, lx, ly, 1.8, 30 + k*200)
        tn = wt('hook', 'nahi')
        if u > tn: red_x(c, 760, 760, 110, ease((u - tn)/0.2)); kchip('TULSI? NAHI!', 540, 400, '#d7263d', ease((u - tn)/0.2))
        tq = wt('hook', 'kyun')
        if u > tq: qmark(c, 300, 700, 2.4*ease((u - tq)/0.18), skia.Font(LILITA, 110))
    elif name == 'twist':
        sky(c, '#2a1a4a', '#7a3a6a')
        ground(c, 1150, flowers=False, near='#3c5a40', far='#4f6a48')
        ts = wt('twist', 'shraap')
        c.save(); cam(c, lerp(1.0, 1.08, u/d), 540, 1100)
        tulsi(c, 540, 1300, 1.55, T, mood='determined' if u > ts else 'normal', arms=('down', 'point'), talk=0)
        c.restore()
        if u > ts:
            for i, bx in enumerate((150, 860)):
                if ((T*3 + i) % 1.2) < 0.5: bolt(c, bx, 420 + i*60, 1.2)
            kchip('EK SHRAAP!', 540, 400, '#d7263d', ease((u - ts)/0.2))
        if ts - 0.05 < u < ts + 0.3: tint(c, '#ffffff', int(200*(1 - abs(u - ts - 0.08)/0.25)))
        tk = wt('twist', 'khud')
        if u > tk: kchip('TULSI NE!', 540, 520, '#2f9a5a', ease((u - tk)/0.2))
    elif name == 'meditate':
        bank(c, T)
        c.save(); cam(c, lerp(1.15, 1.0, ease(u/d)), 700, 900)
        glow(c, 700, 830, 260, '#fff2b0', 120 + 40*math.sin(T*2))
        ganesh_seated(c, 700, 1000, 0.95, T, mood='happy')
        lotus(c, 200, 1250, 1.2); lotus(c, 420, 1330, 0.9)
        c.restore()
        kchip('GANGA KINAARE', 540, 400, '#1f6fe5')
        td = wt('meditate', 'dhyaan')
        if u > td: kchip('DHYAAN', 540, 520, '#6b3fa0', ease((u - td)/0.2))
    elif name == 'tulsi_sees':
        bank(c, T)
        ganesh_seated(c, 700, 1000, 0.95, T, mood='happy')
        k = ease(min(1, u/2.0))
        tx = lerp(-150, 250, k)
        stop = u > 2.0
        tulsi(c, tx, 1240, 1.0, T*(1 if stop else 2.4), mood='happy' if u > wt('tulsi_sees', 'dekhti') else 'normal',
              arms=('down', 'fold') if stop else ('down', 'down'), look=1.0, talk=0)
        if u > wt('tulsi_sees', 'dekhti'):
            for i in range(3):
                ph = (T*0.8 + i/3) % 1
                heart(c, tx + 60 + i*40, 700 - ph*220, 0.8, int(255*(1 - ph)))
        kchip('TULSI', 540, 400, '#2f9a5a', ease(u/0.25))
    elif name == 'proposal':
        bank(c, T)
        c.save(); cam(c, 1.12, 540, 1000)
        ganesh_seated(c, 700, 1000, 0.95, T, mood='happy')
        tulsi(c, 330, 1250, 1.05, T, mood='happy', arms=('down', 'point'), look=1.0)
        c.restore()
        tv = wt('proposal', 'vivaah')
        if u > tv: kchip('VIVAAH?', 540, 400, '#e0337a', ease((u - tv)/0.2))
        heart(c, 520, 650 + math.sin(T*3)*12, 0.9)
    elif name == 'decline':
        bank(c, T)
        c.save(); cam(c, lerp(1.1, 1.22, u/d), 700, 950)
        ganesh_seated(c, 700, 1000, 0.95, T, mood='normal', talkv=gt, arms=('fold', 'bless'), look=-0.8)
        tulsi(c, 300, 1250, 1.05, T, mood='shock' if u > wt('decline', 'brahmachari') else 'happy', arms=('down', 'down'), look=1.0, talk=0)
        c.restore()
        tb = wt('decline', 'brahmachari')
        if u > tb: kchip('BRAHMACHARI', 540, 400, '#f08a24', ease((u - tb)/0.2))
    elif name == 'angry':
        bank(c, T)
        tg = wt('angry', 'gussa')
        a = ease((u - tg)/0.6) if u > tg else 0
        tint(c, '#d7263d', int(70*a))
        ganesh_seated(c, 760, 1000, 0.9, T, mood='normal', look=-0.8)
        c.save(); cam(c, lerp(1.0, 1.1, u/d), 330, 1100)
        tulsi(c, 330, 1270, 1.2, T, mood='determined' if u > tg else 'sad', arms=('down', 'down'), look=1.0, talk=0)
        c.restore()
        if u > tg:
            for i in range(3):
                ph = (T*1.5 + i/3) % 1
                c.drawPath(oval(250 + i*80, 560 - ph*120, 22 + ph*20, 16 + ph*14), fillp(Color=C('#ffffff', int(180*(1 - ph)))))
            kchip('GUSSA!', 540, 400, '#d7263d', ease((u - tg)/0.2))
    elif name == 'curse':
        sky(c, '#3a1a3a', '#a03a3a'); rays(c, 380, 820, T, '#ff8a6a', 50)
        ground(c, 1150, flowers=False, near='#5a3a3a', far='#6a4a48')
        c.save(); cam(c, lerp(1.0, 1.08, u/d), 380, 1100)
        tulsi(c, 380, 1320, 1.5, T, mood='determined', arms=('down', 'point'), look=1.0)
        c.restore()
        td = wt('curse', 'do-do')
        if u > td:
            k = ease((u - td)/0.25)
            c.save(); c.translate(800, 760); c.scale(k, k); big_num(c, '2', 0, 0, 1.6, '#ffd23f'); c.restore()
            kchip('DO-DO VIVAAH!', 540, 400, '#d7263d', k)
            if u < td + 0.3: tint(c, '#ffffff', int(160*(1 - (u - td)/0.3)))
    elif name == 'riddhi_siddhi':
        sky(c, '#ffcf7a', '#fff1cc'); rays(c, 540, 780, T, '#ffffff', 50)
        ground(c, 1150, flowers=True, near='#8fc15a', far='#b5d77a')
        glow(c, 540, 850, 420, '#fff2b0', 150)
        person(c, GANESH, 540, 1260, 1.2, T, mood='happy', arms=('bless', 'bless'))
        tr = wt('riddhi_siddhi', 'Riddhi'); ts = wt('riddhi_siddhi', 'Siddhi')
        if u > tr:
            c.saveLayerAlpha(None, int(255*ease((u - tr)/0.4)))
            person(c, RIDDHI, 210, 1250, 0.95, T, mood='happy', arms=('fold', 'fold'), look=0.6, seed=2); c.restore()
        if u > ts:
            c.saveLayerAlpha(None, int(255*ease((u - ts)/0.4)))
            person(c, SIDDHI, 870, 1250, 0.95, T, mood='happy', arms=('fold', 'fold'), look=-0.6, seed=3); c.restore()
        kchip('MANYATA HAI', 540, 400, '#6b3fa0')
        if u > tr: kchip('RIDDHI + SIDDHI', 540, 520, '#e0337a', ease((u - tr)/0.2))
        for i in range(6): sparkle(c, 540 + math.cos(T*2 + i)*300, 640 + math.sin(T*2.5 + i*2)*80, 10 + 4*math.sin(T*5 + i), '#fff1a8')
    elif name == 'counter':
        bank(c, T)
        tint(c, '#1b1030', 60)
        c.save(); cam(c, lerp(1.0, 1.2, ease(u/d)), 700, 950)
        tc = wt('counter', 'Unhone')
        ganesh_seated(c, 700, 1000, 0.95, T, mood='determined' if u > tc else 'normal', look=-0.8, arms=('fold', 'fold'))
        c.restore()
        tulsi(c, 280, 1260, 1.0, T, mood='shock' if u > tc else 'determined', arms=('down', 'down'), look=1.0, talk=0)
        kchip('AB GANESH JI', 540, 400, '#f08a24', ease(u/0.25))
    elif name == 'plant_curse':
        bank(c, T)
        tint(c, '#1b1030', 70)
        ta = wt('plant_curse', 'asur'); tp = wt('plant_curse', 'paudha')
        ganesh_seated(c, 760, 1000, 0.95, T, mood='determined', talkv=gt, arms=('fold', 'point'), look=-0.8)
        fade = 1 - ease((u - tp)/0.8) if u > tp else 1
        c.saveLayerAlpha(None, int(255*max(0.25, fade)))
        tulsi(c, 300, 1260, 1.0, T, mood='shock', arms=('down', 'down'), look=1.0, talk=0)
        c.restore()
        if ta < u < tp:
            a = ease((u - ta)/0.3)
            c.saveLayerAlpha(None, int(170*a)); asura(c, 330, 1000, 0.85, T, mood='determined', flip=True); c.restore()
            kchip('ASUR SE VIVAAH', 540, 400, '#6b3fa0', a)
        if u > tp:
            tulsi_plant(c, 300, 1260, 1.3, T, grow=ease((u - tp)/0.8))
            kchip('PAUDHA!', 540, 400, '#2f9a5a', ease((u - tp)/0.2))
    elif name == 'sorry':
        bank(c, T)
        tp = wt('sorry', 'pighal')
        c.save(); cam(c, 1.1, 540, 1000)
        ganesh_seated(c, 720, 1000, 0.95, T, mood='happy' if u > tp else 'normal', look=-0.8)
        tulsi(c, 320, 1250, 1.05, T, mood='sad', arms=('fold', 'fold'), look=1.0, talk=0)
        for k in range(2): tear(c, 320 + (k*2 - 1)*30, headpos(1250, 1.05, T) - 10, ((T*0.9 + k*0.5) % 1))
        c.restore()
        kchip('MAAFI', 540, 400, '#1f6fe5', ease(u/0.25))
        if u > tp:
            heart(c, 720, 640 + math.sin(T*3)*10, 1.1*ease((u - tp)/0.3))
            kchip('DIL PIGHAL GAYA', 540, 520, '#e0337a', ease((u - tp)/0.2))
    elif name == 'boon':
        sky(c, '#86c8f0', '#ffe8c4'); rays(c, 540, 760, T, '#ffffff', 40)
        ground(c, 1150, flowers=True, near='#7ab84f', far='#a2cd62')
        tv = wt('boon', 'Vishnu'); tpar = wt('boon', 'par')
        person(c, GANESH, 300, 1250, 1.05, T, talk=gt, mood='happy', arms=('down', 'bless'), look=0.8)
        tulsi_plant(c, 760, 1240, 1.2, T)
        if tv < u < tpar + 0.2:
            a = ease((u - tv)/0.5)
            glow(c, 760, 700, 280, '#bfe0ff', 170*a)
            c.saveLayerAlpha(None, int(230*a)); person(c, VISHNU, 760, 940, 0.62, T, mood='happy', arms=('bless', 'down'), look=-0.3); c.restore()
            kchip('VISHNU PRIYA', 540, 400, '#1f6fe5', a)
        if u > tpar:
            k = ease((u - tpar)/0.3)
            tulsi_leaf(c, 300, 640, 1.6, 20)
            red_x(c, 300, 640, 90, k)
            kchip('GANESH PUJA MEIN NAHI', 540, 400, '#d7263d', k)
    elif name == 'today':
        sky(c, '#ffd2a0', '#fff1dc'); sun(c, 820, 460, 90, '#fff4c8')
        shape(c, rrect(-20, 900, 1100, 1400, 0), '#e8c79a', outline=0, shade=False)
        for i in range(6): c.drawLine(0, 960 + i*70, 1080, 960 + i*70, strokep('#d4b07e', 4))
        tp = wt('today', 'par')
        cam_k = ease((u - tp)/0.6) if u > tp else 0
        c.save(); c.translate(lerp(0, -380, cam_k), 0)
        tulsi_chaura(c, 540, 1230, 0.95, T)
        diya(c, 380, 1230, 0.8, T); diya(c, 700, 1230, 0.8, T)
        # Ganpati side
        glow(c, 1160, 980, 260, '#fff2b0', 140)
        ganesh_seated(c, 1160, 1110, 0.85, T, mood='happy')
        durva(c, 990, 1090, 1.2)
        c.restore()
        if u < tp: kchip('TULSI: HAR AANGAN MEIN', 540, 400, '#2f9a5a', ease(u/0.25))
        else:
            kchip('GANPATI KO DOORVA', 540, 400, '#2f8a3a', ease((u - tp)/0.2))
            tn = wt('today', 'nahi')
            if u > tn: kchip('TULSI NAHI', 540, 520, '#d7263d', ease((u - tn)/0.2))
    elif name == 'cta':
        c.save(); cam(c, 1.2, 540, 900)
        sky(c, '#ffcf7a', '#fff1cc'); rays(c, 540, 820, T, '#ffffff', 40)
        ground(c, 1150, flowers=True, near='#8fc15a', far='#b5d77a')
        person(c, GANESH, 420, 1180, 0.95, T, mood='happy', arms=('down', 'wave'))
        tulsi_chaura(c, 720, 1190, 0.6, T)
        c.restore()
        tint(c, '#1b1030', 120)
        cta_cards(c, u, ease(u/0.35))
