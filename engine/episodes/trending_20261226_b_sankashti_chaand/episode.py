"""Trending Today · Kaam Ki Khabar (Reel B) · Sat 26 Dec 2026 · posts 3:43 PM IST · Kalamkari Ink (Hindi).
"मम्मी, आज संकष्टी! चाँद रात 8:18 पर" — Akhuratha Sankashti Chaturthi today, the last Sankashti of 2026.
Facts (verified, New Delhi):
- Akhuratha Sankashti, Sat 26 Dec 2026; chaturthi tithi 8:05 PM 26 Dec -> 5:13 PM 27 Dec; moonrise 8:18 PM
  (astrologger.in/panchang/sankashti-chaturthi/december-2026; muhuratchoghadiya.com moonrise 8:19 PM Delhi;
  Dainik Jagran MPCG: same tithi times, Ujjain moonrise 8:29 PM -> city times differ, said on screen)
- Ritual: after moonrise, arghya to Chandra Dev, then Ganesh aarti, then the fast is opened (Dainik Jagran MPCG puja vidhi)
- Next Sankashti = Sakat Chauth (Lambodara), Mon 25 Jan 2027 (hindutone.com sakat-chauth-2027; bhaktibharat.com sakat-chauth)
  -> so today is the last Sankashti of 2026.
Run inside this folder:  python3 ../tyohar_kit/tts.py hm_omega 1.3  ->  python3 ../tyohar_kit/build.py Trending_20261226_B
"""
import sys, math
sys.path.insert(0, '/home/claude/kitzz.ai/engine/episodes/tyohar_kit')
import kit
from kit import *
kit.PAD0, kit.PADE = 0.08, 0.08

LINES = [
    "मम्मी, आज संकष्टी है! चाँद, आज रात, आठ बजकर अठारह मिनट पर।",
    "अखुरथ संकष्टी चतुर्थी, साल की, आखिरी संकष्टी। तीन बातें, नोट कर लो।",
    "एक। चतुर्थी तिथि, आज शाम, आठ बजकर पाँच पर, शुरू होगी। और चाँद, आठ बजकर अठारह पर। इसीलिए, व्रत आज है।",
    "सेव कर लो, अगली तारीख भी, आ रही है।",
    "दो। चाँद निकलने के बाद, चंद्र देव को, अर्घ्य दो। फिर, गणेश जी की आरती, और फिर, व्रत खोलो।",
    "तीन। अगली संकष्टी, सकट चौथ, पच्चीस जनवरी, सोमवार को है।",
    "समय, नई दिल्ली का है। अपने शहर का पंचांग, ज़रूर देखें।",
    "ये रील, मम्मी को भेजो, जो छत पर, चाँद का इंतज़ार करती हैं। या फ़ैमिली ग्रुप में, डाल दो।",
    "क्योंकि आज संकष्टी है, और चाँद, आठ बजकर अठारह पर।",
]
CAPS = [
    ["मम्मी, आज संकष्टी है!", "चाँद: आज रात 8:18"],
    ["अखुरथ संकष्टी चतुर्थी", "साल की आखिरी संकष्टी!", "3 बातें नोट कर लो"],
    ["1. चतुर्थी: आज शाम 8:05 से", "चाँद: रात 8:18 पर", "इसलिए व्रत आज!"],
    ["सेव कर लो", "अगली तारीख भी आ रही है"],
    ["2. चाँद को अर्घ्य", "फिर गणेश जी की आरती", "फिर व्रत खोलो"],
    ["3. अगली संकष्टी: सकट चौथ", "25 जनवरी, सोमवार"],
    ["समय: नई दिल्ली", "अपने शहर का पंचांग देखें"],
    ["ये रील मम्मी को भेजो", "जो छत पर चाँद का इंतज़ार करती हैं", "या फ़ैमिली ग्रुप में डाल दो"],
    ["आज संकष्टी!", "चाँद: रात 8:18"],
]
BELLS = [0, 2, 5]
SCRATCH = [1.0, 1.6]
SAVE_TXT = "सेव: चाँद 8:18 · सकट 25 जनवरी"

