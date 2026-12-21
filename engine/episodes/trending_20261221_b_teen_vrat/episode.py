"""Trending Today · Kaam Ki Khabar (Reel B) · Mon 21 Dec 2026 · posts 3:43 PM IST · Kalamkari Ink (Hindi).
"मम्मी, आज सोम प्रदोष! इस हफ्ते 3 व्रत" — the week's three big vrats (New Delhi timings):
1. Som Pradosh, Mon 21 Dec 2026 — last Pradosh of 2026; trayodashi 5:36 PM 21 Dec -> 2:23 PM 22 Dec;
   pradosh kaal puja 6:06 PM - 8:42 PM (Navbharat Live 'Som Pradosh Vrat 2026'; tithi times match Prokerala).
2. Margashirsha Purnima, Wed 23 Dec 2026 — last Purnima of 2026; tithi 10:47 AM 23 Dec -> 6:57 AM 24 Dec; moonrise 4:41 PM
   (Drik Panchang 2026 page; Navbharat Live 'Margashirsha Purnima 2026'; Prokerala lists Purnima Vrat 23 Dec).
3. Akhuratha Sankashti Chaturthi, Sat 26 Dec 2026 (Drik Panchang via Hindutone; Prokerala 26 Dec; Hindu Blog 26 Dec).
   Moonrise sources disagree (8:19 vs 8:40 PM) -> not shown; reel only says the fast is broken after moonrise.
Run inside this folder:  python3 ../tyohar_kit/tts.py hm_omega 1.2  ->  python3 ../tyohar_kit/build.py Trending_20261221_B
"""
import sys, math
sys.path.insert(0, '/home/claude/kitzz.ai/engine/episodes/tyohar_kit')
import kit
from kit import *
kit.PAD0, kit.PADE = 0.08, 0.08

LINES = [
    "मम्मी, आज सोम प्रदोष है! पूजा, आज शाम, छह बजकर छह मिनट से।",
    "और इस हफ्ते, तीन बड़े व्रत हैं। तीनों, नोट कर लो।",
    "एक। आज, इक्कीस दिसंबर, सोमवार। साल का, आखिरी प्रदोष। पूजा, शाम छह बजकर छह से, आठ बजकर बयालीस तक।",
    "सेव कर लो, बाकी दो, आ रहे हैं।",
    "दो। तेईस दिसंबर, बुधवार। मार्गशीर्ष पूर्णिमा, साल की, आखिरी पूर्णिमा। चाँद, शाम चार बजकर इकतालीस पर।",
    "तीन। छब्बीस दिसंबर, शनिवार। अखुरथ संकष्टी चतुर्थी। व्रत, चाँद देखकर, खुलता है।",
    "समय, नई दिल्ली का है। अपने शहर का पंचांग, ज़रूर देखें।",
    "ये रील, मम्मी को भेजो, जो हर व्रत की तारीख, पूछती हैं। या फ़ैमिली ग्रुप में, डाल दो।",
    "और पहला व्रत, आज ही है। सोम प्रदोष, शाम छह बजे से।",
]
CAPS = [
    ["मम्मी, आज सोम प्रदोष!", "पूजा: आज शाम 6:06 से"],
    ["इस हफ्ते 3 बड़े व्रत", "तीनों नोट कर लो"],
    ["1. आज 21 दिसंबर, सोमवार", "साल का आखिरी प्रदोष", "पूजा: शाम 6:06 – 8:42"],
    ["सेव कर लो", "बाकी दो आ रहे हैं"],
    ["2. 23 दिसंबर, बुधवार", "मार्गशीर्ष पूर्णिमा", "साल की आखिरी पूर्णिमा", "चंद्रोदय: शाम 4:41"],
    ["3. 26 दिसंबर, शनिवार", "अखुरथ संकष्टी चतुर्थी", "व्रत चाँद देखकर खुलता है"],
    ["समय: नई दिल्ली", "अपने शहर का पंचांग देखें"],
    ["ये रील मम्मी को भेजो", "जो हर व्रत की तारीख पूछती हैं", "या फ़ैमिली ग्रुप में डाल दो"],
    ["पहला व्रत आज ही!", "सोम प्रदोष: शाम 6:06 से"],
]
BELLS = [2, 4, 5]
SCRATCH = [0.6, 1.0]

