from engine import *
import engine as E

HL = ['GANESH', 'KARTIKEYA', 'NARAD', 'SHIV', 'KAILASH', 'PHAL', 'DUNIYA', 'RACE', 'CHOOHA', 'TEEN', 'JEET', 'PART', 'FOLLOW',
      'MUMMY-PAPA', 'MATA-PITA', 'GYAAN', 'MOR', 'ZOOM', 'KAISE', 'KAHAN', 'SUNEHRA', 'NARAYAN', 'MAA', 'PITAJI', 'BHEJO', 'POOJNE', 'NARAAZ', '2']
WIDE = dict(hook=1.3, narad_arrive=1.3, family=1.3, circle=1.32, return_=1.3, moral=1.3, mouse=1.2, leave=1.25)
WIDE['return'] = 1.3
NUDGE = None
CTA_TITLE = 'PART 2 AA RAHA HAI'
CTA_BUTTONS = [('FOLLOW KARO', '#1f6fe5', 820, 'plus'), ('BHEJO USSE', '#e0337a', 990, 'plane')]

# ------------------------------------------------------------------ shots
def shot(c, name, u, d, T, l):
    if name == 'hook':
        z = lerp(1.0, 1.12, u/d)
        kailash_bg(c, T, 'sunset', z)
        c.save(); cam(c, z)
        person(c, GANESH, 470, 1120, 1.1, T, seated=True, arms=('fold', 'fold'), mood='happy')
        c.restore()
        for (t0, t1, x0, x1, y0, y1, s, fl) in [(0.15, 1.5, -300, 1400, 520, 470, 0.75, False), (2.3, 3.7, 1400, -300, 640, 600, 0.5, True)]:
            if t0 <= u <= t1:
                k = (u - t0) / (t1 - t0); x = lerp(x0, x1, k); y = lerp(y0, y1, k) + math.sin(k*9)*12
                speedlines(c, x - (200 if not fl else -200)*s, y - 100*s, math.pi if not fl else 0, L=300)
                kartik_on_peacock(c, x, y, s, T, flip=fl)
    elif name == 'hook2':
        kailash_bg(c, T, 'sunset', 1.25)
        c.save(); cam(c, lerp(1.0, 1.06, u/d))
        h = person(c, GANESH, 540, 1330, 1.75, T, arms=('down', 'hold'), mood='happy' if u < 1.0 else 'normal', look=0.6)
        fruit(c, h['R'][0], h['R'][1] - 30, 46, T)
        c.restore()
        if u > d - 0.9:
            k = ease((u - (d - 0.9)) / 0.18); qmark(c, 540, 470, 3.2*k, skia.Font(LILITA, 110))
    elif name == 'narad_arrive':
        kailash_bg(c, T, 'sunset', lerp(1.0, 1.05, u/d))
        family_platform(c, T, fruit_on=False, look=0.6)
        k = ease(u / 1.8); nx, ny = lerp(1350, 800, k), 620 + math.sin(T*2)*10
        cloud(c, nx, ny + 30, 1.1)
        h = person(c, NARAD, nx, ny + 10, 0.8, T, talk=0, arms=('down', 'hold'), bob=False, seed=5)
        tanpura(c, nx - 50, ny - 90, 0.7)
        if u > 3.0: fruit(c, h['R'][0], h['R'][1] - 22, 26, T, glow=ease((u - 3.0)/0.4))
    elif name == 'narad_talk':
        sky(c, '#f6a6b2', '#ffd8b0'); sun(c, 820, 700, 130)
        kailash(c, 300, 1100, 1.0)
        for x, y, s in [(150, 400, 0.8), (900, 320, 0.6)]: cloud(c, x + T*10, y, s)
        c.save(); cam(c, lerp(1.0, 1.08, u/d))
        cloud(c, 540, 1230, 2.3)
        h = person(c, NARAD, 540, 1200, 1.35, T, talk=talk('NARAD', T), arms=('down', 'up'), bob=False, seed=5)
        tanpura(c, 390, 1010, 1.0)
        fruit(c, h['R'][0], h['R'][1] - 40, 44, T)
        c.restore()
    elif name == 'family':
        kailash_bg(c, T, 'sunset', lerp(1.05, 1.18, u/d))
        c.save(); cam(c, lerp(1.05, 1.18, u/d), 540, 1000)
        family_platform(c, T, look=-0.8 if u < d/2 else 0.8)
        c.restore()
    elif name == 'parvati':
        kailash_bg(c, T, 'sunset', 1.3)
        c.save(); cam(c, lerp(1.0, 1.05, u/d))
        platform(c, 520, 1250, 900, 180)
        person(c, SHIVA, 300, 1250, 1.25, T, seated=True, arms=('down', 'down'), seed=1, look=0.8)
        person(c, PARVATI, 700, 1250, 1.35, T, talk=talk('PARVATI', T), seated=True, arms=('down', 'point'), seed=2, look=-0.4)
        c.restore()
    elif name == 'kartik':
        kailash_bg(c, T, 'sunset', 1.3)
        c.save(); cam(c, lerp(1.0, 1.1, u/d), 540, 1100)
        rays(c, 540, 900, T, '#fff2b0', 45)
        h = person(c, KARTIK, 540, 1320, 1.7, T, talk=talk('KARTIK', T), mood='determined', arms=('down', 'up'))
        vel(c, h['R'][0], h['R'][1], 1.2)
        c.restore()
    elif name == 'fly':
        if u < 1.3:
            kailash_bg(c, T, 'sunset', 1.1)
            k = ease(u / 1.3); x, y = lerp(540, 760, k), lerp(1150, 450, k**1.5)
            if u < 0.5:
                for i in range(6): c.drawCircle(440 + i*40, 1150 - 10*math.sin(i), 20 + u*40, fillp(Color=C('#e9dcc4', int(200*(1 - u*2)))))
            speedlines(c, x - 80, y + 80, math.pi*0.7, L=260)
            kartik_on_peacock(c, x, y, 0.95, T, flying=u > 0.2)
            person(c, GANESH, 200, 1250, 0.95, T, mood='happy', arms=('down', 'wave'))
        else:
            c.drawRect(skia.Rect(0, 0, W, H), fillp(Color=C('#0d1330')))
            stars(c, T)
            globe(c, 540, 800, 270, T)
            a = (u - 1.3) * 3.4 - 1.0; ox, oy = 540 + math.cos(a)*400, 820 + math.sin(a)*170
            front = math.sin(a) > 0
            def kp(): kartik_on_peacock(c, ox, oy + 80, 0.7 if front else 0.5, T, flip=math.cos(a + math.pi/2) < 0)
            if not front:
                kp(); globe(c, 540, 800, 270, T)
            else:
                kp()
    elif name in ('mouse', 'mouse_talk'):
        kailash_bg(c, T, 'day', 1.2)
        if name == 'mouse':
            c.save(); cam(c, lerp(1.0, 1.08, u/d), 540, 1150)
            person(c, GANESH, 650, 1180, 1.35, T, mood='normal', look=-1.0, arms=('down', 'down'))
            mouse(c, 290, 1190, 0.95, T, mood='normal')
            c.restore()
        else:
            c.save(); cam(c, lerp(1.0, 1.06, u/d), 540, 1150)
            mouse(c, 450, 1150, 2.3, T, talk=talk('MUSHAK', T), mood='sad', sweat=True)
            c.restore()
    elif name == 'circle':
        kailash_bg(c, T, 'sunset', 1.0)
        rays(c, 540, 960, T, '#fff2b0', 22)
        cx, cy, rx, ry = 540, 1030, 300, 140
        ph = -math.pi/2 + max(0, u - 1.4) / (d - 1.6) * 3 * 2*math.pi
        ph = min(ph, -math.pi/2 + 3*2*math.pi)
        gx, gy = cx + math.cos(ph)*rx, cy + math.sin(ph)*ry
        gs = 0.62 + 0.14 * math.sin(ph)
        p = skia.Path(); p.addOval(skia.Rect(cx - rx, cy - ry, cx + rx, cy + ry))
        c.drawPath(p, strokep('#fff2b0', 8, 160))
        behind = math.sin(ph) < 0
        def g(): person(c, GANESH, gx, gy + 40, gs, T*3, mood='happy', arms=('fold', 'fold'), flip=math.cos(ph + math.pi/2) < 0)
        if behind: g()
        family_platform(c, T, kids=False, fruit_on=True)
        if not behind: g()
        n = min(3, int(max(0, u - 1.4) / ((d - 1.6)/3)) + (1 if u > 1.4 else 0))
        if n:
            E.OVER.append(lambda c, n=n: chip(c, 'CHAKKAR %d/3' % n, 540, 380, '#d7263d', 1.0))
    elif name == 'ganesh_talk':
        sky(c, '#ffcf7a', '#fff1cc'); rays(c, 540, 820, T, '#ffffff', 50)
        sun(c, 540, 820, 120, '#fff6d8', 200)
        ground(c, 1100, flowers=False, near='#8fc15a', far='#b5d77a')
        c.save(); cam(c, lerp(1.0, 1.07, u/d), 540, 1100)
        person(c, GANESH, 540, 1360, 1.8, T, talk=talk('GANESH', T), mood='happy', arms=('fold', 'fold'))
        c.restore()
    elif name == 'give_fruit':
        kailash_bg(c, T, 'sunset', 1.25)
        c.save(); cam(c, 1.0)
        platform(c, 700, 1220, 560, 150)
        h = person(c, SHIVA, 700, 1220, 1.2, T, seated=True, arms=('hold', 'down'), flip=True, seed=1, mood='happy' if u > 1 else 'normal')
        g = person(c, GANESH, 330, 1230, 1.15, T, arms=('down', 'hold'), mood='happy' if u > 3.0 else 'normal', look=0.7)
        k = ease((u - 1.4) / 1.6)
        sx, sy = h['L'][0], h['L'][1] - 30; ex, ey = g['R'][0], g['R'][1] - 30
        fx, fy = lerp(sx, ex, k), lerp(sy, ey, k) - math.sin(k*math.pi)*160
        fruit(c, fx, fy, 40, T)
        if 3.0 < u < 3.8:
            b = (u - 3.0)/0.8
            for i in range(10):
                a = i*math.pi/5; sparkle(c, ex + math.cos(a)*b*170, ey + math.sin(a)*b*170, 16*(1 - b) + 4, '#fff1a8')
        c.restore()
    elif name == 'return':
        kailash_bg(c, T, 'sunset', 1.0)
        family_platform(c, T, kids=False, fruit_on=False)
        person(c, GANESH, 230, 1170, 0.8, T, mood='happy', arms=('down', 'hold'))
        fruit(c, 300, 1035, 26, T)
        k = ease(u / 1.3); x, y = lerp(1300, 830, k), lerp(200, 1180, k)
        if u < 1.3: speedlines(c, x + 60, y - 60, -math.pi*0.3, L=240)
        if 1.2 < u < 2.0:
            b = (u - 1.2)/0.8
            for i in range(7): c.drawCircle(830 + (i - 3)*50*b*1.5, 1180 - 15*math.sin(i), 24 + 30*b, fillp(Color=C('#e9dcc4', int(200*(1 - b)))))
        kartik_on_peacock(c, x, y, 0.75, T, flying=u < 1.2, flip=True, mood='normal', sweat=u > 1.2)
    elif name == 'kartik_shock':
        kailash_bg(c, T, 'sunset', 1.25)
        c.save(); cam(c, lerp(1.0, 1.05, u/d))
        g = person(c, GANESH, 790, 1180, 1.05, T, mood='happy', arms=('down', 'hold'))
        fruit(c, g['R'][0], g['R'][1] - 28, 34, T)
        shocked = u > 1.25
        h = person(c, KARTIK, 330, 1320, 1.55, T, talk=talk('KARTIK', T), mood='shock' if shocked else 'happy',
                   arms=('up', 'up') if not shocked else ('down', 'point'), look=1.0)
        c.restore()
        if shocked:
            for i in range(3):
                a = -2.2 + i*0.4; c.drawLine(330 + math.cos(a)*230, 760 + math.sin(a)*230, 330 + math.cos(a)*300, 760 + math.sin(a)*300, strokep(INK, 8))
    elif name == 'moral':
        kailash_bg(c, T, 'gold', lerp(1.2, 1.0, u/d))
        rays(c, 540, 700, T, '#ffffff', 40)
        c.save(); cam(c, lerp(1.2, 1.0, u/d), 540, 1050)
        family_platform(c, T, kids=False, fruit_on=False)
        person(c, GANESH, 540, 1200, 0.95, T, mood='happy', arms=('fold', 'fold'))
        for i in range(8):
            sparkle(c, 540 + math.cos(T + i)*300, 820 + math.sin(T*1.3 + i*2)*200, 10 + 5*math.sin(T*4 + i), '#fff6c4', 200)
        c.restore()
        tint(c, '#ffb347', 30)
    elif name == 'leave':
        kailash_bg(c, T, 'dusk', 1.1)
        k = u / d; x, y, s = lerp(560, 820, k), lerp(1330, 1030, k), lerp(1.6, 0.7, k)
        peacock(c, x + 150*s, y, s*0.8, T, flip=False)
        person(c, KARTIK, x, y, s, T, mood='sad', arms=('down', 'hold'), flip=True, seed=4)
        tint(c, '#2a1a4a', 50)
        lk = TL[16]['words']; tq = [w for w in lk if w[1].startswith('Kahan')][0][0] - TL[16]['start']
        if u > tq: qmark(c, 540, 560, 3.2*ease((u - tq)/0.18), skia.Font(LILITA, 110))
    elif name == 'cta':
        c.save(); cam(c, 1.3, 540, 760)
        kailash_bg(c, T, 'sunset', 1.1)
        family_platform(c, T, kids=True, fruit_on=False, ganesh_mood='happy')
        c.restore()
        tint(c, '#1b1030', 120)
        k = ease(u / 0.35)
        cta_cards(c, u, k)

