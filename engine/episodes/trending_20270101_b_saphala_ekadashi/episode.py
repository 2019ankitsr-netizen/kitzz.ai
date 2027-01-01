"""Trending Today · Kaam Ki Khabar (Reel B) · Fri 1 Jan 2027 · posts 3:43 PM IST · Kalamkari Ink (Hindi).
"मम्मी, साल की पहली एकादशी परसों!" — Saphala Ekadashi, Sun 3 Jan 2027, the first Ekadashi of 2027.
Facts (verified, New Delhi):
- Ekadashi tithi 2:24 PM Sat 2 Jan -> 4:08 PM Sun 3 Jan 2027 (hindutone.com/festivals/saphala-ekadashi-2027-date-parana-vrat-katha,
  Drik Panchang figures; Amar Ujala 29 Dec 2026: 2:24 PM -> 4:09 PM, "first Ekadashi of 2027", fast on 3 Jan)
- Fast: Sun 3 Jan (Smarta and Vaishnava same day in India)
- Parana (New Delhi): Mon 4 Jan 2027, 7:15 AM - 9:19 AM (hindutone / Drik Panchang)
- Avoid rice / grains; phalahar (fruit, milk, sabudana); Vishnu puja with tulsi (hindutone; Amar Ujala: fruit, flowers, tulsi, Vishnu)
- Next Ekadashi: Pausha Putrada, Mon 18 Jan 2027 (Smarta) — not used on screen
Run inside this folder:  python3 ../tyohar_kit/tts.py hm_omega 1.35  ->  python3 ../tyohar_kit/build.py Trending_20270101_B
"""
import sys, math
sys.path.insert(0, '/home/claude/kitzz.ai/engine/episodes/tyohar_kit')
import kit
from kit import *
kit.PAD0, kit.PADE = 0.08, 0.08

LINES = [
    "मम्मी, साल की पहली एकादशी, परसों है! तीन जनवरी, रविवार।",
    "सफला एकादशी। तीन बातें, नोट कर लो।",
    "एक। एकादशी तिथि, शनिवार दोपहर, दो बजकर चौबीस से, रविवार शाम, चार बजकर आठ तक। इसीलिए, व्रत रविवार को है।",
    "सेव कर लो, पारण का समय, आ रहा है।",
    "दो। पारण, यानी व्रत खोलना, सोमवार, चार जनवरी को। सुबह, सात बजकर पंद्रह से, नौ बजकर उन्नीस तक।",
    "तीन। इस दिन, चावल नहीं खाते। फल, दूध, साबूदाना। और तुलसी से, विष्णु जी की पूजा।",
    "समय, नई दिल्ली का है। अपने शहर का पंचांग, ज़रूर देखें।",
    "ये रील, मम्मी को भेजो, जो हर एकादशी, रखती हैं। या फ़ैमिली ग्रुप में, डाल दो।",
    "क्योंकि साल की पहली एकादशी, परसों है!",
]
CAPS = [
    ["मम्मी, साल की पहली एकादशी", "परसों! 3 जनवरी, रविवार"],
    ["सफला एकादशी", "3 बातें नोट कर लो"],
    ["1. तिथि: शनिवार दोपहर 2:24 से", "रविवार शाम 4:08 तक", "इसलिए व्रत रविवार को!"],
    ["सेव कर लो", "पारण का समय आ रहा है"],
    ["2. पारण = व्रत खोलना", "सोमवार, 4 जनवरी", "सुबह 7:15 से 9:19 तक"],
    ["3. इस दिन चावल नहीं", "फल, दूध, साबूदाना", "तुलसी से विष्णु जी की पूजा"],
    ["समय: नई दिल्ली", "अपने शहर का पंचांग देखें"],
    ["ये रील मम्मी को भेजो", "जो हर एकादशी रखती हैं", "या फ़ैमिली ग्रुप में डाल दो"],
    ["साल की पहली एकादशी", "परसों!"],
]
BELLS = [0, 2, 5]
SCRATCH = [1.0, 1.6]
SAVE_TXT = "सेव: व्रत 3 जनवरी · पारण 7:15-9:19"

