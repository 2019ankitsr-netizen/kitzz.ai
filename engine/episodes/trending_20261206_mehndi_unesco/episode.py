"""Trending Today · Fan Buzz (Reel A) · Sun 6 Dec 2026 · posts 6:13 PM IST · Kalamkari Ink (Hindi-first), mehndi motifs.
"मेहंदी अब World Heritage? India की 17वीं!" — UNESCO inscribed "Henna: Rituals, Aesthetic and Social Practices" with India added
on 3 Dec 2026 (21st session of the Intergovernmental Committee, Xiamen, China, 30 Nov - 5 Dec). The listing is a UAE-led
multinational element; with India it covers 17 States Parties (UAE, Algeria, Bahrain, Egypt, India, Iraq, Jordan, Kuwait, Mauritania,
Morocco, Oman, Palestine, Qatar, Saudi Arabia, Sudan, Tunisia, Yemen). India's 17th element (Garba 2023 = 15th, Deepavali 2025 = 16th).
Sources: India Blooms, Organiser (4 Dec 2026), India West (4 Dec 2026), Insights IAS 4 Dec 2026.
Format (checkpoint 29 Nov): hook <1.5 s, 3 numbered cards that stay on screen + 1/3 counter, save nudge ~3 s, end card = blinking
save chip + one named send target, last line loops to the hook. 20-25 s. Original drawn mehndi motifs only (mandala, paisley, vines).
Run inside this folder:  python3 ../tyohar_kit/tts.py hm_omega 1.35  ->  python3 ../tyohar_kit/build.py Trending_20261206
"""
import sys, math
sys.path.insert(0, '/home/claude/kitzz.ai/engine/episodes/tyohar_kit')
import kit
from kit import *
kit.PAD0, kit.PADE = 0.08, 0.08

LINES = [
    "मेहंदी अब, वर्ल्ड हेरिटेज! भारत की सत्रहवीं!",
    "एक। तीन दिसंबर, यूनेस्को की लिस्ट में, मेहंदी।",
    "सेव कर लो, लिस्ट आ रही है।",
    "दो। सत्रह देश साथ। यू ए ई, मिस्र, मोरक्को, और भारत।",
    "तीन। गरबा, दिवाली, अब मेहंदी। सत्रहवीं धरोहर!",
    "उस दोस्त को भेजो, जिसकी इस सीज़न शादी है।",
    "मेहंदी अब, वर्ल्ड हेरिटेज?",
]
CAPS = [
    ["मेहंदी अब World Heritage!", "India की 17वीं!"],
    ["1. 3 दिसंबर:", "UNESCO लिस्ट में मेहंदी"],
    ["सेव कर लो,", "पूरी लिस्ट आ रही है"],
    ["2. 17 देश साथ:", "UAE, मिस्र, मोरक्को + India"],
    ["3. गरबा, दिवाली…", "अब मेहंदी: 17वीं धरोहर!"],
    ["उस दोस्त को भेजो", "जिसकी इस सीज़न शादी है"],
    ["मेहंदी अब World Heritage?"],
]
BELLS = [0, 4]
SCRATCH = [0.2, 1.0]

HEN, HENL, HENP = '#6E2E14', '#B8592A', '#F6E3C4'
POINTS = [("1", "3 दिसंबर: UNESCO लिस्ट", RED), ("2", "17 देश साथ", IND), ("3", "India की 17वीं धरोहर", GRN)]

# ---------- original mehndi motifs ----------
def mandala(k, x, y, r, t0, t1, tt=0):
    d = t1 - t0
    k.shape(circ(x, y, r * 0.22), t0, t0 + d * 0.25, fill=HENL, w=4, col=HEN)
    k.shape(circ(x, y, r * 0.42), t0 + d * 0.1, t0 + d * 0.4, w=4, col=HEN)
    k.shape(circ(x, y, r * 0.58), t0 + d * 0.15, t0 + d * 0.5, w=3, col=HEN)
    for i in range(12):
        a = i * math.pi / 6
        b0, b1 = a - 0.22, a + 0.22
        p = P(('M', x + r * 0.58 * math.cos(b0), y + r * 0.58 * math.sin(b0)),
              ('Q', x + r * 0.95 * math.cos(a - 0.12), y + r * 0.95 * math.sin(a - 0.12), x + r * math.cos(a), y + r * math.sin(a)),
              ('Q', x + r * 0.95 * math.cos(a + 0.12), y + r * 0.95 * math.sin(a + 0.12), x + r * 0.58 * math.cos(b1), y + r * 0.58 * math.sin(b1)))
        s0 = t0 + d * (0.35 + 0.035 * i)
        k.shape(p, s0, s0 + d * 0.25, w=4, col=HEN)
        k.shape(circ(x + r * 1.12 * math.cos(a), y + r * 1.12 * math.sin(a), r * 0.045), s0 + d * 0.2, s0 + d * 0.3, fill=HEN, w=2, col=HEN)
        k.shape(circ(x + r * 0.5 * math.cos(a + math.pi / 12), y + r * 0.5 * math.sin(a + math.pi / 12), r * 0.03), s0, s0 + d * 0.1, fill=HEN, w=1, col=HEN)

