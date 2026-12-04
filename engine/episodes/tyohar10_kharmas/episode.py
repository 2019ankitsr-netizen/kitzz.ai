"""Tyohar 10: परसों से खरमास! (Dhanu Sankranti Wed 16 Dec 2026, 10:29 AM Delhi per Drik Panchang -> Sun into Makar night of 14 Jan 2027; auspicious work resumes 15 Jan). Post Mon 14 Dec."""
import sys
sys.path.insert(0, '/home/claude/kitzz.ai/engine/episodes/tyohar_kit')
import kit
from kit import *

LINES = [
    "परसों से खरमास शुरू! पूरे एक महीने, ये काम मत करना।",
    "बुधवार, सोलह दिसंबर को, सूर्य धनु राशि में। यहीं से खरमास, जो चलेगा, मकर संक्रांति तक।",
    "नाम खरमास क्यों? कथा के अनुसार, सूर्य के रथ के सात घोड़े, साल भर दौड़ कर थक जाते हैं।",
    "उन्हें आराम देने के लिए, एक महीना रथ खींचते हैं, खर, यानी गधे। चाल धीमी, तो सूर्य का तेज भी कम।",
    "इसलिए इस महीने, शादी, सगाई, गृह प्रवेश, मुंडन, और नया काम शुरू करना, टाला जाता है।",
    "पर पूजा पाठ के लिए, ये महीना बहुत अच्छा है। सूर्य को अर्घ्य, और गीता या रामायण का पाठ।",
    "दान का भी बड़ा महत्व है। ठंड में कंबल, गरम कपड़े, और तिल गुड़ का दान।",
    "मकर संक्रांति पर, सूर्य फिर घोड़ों वाले रथ पर। और पंद्रह जनवरी से, शुभ काम फिर शुरू।",
    "ये रील, मम्मी को भेजो। कमेंट में बताओ, आपके घर में खरमास के क्या नियम हैं? क्योंकि, परसों से खरमास!",
]
CAPS = [
    ["परसों से खरमास शुरू!", "पूरे 1 महीने", "ये काम मत करना"],
    ["बुधवार, 16 दिसंबर", "सूर्य धनु राशि में", "यहीं से खरमास", "जो चलेगा मकर संक्रांति तक"],
    ["नाम खरमास क्यों?", "कथा के अनुसार", "सूर्य के रथ के", "7 घोड़े", "साल भर दौड़कर थक जाते हैं"],
    ["उन्हें आराम देने के लिए", "1 महीना रथ खींचते हैं", "खर, यानी गधे!", "चाल धीमी, तो", "सूर्य का तेज भी कम"],
    ["इसलिए इस महीने", "शादी, सगाई", "गृह प्रवेश, मुंडन", "नया काम शुरू करना", "टाला जाता है"],
    ["पर पूजा-पाठ के लिए", "बहुत अच्छा महीना", "सूर्य को अर्घ्य", "गीता या रामायण का पाठ"],
    ["दान का बड़ा महत्व", "ठंड में कंबल", "गरम कपड़े", "और तिल-गुड़ का दान"],
    ["मकर संक्रांति पर", "सूर्य फिर घोड़ों वाले रथ पर", "15 जनवरी से", "शुभ काम फिर शुरू"],
    ["ये रील मम्मी को भेजो", "कमेंट में बताओ —", "आपके घर में खरमास के", "क्या नियम हैं?", "क्योंकि परसों से", "खरमास!"],
]
BELLS = [1, 7]
HORSE = '#FFFBEF'; DONKEY = '#9A9488'; DONK_L = '#C9C3B6'