def big_nudge(c, tau, t0, _dur=None, T=0):
    dur = 4.5
    if t0 <= tau < t0 + dur:
        a = clamp((tau - t0) / 0.15) * clamp((t0 + dur - tau) / 0.25)
        bl = 0.75 + 0.25 * (0.5 + 0.5 * math.sin(T * 9))
        chip(c, "सेव कर लो: अगली तारीख आ रही है", 495, 1327, 46, SAF, INK, a * bl,
             scale=(0.9 + 0.1 * back((tau - t0) / 0.3)) * (1 + 0.03 * math.sin(T * 9)), pad=(28, 16))
kit.nudge = big_nudge

def time_card(c, k, tau, y, t0, big="8:18", top="आज रात · चंद्रोदय", col=IND):
    a = clamp((tau - t0) / 0.15)
    if a <= 0: return
    k.shape(rrect(150, y - 110, 870, y + 110, 26), t0, t0 + 0.3, fill='#FFF6DA', w=7)
    draw_text(c, top, 510, y - 55, F_HB, 52, INK, alpha=a)
    draw_text(c, big, 510, y + 35, F_Y, 120, col, alpha=a, scale=0.8 + 0.2 * back((tau - t0) / 0.35), stroke=6, sfill=CREAM)

def num_badge(c, n, x, y, tau, t0, col=RED):
    a = clamp((tau - t0) / 0.15)
    if a > 0: chip(c, f"{n}/3", x, y, 46, col, CREAM, a, scale=0.85 + 0.15 * back((tau - t0) / 0.3), pad=(22, 8))

def timeline(c, k, tau, y, t0):
    """evening timeline 7 PM -> 9 PM with the 8:05 (tithi) and 8:18 (moon) marks"""
    x0, x1 = 160, 860
    xs = lambda h, m: x0 + (x1 - x0) * ((h - 19) * 60 + m) / 120
    k.shape(P(('M', x0, y), ('L', x1, y)), t0, t0 + 0.5, w=9, col=INK)
    for h in (19, 20, 21):
        k.shape(P(('M', xs(h, 0), y - 18), ('L', xs(h, 0), y + 18)), t0 + 0.2, t0 + 0.4, w=6, col=INK)
        a = clamp((tau - t0 - 0.3) / 0.2)
        if a > 0: draw_text(c, f"{h - 12} बजे", xs(h, 0), y + 52, F_HB, 40, INK, alpha=a)
    for (h, m, txt, col, dy, t1) in [(20, 5, "8:05 चतुर्थी", RED, -70, 0.5), (20, 18, "8:18 चाँद", IND, -165, 1.4)]:
        a = clamp((tau - t0 - t1) / 0.2)
        if a > 0:
            k.shape(P(('M', xs(h, m), y), ('L', xs(h, m), y + dy + 30)), t0 + t1, t0 + t1 + 0.2, w=6, col=col)
            chip(c, txt, xs(h, m) + (-100 if m == 5 else 110), y + dy, 46, col, CREAM, a, scale=0.85 + 0.15 * back((tau - t0 - t1) / 0.3), pad=(18, 8))

def s0(c, k, tau, T):   # HOOK: "today" + moonrise time on screen by ~0.2 s
    headline(c, "मम्मी, आज संकष्टी!", tau, 0.0, 340, 86, RED)
    time_card(c, k, tau, 560, 0.1, "8:18", "आज रात · चाँद निकलेगा")
    a = clamp((tau - 0.6) / 0.15)
    if a > 0: chip(c, "साल की आखिरी संकष्टी", 510, 760, 56, INK, GOLDL, a, scale=0.85 + 0.15 * back((tau - 0.6) / 0.3), pad=(30, 12))
    full_moon(k, 230, 940, 75, 0.4, 0.9)
    modak_thali(k, 640, 960, 1.0, 0.5, 1.0)

def s1(c, k, tau, T):
    ct = cap_times(1)
    headline(c, "अखुरथ संकष्टी चतुर्थी", tau, 0.0, 340, 78, RED)
    mini_card(c, k, tau, 270, 600, "26", "शनिवार", "आज", RED, 0.1)
    modak_thali(k, 690, 640, 1.2, 0.3, 0.9)
    label(c, "साल की आखिरी संकष्टी!", 510, 850, tau, ct[1][0], 56, GOLDL, INK)
    label(c, "3 बातें · नोट कर लो", 510, 960, tau, ct[2][0], 52, SAF, INK)

