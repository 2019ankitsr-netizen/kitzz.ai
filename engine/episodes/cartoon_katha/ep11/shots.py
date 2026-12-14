from engine import *
import engine as E, importlib.util, os
_sp = importlib.util.spec_from_file_location('ep03shots', os.path.join(E.HERE, 'ep03', 'shots.py'))
P3 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(P3)
god, ghats, cosmos, VISHNU = P3.god, P3.ghats, P3.cosmos, P3.VISHNU

HL = ['KASHI', 'PRALAY', 'TRISHUL', 'MAHADEV', 'SHIV', 'NAGRI', 'VISHNU', 'MANI', 'MANIKARNIKA', 'JAL', 'SURAKSHIT', 'AVIMUKT',
      'TAARAK', 'MANTRA', 'MOKSH', 'DOST', 'BHEJO', 'BANARAS', 'KYUN?', 'NOK', 'ROSHNI', 'DWAAR', 'DARWAAZA', 'FOLLOW']
WIDE = dict()
NUDGE = None
CTA_TITLE = 'KASHI: SHIV KI NAGRI'
CTA_BUTTONS = [('BHEJO BANARAS WALE DOST KO', '#e0337a', 820, 'plane'), ('FOLLOW KARO', '#1f6fe5', 990, 'plus')]

def kchip(text, x, y, col, k=1.0): E.OVER.append(lambda c: chip(c, text, x, y, col, k))

def glow(c, x, y, r, col, a):
    g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), r, [C(col, int(a)), C(col, 0)]))
    c.drawCircle(x, y, r, g)

def kashi_city(c, x, y, s, T, gl=1.0):
    """original cartoon temple-city sitting on a rock disc; (x, y) = bottom tip of the disc"""
    if gl > 0: glow(c, x, y - 170*s, 420*s, '#ffd98a', 170*gl)
    c.save(); c.translate(x, y); c.scale(s, s)
    rock = skia.Path(); rock.moveTo(-230, -110); rock.quadTo(-120, 10, 0, 0); rock.quadTo(120, 10, 230, -110); rock.close()
    shape(c, rock, '#9a7652', outline=5)
    shape(c, oval(0, -110, 232, 34), '#c9a77a', outline=5)
    bl = [(-170, 50, 120, '#e9c79a'), (-95, 60, 170, '#f1d6ab'), (95, 60, 150, '#f1d6ab'), (170, 50, 110, '#e7bf8c')]
    for bx, w, h, col in bl:
        shape(c, rrect(bx - w/2, -110 - h, bx + w/2, -104, 4), col, outline=4, sdx=-6, sdy=0)
        c.drawRect(skia.Rect(bx - 10, -110 - h + 30, bx + 10, -110 - h + 60), fillp(Color=C('#7a4a2a')))
    for bx, h, w in [(-40, 230, 90), (45, 290, 110)]:
        base = -110
        shape(c, rrect(bx - w/2, base - 90, bx + w/2, base - 4, 4), '#f1d6ab', outline=4, sdx=-6, sdy=0)
        sh = skia.Path(); sh.moveTo(bx - w*0.45, base - 90); sh.cubicTo(bx - w*0.4, base - h + 40, bx, base - h, bx, base - h)
        sh.cubicTo(bx, base - h, bx + w*0.4, base - h + 40, bx + w*0.45, base - 90); sh.close()
        shape(c, sh, '#f6c431' if bx > 0 else '#f5e3c0', outline=4)
        c.drawLine(bx, base - h, bx, base - h - 60, strokep(INK, 4))
        fl = poly([(bx, base - h - 60), (bx + 44 + 6*math.sin(T*6), base - h - 50), (bx, base - h - 36)])
        c.drawPath(fl, fillp(Color=C('#f28c28'))); c.drawPath(fl, strokep(INK, 3))
    for i in range(7):
        dx = -180 + i*60; c.drawCircle(dx, -100, 6, fillp(Color=C('#ffb347')))
    c.restore()

def water(c, level, T, top='#2f5f8a', bot='#14304d', a=255):
    p = skia.Path(); p.moveTo(-100, 2600); p.lineTo(-100, level)
    for i in range(0, 25):
        x = -100 + i*55
        p.quadTo(x + 27, level - 18 - 10*math.sin(T*3 + i), x + 55, level + 4*math.sin(T*2 + i))
    p.lineTo(1180, 2600); p.close()
    g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeLinear([skia.Point(0, level), skia.Point(0, level + 900)], [C(top, a), C(bot, a)]))
    c.drawPath(p, g); c.drawPath(p, strokep('#bfe3f5', 5, int(a*0.7)))
    for i in range(12):
        x = (i*120 + T*60*(1 if i % 2 else -1)) % 1300 - 100; y = level + 70 + i*55
        c.drawLine(x, y, x + 70, y, strokep('#bfe3f5', 4, int(a*0.5)))