def big_nudge(c, tau, t0, _dur=None, T=0):
    dur = 4.5
    if t0 <= tau < t0 + dur:
        a = clamp((tau - t0) / 0.15) * clamp((t0 + dur - tau) / 0.25)
        bl = 0.75 + 0.25 * (0.5 + 0.5 * math.sin(T * 9))
        chip(c, "सेव कर लो: पारण का समय आ रहा है", 495, 1327, 44, SAF, INK, a * bl,
             scale=(0.9 + 0.1 * back((tau - t0) / 0.3)) * (1 + 0.03 * math.sin(T * 9)), pad=(26, 16))
kit.nudge = big_nudge

def time_card(c, k, tau, y, t0, big, top, col=IND, size=120):
    a = clamp((tau - t0) / 0.15)
    if a <= 0: return
    k.shape(rrect(150, y - 110, 870, y + 110, 26), t0, t0 + 0.3, fill='#FFF6DA', w=7)
    draw_text(c, top, 510, y - 55, F_HB, 50, INK, alpha=a)
    draw_text(c, big, 510, y + 35, F_Y, size, col, alpha=a, scale=0.8 + 0.2 * back((tau - t0) / 0.35), stroke=6, sfill=CREAM)

def num_badge(c, n, x, y, tau, t0, col=RED):
    a = clamp((tau - t0) / 0.15)
    if a > 0: chip(c, f"{n}/3", x, y, 46, col, CREAM, a, scale=0.85 + 0.15 * back((tau - t0) / 0.3), pad=(22, 8))

def tulsi(k, x, y, s, t0, t1, tt):
    """tulsi plant in a square clay planter (vrindavan)"""
    T = lambda a, b: (t0 + (t1 - t0) * a, t0 + (t1 - t0) * b)
    k.shape(poly([(x - 95 * s, y - 40 * s), (x + 95 * s, y - 40 * s), (x + 75 * s, y + 110 * s), (x - 75 * s, y + 110 * s)]), *T(0, 0.35), fill='#B5562B', w=6)
    k.shape(rrect(x - 110 * s, y - 62 * s, x + 110 * s, y - 36 * s, 6 * s), *T(0.15, 0.4), fill=GOLD, w=5)
    k.shape(P(('M', x - 40 * s, y + 35 * s), ('L', x + 40 * s, y + 35 * s)), *T(0.3, 0.45), w=4, col=GOLDL)
    sw = math.sin(tt * 2) * 4 * s
    k.shape(P(('M', x, y - 50 * s), ('Q', x + 5 * s, y - 160 * s, x + sw, y - 250 * s)), *T(0.3, 0.55), w=6, col='#5B3A1E')
    for i in range(7):
        u = 0.2 + i * 0.11; by = y - 50 * s - 200 * s * u; bx = x + sw * u
        for sx in (-1, 1):
            L = (70 - i * 6) * s
            k.shape(P(('M', bx, by), ('Q', bx + sx * L * 0.5, by - 30 * s, bx + sx * L, by - 6 * s), ('Q', bx + sx * L * 0.5, by + 16 * s, bx, by), ('Z',)),
                    *T(0.45 + i * 0.05, 0.95), fill=GRN, w=3)

def rice_no(k, x, y, s, t0, t1):
    bowl(k, x, y, s, t0, t0 + (t1 - t0) * 0.6, item='#FFFDF6', n=9)
    k.shape(P(('M', x - 110 * s, y - 120 * s), ('L', x + 110 * s, y + 60 * s)), t0 + (t1 - t0) * 0.6, t0 + (t1 - t0) * 0.8, w=14, col=RED)
    k.shape(P(('M', x + 110 * s, y - 120 * s), ('L', x - 110 * s, y + 60 * s)), t0 + (t1 - t0) * 0.75, t1, w=14, col=RED)