def big_nudge(c, tau, t0, _dur=None, T=0):
    dur = 4.5
    if t0 <= tau < t0 + dur:
        a = clamp((tau - t0) / 0.15) * clamp((t0 + dur - tau) / 0.25)
        bl = 0.75 + 0.25 * (0.5 + 0.5 * math.sin(T * 9))
        chip(c, "सेव करो: 21 · 23 · 26 दिसंबर", 495, 1327, 48, SAF, INK, a * bl,
             scale=(0.9 + 0.1 * back((tau - t0) / 0.3)) * (1 + 0.03 * math.sin(T * 9)), pad=(30, 16))
kit.nudge = big_nudge

def time_card(c, k, tau, y, t0, big="6:06 – 8:42", top="आज शाम · प्रदोष काल", col=RED):
    a = clamp((tau - t0) / 0.15)
    if a <= 0: return
    k.shape(rrect(150, y - 110, 870, y + 110, 26), t0, t0 + 0.3, fill='#FFF6DA', w=7)
    draw_text(c, top, 510, y - 55, F_HB, 52, INK, alpha=a)
    draw_text(c, big, 510, y + 35, F_Y, 112, col, alpha=a, scale=0.8 + 0.2 * back((tau - t0) / 0.35), stroke=6, sfill=CREAM)

def num_badge(c, n, x, y, tau, t0, col=RED):
    a = clamp((tau - t0) / 0.15)
    if a > 0: chip(c, f"{n}/3", x, y, 46, col, CREAM, a, scale=0.85 + 0.15 * back((tau - t0) / 0.3), pad=(22, 8))

def s0(c, k, tau, T):   # HOOK: "today" + puja window on screen by ~0.3 s
    headline(c, "मम्मी, आज सोम प्रदोष!", tau, 0.0, 340, 80, RED)
    time_card(c, k, tau, 560, 0.12, "6:06 – 8:42", "आज शाम · पूजा का समय")
    a = clamp((tau - 0.6) / 0.15)
    if a > 0: chip(c, "साल का आखिरी प्रदोष", 510, 760, 56, INK, GOLDL, a, scale=0.85 + 0.15 * back((tau - 0.6) / 0.3), pad=(30, 12))
    trishul(k, 200, 1000, 0.5, 0.3, 0.9)
    diya(k, 690, 960, 0.8, 0.4, 0.9, T)

def s1(c, k, tau, T):
    ct = cap_times(1)
    headline(c, "इस हफ्ते 3 बड़े व्रत", tau, 0.0, 340, 84, RED)
    for j, (x, num, l1, l2, col) in enumerate([(230, "21", "सोमवार", "प्रदोष", RED), (510, "23", "बुधवार", "पूर्णिमा", SAF), (790, "26", "शनिवार", "संकष्टी", GRN)]):
        mini_card(c, k, tau, x, 640, num, l1, l2, col, 0.1 + j * 0.35)
    label(c, "नोट कर लो!", 510, 920, tau, ct[1][0], 58, SAF, INK)

def s2(c, k, tau, T):
    ct = cap_times(2)
    headline(c, "सोम प्रदोष · आज", tau, 0.0, 340, 84, RED)
    num_badge(c, 1, 820, 440, tau, 0.1)
    mini_card(c, k, tau, 270, 610, "21", "सोमवार", "आज", RED, 0.1)
    trishul(k, 640, 690, 0.45, 0.2, 0.8)
    crescent(k, 820, 520, 50, 0.4, 0.9)
    label(c, "साल का आखिरी प्रदोष", 520, 830, tau, ct[1][0], 52, GOLDL, INK)
    time_card(c, k, tau, 970, ct[2][0], "6:06 – 8:42", "पूजा · शाम")