def storm(c, T, flash=True):
    sky(c, '#121a3a', '#3e3566')
    for i, (x, y, s) in enumerate([(150, 330, 1.4), (820, 300, 1.6), (500, 420, 1.2), (980, 480, 1.1)]):
        cloud(c, x + math.sin(T*0.6 + i)*30, y, s, 120)
    if flash and (T % 2.7) < 0.12:
        tint(c, '#ffffff', 110)
        b = skia.Path(); b.moveTo(760, 280); b.lineTo(700, 420); b.lineTo(750, 420); b.lineTo(680, 600)
        c.drawPath(b, strokep('#fff6c4', 8))

def big_trishul(c, x, base, sc):
    trishul(c, x, base, sc)
    return base - 410*sc + 18*sc    # top of middle prong

def soul(c, x, y, r, T, a=255):
    glow(c, x, y, r*3.2, '#fff2b0', 150*a/255)
    c.drawCircle(x, y, r*(1 + 0.06*math.sin(T*5)), fillp(Color=C('#fffbe6', a)))
    for i in range(6): sparkle(c, x + math.cos(T*1.5 + i)*r*2, y + math.sin(T*1.5 + i)*r*2, 10, '#fff6c4', a)

def lamp(c, x, y, s, T):
    c.save(); c.translate(x, y); c.rotate(math.sin(T*2.2)*12); c.scale(s, s)
    c.drawLine(0, 0, 0, 70, strokep(INK, 12)); c.drawLine(0, 0, 0, 70, strokep('#d9a441', 6))
    shape(c, oval(0, 0, 60, 16), '#e8b13a', outline=4)
    for i in range(5):
        fx = -44 + i*22; fy = -14 - 6*math.sin(T*9 + i)
        glow(c, fx, fy - 10, 40, '#ffb347', 120)
        p = skia.Path(); p.moveTo(fx - 9, -8); p.quadTo(fx, fy - 40, fx + 9, -8); p.close()
        c.drawPath(p, fillp(Color=C('#ffcf4a'))); c.drawPath(p, strokep('#f2701d', 3))
    c.restore()

PRIEST = dict(skin='#d99a6c', cloth='#f28c28', sash='#f6f1e1', shikha=True)
DEVOTEE = lambda i: dict(skin='#d99a6c', cloth=['#d7263d', '#f28c28', '#2e8b6e', '#f6c431'][i % 4])

