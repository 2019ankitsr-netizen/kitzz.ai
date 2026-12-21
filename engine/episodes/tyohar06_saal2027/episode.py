"""2027 के 12 बड़े त्योहार — पूरा साल एक रील में (Tyohar_06, format R, post 31 Dec 2026).
Dates verified 21 Dec 2026 (AstroSage New Delhi panchang, CalendarLabs, Hindu-blog): 15 Jan Sankranti, 11 Feb Vasant Panchami,
6 Mar Shivratri, 22 Mar Holi (Holika Dahan 21), 15 Apr Ram Navami, 9 May Akshaya Tritiya, 17 Aug Raksha Bandhan,
25 Aug Janmashtami (some traditions 24), 4 Sep Ganesh Chaturthi, 9 Oct Dussehra, 29 Oct Diwali, 4 Nov Chhath."""
import sys
sys.path.insert(0, '/home/claude/kitzz.ai/engine/episodes/tyohar_kit')
import kit
from kit import *

LINES = [
    "दो हज़ार सत्ताईस के, बारह बड़े त्योहार! पूरा साल, एक रील में।",
    "मकर संक्रांति, शुक्रवार, पंद्रह जनवरी।",
    "वसंत पंचमी, गुरुवार, ग्यारह फ़रवरी।",
    "महाशिवरात्रि, शनिवार, छह मार्च।",
    "होली, सोमवार, बाईस मार्च। दहन, एक रात पहले।",
    "राम नवमी, गुरुवार, पंद्रह अप्रैल।",
    "अक्षय तृतीया, रविवार, नौ मई।",
    "रक्षाबंधन, मंगलवार, सत्रह अगस्त।",
    "जन्माष्टमी, बुधवार, पच्चीस अगस्त। कहीं चौबीस को।",
    "गणेश चतुर्थी, शनिवार, चार सितंबर।",
    "दशहरा, शनिवार, नौ अक्टूबर।",
    "दिवाली, शुक्रवार, उनतीस अक्टूबर।",
    "छठ पूजा, गुरुवार, चार नवंबर।",
    "पूरी लिस्ट, स्क्रीनशॉट ले लो!",
    "फ़ैमिली ग्रुप में भेजो, सेव कर लो। कोई त्योहार छूट गया? कमेंट में बताओ। पूरा साल, एक रील में!",
]
CAPS = [
    ["2027 के 12 बड़े त्योहार!", "पूरा साल, एक रील में"],
    ["मकर संक्रांति", "शुक्रवार, 15 जनवरी"],
    ["वसंत पंचमी", "गुरुवार, 11 फ़रवरी"],
    ["महाशिवरात्रि", "शनिवार, 6 मार्च"],
    ["होली, सोमवार 22 मार्च", "दहन एक रात पहले"],
    ["राम नवमी", "गुरुवार, 15 अप्रैल"],
    ["अक्षय तृतीया", "रविवार, 9 मई"],
    ["रक्षाबंधन", "मंगलवार, 17 अगस्त"],
    ["जन्माष्टमी", "बुधवार, 25 अगस्त", "कहीं 24 को"],
    ["गणेश चतुर्थी", "शनिवार, 4 सितंबर"],
    ["दशहरा", "शनिवार, 9 अक्टूबर"],
    ["दिवाली", "शुक्रवार, 29 अक्टूबर"],
    ["छठ पूजा", "गुरुवार, 4 नवंबर"],
    ["पूरी लिस्ट —", "स्क्रीनशॉट ले लो!"],
    ["फ़ैमिली ग्रुप में भेजो", "सेव कर लो", "कोई त्योहार छूट गया?", "कमेंट में बताओ", "पूरा साल, एक रील में!"],
]
BELLS = [1, 5, 9, 13]
SCRATCH = []

# ---------- new folk motifs ----------
def mustard(k, x, y, s, t0, t1, tt):
    for j, (dx, h) in enumerate([(-60, 220), (-20, 270), (25, 240), (65, 200)]):
        sw = 6 * math.sin(tt * 2 + j)
        tx, ty = x + dx * s + sw, y - h * s
        k.shape(P(('M', x + dx * s * 0.4, y), ('Q', x + dx * s, y - h * s * 0.5, tx, ty)), t0 + j * 0.05, t1, w=5, col=GRN)
        for q in range(5):
            fx = tx + (q - 2) * 14 * s; fy = ty + abs(q - 2) * 12 * s
            k.shape(circ(fx, fy, 11 * s), t0 + 0.3 + j * 0.05, t1, fill='#F2D23A', w=2.5)
    for sx in (-1, 1):
        k.shape(P(('M', x, y), ('Q', x + sx * 50 * s, y - 40 * s, x + sx * 90 * s, y - 30 * s), ('Q', x + sx * 50 * s, y - 10 * s, x, y), ('Z',)), t0 + 0.2, t1, fill=GRN, w=3)

