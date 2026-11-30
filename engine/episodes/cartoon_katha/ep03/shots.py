from engine import *
import engine as E

HL = ['KASHI', 'VISHWANATH', 'KOTWAL', 'KAAL', 'BHAIRAV', 'BRAHMA', 'VISHNU', 'SHIV', 'STAMBH', 'ANANT', 'CHHOR', 'JHOOTH',
      'PAANCHVAAN', 'SIR', 'KAPAAL', 'MOCHAN', 'PAAP', 'BRAHMAHATYA', 'KUTTE', 'IJAAZAT', 'DECEMBER', 'JAYANTI', 'DOST', 'BHEJO', 'KAISE?', 'KAUN?']
WIDE = dict(hook=1.1, kotwal=1.0, pillar=1.0, search=1.0, wander=1.0, kashi_enter=1.05, kapal_mochan=1.05, today=1.05)
NUDGE = None
CTA_TITLE = 'KASHI KE KOTWAL'
CTA_BUTTONS = [('BHEJO USS DOST KO', '#e0337a', 820, 'plane'), ('FOLLOW KARO', '#1f6fe5', 990, 'plus')]

BHAIRAV = dict(skin='#3a3f6b', cloth='#c0392b', sash='#f2b731', tiger=True, snake=True, mala=True, tripundra=True, earring=True, flamehair=True, legs='#c0392b')
VISHNU = dict(skin='#5b8be0', cloth='#f6c431', sash='#d7263d', crown=True, hair='#1d1414', earring=True, mala=True)
BRAHMA = dict(skin='#e8b070', cloth='#d24b2a', sash='#f2b731', crown=True, beard=True, earring=True, fivehead=True)

def kchip(text, x, y, col, k=1.0): E.OVER.append(lambda c: chip(c, text, x, y, col, k))

def face_small(c, x, y, r, mood='normal', T=0, talkv=0):
    shape(c, circle(x, y, r), BRAHMA['skin'], outline=5)
    eyes(c, x, y - r*0.05, r*0.38, r*0.2, T, mood, 0, 9)
    mouth(c, x, y + r*0.45, r*0.55, talkv, mood)

def god(c, P, x, y, sc, T, **kw):
    flip = kw.get('flip', False); seated = kw.get('seated', False)
    by = math.sin(T*2.2 + kw.get('seed', 0))*3 if kw.get('bob', True) else 0
    hy = y + (by - (40 if seated else 45) - 105 - 64)*sc
    if P.get('fivehead'):   # side heads drawn behind
        for s in (-1, 1): face_small(c, x + s*95*sc, hy + 5*sc, 50*sc, 'normal', T)
    if P.get('flamehair'):
        for i in range(9):
            a = math.pi*(1.05 + 0.9*i/8); L = 120 + 25*math.sin(T*8 + i)
            p = skia.Path(); bx, byy = x + math.cos(a)*60*sc, hy + math.sin(a)*60*sc
            p.moveTo(bx - 18*sc, byy); p.quadTo(x + math.cos(a)*L*sc*1.2, hy + math.sin(a)*L*sc*1.2, bx + 18*sc, byy)
            c.drawPath(p, fillp(Color=C('#ff7a1a'))); c.drawPath(p, strokep(INK, 4))
    pk = {k: v for k, v in kw.items() if k not in ('top', 'toptalk', 'topmood')}
    h = person(c, P, x, y, sc, T, **pk)
    if P.get('fivehead') and kw.get('top', True):
        face_small(c, x, hy - 120*sc, 46*sc, kw.get('topmood', 'normal'), T, kw.get('toptalk', 0))
    return h