# ---------------- art ----------------
def quad(k, x, y, s, t0, t1, tt, kind='horse', col=HORSE, ph=0.0, speed=10.0, tired=False):
    """original folk-style side-view animal facing right; (x,y) = body centre."""
    T = lambda a, b: (t0 + (t1 - t0) * a, t0 + (t1 - t0) * b)
    don = kind == 'donkey'
    bl = 0.8 if don else 1.0
    # legs (animated trot)
    for j, (lx, p) in enumerate([(-62, 0), (-44, math.pi), (46, math.pi), (64, 0)]):
        sw = math.sin(tt * speed + ph + p) * (10 if don else 18) * s
        hx, hy = x + lx * s * bl, y + 22 * s
        k.tube(P(('M', hx, hy), ('Q', hx + sw * 0.5, hy + 40 * s, hx + sw, hy + 82 * s)), *T(0.15, 0.45), col if j % 2 else (DONK_L if don else '#EFE3C8'), 12 * s)
        k.shape(circ(hx + sw, hy + 84 * s, 7 * s), *T(0.4, 0.5), fill=INK, w=0)
    # body
    k.shape(oval(x, y, 92 * s * bl, 44 * s), *T(0, 0.4), fill=col, w=5 * s)
    if don:
        k.shape(P(('M', x - 60 * s, y - 30 * s), ('Q', x, y - 46 * s, x + 50 * s, y - 34 * s)), *T(0.3, 0.55), w=4 * s, col='#6E685D')
    else:
        # saddle cloth
        k.shape(P(('M', x - 40 * s, y - 40 * s), ('L', x + 30 * s, y - 40 * s), ('L', x + 22 * s, y + 10 * s), ('L', x - 32 * s, y + 10 * s), ('Z',)), *T(0.3, 0.55), fill=RED, w=3 * s)
        for q in range(4):
            k.shape(circ(x - 26 * s + q * 16 * s, y + 4 * s, 4 * s), *T(0.45, 0.6), fill=GOLD, w=0)
    # neck + head
    nx, ny = x + 78 * s * bl, y - 18 * s
    hx, hy = nx + (34 if don else 44) * s, ny - (52 if don else 78) * s
    if tired: hy += 26 * s
    k.tube(P(('M', nx - 14 * s, ny + 6 * s), ('Q', nx + 10 * s, ny - 30 * s, hx - 6 * s, hy + 10 * s)), *T(0.25, 0.5), col, 34 * s)
    k.shape(P(('M', hx - 22 * s, hy - 14 * s), ('Q', hx + 10 * s, hy - 30 * s, hx + 52 * s, hy + 10 * s), ('Q', hx + 58 * s, hy + 30 * s, hx + 36 * s, hy + 32 * s),
              ('Q', hx - 6 * s, hy + 26 * s, hx - 22 * s, hy + 6 * s), ('Z',)), *T(0.35, 0.6), fill=col, w=4 * s)
    k.shape(circ(hx + 8 * s, hy - 6 * s, 5 * s), *T(0.5, 0.65), fill=INK, w=0)
    k.shape(circ(hx + 46 * s, hy + 18 * s, 3 * s), *T(0.55, 0.65), fill=INK, w=0)
    if don:
        for e, dx in enumerate((-12, 2)):
            k.shape(P(('M', hx + dx * s, hy - 16 * s), ('Q', hx + (dx - 18) * s, hy - 70 * s, hx + (dx - 4) * s, hy - 84 * s), ('Q', hx + (dx + 10) * s, hy - 60 * s, hx + (dx + 12) * s, hy - 18 * s), ('Z',)),
                    *T(0.5 + e * 0.05, 0.7), fill=col if e else DONK_L, w=3.5 * s)
        k.shape(P(('M', nx - 4 * s, ny - 20 * s), ('Q', nx + 6 * s, ny - 50 * s, hx - 14 * s, hy - 10 * s)), *T(0.55, 0.7), w=7 * s, col='#4A453D')
        # tail
        k.shape(P(('M', x - 88 * s, y - 10 * s), ('Q', x - 104 * s, y + 20 * s, x - 100 * s, y + 52 * s)), *T(0.6, 0.75), w=4 * s)
        k.shape(oval(x - 100 * s, y + 60 * s, 7 * s, 12 * s), *T(0.65, 0.8), fill=INK, w=0)
    else:
        k.shape(P(('M', hx - 4 * s, hy - 20 * s), ('L', hx - 2 * s, hy - 44 * s), ('L', hx + 10 * s, hy - 22 * s)), *T(0.5, 0.65), fill=col, w=3.5 * s)
        # mane (saffron) + plume
        for q in range(5):
            u = q / 4; mx = nx - 10 * s + (hx - nx) * u; my = ny - 10 * s + (hy - ny) * u
            k.shape(P(('M', mx, my), ('Q', mx - 24 * s, my - 4 * s, mx - 30 * s, my + 18 * s)), *T(0.5 + q * 0.03, 0.72), w=6 * s, col=SAF)
        k.shape(P(('M', hx - 2 * s, hy - 30 * s), ('Q', hx - 10 * s, hy - 70 * s, hx + 14 * s, hy - 84 * s)), *T(0.6, 0.75), w=7 * s, col=RED)
        wv = math.sin(tt * 6 + ph) * 8 * s
        k.shape(P(('M', x - 88 * s, y - 16 * s), ('Q', x - 140 * s, y - 20 * s + wv, x - 150 * s, y + 40 * s + wv)), *T(0.6, 0.8), w=12 * s, col=SAF)
    if tired and k.t > t1:
        for q in range(3):
            ph2 = (tt * 0.9 + q / 3) % 1
            k.c.drawCircle(hx - 30 * s - q * 8 * s, hy - 30 * s + ph2 * 60 * s, 6 * s, skia.Paint(AntiAlias=True, Color=C('#6FA8DC', 230 * (1 - ph2))))

