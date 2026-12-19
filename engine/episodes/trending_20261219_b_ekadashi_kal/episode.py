"""Trending Today · Kaam Ki Khabar (Reel B) · Sat 19 Dec 2026 · posts 3:43 PM IST · Kalamkari Ink (Hindi).
"मम्मी, कल एकादशी! पारण 21 दिसंबर 7:10–9:13" — Mokshada Ekadashi + Gita Jayanti, Sun 20 Dec 2026:
Ekadashi tithi 10:09 PM Sat 19 Dec -> 8:14 PM Sun 20 Dec; parana Mon 21 Dec 7:10 AM - 9:13 AM
(Navbharat Live 'Mokshada Ekadashi 2026 ... पारण का सही समय'; Dainik Jagran MPCG gives Ujjain 7:07-9:14 and tithi end 8:15 PM;
Drik Panchang tithi 10:09 PM 19 Dec -> 8:14 PM 20 Dec as noted in trending_20261204_b_utpanna_ekadashi).
Gita Jayanti on the same day (Navbharat Live, Ajmer Astro, Dainik Jagran MPCG). Tradition: no rice/grains; fruits, milk OK.
Run inside this folder:  python3 ../tyohar_kit/tts.py hm_omega 1.2  ->  python3 ../tyohar_kit/build.py Trending_20261219_B
"""
import sys, math
sys.path.insert(0, '/home/claude/kitzz.ai/engine/episodes/tyohar_kit')
import kit
from kit import *
kit.PAD0, kit.PADE = 0.08, 0.08

LINES = [
    "मम्मी, कल एकादशी है! व्रत, परसों सुबह, नौ बजकर तेरह से पहले खोलना।",
    "कल, बीस दिसंबर, रविवार। मोक्षदा एकादशी, और गीता जयंती, एक ही दिन।",
    "मान्यता है, इसी दिन, कृष्ण ने अर्जुन को, गीता का उपदेश दिया था।",
    "पारण का समय, अभी सेव कर लो।",
    "पारण, इक्कीस दिसंबर, सोमवार सुबह। सात बजकर दस से, नौ बजकर तेरह तक।",
    "एकादशी तिथि, आज रात, दस बजकर नौ से शुरू। कल रात, आठ बजकर चौदह तक।",
    "परंपरा में, कल चावल नहीं। फल, दूध, साबूदाना, चलेगा।",
    "गीता जयंती पर, गीता का, एक अध्याय पढ़ना, शुभ माना जाता है।",
    "समय, नई दिल्ली का है। अपने शहर का पंचांग, ज़रूर देखें।",
    "ये रील, मम्मी को भेजो, जो कल व्रत रखेंगी। पारण, सोमवार, नौ बजकर तेरह से पहले।",
    "क्योंकि कल एकादशी है, और व्रत, सोमवार सुबह खुलेगा।",
]
CAPS = [
    ["मम्मी, कल एकादशी है!", "व्रत खोलना सोमवार सुबह", "9:13 से पहले"],
    ["कल 20 दिसंबर, रविवार", "मोक्षदा एकादशी", "+ गीता जयंती, एक ही दिन"],
    ["मान्यता: इसी दिन", "कृष्ण ने अर्जुन को", "गीता का उपदेश दिया"],
    ["पारण का समय", "अभी सेव कर लो"],
    ["पारण: 21 दिसंबर, सोमवार", "सुबह 7:10 से 9:13 तक"],
    ["एकादशी तिथि शुरू", "आज रात 10:09", "खत्म: कल रात 8:14"],
    ["परंपरा: कल चावल नहीं", "फल, दूध, साबूदाना — चलेगा"],
    ["गीता जयंती पर", "एक अध्याय पढ़ना", "शुभ माना जाता है"],
    ["समय: नई दिल्ली", "अपने शहर का पंचांग देखें"],
    ["ये रील मम्मी को भेजो", "जो कल व्रत रखेंगी", "पारण: सोमवार 9:13 से पहले"],
    ["कल एकादशी…", "व्रत सोमवार सुबह खुलेगा"],
]
BELLS = [1, 4, 7]
SCRATCH = [0.6, 1.0]

def big_nudge(c, tau, t0, _dur=None, T=0):
    dur = 4.5
    if t0 <= tau < t0 + dur:
        a = clamp((tau - t0) / 0.15) * clamp((t0 + dur - tau) / 0.25)
        bl = 0.75 + 0.25 * (0.5 + 0.5 * math.sin(T * 9))
        chip(c, "सेव करो: पारण 7:10–9:13", 495, 1327, 50, SAF, INK, a * bl,
             scale=(0.9 + 0.1 * back((tau - t0) / 0.3)) * (1 + 0.03 * math.sin(T * 9)), pad=(30, 16))