def s2(c, k, tau, T):
    ct = cap_times(2)
    headline(c, "व्रत आज क्यों?", tau, 0.0, 340, 88, RED)
    num_badge(c, 1, 830, 440, tau, 0.1)
    full_moon(k, 260, 540, 65, ct[1][0], ct[1][0] + 0.5)
    timeline(c, k, tau, 780, 0.2)
    label(c, "चतुर्थी + चाँद = आज ही व्रत", 510, 980, tau, ct[2][0], 52, GRN, CREAM)

def s3(c, k, tau, T):
    headline(c, "सेव कर लो!", tau, 0.0, 340, 96, RED)
    for j, (x, num, l1, l2, col, hdr) in enumerate([(300, "26", "आज", "8:18", RED, "दिसंबर"), (720, "?", "अगली", "संकष्टी", GRN, "जनवरी")]):
        mini_card(c, k, tau, x, 640, num, l1, l2, col, 0.05 + j * 0.15, hdr=hdr)
    label(c, "अगली तारीख आ रही है…", 510, 930, tau, 0.4, 52, CREAM, INK)

def s4(c, k, tau, T):
    ct = cap_times(4)
    headline(c, "व्रत कैसे खोलें", tau, 0.0, 340, 88, RED)
    num_badge(c, 2, 830, 440, tau, 0.1, SAF)
    full_moon(k, 760, 560, 70, 0.1, 0.6)
    lota(k, 330, 600, 1.0, 0.2, 0.8, T, pour_to=(700, 610) if tau > 0.9 else None)
    steps = [("1", "चाँद को अर्घ्य", IND), ("2", "गणेश जी की आरती", SAF), ("3", "फिर व्रत खोलो", GRN)]
    for j, (n, txt, col) in enumerate(steps):
        label(c, f"{n}. {txt}", 510, 800 + j * 95, tau, ct[j][0], 52, col, CREAM)

def s5(c, k, tau, T):
    ct = cap_times(5)
    headline(c, "अगली संकष्टी", tau, 0.0, 340, 92, RED)
    num_badge(c, 3, 830, 440, tau, 0.1, GRN)
    mini_card(c, k, tau, 290, 640, "25", "सोमवार", "सकट चौथ", GRN, 0.1, hdr="जनवरी 2027")
    modak_thali(k, 700, 680, 1.1, 0.3, 0.9)
    label(c, "सकट चौथ: 25 जनवरी", 510, 930, tau, ct[1][0], 56, SAF, INK)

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
    draw_text(c, "जो छत पर चाँद का", 505, 530, F_HB, 56, INK, alpha=clamp((tau - ct[1][0]) / 0.2))
    draw_text(c, "इंतज़ार करती हैं", 505, 605, F_HB, 56, INK, alpha=clamp((tau - ct[1][0]) / 0.2))
    draw_text(c, "या फ़ैमिली ग्रुप में डाल दो", 505, 690, F_Y, 52, RED, alpha=clamp((tau - ct[2][0]) / 0.2))
    b = clamp((tau - 0.4) / 0.2)
    if b > 0:
        bl = 0.7 + 0.3 * (0.5 + 0.5 * math.sin(T * 9))
        chip(c, SAVE_TXT, 495, 800, 50, SAF, INK, b * bl, scale=1 + 0.03 * math.sin(T * 9), pad=(24, 14))
    full_moon(k, 260, 920, 55, 0.3, 0.8)
    modak_thali(k, 500, 930, 0.8, 0.4, 0.9)
    k.shape(P(('M', 700, 960), ('Q', 820, 950, 870, 890)), 0.6, 1.0, w=9, col=RED)
    k.shape(P(('M', 838, 885), ('L', 874, 884), ('L', 878, 920)), 0.95, 1.1, w=9, col=RED)

def s8(c, k, tau, T):
    headline(c, "आज संकष्टी!", tau, 0.0, 340, 96, RED)
    time_card(c, k, tau, 580, 0.1, "8:18", "आज रात · चाँद निकलेगा")
    full_moon(k, 540, 930, 80, 0.2, 0.7)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]

if __name__ == '__main__':
    kit.init('durs.json', CAPS, SCENES, nudge_frac=None)
    kit.NUDGE_AT = kit.START[3]
    kit.main()