def chariot(k, x, y, s, t0, t1, tt, sun_dim=1.0):
    """chariot with sun disc; (x,y)=axle centre."""
    T = lambda a, b: (t0 + (t1 - t0) * a, t0 + (t1 - t0) * b)
    k.shape(P(('M', x - 110 * s, y - 40 * s), ('L', x + 100 * s, y - 40 * s), ('Q', x + 120 * s, y - 120 * s, x + 70 * s, y - 150 * s), ('L', x - 110 * s, y - 150 * s), ('Z',)), *T(0, 0.35), fill=GOLD, w=5 * s)
    k.shape(P(('M', x - 96 * s, y - 70 * s), ('Q', x, y - 50 * s, x + 96 * s, y - 70 * s)), *T(0.2, 0.4), w=4 * s, col=RED)
    for q in range(5):
        k.shape(circ(x - 80 * s + q * 38 * s, y - 110 * s, 9 * s), *T(0.25, 0.45), fill=RED, w=2.5 * s)
    k.tube(P(('M', x + 100 * s, y - 50 * s), ('L', x + 260 * s, y - 40 * s)), *T(0.2, 0.4), '#8A5A2B', 12 * s)
    c = k.c; c.save(); c.translate(x - 10 * s, y + 10 * s); c.scale(s, s)
    wheel(Ink(c, k.t), 0, 0, 70, *T(0.1, 0.5), tt * 4); c.restore()
    # sun on chariot
    c.save(); c.translate(x - 10 * s, y - 250 * s); c.scale(s * (0.75 + 0.25 * sun_dim), s * (0.75 + 0.25 * sun_dim))
    sun(Ink(c, k.t), 0, 0, 80, *T(0.3, 0.7), tt)
    c.restore()
    if sun_dim < 1:
        c.drawCircle(x - 10 * s, y - 250 * s, 120 * s, skia.Paint(AntiAlias=True, Color=C('#9BA6B8', 255 * 0.32 * (1 - sun_dim))))

def tulsi(k, x, y, s, t0, t1, tt):
    T = lambda a, b: (t0 + (t1 - t0) * a, t0 + (t1 - t0) * b)
    k.shape(rrect(x - 80 * s, y - 120 * s, x + 80 * s, y + 40 * s, 10 * s), *T(0, 0.35), fill='#C9596A', w=5 * s)
    k.shape(rrect(x - 96 * s, y - 140 * s, x + 96 * s, y - 112 * s, 8 * s), *T(0.15, 0.4), fill=GOLD, w=4 * s)
    k.shape(P(('M', x - 30 * s, y - 70 * s), ('L', x, y - 100 * s), ('L', x + 30 * s, y - 70 * s), ('L', x, y - 40 * s), ('Z',)), *T(0.25, 0.45), fill=CREAM, w=3 * s)
    k.tube(P(('M', x, y - 140 * s), ('L', x + 4 * s, y - 330 * s)), *T(0.3, 0.55), '#6E8F3A', 10 * s)
    for q in range(8):
        yy = y - 170 * s - q * 22 * s; d = 1 if q % 2 else -1; L = (60 - q * 5) * s
        sw = math.sin(tt * 2 + q) * 3 * s
        k.shape(P(('M', x, yy), ('Q', x + d * L * 0.6, yy - 26 * s + sw, x + d * L, yy - 4 * s + sw), ('Q', x + d * L * 0.5, yy + 10 * s, x, yy), ('Z',)), *T(0.45 + q * 0.03, 0.8), fill=GRN, w=3 * s)
    k.shape(circ(x + 4 * s, y - 336 * s, 10 * s), *T(0.75, 0.9), fill='#8A4E8C', w=3 * s)

def blankets(k, x, y, s, t0, t1):
    cols = [RED, IND, SAF, GRN]
    for q, col in enumerate(cols):
        yy = y - q * 46 * s
        k.shape(rrect(x - 150 * s + q * 6 * s, yy - 40 * s, x + 150 * s - q * 6 * s, yy, 14 * s), t0 + q * 0.1, t1, fill=col, w=4 * s)
        for z in range(6):
            zx = x - 120 * s + z * 48 * s
            k.shape(P(('M', zx, yy - 30 * s), ('L', zx + 12 * s, yy - 12 * s), ('L', zx + 24 * s, yy - 30 * s)), t0 + q * 0.1 + 0.2, t1, w=3 * s, col=GOLDL)