kit.nudge = big_nudge

def time_card(c, k, tau, y, t0, big="7:10 – 9:13", top="सोमवार सुबह · पारण", col=RED):
    a = clamp((tau - t0) / 0.15)
    if a <= 0: return
    k.shape(rrect(150, y - 110, 870, y + 110, 26), t0, t0 + 0.3, fill='#FFF6DA', w=7)
    draw_text(c, top, 510, y - 55, F_HB, 52, INK, alpha=a)
    draw_text(c, big, 510, y + 35, F_Y, 112, col, alpha=a, scale=0.8 + 0.2 * back((tau - t0) / 0.35), stroke=6, sfill=CREAM)

def halo(k, x, y, r, t0, t1, tt):
    k.shape(circ(x, y, r), t0, t1, fill=GOLDL, w=6)
    k.shape(circ(x, y, r * 0.72), t0 + 0.1, t1, fill='#FFF6DA', w=4, col=SAF)
    for j in range(16):
        a = j * math.pi / 8 + tt * 0.2
        k.shape(P(('M', x + r * 1.08 * math.cos(a), y + r * 1.08 * math.sin(a)),
                  ('L', x + r * 1.3 * math.cos(a), y + r * 1.3 * math.sin(a))), t0 + 0.2, t1, w=6, col=SAF)

def strike_x(k, x, y, r, t0, t1):
    k.shape(P(('M', x - r, y - r), ('L', x + r, y + r)), t0, t0 + (t1 - t0) / 2, w=12, col=RED)
    k.shape(P(('M', x + r, y - r), ('L', x - r, y + r)), t0 + (t1 - t0) / 2, t1, w=12, col=RED)

def s0(c, k, tau, T):   # HOOK: "tomorrow" + parana window on screen by 0.35 s
    headline(c, "मम्मी, कल एकादशी!", tau, 0.0, 340, 84, RED)
    time_card(c, k, tau, 560, 0.15, "7:10 – 9:13", "पारण · सोमवार सुबह")
    a = clamp((tau - 0.6) / 0.15)
    if a > 0: chip(c, "9:13 से पहले!", 510, 760, 60, INK, GOLDL, a, scale=0.85 + 0.15 * back((tau - 0.6) / 0.3), pad=(30, 12))
    diya(k, 540, 950, 0.9, 0.3, 0.9, T)

def s1(c, k, tau, T):
    ct = cap_times(1)
    headline(c, "मोक्षदा एकादशी", tau, 0.0, 340, 88, RED)
    mini_card(c, k, tau, 300, 640, "20", "रविवार", "कल", RED, 0.1)
    label(c, "मार्गशीर्ष शुक्ल", 720, 580, tau, ct[1][0], 46, SAF, INK)
    label(c, "+ गीता जयंती", 720, 690, tau, ct[2][0], 52, GRN, CREAM)
    for m in (190, 540, 870): marigold(k, m, 960, 34, 0.4 + m / 3000, 1.0)

def s2(c, k, tau, T):
    ct = cap_times(2)
    headline(c, "गीता जयंती", tau, 0.0, 340, 92, RED)
    wheel(k, 540, 560, 120, 0.1, 0.8, T)
    book(k, 540, 640, ct[1][0], ct[1][0] + 0.8, tau)
    label(c, "मान्यता: इसी दिन", 520, 925, tau, ct[0][0] + 0.2, 50, CREAM, INK)
    label(c, "गीता का उपदेश", 520, 1020, tau, ct[2][0], 54, SAF, INK)

def s3(c, k, tau, T):
    headline(c, "सेव कर लो!", tau, 0.0, 340, 96, RED)
    time_card(c, k, tau, 600, 0.1, "7:10 – 9:13", "पारण · 21 दिसंबर, सोमवार")
    sun(k, 540, 900, 70, 0.4, 1.0, T, face=False)

def s4(c, k, tau, T):
    ct = cap_times(4)
    headline(c, "पारण कब?", tau, 0.0, 340, 92, RED)
    mini_card(c, k, tau, 270, 620, "21", "सोमवार", "पारण", SAF, 0.1)
    sun(k, 720, 560, 80, 0.4, 1.0, T, face=False)
    label(c, "सुबह", 720, 720, tau, ct[0][0] + 0.8, 52, CREAM, INK)
    time_card(c, k, tau, 900, ct[1][0], "7:10 – 9:13", "नई दिल्ली")