def gulal(k, x, y, r, col, t0, t1, tt):
    a = clamp((k.t - t0) / 0.35)
    if a <= 0: return
    rng = random.Random(int(x * 7 + y))
    for j in range(9):
        an = rng.uniform(0, 6.28); d = rng.uniform(0.3, 1.0) * r * ease(a)
        k.c.drawCircle(x + math.cos(an) * d, y + math.sin(an) * d, rng.uniform(0.18, 0.4) * r, skia.Paint(AntiAlias=True, Color=C(col, 170 * a)))
    k.shape(circ(x, y, r * 0.45), t0, t1, fill=col, w=3)

def bow_arrow(k, x, y, s, t0, t1, ang=0):
    k.c.save(); k.c.rotate(ang, x, y)
    k.tube(P(('M', x - 30 * s, y - 210 * s), ('Q', x + 140 * s, y, x - 30 * s, y + 210 * s)), t0, t0 + (t1 - t0) * 0.5, '#8A5A2B', 14 * s)
    k.shape(P(('M', x - 30 * s, y - 210 * s), ('L', x - 30 * s, y + 210 * s)), t0 + (t1 - t0) * 0.3, t1, w=3)
    k.shape(rrect(x + 50 * s, y - 30 * s, x + 74 * s, y + 30 * s, 6 * s), t0 + (t1 - t0) * 0.3, t1, fill=RED, w=3)
    k.tube(P(('M', x - 60 * s, y), ('L', x + 260 * s, y)), t0 + (t1 - t0) * 0.5, t1, '#6B4A2B', 7 * s)
    k.shape(poly([(x + 290 * s, y), (x + 250 * s, y - 20 * s), (x + 250 * s, y + 20 * s)]), t0 + (t1 - t0) * 0.7, t1, fill=GOLD, w=3)
    for sy in (-1, 1):
        k.shape(poly([(x - 60 * s, y), (x - 90 * s, y + sy * 22 * s), (x - 40 * s, y + sy * 22 * s), (x - 20 * s, y)]), t0 + (t1 - t0) * 0.7, t1, fill=SAF, w=3)
    k.c.restore()

def coins(k, x, y, s, t0, t1):
    for j, (dx, dy) in enumerate([(-80, 0), (0, 6), (80, 0), (-40, -30), (40, -30), (0, -62)]):
        cx, cy = x + dx * s, y + dy * s
        k.shape(oval(cx, cy, 44 * s, 16 * s), t0 + j * 0.06, t1, fill=GOLD, w=4)
        k.shape(oval(cx, cy, 28 * s, 9 * s), t0 + 0.1 + j * 0.06, t1, w=2.5, col='#8A5A2B')

def rakhi(k, x, y, s, t0, t1, tt):
    for sx in (-1, 1):
        k.shape(P(('M', x + sx * 60 * s, y), ('Q', x + sx * 200 * s, y + 40 * s * math.sin(tt), x + sx * 330 * s, y - 10 * s)), t0, t1, w=8, col=RED)
        k.shape(P(('M', x + sx * 60 * s, y + 10), ('Q', x + sx * 200 * s, y + 50 * s + 40 * s * math.sin(tt), x + sx * 330 * s, y + 4 * s)), t0 + 0.05, t1, w=4, col=GOLD)
        k.shape(circ(x + sx * 330 * s, y - 3 * s, 12 * s), t0 + 0.3, t1, fill=GOLD, w=3)
    for i in range(12):
        a = i * math.pi / 6
        k.shape(P(('M', x, y), ('Q', x + math.cos(a + 0.3) * 80 * s, y + math.sin(a + 0.3) * 80 * s, x + math.cos(a) * 110 * s, y + math.sin(a) * 110 * s),
                  ('Q', x + math.cos(a - 0.3) * 80 * s, y + math.sin(a - 0.3) * 80 * s, x, y), ('Z',)), t0 + 0.2 + i * 0.02, t1, fill=PINK if i % 2 else SAF, w=3)
    marigold(k, x, y, 50 * s, t0 + 0.4, t1)