def cross(k, x, y, r, t0, t1):
    k.shape(P(('M', x - r, y - r), ('L', x + r, y + r)), t0, t0 + (t1 - t0) * 0.5, w=10, col=RED)
    k.shape(P(('M', x + r, y - r), ('L', x - r, y + r)), t0 + (t1 - t0) * 0.5, t1, w=10, col=RED)

def house(k, x, y, s, t0, t1):
    k.shape(rrect(x - 70 * s, y - 60 * s, x + 70 * s, y + 40 * s, 6), t0, t1, fill=CREAM, w=5)
    k.shape(poly([(x - 92 * s, y - 56 * s), (x, y - 130 * s), (x + 92 * s, y - 56 * s)]), t0 + 0.1, t1, fill=RED, w=5)
    k.shape(rrect(x - 18 * s, y - 20 * s, x + 18 * s, y + 40 * s, 14 * s), t0 + 0.2, t1, fill=IND, w=4)
    for dx in (-44, 44):
        k.shape(rrect(x + dx * s - 14 * s, y - 40 * s, x + dx * s + 14 * s, y - 12 * s, 3), t0 + 0.25, t1, fill=GOLDL, w=3)

def ring_rect(c, x, y, w, h, a):
    if a > 0:
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2), 16, 16),
                    skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=6, Color=C(RED, 255 * a)))

# ---------------- scenes ----------------
def s0(c, k, tau, T):
    headline(c, "परसों से खरमास!", tau, 0.0, 330, 104, RED)
    c.save(); c.translate(540, 640); c.scale(0.95, 0.95); c.translate(-540, -640)
    sun(k, 540, 600, 120, 0.05, 0.6, T)
    c.restore()
    ct = cap_times(0)
    date_chip(c, "पूरे 1 महीने", tau, ct[1][0], 445, SAF)
    quad(k, 300, 860, 0.9, 0.3, 1.2, T, 'donkey', DONKEY, speed=6)
    house(k, 800, 900, 0.9, ct[2][0] - 0.2, ct[2][0] + 0.4)
    cross(k, 800, 850, 70, ct[2][0] + 0.2, ct[2][0] + 0.6)

def s1(c, k, tau, T):
    headline(c, "कब से कब तक?", tau, 0.0, 330, 88, RED)
    ct = cap_times(1)
    date_chip(c, "बुधवार, 16 दिसंबर", tau, 0.15, 440, SAF)
    c.save(); c.translate(540, 560); c.scale(0.82, 0.82); c.translate(-540, -530)
    kk = Ink(c, tau)
    cells = calendar_page(c, kk, tau, T, 0.1, 2026, 12, "दिसंबर 2026")
    cx, cy = cells[16]
    ring(kk, cx, cy, 42, 0.9, 1.4)
    c.restore()
    if tau < ct[3][0]: label(c, "सूर्य: धनु राशि में", 540, 1000, tau, ct[1][0], 44, GOLDL, INK)
    else: label(c, "16 दिसंबर से मकर संक्रांति तक", 540, 1000, tau, ct[3][0], 40, '#FFF6DA', RED)

def s2(c, k, tau, T):
    headline(c, "नाम खरमास क्यों?", tau, 0.0, 330, 88, RED)
    ct = cap_times(2)
    label(c, "कथा के अनुसार", 540, 440, tau, ct[1][0], 40, '#FFF6DA', IND)
    tired = tau > ct[4][0]
    chariot(k, 230, 860, 0.9, 0.3, 1.4, T)
    for j, (dx, dy) in enumerate([(0, 0), (60, -40), (120, 0)]):
        quad(k, 560 + dx * 2.2, 820 + dy, 0.78, ct[3][0] - 0.3 + j * 0.15, ct[3][0] + 0.6 + j * 0.15, T, 'horse', HORSE, ph=j, speed=12 if not tired else 4, tired=tired)
    label(c, "7 घोड़े", 700, 580, tau, ct[3][0], 48, SAF, INK)
    if tired: label(c, "थक गए!", 760, 1000, tau, ct[4][0] + 0.3, 44, '#FFF6DA', RED)

def s3(c, k, tau, T):
    headline(c, "खर = गधा", tau, 0.0, 330, 104, RED)
    ct = cap_times(3)
    dim = 1 - clamp((tau - ct[3][0]) / 0.6)
    chariot(k, 230, 860, 0.9, -1, -0.5, T, sun_dim=dim)
    for j, dx in enumerate([0, 230]):
        quad(k, 560 + dx, 840 + (j % 2) * -20, 0.78, ct[1][0] + j * 0.25, ct[1][0] + 0.9 + j * 0.25, T, 'donkey', DONKEY, ph=j * 1.3, speed=5)
    label(c, "चाल धीमी", 760, 600, tau, ct[3][0], 46, '#DCE3EE', INK)
    label(c, "सूर्य का तेज कम", 540, 460, tau, ct[4][0], 44, '#FFF6DA', RED)