def s5(c, k, tau, T):
    ct = cap_times(5)
    headline(c, "एकादशी तिथि", tau, 0.0, 340, 88, RED)
    crescent(k, 540, 540, 100, 0.1, 0.7)
    label(c, "शुरू: आज रात 10:09", 510, 730, tau, ct[1][0], 56, SAF, INK)
    time_card(c, k, tau, 920, ct[2][0], "8:14", "खत्म: कल रात", IND)

def s6(c, k, tau, T):
    ct = cap_times(6)
    headline(c, "कल क्या खाएँ?", tau, 0.0, 340, 88, RED)
    bowl(k, 300, 640, 1.1, 0.1, 0.6, item='#F4F1E6', n=9)
    label(c, "चावल", 300, 800, tau, 0.4, 50, CREAM, INK)
    st = ct[0][1] if len(ct[0]) > 1 else 0.8
    strike_x(k, 300, 620, 120, st * 0.6, st * 0.6 + 0.4)
    bowl(k, 740, 640, 1.1, ct[1][0], ct[1][0] + 0.5, item='#E8A33D', n=7)
    label(c, "फल · दूध · साबूदाना", 520, 960, tau, ct[1][0] + 0.2, 52, GRN, CREAM)

def s7(c, k, tau, T):
    ct = cap_times(7)
    headline(c, "गीता जयंती पर", tau, 0.0, 340, 88, INK)
    book(k, 540, 600, 0.1, 0.9, tau)
    shankh(k, 230, 930, 0.8, 0.5, 1.1)
    label(c, "एक अध्याय पढ़ें", 640, 960, tau, ct[1][0], 56, SAF, INK)
    for m in (160, 880): marigold(k, m, 1010, 30, 0.4, 0.9)

def s8(c, k, tau, T):
    ct = cap_times(8)
    headline(c, "एक ज़रूरी बात", tau, 0.0, 340, 88, RED)
    diya(k, 540, 640, 1.4, 0.1, 0.8, T)
    label(c, "समय: नई दिल्ली", 520, 860, tau, 0.3, 50, CREAM, INK)
    label(c, "अपने शहर का पंचांग देखें", 520, 960, tau, ct[1][0], 50, SAF, INK)

def s9(c, k, tau, T):   # main SEND ask + blinking SAVE chip inside the safe zone (arrow left of x 920)
    ct = cap_times(9)
    a = clamp((tau - 0.05) / 0.2)
    if a > 0:
        r = skia.Rect(110, 320, 900, 1010)
        c.drawRRect(skia.RRect.MakeRectXY(r.makeOffset(10, 12), 34, 34), skia.Paint(AntiAlias=True, Color=C(INK, 255 * a)))
        c.drawRRect(skia.RRect.MakeRectXY(r, 34, 34), skia.Paint(AntiAlias=True, Color=C('#FFF6DA', 255 * a)))
        c.drawRRect(skia.RRect.MakeRectXY(r, 34, 34), skia.Paint(AntiAlias=True, Color=C(RED, 255 * a), Style=skia.Paint.kStroke_Style, StrokeWidth=8))
    headline(c, "मम्मी को भेजो", tau, 0.1, 420, 96, RED)
    draw_text(c, "जो कल व्रत रखेंगी", 505, 535, F_HB, 58, INK, alpha=clamp((tau - ct[1][0]) / 0.2))
    draw_text(c, "पारण: सोमवार 9:13 से पहले", 505, 625, F_Y, 58, RED, alpha=clamp((tau - ct[2][0]) / 0.2))
    b = clamp((tau - 0.4) / 0.2)
    if b > 0:
        bl = 0.7 + 0.3 * (0.5 + 0.5 * math.sin(T * 9))
        chip(c, "सेव करो: 7:10–9:13", 470, 750, 52, SAF, INK, b * bl, scale=1 + 0.03 * math.sin(T * 9), pad=(28, 14))
    diya(k, 330, 905, 0.7, 0.3, 0.8, T)
    label(c, "+ गीता जयंती", 600, 920, tau, 0.6, 44, GRN, CREAM)
    k.shape(P(('M', 790, 860), ('Q', 860, 830, 885, 770)), 0.6, 1.0, w=9, col=RED)
    k.shape(P(('M', 855, 762), ('L', 889, 766), ('L', 883, 800)), 0.95, 1.1, w=9, col=RED)

def s10(c, k, tau, T):
    headline(c, "मम्मी, कल एकादशी!", tau, 0.0, 340, 84, RED)
    time_card(c, k, tau, 580, 0.1, "7:10 – 9:13", "व्रत खुलेगा सोमवार सुबह")
    diya(k, 540, 900, 0.9, 0.2, 0.8, T)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]

if __name__ == '__main__':
    kit.init('durs.json', CAPS, SCENES, nudge_frac=None)
    kit.NUDGE_AT = kit.START[3]
    kit.main()