def matki(k, x, y, s, t0, t1, tt):
    sw = 8 * math.sin(tt * 2)
    for sx in (-1, 1):
        k.shape(P(('M', x + sx * 80 * s + sw, y - 40 * s), ('L', x + sx * 30 * s, y - 240 * s)), t0, t1, w=3, col='#6B4A2B')
    k.shape(P(('M', x - 200 * s, y - 240 * s), ('L', x + 200 * s, y - 240 * s)), t0, t1, w=4, col='#6B4A2B')
    body = P(('M', x - 50 * s + sw, y - 60 * s), ('Q', x - 140 * s + sw, y + 10 * s, x - 70 * s + sw, y + 80 * s), ('Q', x + sw, y + 110 * s, x + 70 * s + sw, y + 80 * s),
             ('Q', x + 140 * s + sw, y + 10 * s, x + 50 * s + sw, y - 60 * s), ('Z',))
    k.shape(body, t0 + 0.1, t1, fill='#B5562B', w=5)
    k.shape(rrect(x - 56 * s + sw, y - 84 * s, x + 56 * s + sw, y - 56 * s, 8 * s), t0 + 0.2, t1, fill=GOLD, w=4)
    k.shape(oval(x + sw, y - 92 * s, 52 * s, 14 * s), t0 + 0.3, t1, fill='#FFFDF6', w=3)
    k.shape(P(('M', x - 110 * s + sw, y + 10 * s), ('Q', x + sw, y + 40 * s, x + 110 * s + sw, y + 10 * s)), t0 + 0.3, t1, w=4, col=GOLDL)

def soop(k, x, y, s, t0, t1):
    k.shape(P(('M', x - 150 * s, y - 40 * s), ('Q', x, y - 90 * s, x + 150 * s, y - 40 * s), ('L', x + 110 * s, y + 50 * s), ('Q', x, y + 70 * s, x - 110 * s, y + 50 * s), ('Z',)), t0, t1, fill='#D9B26A', w=5)
    for i in range(5):
        xx = x - 100 * s + i * 50 * s
        k.shape(P(('M', xx, y - 50 * s), ('L', xx + 4 * s, y + 50 * s)), t0 + 0.2, t1, w=2, col='#8A6A3A')
    for j, (dx, col) in enumerate([(-60, '#E8C35A'), (0, '#F2A33A'), (60, '#E8C35A')]):
        k.shape(circ(x + dx * s, y - 50 * s, 26 * s), t0 + 0.3 + j * 0.05, t1, fill=col, w=3)
    sugarcane(k, x + 190 * s, y + 60 * s, y - 230 * s, t0 + 0.2, t1, lean=-20)

def fest_head(c, tau, month, name, date, col=RED, name_size=92):
    label(c, month, 540, 318, tau, 0.0, 44, CREAM, INK)
    headline(c, name, tau, 0.05, 425, name_size, col)
    date_chip(c, date, tau, 0.4, 535, SAF)

# ---------- scenes ----------
def s0(c, k, tau, T):
    headline(c, "2027 के", tau, 0.0, 325, 84, INK)
    headline(c, "12 बड़े त्योहार!", tau, 0.05, 440, 104, RED)
    wheel(k, 540, 790, 170, 0.1, 0.9, T)
    for j in range(12):
        a = j * math.pi / 6 - math.pi / 2 + T * 0.1
        marigold(k, 540 + math.cos(a) * 215, 790 + math.sin(a) * 215, 24, 0.3 + j * 0.04, 0.7 + j * 0.04)

def s1(c, k, tau, T):
    fest_head(c, tau, "जनवरी", "मकर संक्रांति", "शुक्रवार, 15 जनवरी")
    sun(k, 540, 790, 120, 0.1, 0.8, T)
    kite(k, 230, 720, 0.7, IND, 0.4, 1.0, T); kite(k, 850, 760, 0.6, GRN, 0.5, 1.1, T, ph=2)

def s2(c, k, tau, T):
    fest_head(c, tau, "फ़रवरी", "वसंत पंचमी", "गुरुवार, 11 फ़रवरी", col=SAF)
    mustard(k, 270, 1000, 1.0, 0.1, 0.8, T); mustard(k, 800, 1000, 0.9, 0.2, 0.9, T)
    inkpot(k, 540, 900, 1.0, 0.3, 0.8)
    quill(k, 560, 850, 640, 640, 0.5, 1.0)

