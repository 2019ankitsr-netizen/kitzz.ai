"""Trending Today · Kaam Ki Khabar (Reel B) · Fri 4 Dec 2026 · posts 3:43 PM IST · Kalamkari Ink (Hindi).
"मम्मी, आज एकादशी! व्रत खोलो कल 6:59–9:04" — Utpanna Ekadashi today + parana window tomorrow (New Delhi, Drik Panchang):
Ekadashi tithi 11:03 PM 3 Dec -> 11:44 PM 4 Dec; parana Sat 5 Dec 6:59 AM - 9:04 AM; Dwadashi ends 12:51 AM 6 Dec
(Daily Jagran 'Utpanna Ekadashi 2026 correct date', citing Drik Panchang; drikpanchang.com/vrats/ekadashidates.html?year=2026).
Next: Mokshada Ekadashi Sun 20 Dec 2026 (Drik: 10:09 PM 19 Dec -> 8:14 PM 20 Dec), traditionally also Gita Jayanti.
Belief: Devi Ekadashi appeared on this day (Margashirsha Krishna Ekadashi) -> the traditional day to begin Ekadashi vrats.
Run inside this folder:  python3 ../tyohar_kit/tts.py hm_omega 1.3  ->  python3 ../tyohar_kit/build.py Trending_20261204_B
"""
import sys, math
sys.path.insert(0, '/home/claude/kitzz.ai/engine/episodes/tyohar_kit')
import kit
from kit import *
kit.PAD0, kit.PADE = 0.08, 0.08

LINES = [
    "मम्मी, आज एकादशी है! व्रत, कल सुबह, नौ बजकर चार से पहले खोलना।",
    "आज, चार दिसंबर, शुक्रवार। उत्पन्ना एकादशी।",
    "मान्यता है, आज देवी एकादशी प्रकट हुईं। इसलिए, व्रत शुरू करने का, ये पहला दिन है।",
    "पारण का समय, अभी सेव कर लो।",
    "पारण, कल, शनिवार सुबह। छह बजकर उनसठ से, नौ बजकर चार तक।",
    "एकादशी तिथि, आज रात, ग्यारह बजकर चवालीस तक।",
    "परंपरा में, आज चावल नहीं। फल, दूध, साबूदाना, चलेगा।",
    "अगली एकादशी, बीस दिसंबर। मोक्षदा एकादशी, और गीता जयंती।",
    "समय, नई दिल्ली का है। अपना पंचांग, ज़रूर देखें।",
    "ये रील, मम्मी को भेजो, जो आज व्रत पर हैं। पारण, कल नौ बजकर चार से पहले।",
    "क्योंकि आज एकादशी है, और व्रत, कल सुबह खुलेगा।",
]
CAPS = [
    ["मम्मी, आज एकादशी है!", "व्रत खोलो कल सुबह", "9:04 से पहले"],
    ["आज 4 दिसंबर, शुक्रवार", "उत्पन्ना एकादशी"],
    ["मान्यता: आज प्रकट हुईं", "देवी एकादशी", "व्रत शुरू करने का पहला दिन"],
    ["पारण का समय", "अभी सेव कर लो"],
    ["पारण: कल, शनिवार सुबह", "6:59 से 9:04 तक"],
    ["एकादशी तिथि", "आज रात 11:44 तक"],
    ["परंपरा: आज चावल नहीं", "फल, दूध, साबूदाना — चलेगा"],
    ["अगली: 20 दिसंबर", "मोक्षदा एकादशी", "+ गीता जयंती"],
    ["समय: नई दिल्ली", "अपना पंचांग ज़रूर देखें"],
    ["ये रील मम्मी को भेजो", "जो आज व्रत पर हैं", "पारण: कल 9:04 से पहले"],
    ["आज एकादशी…", "व्रत कल सुबह खुलेगा"],
]
BELLS = [1, 4, 7]
SCRATCH = [0.6, 1.0]

def big_nudge(c, tau, t0, _dur=None, T=0):
    dur = 4.5
    if t0 <= tau < t0 + dur:
        a = clamp((tau - t0) / 0.15) * clamp((t0 + dur - tau) / 0.25)
        bl = 0.75 + 0.25 * (0.5 + 0.5 * math.sin(T * 9))
        chip(c, "सेव करो: पारण 6:59–9:04", 495, 1327, 50, SAF, INK, a * bl,
             scale=(0.9 + 0.1 * back((tau - t0) / 0.3)) * (1 + 0.03 * math.sin(T * 9)), pad=(30, 16))
kit.nudge = big_nudge

def time_card(c, k, tau, y, t0, big="6:59 – 9:04", top="कल सुबह · पारण", col=RED):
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

def s0(c, k, tau, T):   # HOOK: "today" + parana window on screen by 0.35 s
    headline(c, "मम्मी, आज एकादशी!", tau, 0.0, 340, 84, RED)
    time_card(c, k, tau, 560, 0.15, "6:59 – 9:04", "व्रत खोलो कल सुबह")
    a = clamp((tau - 0.6) / 0.15)
    if a > 0: chip(c, "9:04 से पहले!", 510, 760, 60, INK, GOLDL, a, scale=0.85 + 0.15 * back((tau - 0.6) / 0.3), pad=(30, 12))
    diya(k, 540, 950, 0.9, 0.3, 0.9, T)