def paisley(k, x, y, s, t0, t1, flip=1):
    d = t1 - t0; f = flip
    outer = P(('M', x, y + s), ('C', x - f * s * 1.1, y + s * 0.6, x - f * s * 0.8, y - s * 0.9, x + f * s * 0.1, y - s * 0.8),
              ('C', x + f * s * 0.9, y - s * 0.7, x + f * s * 0.8, y + s * 0.4, x, y + s), ('Z',))
    k.shape(outer, t0, t0 + d * 0.55, fill=HENP, w=5, col=HEN)
    s2 = s * 0.6; y2 = y + s * 0.15
    inner = P(('M', x, y2 + s2), ('C', x - f * s2 * 1.1, y2 + s2 * 0.6, x - f * s2 * 0.8, y2 - s2 * 0.9, x + f * s2 * 0.1, y2 - s2 * 0.8),
              ('C', x + f * s2 * 0.9, y2 - s2 * 0.7, x + f * s2 * 0.8, y2 + s2 * 0.4, x, y2 + s2), ('Z',))
    k.shape(inner, t0 + d * 0.3, t0 + d * 0.75, fill=HENL, w=3, col=HEN)
    k.shape(P(('M', x + f * s * 0.1, y - s * 0.8), ('Q', x + f * s * 0.7, y - s * 1.35, x + f * s * 1.0, y - s * 0.95),
              ('Q', x + f * s * 1.1, y - s * 0.7, x + f * s * 0.85, y - s * 0.75)), t0 + d * 0.5, t1, w=4, col=HEN)

def vine(k, x0, y, x1, t0, t1):
    n = 6; d = t1 - t0; w = (x1 - x0) / n
    cmds = [('M', x0, y)]
    for i in range(n):
        cmds.append(('Q', x0 + w * (i + 0.5), y + (-26 if i % 2 else 26), x0 + w * (i + 1), y))
    k.shape(P(*cmds), t0, t0 + d * 0.6, w=4, col=HEN)
    for i in range(n):
        lx = x0 + w * (i + 0.5); ly = y + (-26 if i % 2 else 26)
        k.shape(oval(lx, ly + (-14 if i % 2 else 14), 9, 16), t0 + d * (0.4 + 0.08 * i), t0 + d * (0.55 + 0.08 * i), fill=HENL, w=2, col=HEN)

def counter(c, tau, idx):
    if idx: chip(c, f"{idx}/3", 938, 300, 46, INK, GOLDL, 1, pad=(22, 8))

def compact_rows(c, upto, y0=420):
    for i in range(upto):
        n, txt, col = POINTS[i]; y = y0 + i * 84
        r = skia.Rect(110, y, 900, y + 72)
        c.drawRRect(skia.RRect.MakeRectXY(r, 22, 22), skia.Paint(AntiAlias=True, Color=C('#FFF6DA')))
        c.drawRRect(skia.RRect.MakeRectXY(r, 22, 22), skia.Paint(AntiAlias=True, Color=C(col), Style=skia.Paint.kStroke_Style, StrokeWidth=5))
        c.drawCircle(152, y + 36, 27, skia.Paint(AntiAlias=True, Color=C(col)))
        draw_text(c, n, 152, y + 38, F_HB, 44, CREAM)
        draw_text(c, txt, 200, y + 40, F_HB, 46, INK, anchor='l')

def big_card(c, tau, i, y0, y1=1030):
    n, txt, col = POINTS[i]; kk = back(clamp(tau / 0.35)); dy = (1 - kk) * 140
    r = skia.Rect(110, y0 + dy, 900, y1 + dy)
    c.drawRRect(skia.RRect.MakeRectXY(r.makeOffset(10, 12), 34, 34), skia.Paint(AntiAlias=True, Color=C(INK, 200)))
    c.drawRRect(skia.RRect.MakeRectXY(r, 34, 34), skia.Paint(AntiAlias=True, Color=C('#FFF6DA')))
    c.drawRRect(skia.RRect.MakeRectXY(r, 34, 34), skia.Paint(AntiAlias=True, Color=C(col), Style=skia.Paint.kStroke_Style, StrokeWidth=8))
    c.drawCircle(195, y0 + dy + 80, 56, skia.Paint(AntiAlias=True, Color=C(col)))
    draw_text(c, n, 195, y0 + dy + 84, F_Y, 84, CREAM)
    return dy