def s3(c, k, tau, T):
    fest_head(c, tau, "मार्च", "महाशिवरात्रि", "शनिवार, 6 मार्च", col=IND)
    trishul(k, 400, 860, 0.62, 0.1, 0.8)
    damru(k, 400, 760, 0.6, 0.4, 0.9, T)
    crescent(k, 760, 720, 80, 0.3, 0.8)
    for j in range(5):
        k.c.drawCircle(640 + j * 55, 900 + 20 * math.sin(j), 4, skia.Paint(AntiAlias=True, Color=C(GOLDL, 200 * clamp(tau - 0.6))))

def s4(c, k, tau, T):
    ct = cap_times(4)
    fest_head(c, tau, "मार्च", "होली", "सोमवार, 22 मार्च", col='#C2185B', name_size=110)
    gulal(k, 260, 800, 100, '#E0457B', 0.2, 0.6, T)
    gulal(k, 540, 760, 85, '#F2C12E', 0.35, 0.75, T)
    gulal(k, 820, 800, 100, '#3FA34D', 0.5, 0.9, T)
    bonfire(k, 540, 990, 0.5, ct[1][0] - 0.2, ct[1][0] + 0.5, T)
    label(c, "होलिका दहन — रविवार, 21 मार्च", 540, 630, tau, ct[1][0], 40, '#FFF6DA', RED)

def s5(c, k, tau, T):
    fest_head(c, tau, "अप्रैल", "राम नवमी", "गुरुवार, 15 अप्रैल")
    temple(k, 360, 990, 0.85, 0.1, 0.9, T)
    flag(k, 760, 1000, 0.3, 0.9, T)
    marigold(k, 640, 700, 30, 0.5, 0.9); marigold(k, 880, 680, 26, 0.6, 1.0)

def s6(c, k, tau, T):
    fest_head(c, tau, "मई", "अक्षय तृतीया", "रविवार, 9 मई", col=SAF)
    kalash(k, 340, 900, 0.95, 0.1, 0.9)
    coins(k, 740, 940, 1.0, 0.3, 1.0)
    a = clamp(tau - 0.8)
    if a > 0: glow(c, 740, 900, 90, GOLDL, 0.3 * a)

def s7(c, k, tau, T):
    fest_head(c, tau, "अगस्त", "रक्षाबंधन", "मंगलवार, 17 अगस्त")
    rakhi(k, 540, 790, 1.0, 0.1, 0.9, T)
    garland(k, 160, 960, 920, 960, 40, 0.4, 1.1, n=11, r=18)

def s8(c, k, tau, T):
    ct = cap_times(8)
    fest_head(c, tau, "अगस्त", "जन्माष्टमी", "बुधवार, 25 अगस्त", col=IND)
    matki(k, 360, 910, 0.95, 0.1, 0.9, T)
    peacock_feather(k, 760, 1000, 0.95, 0.3, 1.0, T)
    label(c, "कहीं-कहीं 24 अगस्त", 540, 622, tau, ct[2][0], 40, '#FFF6DA', RED)

def s9(c, k, tau, T):
    fest_head(c, tau, "सितंबर", "गणेश चतुर्थी", "शनिवार, 4 सितंबर", col=SAF)
    modak_thali(k, 540, 900, 1.15, 0.1, 0.9)
    marigold(k, 230, 700, 32, 0.4, 0.8); marigold(k, 850, 700, 32, 0.5, 0.9)
    garland(k, 230, 700, 850, 700, 60, 0.5, 1.1, n=9, r=16)

def s10(c, k, tau, T):
    fest_head(c, tau, "अक्टूबर", "दशहरा", "शनिवार, 9 अक्टूबर", name_size=110)
    bow_arrow(k, 400, 820, 0.95, 0.1, 0.9, ang=-18)
    flag(k, 800, 1010, 0.4, 0.9, T)

def s11(c, k, tau, T):
    fest_head(c, tau, "अक्टूबर", "दिवाली", "शुक्रवार, 29 अक्टूबर", col=SAF, name_size=110)
    garland(k, 160, 640, 920, 640, 70, 0.1, 0.8, n=13, r=20)
    for j, x in enumerate([250, 540, 830]):
        diya(k, x - 40, 920, 1.0 if j == 1 else 0.8, 0.2 + j * 0.1, 0.6 + j * 0.1, T + j)
    a = clamp(tau - 0.5)
    rng = random.Random(3)
    for j in range(14):
        x, y = rng.uniform(180, 900), rng.uniform(720, 840)
        tw = 0.5 + 0.5 * math.sin(T * 5 + j)
        c.drawCircle(x, y, 4 + 3 * tw, skia.Paint(AntiAlias=True, Color=C(GOLDL, 230 * a * tw)))