AVOID = [("शादी, सगाई", 1), ("गृह प्रवेश", 2), ("मुंडन", 2), ("नया काम शुरू करना", 3)]
def s4(c, k, tau, T):
    headline(c, "ये काम टाले जाते हैं", tau, 0.0, 330, 80, RED)
    ct = cap_times(4)
    t_items = [ct[1][0], ct[2][0], ct[2][0] + (ct[2][1] - ct[2][0]) * 0.5, ct[3][0]]
    for j, (txt, _) in enumerate(AVOID):
        y = 470 + j * 120; t0 = t_items[j]
        label(c, txt, 470, y, tau, t0, 50, '#FFF6DA', INK)
        cross(k, 860, y, 30, t0 + 0.2, t0 + 0.55)

def s5(c, k, tau, T):
    headline(c, "पूजा-पाठ का महीना", tau, 0.0, 330, 84, GRN)
    ct = cap_times(5)
    sun(k, 790, 540, 80, ct[2][0] - 0.4, ct[2][0] + 0.2, T)
    lota(k, 330, 560, 0.9, ct[2][0] - 0.2, ct[2][0] + 0.3, T, pour_to=(470, 700))
    label(c, "सूर्य को अर्घ्य", 540, 440, tau, ct[2][0], 44, GOLDL, INK)
    book(k, 540, 790, ct[3][0] - 0.2, ct[3][0] + 0.9, tau)

def s6(c, k, tau, T):
    headline(c, "दान का महत्व", tau, 0.0, 330, 96, RED)
    ct = cap_times(6)
    blankets(k, 300, 720, 0.95, ct[1][0] - 0.2, ct[1][0] + 0.5)
    label(c, "कंबल", 300, 790, tau, ct[1][0], 44, '#FFF6DA', INK)
    label(c, "गरम कपड़े", 300, 900, tau, ct[2][0], 44, '#FFF6DA', IND)
    laddoos(k, 780, 700, 0.85, ct[3][0] - 0.3, ct[3][0] + 0.4)
    label(c, "तिल-गुड़", 780, 860, tau, ct[3][0], 44, GOLDL, INK)
    diya(k, 520, 520, 0.6, 0.2, 0.6, T)

def s7(c, k, tau, T):
    headline(c, "फिर शुभ काम शुरू", tau, 0.0, 330, 84, RED)
    ct = cap_times(7)
    chariot(k, 200, 760, 0.62, 0.1, 0.9, T)
    quad(k, 460, 740, 0.55, ct[1][0] - 0.3, ct[1][0] + 0.4, T, 'horse', HORSE, speed=14)
    kite(k, 880, 520, 0.6, SAF, 0.4, 0.9, T, ph=1)
    c.save(); c.translate(760, 820); c.scale(0.95, 0.95); c.translate(-760, -820)
    mini_card(c, k, tau, 760, 820, "15", "2027", "शुक्रवार", RED, ct[2][0] - 0.1, hdr="जनवरी")
    c.restore()
    label(c, "मकर संक्रांति", 270, 980, tau, ct[0][0] + 0.3, 40, SAF, INK)

def s8(c, k, tau, T):
    headline(c, "परसों से खरमास!", tau, 0.0, 330, 96, RED)
    tulsi(k, 200, 960, 0.7, 0.1, 0.8, T)
    kalash(k, 860, 900, 0.7, 0.2, 0.9)
    diya(k, 520, 900, 0.75, 0.6, 0.9, T)
    bl = 0.82 + 0.18 * (0.5 + 0.5 * math.sin(T * 8))
    a1 = clamp((tau - 0.15) / 0.2)
    chip(c, "मम्मी को भेजो", 540, 520, 64, SAF, INK, a1 * (bl if tau > 0.7 else 1),
         scale=(0.92 + 0.08 * back((tau - 0.15) / 0.3)) * (1 + 0.03 * math.sin(T * 8)))
    ct = cap_times(8); t3 = ct[1][0]
    chip(c, "कमेंट: आपके घर के नियम?", 540, 650, 44, '#FFF6DA', RED, clamp((tau - t3) / 0.2) * bl, scale=0.9 + 0.1 * back((tau - t3) / 0.3), outline=RED)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
SCRATCH = []

if __name__ == '__main__':
    kit.init('durs.json', CAPS, SCENES); kit.main()