def two_day_bar(c, k, tau, y, t0):
    """Sat noon -> Sun night bar with the tithi span 2:24 PM Sat -> 4:08 PM Sun shaded"""
    x0, x1 = 150, 870
    hx = lambda h: x0 + (x1 - x0) * (h - 12) / 36          # h = hours from Sat 00:00; bar = Sat 12:00 -> Sun 24:00
    k.shape(P(('M', x0, y), ('L', x1, y)), t0, t0 + 0.5, w=9, col=INK)
    mid = hx(24)
    k.shape(P(('M', mid, y - 24), ('L', mid, y + 24)), t0 + 0.2, t0 + 0.4, w=6, col=INK)
    a = clamp((tau - t0 - 0.3) / 0.2)
    if a > 0:
        draw_text(c, "शनिवार", (x0 + mid) / 2, y + 60, F_HB, 44, INK, alpha=a)
        draw_text(c, "रविवार", (mid + x1) / 2, y + 60, F_HB, 44, INK, alpha=a)
    s0, s1 = hx(14.4), hx(24 + 16.13)
    b = clamp((tau - t0 - 0.6) / 0.9)
    if b > 0:
        r = skia.Rect(s0, y - 22, s0 + (s1 - s0) * ease(b), y + 22)
        c.drawRRect(skia.RRect.MakeRectXY(r, 14, 14), skia.Paint(AntiAlias=True, Color=C(SAF, 235)))
    for (xx, txt, col, dy, tt1) in [(s0, "2:24", RED, -70, 0.6), (s1, "4:08", IND, -70, 1.5)]:
        a2 = clamp((tau - t0 - tt1) / 0.2)
        if a2 > 0:
            chip(c, txt, xx, y + dy, 50, col, CREAM, a2, scale=0.85 + 0.15 * back((tau - t0 - tt1) / 0.3), pad=(18, 8))

def s0(c, k, tau, T):   # HOOK: date card on screen by ~0.2 s
    headline(c, "मम्मी, एकादशी परसों!", tau, 0.0, 340, 84, RED)
    time_card(c, k, tau, 570, 0.1, "3 जनवरी", "रविवार · सफला एकादशी", RED, 116)
    a = clamp((tau - 0.6) / 0.15)
    if a > 0: chip(c, "साल की पहली एकादशी", 510, 770, 56, INK, GOLDL, a, scale=0.85 + 0.15 * back((tau - 0.6) / 0.3), pad=(30, 12))
    tulsi(k, 250, 990, 0.75, 0.3, 1.0, T)
    diya(k, 690, 960, 1.1, 0.5, 1.0, T)

def s1(c, k, tau, T):
    ct = cap_times(1)
    headline(c, "सफला एकादशी", tau, 0.0, 340, 92, RED)
    mini_card(c, k, tau, 280, 620, "3", "रविवार", "व्रत", RED, 0.1, hdr="जनवरी 2027")
    shankh(k, 690, 560, 1.15, 0.2, 0.8)
    wheel(k, 690, 760, 95, 0.4, 1.0, T)
    label(c, "3 बातें · नोट कर लो", 510, 960, tau, ct[1][0], 54, SAF, INK)

def s2(c, k, tau, T):
    ct = cap_times(2)
    headline(c, "व्रत किस दिन?", tau, 0.0, 340, 88, RED)
    num_badge(c, 1, 830, 440, tau, 0.1)
    draw_text(c, "एकादशी तिथि", 330, 470, F_HB, 52, INK, alpha=clamp((tau - 0.2) / 0.2))
    two_day_bar(c, k, tau, 700, 0.3)
    label(c, "सूर्योदय पर एकादशी = रविवार", 510, 890, tau, ct[2][0] - 0.3, 48, CREAM, INK)
    label(c, "व्रत: रविवार, 3 जनवरी", 510, 990, tau, ct[2][0], 54, GRN, CREAM)

def s3(c, k, tau, T):
    headline(c, "सेव कर लो!", tau, 0.0, 340, 96, RED)
    for j, (x, num, l1, l2, col) in enumerate([(300, "3", "रविवार", "व्रत", RED), (720, "4", "सोमवार", "पारण ?", GRN)]):
        mini_card(c, k, tau, x, 640, num, l1, l2, col, 0.05 + j * 0.15, hdr="जनवरी")
    label(c, "पारण का समय आ रहा है…", 510, 930, tau, 0.4, 52, CREAM, INK)

def s4(c, k, tau, T):
    ct = cap_times(4)
    headline(c, "व्रत कब खोलें", tau, 0.0, 340, 88, RED)
    num_badge(c, 2, 830, 440, tau, 0.1, SAF)
    label(c, "पारण = व्रत खोलना", 400, 450, tau, 0.15, 50, CREAM, INK)
    time_card(c, k, tau, 640, ct[1][0], "7:15 – 9:19", "सोमवार, 4 जनवरी · सुबह", IND, 112)
    sun(k, 230, 900, 60, ct[1][0], ct[1][0] + 0.6, T, face=False)
    lota(k, 520, 930, 0.8, ct[2][0], ct[2][0] + 0.6, T)
    bowl(k, 760, 960, 0.8, ct[2][0] + 0.2, ct[2][0] + 0.8, item='#E0563C', n=7)