def dog(c, x, y, sc, T, flip=False):
    c.save(); c.translate(x, y); c.scale(-sc if flip else sc, sc)
    c.drawPath(oval(0, 0, 70, 12), fillp(Color=C('#000000', 50)))
    tail = skia.Path(); tail.moveTo(-55, -55); tail.quadTo(-95, -90 + math.sin(T*10)*15, -80, -110)
    c.drawPath(tail, strokep(INK, 16)); c.drawPath(tail, strokep('#2b2b33', 9))
    for s in (-40, -15, 20, 45): capsule(s, -40, s, -4, 16, '#2b2b33', c, 4)
    shape(c, oval(0, -55, 62, 30), '#2b2b33')
    shape(c, oval(55, -95, 34, 30), '#2b2b33')
    shape(c, oval(80, -85, 22, 15), '#3b3b45', outline=4)
    c.drawCircle(98, -88, 6, fillp(Color=C('#111111')))
    for s in (-1, 1): shape(c, poly([(40 + s*10, -118), (35 + s*16, -150), (58 + s*8, -122)]), '#2b2b33', outline=4)
    c.drawCircle(60, -102, 6, fillp(Color=C('#ffffff'))); c.drawCircle(62, -102, 3.5, fillp(Color=C('#111111')))
    c.drawLine(40, -70, 72, -76, strokep('#d7263d', 7))
    c.restore()

def fire_pillar(c, x, T, w=150, a=255, top=-200, bot=2200):
    g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeLinear([skia.Point(x - w*2, 0), skia.Point(x + w*2, 0)],
        [C('#ff7a1a', 0), C('#ffb347', int(a*0.5)), C('#fff6d0', a), C('#ffb347', int(a*0.5)), C('#ff7a1a', 0)], [0, 0.3, 0.5, 0.7, 1]))
    c.drawRect(skia.Rect(x - w*2, top, x + w*2, bot), g)
    for i in range(18):
        yy = ((i*130 - T*400) % 2400) - 200
        sparkle(c, x + math.sin(i*1.7 + T)*w*0.8, yy, 10 + 6*math.sin(i), '#fff6c4', a)

def cosmos(c, T):
    sky(c, '#0b0f2e', '#2a1d55'); stars(c, T, 120)

def kapal(c, x, y, r, T, glow=1.0):
    g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), r*2.6, [C('#ffd98a', int(170*glow)), C('#ffd98a', 0)]))
    c.drawCircle(x, y, r*2.6, g)
    shape(c, oval(x, y, r, r*1.05), '#f3ead2', outline=5)
    for s in (-1, 1): c.drawPath(oval(x + s*r*0.38, y - r*0.05, r*0.22, r*0.26), fillp(Color=C('#5a4a3a')))
    c.drawPath(poly([(x - r*0.1, y + r*0.3), (x, y + r*0.15), (x + r*0.1, y + r*0.3)]), fillp(Color=C('#5a4a3a')))
    for i in range(4): c.drawLine(x - r*0.3 + i*r*0.2, y + r*0.62, x - r*0.3 + i*r*0.2, y + r*0.8, strokep('#5a4a3a', 4))

def shadow_ghost(c, x, y, s, T, a=200):
    c.save(); c.translate(x, y + math.sin(T*3)*12); c.scale(s, s)
    p = skia.Path(); p.moveTo(-70, 0); p.cubicTo(-80, -200, 80, -200, 70, 0)
    for i in range(4): p.quadTo(52 - i*35, 30 + 10*math.sin(T*6 + i), 35 - i*35, 0)
    p.close()
    c.drawPath(p, fillp(Color=C('#2a1840', a))); c.drawPath(p, strokep('#7a4aa8', 4, a))
    for s2 in (-1, 1): c.drawPath(oval(s2*25, -100, 12, 16), fillp(Color=C('#ff4d6d', a)))
    c.restore()

