"""S2 AI Ki Kahani · Ep 11 · Tara ki aankhein (how AI "sees" a photo: pixels -> numbers -> patterns, can be fooled)."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "pilots"))
from s2_kit import L, build, text_card, N, T_, B, F
from s2_tara import card
from reel import eout, ease, eback
INK, RED, ORG, GRN, YEL, BLU = (60, 35, 25), (200, 40, 40), (200, 80, 40), (40, 130, 70), (245, 190, 40), (40, 90, 170)
LINES = [
    L(N, "आज बबलू ने तारा को अपने कुत्ते की फ़ोटो दिखाई... और तारा बोली: बादल!",
      "Aaj Bablu ne Tara ko apne kutte ki photo dikhayi... aur Tara boli: 'Baadal!'", tag="hook", sfx="whoosh", gap=.3),
    L(B, "तारा, ये क्या है?", "Tara, yeh kya hai?", who="BABLU", tag="b1", sfx="chime"),
    L(T_, "तकिये पर एक सफ़ेद, मुलायम बादल!", "Takiye par ek safed, mulayam baadal!", who="TARA", pitch=.5, tag="sorry", sfx="pop"),
    L(B, "बादल नहीं! ये मेरा मोती है, मेरा कुत्ता!", "Baadal nahi! Yeh mera Moti hai, mera kutta!", who="BABLU", tag="moti"),
    L(N, "ए आई आँख से नहीं देखता। उसके लिए फ़ोटो लाखों छोटे बिंदु हैं, और हर बिंदु एक नंबर।",
      "AI aankh se nahi dekhta. Uske liye photo laakhon chhote dots hain, aur har dot ek number.", speed=.95, tag="px", drop=True),
    L(N, "फिर वो पैटर्न मिलाता है। सफ़ेद, गोल, मुलायम, यानी बादल!",
      "Phir woh pattern milata hai. Safed, gol, mulayam... yaani baadal!", speed=.95, tag="pat"),
    L(B, "तो तुम दवाई का लेबल भी गलत पढ़ सकती हो?", "Toh tum dawai ka label bhi galat padh sakti ho?", who="BABLU", tag="b2"),
    L(T_, "हाँ! दवाई, बिल या मशरूम, फ़ोटो पर मेरी बात आँख बंद करके मत मानना।",
      "Haan! Dawai, bill ya mushroom: photo par meri baat aankh band karke mat maanna.", who="TARA", pitch=.5, tag="tip", sfx="pop"),
    L(T_, "खुद पढ़ो, किसी जानकार से पूछो, फिर फ़ैसला करो।",
      "Khud padho, kisi jaankar se poochho, phir faisla karo.", who="TARA", tag="tip2"),
    L(B, "ठीक है! पर मेरे मोती को बादल मत बोलना!", "Theek hai! Par mere Moti ko baadal mat bolna!", who="BABLU", tag="b3"),
    L(T_, "सॉरी मोती! तुम बादल से भी प्यारे हो!", "Sorry Moti! Tum baadal se bhi pyaare ho!", who="TARA", pitch=.5, tag="t3", sfx="pop"),
    L(N, "अगले दिन तारा ने बबलू का होमवर्क दो मिनट में कर दिया... पर टीचर ने पकड़ लिया!",
      "Agle din Tara ne Bablu ka homework 2 minute mein kar diya... par teacher ne pakad liya!", pre=.4, speed=.93, pitch=-1, tag="cliff", drop=True),
    L(N, "भाग बारह, जल्द। फ़ॉलो करो, और उस दोस्त को भेजो जो हर फ़ोटो ए आई से पूछता है।",
      "Part 12 jald. Follow karo, aur us dost ko bhejo jo har photo AI se poochhta hai.", tag="cta", sfx="pop", gap=.2),
]
WHITE, PIL = (252, 252, 248), (170, 200, 235)


def tick(d, x, y, col=GRN, s=1.0):
    d.line([(x, y + 18 * s), (x + 14 * s, y + 34 * s), (x + 42 * s, y)], fill=col, width=int(8 * s))


def cross(d, x, y, col=RED, s=1.0):
    d.line([(x, y), (x + 36 * s, y + 36 * s)], fill=col, width=int(8 * s))
    d.line([(x + 36 * s, y), (x, y + 36 * s)], fill=col, width=int(8 * s))


def photo(fr, x, y, k, s=1.0, heart=False):
    """Polaroid of a fluffy white dog lying on a blue pillow."""
    d = fr.d
    yy = y - (1 - k) * 20
    w, h = 300 * s, 230 * s
    d.rounded_rectangle((x, yy, x + w, yy + h), 10, fill=(255, 250, 240), outline=INK, width=4)
    d.rectangle((x + 14 * s, yy + 14 * s, x + w - 14 * s, yy + h - 40 * s), fill=(236, 222, 196))
    d.rounded_rectangle((x + 30 * s, yy + 110 * s, x + w - 30 * s, yy + 178 * s), int(30 * s), fill=PIL, outline=INK, width=3)
    for cx, cy, r in ((150, 108, 54), (100, 118, 40), (200, 118, 40), (125, 82, 34), (178, 82, 34), (150, 132, 44)):
        d.ellipse((x + (cx - r) * s, yy + (cy - r) * s, x + (cx + r) * s, yy + (cy + r) * s), fill=WHITE)
    d.ellipse((x + 92 * s, yy + 62 * s, x + 118 * s, yy + 104 * s), fill=(235, 232, 225))
    d.ellipse((x + 182 * s, yy + 62 * s, x + 208 * s, yy + 104 * s), fill=(235, 232, 225))
    for ex in (132, 168):
        d.ellipse((x + (ex - 6) * s, yy + 94 * s, x + (ex + 6) * s, yy + 106 * s), fill=INK)
    d.ellipse((x + 143 * s, yy + 112 * s, x + 157 * s, yy + 122 * s), fill=INK)
    if heart:
        hx, hy = x + w - 50 * s, yy + 36 * s
        d.ellipse((hx - 18 * s, hy, hx, hy + 18 * s), fill=RED)
        d.ellipse((hx, hy, hx + 18 * s, hy + 18 * s), fill=RED)
        d.polygon([(hx - 18 * s, hy + 11 * s), (hx + 18 * s, hy + 11 * s), (hx, hy + 32 * s)], fill=RED)


def cloud(d, x, y, k, s=1.0):
    yy = y - (1 - k) * 15
    for cx, cy, r in ((60, 50, 38), (110, 38, 48), (160, 52, 36), (100, 70, 36)):
        d.ellipse((x + (cx - r) * s, yy + (cy - r) * s, x + (cx + r) * s, yy + (cy + r) * s), fill=(235, 242, 252), outline=INK, width=3)
    for cx, cy, r in ((60, 50, 35), (110, 38, 45), (160, 52, 33), (100, 70, 33)):
        d.ellipse((x + (cx - r) * s, yy + (cy - r) * s, x + (cx + r) * s, yy + (cy + r) * s), fill=(235, 242, 252))


def pixels(fr, x, y, t, t0, dd):
    """Zoomed pixel grid: each square is a colour + a number."""
    d = fr.d
    vals = [[250, 248, 245, 190], [252, 60, 251, 170], [249, 247, 30, 175], [200, 210, 205, 160]]
    for r in range(4):
        for c in range(4):
            k = eout((t - t0 - (r * 4 + c) * .05) / .25)
            if k <= 0: continue
            v = vals[r][c]
            col = (v, v, min(255, v + 4)) if v > 100 else (v, v - 10 if v > 10 else 0, v)
            if v < 220 and v > 100: col = (150, 185, 225)
            xx, yy = x + c * 78, y + r * 56
            d.rectangle((xx, yy, xx + 74, yy + 52), fill=col, outline=INK, width=2)
            fr.text((xx + 8, yy + 10), str(v), F("xb", 28), INK if v > 100 else (255, 255, 255))


def cards(fr, t, R):
    T = R.T
    d = fr.d
    p0, p1 = T("b1"), T("tip")
    if p0 - .1 <= t < p1:
        y = card(fr, (90, 340, 990, 632), eback((t - p0) / .5))
        if y is not None and y < 360:
            if t < T("px"):
                fr.text((130, 356), "Bablu: 'Yeh kya hai?'", F("xb", 44), INK)
                photo(fr, 130, 410, eout((t - p0) / .4), .88)
                if t >= T("sorry"):
                    k = eout((t - T("sorry")) / .3)
                    fr.text((470, 420 - (1 - k) * 15), "Tara:", F("xb", 40), BLU)
                    cloud(d, 470, 470, k, .9)
                    fr.text((690, 470 - (1 - k) * 15), "BAADAL!", F("black", 56), BLU)
                if t >= T("moti"):
                    k = eout((t - T("moti")) / .3)
                    cross(d, 840, 548, RED, 1.1 * k + .01)
                    fr.text((470 + (1 - k) * 20, 566), "Yeh MOTI hai!", F("black", 46), RED)
            elif t < T("pat"):
                fr.text((130, 356), "AI ko photo aise dikhti hai:", F("xb", 44), INK)
                pl = R.line("px"); dd = pl.t1 - pl.t0
                photo(fr, 130, 420, 1, .62)
                if t >= pl.t0 + dd * .3:
                    k = eout((t - pl.t0 - dd * .3) / .3)
                    fr.text((370, 470), "=", F("black", 80), ORG)
                    pixels(fr, 480, 404, t, pl.t0 + dd * .3, dd)
                if t >= pl.t0 + dd * .7:
                    fr.text((130, 580), "Dots + numbers", F("black", 44), BLU)
            elif t < T("b2"):
                fr.text((130, 356), "Phir pattern milata hai:", F("xb", 44), INK)
                al = R.line("pat"); dd = al.t1 - al.t0
                for i, (txt, f) in enumerate([("Safed", .3), ("Gol", .45), ("Mulayam", .6)]):
                    if t >= al.t0 + dd * f:
                        k = eout((t - al.t0 - dd * f) / .3)
                        yy = 430 + i * 56 - (1 - k) * 10
                        tick(d, 135, yy + 2, GRN, .9)
                        fr.text((190, yy - 4), txt, F("black", 46), INK)
                if t >= al.t0 + dd * .75:
                    k = eout((t - al.t0 - dd * .75) / .3)
                    fr.text((500, 440), "=", F("black", 80), ORG)
                    cloud(d, 600, 430, k, .95)
                    fr.text((560, 560), "Baadal? Galat!", F("black", 46), RED)
            else:
                fr.text((130, 356), "Photo se AI ka jawab:", F("xb", 44), INK)
                for i, (txt, f) in enumerate([("Dawai ka label", .15), ("Bill / receipt", .4), ("Jangli mushroom", .65)]):
                    bl = R.line("b2"); dd = bl.t1 - bl.t0
                    if t >= bl.t0 + dd * f:
                        k = eout((t - bl.t0 - dd * f) / .3)
                        yy = 428 + i * 62 - (1 - k) * 10
                        d.rounded_rectangle((130, yy, 640, yy + 52), 12, fill=(255, 244, 214), outline=INK, width=3)
                        fr.text((150, yy + 6), txt, F("xb", 38), INK)
                        fr.text((680, yy), "?", F("black", 52), RED)
    tp = T("tip")
    t2 = R.line("tip2")
    d2 = t2.t1 - t2.t0
    text_card(fr, t, tp, T("b3"), [("Photo wala rule:", 54, INK, "black", tp),
                                   ("Dawai, bill, mushroom:", 46, RED, "black", tp + .9),
                                   ("1. Khud padho", 48, GRN, "black", t2.t0 + d2 * .05),
                                   ("2. Jaankar se poochho", 48, BLU, "black", t2.t0 + d2 * .4)])
    b3, cl = T("b3"), T("cliff")
    if b3 - .1 <= t < cl:
        y = card(fr, (90, 340, 990, 632), eback((t - b3) / .5))
        if y is not None and y < 360:
            fr.text((130, 356), "Moti = kutta, baadal nahi!", F("xb", 44), INK)
            photo(fr, 130, 410, eout((t - b3) / .4), .88, heart=t >= T("t3"))
            if t >= T("t3"):
                k = eout((t - T("t3")) / .3)
                d.rounded_rectangle((470, 440 - (1 - k) * 15, 940, 570 - (1 - k) * 15), 18, fill=YEL, outline=INK, width=4)
                fr.text((495, 452 - (1 - k) * 15), "Sorry Moti!", F("black", 50), INK)
                fr.text((495, 508 - (1 - k) * 15), "Baadal se pyaara", F("xb", 38), INK)
    c = R.line("cliff")
    text_card(fr, t, c.t0 + .3, T("cta"), [("Tara ne homework", 52, INK, "xb", c.t0 + .6),
                                           ("2 minute mein kiya...", 52, BLU, "black", c.t0 + (c.t1 - c.t0) * .4),
                                           ("teacher ne pakda!", 58, RED, "black", c.t0 + (c.t1 - c.t0) * .75)],
              box=(90, 340, 990, 590), fill=(255, 235, 230))


if __name__ == "__main__":
    R, p = build("S2_AIKiKahani_ep11_TaraKiAankhein", 11, "Tara ki\naankhein", LINES, cards, "cliff", sys.argv[1],
                 nudge="Us dost ko bhejo", cta_head="Part 12 jald", cta_body="Us dost ko bhejo\njo har photo\nAI se poochhta hai.")
    print(p, round(R.dur, 1), "s violations:", R.violations[:8], len(R.violations))