def s5(c, k, tau, T):
    ct = cap_times(5)
    headline(c, "क्या खाएँ, क्या नहीं", tau, 0.0, 340, 84, RED)
    num_badge(c, 3, 830, 440, tau, 0.1, GRN)
    rice_no(k, 260, 640, 1.0, 0.15, 0.9)
    label(c, "चावल नहीं", 260, 790, tau, 0.6, 50, RED, CREAM)
    bowl(k, 700, 620, 0.9, ct[1][0], ct[1][0] + 0.6, item='#E0563C', n=7)
    label(c, "फल · दूध · साबूदाना", 680, 790, tau, ct[1][0] + 0.2, 46, SAF, INK)
    tulsi(k, 330, 1060, 0.55, ct[2][0], ct[2][0] + 0.8, T)
    label(c, "तुलसी + विष्णु पूजा", 640, 950, tau, ct[2][0] + 0.2, 50, GRN, CREAM)

def s6(c, k, tau, T):
    ct = cap_times(6)
    headline(c, "एक ज़रूरी बात", tau, 0.0, 340, 88, RED)
    diya(k, 540, 640, 1.4, 0.1, 0.8, T)
    label(c, "समय: नई दिल्ली", 520, 860, tau, 0.3, 50, CREAM, INK)
    label(c, "अपने शहर का पंचांग देखें", 520, 960, tau, ct[1][0], 50, SAF, INK)

def s7(c, k, tau, T):   # main SEND ask + blinking SAVE chip inside the safe zone (arrow left of x 920)
    ct = cap_times(7)
    a = clamp((tau - 0.05) / 0.2)
    if a > 0:
        r = skia.Rect(110, 320, 900, 1010)
        c.drawRRect(skia.RRect.MakeRectXY(r.makeOffset(10, 12), 34, 34), skia.Paint(AntiAlias=True, Color=C(INK, 255 * a)))
        c.drawRRect(skia.RRect.MakeRectXY(r, 34, 34), skia.Paint(AntiAlias=True, Color=C('#FFF6DA', 255 * a)))
        c.drawRRect(skia.RRect.MakeRectXY(r, 34, 34), skia.Paint(AntiAlias=True, Color=C(RED, 255 * a), Style=skia.Paint.kStroke_Style, StrokeWidth=8))
    headline(c, "मम्मी को भेजो", tau, 0.1, 420, 96, RED)
    draw_text(c, "जो हर एकादशी", 505, 530, F_HB, 58, INK, alpha=clamp((tau - ct[1][0]) / 0.2))
    draw_text(c, "रखती हैं", 505, 605, F_HB, 58, INK, alpha=clamp((tau - ct[1][0]) / 0.2))
    draw_text(c, "या फ़ैमिली ग्रुप में डाल दो", 505, 690, F_Y, 52, RED, alpha=clamp((tau - ct[2][0]) / 0.2))
    b = clamp((tau - 0.4) / 0.2)
    if b > 0:
        bl = 0.7 + 0.3 * (0.5 + 0.5 * math.sin(T * 9))
        chip(c, SAVE_TXT, 495, 800, 46, SAF, INK, b * bl, scale=1 + 0.03 * math.sin(T * 9), pad=(22, 14))
    tulsi(k, 250, 990, 0.45, 0.3, 0.9, T)
    diya(k, 470, 950, 0.8, 0.4, 0.9, T)
    k.shape(P(('M', 650, 960), ('Q', 800, 950, 870, 890)), 0.6, 1.0, w=9, col=RED)
    k.shape(P(('M', 838, 885), ('L', 874, 884), ('L', 878, 920)), 0.95, 1.1, w=9, col=RED)

def s8(c, k, tau, T):
    headline(c, "एकादशी परसों!", tau, 0.0, 340, 96, RED)
    time_card(c, k, tau, 580, 0.1, "3 जनवरी", "रविवार · सफला एकादशी", RED, 116)
    tulsi(k, 540, 1000, 0.7, 0.2, 0.8, T)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]

if __name__ == '__main__':
    kit.init('durs.json', CAPS, SCENES, nudge_frac=None)
    kit.NUDGE_AT = kit.START[3]
    kit.main()