def ghats(c, T, mood='dawn'):
    if mood == 'dawn': sky(c, '#ffb38a', '#ffe8c8'); sun(c, 760, 560, 110, '#fff1c8')
    elif mood == 'night': sky(c, '#1b1640', '#5a3a7a')
    else: sky(c, '#ffcf7a', '#fff1cc'); sun(c, 540, 600, 140, '#fff6d8')
    c.save(); c.translate(0, 190)
    for i, (x, w, h, col) in enumerate([(80, 170, 330, '#e9c79a'), (260, 150, 420, '#f1d6ab'), (420, 200, 520, '#e7bf8c'), (640, 170, 380, '#f1d6ab'), (820, 160, 460, '#e9c79a'), (990, 150, 340, '#e7bf8c')]):
        base = 900
        shape(c, rrect(x - w/2, base - h, x + w/2, base, 4), col, outline=5, sdx=-8, sdy=0)
        if i in (2, 4):
            sh = skia.Path(); sh.moveTo(x - w*0.35, base - h); sh.cubicTo(x - w*0.3, base - h - 150, x, base - h - 210, x, base - h - 220); sh.cubicTo(x, base - h - 210, x + w*0.3, base - h - 150, x + w*0.35, base - h); sh.close()
            shape(c, sh, '#f5e3c0', outline=5)
            c.drawLine(x, base - h - 220, x, base - h - 290, strokep(INK, 4))
            c.drawPath(poly([(x, base - h - 290), (x + 50, base - h - 278), (x, base - h - 262)]), fillp(Color=C('#f28c28')))
        for k in range(3):
            c.drawRect(skia.Rect(x - w/2 + 20 + k*(w - 40)/3, base - h + 40, x - w/2 + 20 + k*(w - 40)/3 + 22, base - h + 80), fillp(Color=C('#7a4a2a')))
    for i in range(6):
        y = 900 + i*28; c.drawRect(skia.Rect(-100, y, 1180, y + 28), fillp(Color=C('#d9c2a0' if i % 2 else '#cdb58f'))); c.drawLine(-100, y, 1180, y, strokep('#a8916c', 3))
    river = skia.Paint(); river.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 1068), skia.Point(0, 1900)], [C('#5fa3c8'), C('#2f6f99')]))
    c.drawRect(skia.Rect(-100, 1068, 1180, 2600), river)
    for i in range(10):
        x = (i*140 + T*30) % 1300 - 100; c.drawLine(x, 1120 + i*40, x + 60, 1120 + i*40, strokep('#bfe3f5', 4, 160))
    for i in range(5):
        x = 120 + i*210 + math.sin(T + i)*10; y = 1110 + (i % 2)*40
        c.drawCircle(x, y, 9, fillp(Color=C('#ffb347'))); g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), 40, [C('#ffd98a', 160), C('#ffd98a', 0)])); c.drawCircle(x, y, 40, g)
    c.restore()