def big_nudge(c, tau, t0, _dur=None, T=0):
    dur = 3.0
    if t0 <= tau < t0 + dur:
        a = clamp((tau - t0) / 0.15) * clamp((t0 + dur - tau) / 0.25)
        on = int((tau - t0) / 0.45) % 2 == 0
        bg, fg = (SAF, INK) if on else (INK, SAF)
        chip(c, "सेव कर लो, पूरी लिस्ट आ रही है", 495, 1327, 48, bg, fg, a,
             scale=(0.9 + 0.1 * back((tau - t0) / 0.3)), pad=(30, 18))
kit.nudge = big_nudge

def hook(c, k, tau, T, ask=False):
    headline(c, "मेहंदी अब", tau, 0.0, 345, 104, RED)
    a = clamp((tau - 0.1) / 0.15)
    if a > 0:
        draw_text(c, "World Heritage" + ("?" if ask else "!"), 540, 470, F_HB, 92, INK, alpha=a,
                  scale=0.85 + 0.15 * back((tau - 0.1) / 0.3), stroke=5, sfill=CREAM)
    if tau > 0.15:
        n = min(17, max(1, int(1 + 16 * ease((tau - 0.15) / 0.4))))
        pop = 1 + 0.18 * clamp(1 - (tau - 0.55) / 0.25) if tau > 0.55 else 1
        draw_text(c, f"{n}वीं", 320, 660, F_Y, int(190 * pop), RED, stroke=7, sfill=CREAM)
    b = clamp((tau - 0.6) / 0.15)
    if b > 0: chip(c, "India की धरोहर", 770, 720, 54, INK, GOLDL, b, scale=0.85 + 0.15 * back((tau - 0.6) / 0.3), pad=(26, 12))
    mandala(k, 540, 905, 92, 0.3, 1.6, T)
    paisley(k, 230, 900, 70, 0.5, 1.4, 1); paisley(k, 850, 900, 70, 0.6, 1.5, -1)

def s0(c, k, tau, T): hook(c, k, tau, T)

def s1(c, k, tau, T):
    counter(c, tau, 1)
    headline(c, "1 · कब?", tau, 0.0, 345, 80, RED)
    dy = big_card(c, tau, 0, 420)
    draw_text(c, "3 दिसंबर 2026", 280, 500 + dy, F_Y, 72, RED, anchor='l')
    if dy < 5:
        mini_card(c, k, tau, 300, 730, "3", "गुरुवार", "UNESCO", RED, 0.3)
        label(c, "लिस्ट में: मेहंदी", 650, 660, tau, 0.6, 50, SAF, INK)
        label(c, "Xiamen, चीन", 650, 770, tau, 0.9, 44, CREAM, INK)
        vine(k, 160, 960, 860, 0.4, 1.6)

def s2(c, k, tau, T):
    counter(c, tau, 1)
    compact_rows(c, 1)
    r = skia.Rect(110, 530, 900, 1020)
    c.drawRRect(skia.RRect.MakeRectXY(r, 34, 34), skia.Paint(AntiAlias=True, Color=C('#FFF6DA')))
    c.drawRRect(skia.RRect.MakeRectXY(r, 34, 34), skia.Paint(AntiAlias=True, Color=C(HEN), Style=skia.Paint.kStroke_Style, StrokeWidth=5))
    for j in range(3):
        y = 600 + j * 140; col = POINTS[j][2] if j == 0 else '#CDBB98'
        c.drawCircle(200, y + 40, 46, skia.Paint(AntiAlias=True, Color=C(col)))
        draw_text(c, str(j + 1), 200, y + 44, F_Y, 64, CREAM)
        if j == 0: draw_text(c, "3 दिसंबर ✓".replace(" ✓", ""), 280, y + 44, F_HB, 54, INK, anchor='l')
        else:
            w = 380 + 60 * math.sin(T * 6 + j)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(280, y + 22, 280 + w, y + 62), 18, 18), skia.Paint(AntiAlias=True, Color=C('#E6D6B4')))
    headline(c, "पूरी लिस्ट आ रही है…", tau, 0.0, 345, 70, INK)