def s1(c, k, tau, T):
    ct = cap_times(1)
    headline(c, "उत्पन्ना एकादशी", tau, 0.0, 340, 88, RED)
    mini_card(c, k, tau, 330, 640, "4", "शुक्रवार", "आज", RED, 0.1)
    label(c, "मार्गशीर्ष", 720, 580, tau, ct[1][0], 48, SAF, INK)
    label(c, "कृष्ण पक्ष", 720, 680, tau, ct[1][0] + 0.2, 48, CREAM, INK)
    for m in (190, 540, 870): marigold(k, m, 960, 34, 0.4 + m / 3000, 1.0)

def s2(c, k, tau, T):
    ct = cap_times(2)
    headline(c, "देवी एकादशी", tau, 0.0, 340, 88, RED)
    halo(k, 540, 640, 150, 0.1, 0.9, T)
    diya(k, 540, 680, 1.1, 0.3, 1.0, T)
    label(c, "मान्यता: आज प्रकट हुईं", 520, 870, tau, ct[1][0], 50, CREAM, INK)
    label(c, "व्रत शुरू करने का पहला दिन", 500, 970, tau, ct[2][0], 50, SAF, INK)

def s3(c, k, tau, T):
    headline(c, "सेव कर लो!", tau, 0.0, 340, 96, RED)
    time_card(c, k, tau, 600, 0.1, "6:59 – 9:04", "पारण · 5 दिसंबर, शनिवार")
    sun(k, 540, 900, 70, 0.4, 1.0, T, face=False)

def s4(c, k, tau, T):
    ct = cap_times(4)
    headline(c, "पारण कब?", tau, 0.0, 340, 92, RED)
    mini_card(c, k, tau, 270, 620, "5", "शनिवार", "पारण", SAF, 0.1)
    sun(k, 720, 560, 80, 0.4, 1.0, T, face=False)
    label(c, "सुबह", 720, 720, tau, ct[0][0] + 0.8, 52, CREAM, INK)
    time_card(c, k, tau, 900, ct[1][0], "6:59 – 9:04", "नई दिल्ली")

def s5(c, k, tau, T):
    ct = cap_times(5)
    headline(c, "एकादशी तिथि", tau, 0.0, 340, 88, RED)
    crescent(k, 540, 590, 110, 0.1, 0.7)
    time_card(c, k, tau, 880, ct[1][0], "11:44", "आज रात तक", IND)

def s6(c, k, tau, T):
    ct = cap_times(6)
    headline(c, "आज क्या खाएँ?", tau, 0.0, 340, 88, RED)
    bowl(k, 300, 640, 1.1, 0.1, 0.6, item='#F4F1E6', n=9)
    label(c, "चावल", 300, 800, tau, 0.4, 50, CREAM, INK)
    strike_x(k, 300, 620, 120, ct[0][1] if len(ct[0]) > 1 else 0.8, (ct[0][1] if len(ct[0]) > 1 else 0.8) + 0.4)
    bowl(k, 740, 640, 1.1, ct[1][0], ct[1][0] + 0.5, item='#E8A33D', n=7)
    label(c, "फल · दूध · साबूदाना", 600, 960, tau, ct[1][0] + 0.2, 52, GRN, CREAM)

def s7(c, k, tau, T):
    ct = cap_times(7)
    headline(c, "अगली एकादशी", tau, 0.0, 340, 88, INK)
    mini_card(c, k, tau, 230, 640, "20", "रविवार", "मोक्षदा", GRN, 0.1)
    book(k, 700, 600, ct[2][0], ct[2][0] + 0.8, tau)
    label(c, "+ गीता जयंती", 680, 880, tau, ct[2][0] + 0.3, 52, SAF, INK)
    for m in (160, 900): marigold(k, m, 1000, 30, 0.4, 0.9)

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
    draw_text(c, "जो आज व्रत पर हैं", 505, 535, F_HB, 58, INK, alpha=clamp((tau - ct[1][0]) / 0.2))
    draw_text(c, "पारण: कल 9:04 से पहले", 505, 625, F_Y, 62, RED, alpha=clamp((tau - ct[2][0]) / 0.2))
    b = clamp((tau - 0.4) / 0.2)
    if b > 0:
        bl = 0.7 + 0.3 * (0.5 + 0.5 * math.sin(T * 9))
        chip(c, "सेव करो: 6:59–9:04", 470, 750, 52, SAF, INK, b * bl, scale=1 + 0.03 * math.sin(T * 9), pad=(28, 14))
    diya(k, 330, 905, 0.7, 0.3, 0.8, T)
    mini_card_small = None
    label(c, "अगली: 20 दिसंबर", 600, 920, tau, 0.6, 44, GRN, CREAM)
    k.shape(P(('M', 790, 860), ('Q', 860, 830, 885, 770)), 0.6, 1.0, w=9, col=RED)
    k.shape(P(('M', 855, 762), ('L', 889, 766), ('L', 883, 800)), 0.95, 1.1, w=9, col=RED)

def s10(c, k, tau, T):
    headline(c, "मम्मी, आज एकादशी!", tau, 0.0, 340, 84, RED)
    time_card(c, k, tau, 580, 0.1, "6:59 – 9:04", "व्रत खुलेगा कल सुबह")
    diya(k, 540, 900, 0.9, 0.2, 0.8, T)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]

if __name__ == '__main__':
    kit.init('durs.json', CAPS, SCENES, nudge_frac=None)
    kit.NUDGE_AT = kit.START[3]
    kit.main()