def shot(c, name, u, d, T, l):
    ws = l['words']; t0 = l['start']
    def at(prefix):
        m = [t for t, w in ws if w.lower().startswith(prefix.lower())]
        return (m[0] - t0) if m else 0
    if name == 'hook':
        storm(c, T)
        lv = lerp(1350, 1020, ease(u/2.0))
        mountain(c, 150, 1300, 500, 420, '#5a5f8a', '#43476e', snow=False); mountain(c, 930, 1300, 520, 460, '#5a5f8a', '#43476e', snow=False)
        kashi_city(c, 540, 820 + math.sin(T*1.5)*8, 1.15, T, gl=1.0)
        water(c, lv, T)
        kchip('PRALAY', 540, 400, '#14304d', ease(u/0.15))
        if u > at('Kyun'): qmark(c, 870, 600, 2.4*ease((u - at('Kyun'))/0.18), skia.Font(LILITA, 110))
    elif name == 'twist':
        ghats(c, T, 'dawn')
        for i, x in enumerate((200, 540, 880)):
            god(c, DEVOTEE(i), x, 1200, 0.78, T + i*0.7, arms=('fold', 'fold'), mood='happy', seed=i)
        if u < at('katha'): kchip('KASHI', 540, 400, '#9b2335', ease(u/0.15))
        else: kchip('DHARTI PAR NAHI?', 540, 400, '#3a2418', ease((u - at('katha'))/0.2))
    elif name == 'trishul_reveal':
        storm(c, T, flash=False); rays(c, 540, 620, T, '#ffd98a', 40)
        k = ease(u/1.2)
        top = big_trishul(c, 540, lerp(2400, 1560, k), 2.2)
        kashi_city(c, 540, top, 0.85, T)
        water(c, 1180, T)
        if u > at('trishul'): kchip('TRISHUL KI NOK PAR', 540, 400, '#c0392b', ease((u - at('trishul'))/0.2))
    elif name == 'create':
        cosmos(c, T)
        rays(c, 540, 640, T, '#fff2b0', 35)
        glow(c, 540, 700, 420, '#9fd3ff', 110)
        god(c, SHIVA, 540, 900, 1.05, T, arms=('bless', 'bless'), mood='happy', seated=True)
        kt = at('tej'); k = ease((u - kt)/1.2)
        if u > kt:
            for i in range(5):
                c.drawLine(540, 800, 360 + i*90, 1040, strokep('#fff2b0', 6, int(160*k)))
            kashi_city(c, 540, 1110, 0.95*k + 0.01, T, gl=k)
        kchip('SHIV PURAAN', 540, 360, '#3a5bb8', ease(u/0.2))
    elif name == 'city_light':
        sky(c, '#ffcf7a', '#fff1cc'); rays(c, 540, 820, T, '#ffffff', 45)
        c.save(); cam(c, lerp(1.0, 1.08, u/d), 540, 900)
        kashi_city(c, 540, 1120, 1.7, T, gl=1.2)
        c.restore()
        if u < at('Kashi'): kchip('5 KOS KI NAGRI', 540, 400, '#7a4a2a', ease(u/0.2))
        else: kchip('KASHI = ROSHNI KA SHEHAR', 540, 400, '#f28c28', ease((u - at('Kashi'))/0.2))
    elif name == 'vishnu_tapas':
        sky(c, '#ffd9a0', '#fff1cc'); rays(c, 540, 760, T, '#ffffff', 35)
        for x, y, s in [(170, 1180, 1.3), (900, 1150, 1.2), (540, 1230, 1.6)]: cloud(c, x, y, s)
        glow(c, 540, 820, 330, '#9fd3ff', 90)
        god(c, VISHNU, 540, 1140, 1.25, T, arms=('fold', 'fold'), mood='happy', seated=True, bob=False)
        km = at('mani')
        ex, ey = 540 + 72*1.25, 1140 - 209*1.25 + 34*1.25
        if u > km:
            k = ease((u - km)/0.9); gy = lerp(ey + 20, 1150, k)
            glow(c, ex + 40*k, gy, 70, '#7fe3ff', 200)
            shape(c, poly([(ex + 40*k, gy - 22), (ex + 40*k + 16, gy), (ex + 40*k, gy + 22), (ex + 40*k - 16, gy)]), '#4fd1ff', outline=4)
            kchip('EK MANI GIRI', 540, 400, '#1f6fe5', ease((u - km)/0.2))
        else: kchip('VISHNU KI TAPASYA', 540, 400, '#3a5bb8', ease(u/0.2))
    elif name == 'manikarnika_name':
        ghats(c, T, 'gold')
        glow(c, 540, 1010, 260, '#7fe3ff', 170)
        shape(c, oval(540, 1060, 170, 40), '#5fa3c8', outline=5)
        shape(c, poly([(540, 980), (562, 1010), (540, 1040), (518, 1010)]), '#4fd1ff', outline=4)
        for i in range(8): sparkle(c, 540 + math.cos(T + i)*190, 1000 + math.sin(T*1.2 + i)*90, 12, '#ffffff')
        if u > at('Manikarnika') - 0.1: kchip('MANIKARNIKA', 540, 420, '#f28c28', ease((u - at('Manikarnika') + 0.1)/0.2))
        else: kchip('KAAN KI MANI', 540, 420, '#1f6fe5', ease(u/0.2))
    elif name == 'flood':
        storm(c, T)
        lv = lerp(1500, 980, ease(u/d))
        for x, w, h in [(120, 520, 560), (560, 600, 700), (960, 520, 520)]: mountain(c, x, 1500, w, h, '#6a6f9a', '#4b4f78')
        for x in (60, 260, 880, 1020): pine(c, x, 1500, 1.4, '#3a5a4a')
        water(c, lv, T)
        if u < at('pralay'): kchip("BRAHMA KA 1 DIN KHATAM", 540, 400, '#3a2418', ease(u/0.2))
        else: kchip('PRALAY', 540, 400, '#14304d', ease((u - at('pralay'))/0.2))
    elif name == 'lift':
        storm(c, T, flash=False)
        glow(c, 540, 700, 520, '#9fd3ff', 90)
        c.saveLayer(skia.Rect(0, 0, W, H), skia.Paint(Alphaf=0.55))
        god(c, SHIVA, 300, 1020, 1.35, T, arms=('down', 'out'), mood='determined', bob=False)
        c.restore()
        k = ease((u - at('trishul'))/1.4) if u > at('trishul') else 0
        top = big_trishul(c, 700, lerp(1900, 1480, k), 2.0)
        kashi_city(c, 700, top, 0.75, T)
        water(c, 1000, T)
        kchip('UTHA LIYA!', 540, 400, '#c0392b', k)
    elif name == 'safe':
        storm(c, T)
        top = big_trishul(c, 540, 1480, 2.0)
        kashi_city(c, 540, top + math.sin(T*1.5)*6, 0.8, T, gl=1.2)
        water(c, 900 + 30*math.sin(T*1.3), T)
        for i in range(6): c.drawCircle((i*190 + T*80) % 1200, 880 + 40*math.sin(T*3 + i), 14, fillp(Color=C('#bfe3f5', 200)))
        if u > at('surakshit') - 0.1: kchip('SURAKSHIT', 540, 400, '#2e8b6e', ease((u - at('surakshit') + 0.1)/0.2))
        else: kchip('SAB DOOB GAYA...', 540, 400, '#14304d', ease(u/0.2))
    elif name == 'place_back':
        sky(c, '#ffb38a', '#ffe8c8'); sun(c, 800, 520, 100, '#fff1c8')
        k = ease(u/d)
        ground(c, 1100, near='#6fb046', far='#9cc95a')
        top = big_trishul(c, 540, lerp(1480, 1820, k), 2.0)
        kashi_city(c, 540, lerp(top, 1130, k), lerp(0.8, 1.1, k), T)
        water(c, lerp(900, 1500, k), T, top='#5fa3c8', bot='#2f6f99')
        kchip('NAYI SRISHTI', 540, 400, '#2e8b6e', ease(u/0.2))
    elif name == 'shiva_vow':
        ghats(c, T, 'gold'); rays(c, 540, 700, T, '#ffffff', 40)
        c.save(); cam(c, lerp(1.0, 1.05, u/d), 540, 1150)
        god(c, SHIVA, 540, 1310, 1.55, T, talk=talk('SHIVA', T), arms=('bless', 'down'), mood='happy')
        trishul(c, 790, 1300, 1.1)
        c.restore()
    elif name == 'avimukt':
        ghats(c, T, 'dawn')
        god(c, SHIVA, 330, 1260, 1.1, T, arms=('bless', 'down'), mood='happy')
        kashi_city(c, 790, 1080, 0.75, T, gl=0.8)
        if u < at('jise'): kchip('AVIMUKT', 540, 400, '#9b2335', ease(u/0.2))
        else: kchip('JISE SHIV KABHI NAHI CHHODTE', 540, 400, '#c0392b', ease((u - at('jise'))/0.2))
    elif name in ('taarak', 'moksha'):
        ghats(c, T, 'night')
        for i in range(14): c.drawCircle(60 + i*75, 1290 + (i % 3)*18, 7, fillp(Color=C('#ffb347')))
        if name == 'taarak':
            god(c, SHIVA, 380, 1250, 1.1, T, arms=('out', 'bless'), mood='happy')
            sx, sy = 720, 860 + math.sin(T*1.4)*10
            soul(c, sx, sy, 34, T)
            ks = at('kaan')
            if u > ks:
                for i in range(3):
                    r = 40 + ((u - ks)*120 + i*45) % 140
                    c.drawArc(skia.Rect(470 - r, 1000 - r, 470 + r, 1000 + r), -60, 50, False, strokep('#fff2b0', 6, 200))
                kchip('TAARAK MANTRA', 540, 400, '#f28c28', ease((u - ks)/0.2))
            else: kchip('MANIKARNIKA', 540, 400, '#3a2418', ease(u/0.2))
        else:
            k = ease(u/d)
            door = rrect(420, 320, 660, 640, 120)
            glow(c, 540, 480, 360, '#fff2b0', 200*k)
            c.drawPath(door, fillp(Color=C('#fff6d8', int(230*k)))); c.drawPath(door, strokep('#f2b731', 8, int(255*k)))
            soul(c, 540, lerp(1000, 520, k), 30, T)
            if u > at('moksh') - 0.1: kchip('MOKSH KA DWAAR', 540, 760, '#9b2335', ease((u - at('moksh') + 0.1)/0.2))
    elif name == 'aarti':
        ghats(c, T, 'night')
        glow(c, 540, 560, 400, '#9fd3ff', 60)
        for i, x in enumerate((230, 540, 850)):
            h = god(c, PRIEST, x, 1190, 0.85, T + i*0.5, arms=('down', 'up'), mood='happy', seed=i)
            lamp(c, h['R'][0], h['R'][1] - 30, 0.9, T + i*0.4)
        for i in range(10):
            x = (i*120 + T*25) % 1200 - 60; c.drawCircle(x, 1320 + (i % 3)*30, 8, fillp(Color=C('#ffb347')))
        if u > at('Har') - 0.1 and u < at('lagta'): kchip('HAR HAR MAHADEV', 540, 400, '#c0392b', ease((u - at('Har') + 0.1)/0.2))
        elif u >= at('lagta'): kchip('SHIV YAHIN HAIN', 540, 400, '#3a5bb8', ease((u - at('lagta'))/0.2))
        else: kchip('GANGA AARTI', 540, 400, '#f28c28', ease(u/0.2))
    elif name == 'cta':
        ghats(c, T, 'night'); kashi_city(c, 540, 1200, 0.9, T, gl=0.8)
        tint(c, '#1b1030', 120)
        cta_cards(c, u, ease(u/0.35))