def s3(c, k, tau, T):
    counter(c, tau, 2)
    headline(c, "2 · अकेले नहीं!", tau, 0.0, 345, 78, IND)
    compact_rows(c, 1)
    dy = big_card(c, tau, 1, 520)
    if dy < 5:
        n = min(17, max(1, int(1 + 16 * ease(tau / 0.5))))
        draw_text(c, f"{n} देश", 300, 600, F_Y, 110, IND, anchor='l', stroke=5, sfill=CREAM)
        ct = cap_times(3)
        t1 = ct[1][0]
        for j, (nm, x, y) in enumerate([("UAE", 250, 760), ("मिस्र", 450, 760), ("मोरक्को", 680, 760), ("+13 और", 330, 870)]):
            label(c, nm, x, y, tau, t1 + 0.18 * j, 50, CREAM, INK)
        label(c, "+ India", 680, 870, tau, t1 + 0.8, 56, SAF, INK)
        paisley(k, 820, 600, 52, 0.3, 1.1, -1)

def s4(c, k, tau, T):
    counter(c, tau, 3)
    headline(c, "3 · India की गिनती", tau, 0.0, 345, 72, GRN)
    compact_rows(c, 2)
    dy = big_card(c, tau, 2, 604)
    if dy < 5:
        ct = cap_times(4)
        items = [("गरबा", "2023", 330), ("दिवाली", "2025", 560), ("मेहंदी", "2026", 790)]
        for j, (nm, yr, x) in enumerate(items):
            t0 = 0.25 + 0.45 * j
            col = RED if j == 2 else SAF
            k.shape(circ(x, 760, 58), t0, t0 + 0.4, fill=col if j == 2 else '#F2D9A8', w=5, col=HEN)
            draw_text(c, yr, x, 764, F_HB, 40, CREAM if j == 2 else INK, alpha=clamp((tau - t0 - 0.2) / 0.2))
            draw_text(c, nm, x, 860, F_HB, 50, INK, alpha=clamp((tau - t0 - 0.2) / 0.2))
            if j < 2: k.shape(P(('M', x + 66, 760), ('L', x + 164, 760)), t0 + 0.3, t0 + 0.5, w=5, col=HEN)
        draw_text(c, "17वीं धरोहर!", 540, 960, F_Y, 72, RED, alpha=clamp((tau - ct[1][0]) / 0.2), stroke=5, sfill=CREAM,
                  scale=0.85 + 0.15 * back((tau - ct[1][0]) / 0.3))

def s5(c, k, tau, T):   # main ask: blinking SAVE chip + ONE named send target (inside the safe zone, arrow left of x 920)
    on = int(tau / 0.45) % 2 == 0
    bg, fg = (SAF, INK) if on else (INK, SAF)
    chip(c, "सेव: 17 देश · 17वीं धरोहर", 505, 330, 52, bg, fg, 1, scale=1 + 0.03 * math.sin(T * 9), pad=(30, 14))
    a = clamp((tau - 0.05) / 0.2); kk = back(clamp(tau / 0.4)); dy = (1 - kk) * 120
    r = skia.Rect(110, 430 + dy, 900, 1010 + dy)
    c.drawRRect(skia.RRect.MakeRectXY(r.makeOffset(10, 12), 34, 34), skia.Paint(AntiAlias=True, Color=C(INK, 255 * a)))
    c.drawRRect(skia.RRect.MakeRectXY(r, 34, 34), skia.Paint(AntiAlias=True, Color=C('#FFF6DA', 255 * a)))
    c.drawRRect(skia.RRect.MakeRectXY(r, 34, 34), skia.Paint(AntiAlias=True, Color=C(RED, 255 * a), Style=skia.Paint.kStroke_Style, StrokeWidth=8))
    draw_text(c, "उस दोस्त को भेजो", 505, 530 + dy, F_Y, 84, RED, alpha=a)
    draw_text(c, "जिसकी इस सीज़न", 505, 650 + dy, F_HB, 64, INK, alpha=clamp((tau - 0.3) / 0.2))
    draw_text(c, "शादी है!", 505, 740 + dy, F_HB, 72, INK, alpha=clamp((tau - 0.5) / 0.2))
    if dy < 5:
        mandala(k, 300, 900, 62, 0.4, 1.3, T)
        paisley(k, 520, 900, 54, 0.5, 1.3, 1)
        k.shape(P(('M', 650, 920), ('Q', 760, 900, 830, 820)), 0.6, 1.0, w=10, col=RED)
        k.shape(P(('M', 800, 812), ('L', 838, 812), ('L', 836, 850)), 0.95, 1.1, w=10, col=RED)

def s6(c, k, tau, T): hook(c, k, tau, T, ask=True)

SCENES = [s0, s1, s2, s3, s4, s5, s6]

if __name__ == '__main__':
    kit.init('durs.json', CAPS, SCENES, nudge_frac=None)
    kit.NUDGE_AT = kit.START[2]
    kit.main()