# ---------------- shots ----------------
def shot(c, name, u, d, T, l):
    ws = l['words']; t0 = l['start']
    def at(prefix):
        m = [t for t, w in ws if w.lower().startswith(prefix.lower())]
        return (m[0] - t0) if m else 0
    if name == 'hook':
        ghats(c, T, 'dawn')
        c.save(); cam(c, lerp(1.0, 1.08, u/d), 540, 1000)
        for i in range(8):
            god(c, dict(skin='#d99a6c', cloth=['#d7263d', '#f28c28', '#2e8b6e', '#f6c431'][i % 4]), 150 + i*110, 1010 + (i % 2)*20, 0.34, T + i*0.7, arms=('fold', 'fold'), seed=i)
        c.restore()
        kchip('KASHI', 540, 400, '#9b2335')
    elif name in ('kotwal', 'reveal'):
        ghats(c, T, 'night')
        k = ease(u/1.2) if name == 'kotwal' else 1
        c.save(); cam(c, lerp(1.0, 1.06, u/d), 540, 1150)
        if name == 'kotwal':
            c.saveLayer(); god(c, BHAIRAV, 540, 1300, 1.5, T, arms=('down', 'down'), mood='determined');
            c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=C('#0b0820', int(255*(1 - k*0.35))), BlendMode=skia.BlendMode.kSrcATop)); c.restore()
        else:
            rays(c, 540, 820, T, '#ffb347', 40)
            god(c, BHAIRAV, 560, 1300, 1.5, T, arms=('down', 'hold'), mood='determined')
            trishul(c, 760, 1290, 1.0)
            dog(c, 300, 1310, 1.0, T)
            if u > at('Par'): qmark(c, 540, 470, 3.0*ease((u - at('Par'))/0.18), skia.Font(LILITA, 110))
            else: kchip('KAAL BHAIRAV', 540, 420, '#c0392b', ease(u/0.2))
        c.restore()
    elif name == 'debate':
        cosmos(c, T)
        c.save(); cam(c, lerp(1.0, 1.05, u/d), 540, 1150)
        god(c, BRAHMA, 290, 1320, 1.25, T, arms=('down', 'point'), mood='determined', seed=1)
        god(c, VISHNU, 800, 1320, 1.25, T, arms=('point', 'down'), mood='determined', flip=True, seed=2)
        c.restore()
        if u > at('sabse'): qmark(c, 540, 520, 2.6*ease((u - at('sabse'))/0.18), skia.Font(LILITA, 110))
        kchip('BRAHMA', 300, 640, '#d24b2a'); kchip('VISHNU', 790, 640, '#3a5bb8')
    elif name in ('pillar', 'bet'):
        cosmos(c, T)
        k = ease((u - (at('aag') if name == 'pillar' else -1))/0.8) if name == 'pillar' else 1
        fire_pillar(c, 540, T, w=120, a=int(255*k))
        god(c, BRAHMA, 230, 1300, 1.05, T, arms=('down', 'down'), mood='shock' if name == 'pillar' else 'determined', seed=1)
        god(c, VISHNU, 850, 1300, 1.05, T, arms=('down', 'down'), mood='shock' if name == 'pillar' else 'determined', flip=True, seed=2)
        if name == 'bet': kchip('CHHOR DHOONDHO = JEET', 540, 420, '#3a2418')
        else: kchip('ANANT STAMBH', 540, 420, '#f28c28', k)
    elif name == 'search':
        cosmos(c, T)
        fire_pillar(c, 540, T, w=120)
        k = u / d
        # Brahma flies up on a swan-ish cloud, Vishnu dives down (boar form simplified as glowing orb trail)
        by = lerp(900, 380, k); vy = lerp(1100, 1500, k)
        cloud(c, 300, by + 60, 0.8)
        god(c, BRAHMA, 300, by + 40, 0.55, T, arms=('up', 'up'), mood='determined', bob=False, seed=1)
        god(c, VISHNU, 790, vy, 0.55, T, arms=('down', 'down'), mood='determined', bob=False, flip=True, seed=2)
        for i in range(5): c.drawLine(300, by + 120 + i*30, 300, by + 150 + i*30, strokep('#ffffff', 5, 160 - i*30))
        kchip('YUGON TAK...', 540, 400, '#3a2418')
    elif name in ('vishnu_talk', 'brahma_talk'):
        cosmos(c, T); fire_pillar(c, 900 if name == 'vishnu_talk' else 180, T, w=90, a=180)
        c.save(); cam(c, lerp(1.0, 1.06, u/d), 540, 1150)
        if name == 'vishnu_talk':
            god(c, VISHNU, 500, 1330, 1.5, T, talk=talk('VISHNU', T), arms=('fold', 'fold'), mood='happy', seed=2)
        else:
            god(c, BRAHMA, 580, 1330, 1.45, T, talk=0, arms=('down', 'up'), mood='happy', seed=1, toptalk=talk('BRAHMA', T), topmood='happy')
        c.restore()
    elif name == 'shiva_appear':
        cosmos(c, T)
        k = ease((u - at('stambh'))/0.8)
        fire_pillar(c, 540, T, w=140)
        if u > at('stambh'):
            c.save(); c.translate(540, 900); c.scale(k, k); c.translate(-540, -900)
            god(c, SHIVA, 540, 1050, 1.0, T, arms=('bless', 'down'), mood='determined', bob=False)
            c.restore()
        god(c, BRAHMA, 200, 1300, 0.75, T, arms=('down', 'down'), mood='shock', seed=1)
        god(c, VISHNU, 880, 1300, 0.75, T, arms=('fold', 'fold'), mood='happy', flip=True, seed=2)
        if u < at('Aur') + 0.3: kchip('JHOOTH!', 540, 420, '#c0392b', ease(u/0.2))
    elif name == 'birth':
        cosmos(c, T)
        kb = at('janme'); k = ease((u - kb)/0.6)
        if u < kb:
            c.save(); cam(c, 1.1, 540, 1150)
            god(c, BRAHMA, 540, 1330, 1.35, T, arms=('down', 'down'), mood='determined', seed=1, toptalk=0.4*abs(math.sin(T*9)), topmood='determined')
            c.restore()
            kchip('AHANKAAR', 540, 420, '#d24b2a')
        else:
            rays(c, 540, 880, T, '#ff7a1a', int(70*k))
            g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeRadial(skia.Point(540, 900), 600, [C('#ff7a1a', int(150*k)), C('#ff7a1a', 0)])); c.drawCircle(540, 900, 600, g)
            c.save(); c.translate(540, 1200); c.scale(0.6 + 0.4*k, 0.6 + 0.4*k); c.translate(-540, -1200)
            god(c, BHAIRAV, 540, 1330, 1.5, T, arms=('up', 'down'), mood='determined')
            c.restore()
            kchip('KAAL BHAIRAV', 540, 420, '#c0392b', k)
    elif name == 'strike':
        cosmos(c, T)
        ks = at('vaar') + 0.2
        god(c, BHAIRAV, 300, 1300, 1.1, T, arms=('down', 'up'), mood='determined')
        god(c, BRAHMA, 780, 1300, 1.05, T, arms=('down', 'down'), mood='shock', flip=True, seed=1, top=u < ks)
        if abs(u - ks) < 0.25: c.drawRect(skia.Rect(0, 0, W, H), fillp(Color=C('#ffffff', int(230*(1 - abs(u - ks)/0.25)))))
        if u > ks:
            k = ease((u - ks)/0.8); kapal(c, lerp(780, 560, k), lerp(760, 640, k) - math.sin(k*math.pi)*120, 50, T)
        if u < ks:
            p = skia.Path(); p.moveTo(380, 700); p.lineTo(720, 760); c.drawPath(p, strokep('#fff6c4', 10, int(200*abs(math.sin(T*8)))))
    elif name == 'stuck':
        cosmos(c, T)
        c.save(); cam(c, lerp(1.0, 1.06, u/d), 540, 1150)
        h = god(c, BHAIRAV, 520, 1330, 1.45, T, arms=('down', 'out'), mood='sad')
        kapal(c, h['R'][0], h['R'][1] - 30, 48, T)
        c.restore()
        if u > at('peeche'):
            k = ease((u - at('peeche'))/0.6); shadow_ghost(c, 850, 1200, 1.2*k, T)
            kchip('BRAHMAHATYA KA PAAP', 540, 420, '#2a1840', k)
    elif name == 'wander':
        sky(c, '#e7a07a', '#ffe0c0')
        for x, s in [(-20, 1.6), (180, 1.3), (900, 1.5), (1080, 1.7)]: pine(c, x, 900, s, '#5a7a4a')
        ground(c, 880, near='#b9a46a', far='#d7c48a', flowers=False)
        k = (u % 2.2)/2.2; x = lerp(150, 700, u/d)
        h = god(c, BHAIRAV, x, 1250, 0.9, T*2, arms=('down', 'out'), mood='sad', bob=True)
        kapal(c, h['R'][0], h['R'][1] - 20, 30, T)
        dog(c, x - 170, 1260, 0.7, T*2)
        shadow_ghost(c, x + 300, 1200, 0.9, T)
        n = min(4, int(u/d*5) + 1); kchip('TEERTH %d...' % n, 540, 400, '#7a4a2a')
    elif name == 'kashi_enter':
        ghats(c, T, 'dawn')
        kd = at('kapaal'); k = ease((u - kd)/0.8)
        h = god(c, BHAIRAV, 540, 1250, 1.1, T, arms=('down', 'out' if u < kd else 'bless'), mood='normal' if u < kd else 'happy')
        if u < kd: kapal(c, h['R'][0], h['R'][1] - 25, 38, T); shadow_ghost(c, 900, 1150, 1.0, T, a=int(200*(1 - ease(u/d))))
        else: kapal(c, h['R'][0] + 60*k, lerp(h['R'][1] - 25, 1230, k), 38, T, glow=1 - k*0.5)
        kchip('KASHI', 540, 400, '#9b2335')
    elif name == 'kapal_mochan':
        ghats(c, T, 'gold')
        kapal(c, 540, 1030, 60, T, glow=0.6)
        for i in range(8): sparkle(c, 540 + math.cos(T + i)*200, 980 + math.sin(T*1.2 + i)*120, 12, '#fff6c4')
        if u > at('Kapaal'): kchip('KAPAAL MOCHAN TEERTH', 540, 420, '#f28c28', ease((u - at('Kapaal'))/0.2))
    elif name == 'shiva_order':
        ghats(c, T, 'gold'); rays(c, 540, 700, T, '#ffffff', 40)
        c.save(); cam(c, lerp(1.0, 1.05, u/d), 540, 1150)
        god(c, SHIVA, 330, 1300, 1.2, T, talk=talk('SHIVA', T), arms=('bless', 'down'), mood='happy', seed=1)
        god(c, BHAIRAV, 760, 1300, 1.2, T, arms=('fold', 'fold'), mood='happy', flip=True)
        c.restore()
        if u > at('Kotwal'): kchip('KOTWAL OF KASHI', 540, 420, '#c0392b', ease((u - at('Kotwal'))/0.2))
    elif name == 'today':
        ghats(c, T, 'dawn')
        kd = at('Aur')
        if u < kd:
            god(c, BHAIRAV, 540, 1250, 1.05, T, arms=('bless', 'down'), mood='happy')
            for i in range(4): god(c, dict(skin='#d99a6c', cloth=['#d7263d', '#f28c28', '#2e8b6e', '#f6c431'][i]), 180 + i*240 if i < 2 else 660 + (i - 2)*240, 1250, 0.45, T + i, arms=('fold', 'fold'), mood='happy', seed=i)
            kchip('PEHLE BHAIRAV BABA', 540, 420, '#c0392b')
        else:
            c.save(); cam(c, 1.15, 540, 1150)
            dog(c, 420, 1240, 1.4, T)
            shape(c, oval(700, 1230, 70, 22), '#c0c4cc', outline=5)
            for i in range(5): c.drawCircle(670 + i*15, 1215, 10, fillp(Color=C('#f2d39a')))
            c.restore()
            kchip('KUTTE KO KHAANA = SHUBH', 540, 420, '#2e8b6e')
    elif name == 'jayanti':
        ghats(c, T, 'night')
        for i in range(20): c.drawCircle(60 + i*50, 1100 + (i % 3)*20, 8, fillp(Color=C('#ffb347')))
        god(c, BHAIRAV, 540, 1250, 1.1, T, arms=('bless', 'hold'), mood='happy')
        dog(c, 260, 1260, 0.9, T)
        kchip('1 DECEMBER: KAAL BHAIRAV JAYANTI', 540, 420, '#c0392b', ease(u/0.2))
    elif name == 'cta':
        c.save(); cam(c, 1.0, 540, 900); ghats(c, T, 'night'); god(c, BHAIRAV, 540, 1250, 1.0, T, arms=('bless', 'hold'), mood='happy'); dog(c, 300, 1260, 0.8, T); c.restore()
        tint(c, '#1b1030', 120)
        cta_cards(c, u, ease(u/0.35))