def s12(c, k, tau, T):
    fest_head(c, tau, "नवंबर", "छठ पूजा", "गुरुवार, 4 नवंबर", col=SAF)
    sun(k, 700, 790, 95, 0.1, 0.7, T, face=False)
    for i in range(3):
        yy = 900 + i * 24
        pth = skia.Path(); pth.moveTo(150, yy)
        for j in range(1, 40): pth.lineTo(150 + j * 20, yy + 6 * math.sin(j * 0.9 + i + T * 2))
        k.shape(pth, 0.3 + i * 0.08, 1.0, w=4, col=IND)
    soop(k, 330, 830, 0.85, 0.3, 1.0)

TILES = [("मकर संक्रांति", "15 जनवरी", RED), ("वसंत पंचमी", "11 फ़रवरी", SAF), ("महाशिवरात्रि", "6 मार्च", IND),
         ("होली", "22 मार्च", '#C2185B'), ("राम नवमी", "15 अप्रैल", RED), ("अक्षय तृतीया", "9 मई", SAF),
         ("रक्षाबंधन", "17 अगस्त", RED), ("जन्माष्टमी", "25 अगस्त", IND), ("गणेश चतुर्थी", "4 सितंबर", SAF),
         ("दशहरा", "9 अक्टूबर", RED), ("दिवाली", "29 अक्टूबर", SAF), ("छठ पूजा", "4 नवंबर", IND)]

def tile(c, k, tau, x, y, name, date, col, t0):
    k.shape(rrect(x - 118, y - 66, x + 118, y + 66, 14), t0, t0 + 0.3, fill=CREAM, w=4)
    k.shape(rrect(x - 118, y - 66, x + 118, y - 16, 14), t0 + 0.03, t0 + 0.3, fill=col, w=4)
    a = clamp((tau - t0 - 0.15) / 0.2)
    draw_text(c, name, x, y - 41, F_HB, 32, CREAM, alpha=a)
    draw_text(c, date, x, y + 24, F_Y, 46, INK, alpha=a, scale=0.85 + 0.15 * back((tau - t0 - 0.15) / 0.3))

def grid(c, k, tau, t0=0.0, step=0.08):
    for i, (n, d, col) in enumerate(TILES):
        r, cl = divmod(i, 3)
        tile(c, k, tau, 270 + cl * 260, 430 + r * 150, n, d, col, t0 + i * step)

def s13(c, k, tau, T):
    headline(c, "2027 — एक नज़र में", tau, 0.0, 300, 66, RED)
    grid(c, k, tau, 0.1, 0.08)

def s14(c, k, tau, T):
    ct = cap_times(14)
    headline(c, "2027 — एक नज़र में", tau - 1, 0.0, 300, 66, RED)
    grid(c, k, tau + 5, 0.0, 0.0)
    veil = clamp((tau - 0.05) / 0.3)
    c.drawRect(skia.Rect(80, 340, 1000, 1010), skia.Paint(AntiAlias=True, Color=C(PAPER, 200 * veil)))
    bl = 0.82 + 0.18 * (0.5 + 0.5 * math.sin(T * 8))
    a1 = clamp((tau - 0.1) / 0.2)
    chip(c, "फ़ैमिली ग्रुप में भेजो", 520, 520, 60, SAF, INK, a1 * (bl if tau > 0.6 else 1), scale=(0.92 + 0.08 * back((tau - 0.1) / 0.3)) * (1 + 0.03 * math.sin(T * 8)))
    t2 = ct[1][0] - 0.1
    chip(c, "सेव कर लो", 520, 650, 50, '#FFF6DA', RED, clamp((tau - t2) / 0.2) * bl, scale=0.9 + 0.1 * back((tau - t2) / 0.3), outline=RED)
    t3 = ct[2][0] - 0.1
    chip(c, "कोई त्योहार छूट गया? कमेंट में बताओ", 520, 790, 42, '#FFF6DA', IND, clamp((tau - t3) / 0.2) * bl, scale=0.9 + 0.1 * back((tau - t3) / 0.3), outline=IND)
    for j, x in enumerate([300, 740]):
        diya(k, x - 40, 930, 0.6, ct[4][0] - 0.3 + j * 0.1, ct[4][0] + j * 0.1, T + j)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]

if __name__ == '__main__':
    kit.init('durs.json', CAPS, SCENES); kit.main()