def s3(c, k, tau, T):
    headline(c, "सेव कर लो!", tau, 0.0, 340, 96, RED)
    for j, (x, num, l1, l2, col) in enumerate([(230, "21", "सोमवार", "प्रदोष", RED), (510, "23", "बुधवार", "?", SAF), (790, "26", "शनिवार", "?", GRN)]):
        mini_card(c, k, tau, x, 640, num, l1, l2, col, 0.05 + j * 0.1)
    label(c, "बाकी दो आ रहे हैं…", 510, 930, tau, 0.4, 52, CREAM, INK)

def s4(c, k, tau, T):
    ct = cap_times(4)
    headline(c, "मार्गशीर्ष पूर्णिमा", tau, 0.0, 340, 84, RED)
    num_badge(c, 2, 820, 440, tau, 0.1, SAF)
    mini_card(c, k, tau, 270, 610, "23", "बुधवार", "पूर्णिमा", SAF, 0.1)
    full_moon(k, 700, 590, 110, 0.3, 0.9)
    label(c, "साल की आखिरी पूर्णिमा", 520, 830, tau, ct[2][0], 52, GOLDL, INK)
    time_card(c, k, tau, 970, ct[3][0], "4:41", "चंद्रोदय · शाम", IND)

def s5(c, k, tau, T):
    ct = cap_times(5)
    headline(c, "अखुरथ संकष्टी", tau, 0.0, 340, 90, RED)
    num_badge(c, 3, 820, 440, tau, 0.1, GRN)
    mini_card(c, k, tau, 270, 610, "26", "शनिवार", "चतुर्थी", GRN, 0.1)
    modak_thali(k, 700, 680, 1.1, 0.3, 0.9)
    crescent(k, 760, 500, 55, ct[2][0], ct[2][0] + 0.5)
    label(c, "संकष्टी चतुर्थी", 520, 860, tau, ct[1][0], 54, SAF, INK)
    label(c, "व्रत: चाँद देखकर खुलता है", 520, 970, tau, ct[2][0], 50, GRN, CREAM)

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
    draw_text(c, "जो हर व्रत की तारीख पूछती हैं", 505, 535, F_HB, 54, INK, alpha=clamp((tau - ct[1][0]) / 0.2))
    draw_text(c, "या फ़ैमिली ग्रुप में डाल दो", 505, 620, F_Y, 54, RED, alpha=clamp((tau - ct[2][0]) / 0.2))
    b = clamp((tau - 0.4) / 0.2)
    if b > 0:
        bl = 0.7 + 0.3 * (0.5 + 0.5 * math.sin(T * 9))
        chip(c, "सेव करो: 21 · 23 · 26 दिसंबर", 490, 745, 50, SAF, INK, b * bl, scale=1 + 0.03 * math.sin(T * 9), pad=(28, 14))
    diya(k, 330, 905, 0.7, 0.3, 0.8, T)
    label(c, "प्रदोष · पूर्णिमा · संकष्टी", 560, 920, tau, 0.6, 40, GRN, CREAM)
    k.shape(P(('M', 790, 860), ('Q', 860, 830, 885, 770)), 0.6, 1.0, w=9, col=RED)
    k.shape(P(('M', 855, 762), ('L', 889, 766), ('L', 883, 800)), 0.95, 1.1, w=9, col=RED)

def s8(c, k, tau, T):
    headline(c, "पहला व्रत आज ही!", tau, 0.0, 340, 86, RED)
    time_card(c, k, tau, 580, 0.1, "6:06 – 8:42", "सोम प्रदोष · आज शाम")
    trishul(k, 540, 985, 0.55, 0.2, 0.8)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]

if __name__ == '__main__':
    kit.init('durs.json', CAPS, SCENES, nudge_frac=None)
    kit.NUDGE_AT = kit.START[3]
    kit.main()
