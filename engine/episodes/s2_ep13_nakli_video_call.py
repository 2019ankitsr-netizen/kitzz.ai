"""S2 AI Ki Kahani · Ep 13 · Nakli video call (deepfake video call scam)."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "pilots"))
from s2_kit import L, build, text_card, N, T_, B, F
from s2_tara import card
from reel import eout, ease, eback
INK, RED, ORG, GRN, YEL, BLU = (60, 35, 25), (200, 40, 40), (200, 80, 40), (40, 130, 70), (245, 190, 40), (40, 90, 170)
LINES = [
    L(N, "आज रात चाचू का वीडियो कॉल आया... पर उनकी आँखें झपक ही नहीं रही थीं!",
      "Aaj raat Chachu ka video call aaya... par unki aankhein jhapak hi nahi rahi thi!", tag="hook", sfx="whoosh", gap=.3),
    L(N, "चाचू बोले: बबलू, जल्दी पचास हज़ार भेजो!",
      "Chachu bole: 'Bablu, jaldi 50 hazaar bhejo!'", tag="chachu", sfx="chime"),
    L(B, "मम्मी, चाचू को पैसे भेजो, जल्दी!", "Mummy, Chachu ko paise bhejo, jaldi!", who="BABLU", tag="b1"),
    L(T_, "रुको बबलू! ये चाचू नहीं, ए आई का बनाया नकली वीडियो हो सकता है।",
      "Ruko Bablu! Yeh Chachu nahi, AI ka banaya nakli video ho sakta hai.", who="TARA", pitch=.5, tag="stop", sfx="pop"),
    L(B, "पर चेहरा तो बिल्कुल चाचू का है!", "Par chehra toh bilkul Chachu ka hai!", who="BABLU", tag="b2"),
    L(N, "ए आई कुछ फ़ोटो और थोड़ी सी आवाज़ से नकली चेहरा और आवाज़ बना देता है। इसे डीपफ़ेक कहते हैं।",
      "AI kuch photos aur thodi si awaaz se nakli chehra aur awaaz bana deta hai. Ise deepfake kehte hain.", speed=1.04, tag="idea", drop=True),
    L(T_, "देखो: आँखें नहीं झपकतीं, होंठ और आवाज़ मेल नहीं खाते, और बस जल्दी पैसे!",
      "Dekho: aankhein nahi jhapakti, hoth aur awaaz match nahi karte, aur bas jaldi paise!", who="TARA", pitch=.5, speed=1.06, tag="signs", sfx="pop"),
    L(T_, "फ़ोन काटो, सेव्ड नंबर पर कॉल करो, या कोड वर्ड पूछो। ठगी हो, तो उन्नीस सौ तीस पर कॉल करो।",
      "Phone kaato, saved number pe call karo, ya code word poochho. Thagi ho, toh 1930 pe call karo.", who="TARA", speed=1.06, tag="tip"),
    L(B, "मैंने असली चाचू को फ़ोन किया... वो तो सो रहे थे!", "Maine asli Chachu ko phone kiya... woh toh so rahe the!", who="BABLU", tag="b3"),
    L(T_, "हाहा! असली चाचू खर्राटे ले रहे थे, नकली चाचू पैसे माँग रहे थे!",
      "Haha! Asli Chachu kharraate le rahe the, nakli Chachu paise maang rahe the!", who="TARA", pitch=.5, speed=1.06, tag="t3", sfx="pop"),
    L(N, "बबलू ने सोचा: तारा मेरे बारे में कितना याद रखती है?... जवाब सुनके वो चौंक गया!",
      "Bablu ne socha: Tara mere baare mein kitna yaad rakhti hai?... Jawab sunke woh chaunk gaya!", speed=1.0, pitch=-1, tag="cliff", drop=True),
    L(N, "भाग चौदह, जल्द। फ़ॉलो करो, और ये वीडियो फ़ैमिली ग्रुप में भेजो।",
      "Part 14 jald. Follow karo, aur yeh video family group mein bhejo.", tag="cta", sfx="pop", gap=.2),
]
SCREEN, SKIN, HAIR = (40, 50, 70), (225, 175, 130), (50, 35, 30)


def cross(d, x, y, col=RED, s=1.0):
    d.line([(x, y), (x + 30 * s, y + 30 * s)], fill=col, width=int(7 * s))
    d.line([(x + 30 * s, y), (x, y + 30 * s)], fill=col, width=int(7 * s))


def tick(d, x, y, col=GRN, s=1.0):
    d.line([(x, y + 16 * s), (x + 12 * s, y + 30 * s), (x + 36 * s, y)], fill=col, width=int(7 * s))


def arrow(d, x0, y, x1, col=INK):
    d.line([(x0, y), (x1, y)], fill=col, width=6)
    d.polygon([(x1 + 14, y), (x1 - 4, y - 12), (x1 - 4, y + 12)], fill=col)


def phone(fr, x, y, w, h, k, t, label="Chachu", fake=True, asleep=False):
    """Video-call phone with a simple face. fake = staring eyes, asleep = closed eyes + Zzz."""
    d = fr.d
    yy = y + (1 - k) * 20
    d.rounded_rectangle((x, yy, x + w, yy + h), 22, fill=INK, outline=INK, width=4)
    d.rounded_rectangle((x + 10, yy + 34, x + w - 10, yy + h - 14), 12, fill=SCREEN)
    fr.text((x + 16, yy + 2), label, F("xb", 26), (255, 245, 230))
    cx, cy, r = x + w / 2, yy + 34 + (h - 48) * .48, min(w, h) * .26
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=SKIN, outline=INK, width=3)
    d.chord((cx - r, cy - r, cx + r, cy + r * .2), 180, 360, fill=HAIR)
    ey = cy + r * .05
    for ex in (cx - r * .38, cx + r * .38):
        if asleep:
            d.arc((ex - 10, ey - 6, ex + 10, ey + 8), 0, 180, fill=INK, width=3)
        else:
            d.ellipse((ex - 11, ey - 11, ex + 11, ey + 11), fill=(255, 255, 255), outline=INK, width=2)
            d.ellipse((ex - 5, ey - 5, ex + 5, ey + 5), fill=INK)
    d.line([(cx - r * .3, cy + r * .5), (cx + r * .3, cy + r * .5)], fill=(150, 60, 50), width=4)
    d.line([(cx - r * .45, cy + r * .32), (cx + r * .45, cy + r * .32)], fill=HAIR, width=6)  # moustache
    if asleep:
        for i in range(3):
            fr.text((cx + r * .6 + i * 18, cy - r - 10 - i * 22 + 4 * math.sin(t * 3 + i)), "z", F("black", 28 + i * 6), (255, 245, 230))
    if fake:
        d.ellipse((x + w - 34, yy + 10, x + w - 18, yy + 26), fill=(230, 60, 60))


def bubble(fr, x, y, w, h, lines_, fill=(255, 244, 214)):
    d = fr.d
    d.rounded_rectangle((x, y, x + w, y + h), 18, fill=fill, outline=INK, width=4)
    d.polygon([(x, y + 30), (x - 24, y + 44), (x, y + 56)], fill=fill, outline=INK)
    d.line([(x, y + 32), (x, y + 54)], fill=fill, width=5)
    yy = y + 12
    for txt, size, col, wt in lines_:
        fr.text((x + 18, yy), txt, F(wt, size), col); yy += int(size * 1.15)


def cards(fr, t, R):
    T = R.T
    d = fr.d
    p0, p1 = T("chachu"), T("tip")
    if p0 - .1 <= t < p1:
        y = card(fr, (90, 340, 990, 632), eback((t - p0) / .5))
        if y is not None and y < 360:
            if t < T("idea"):
                fr.text((130, 356), "Raat 11 baje, video call:", F("xb", 42), INK)
                phone(fr, 130, 412, 190, 210, eout((t - p0) / .4), t)
                cl = R.line("chachu")
                if t >= cl.t0 + .4:
                    k = eout((t - cl.t0 - .4) / .3)
                    bubble(fr, 360, 420 - (1 - k) * 12, 330, 112, [("'Bablu, jaldi", 34, INK, "xb"), ("50,000 bhejo!'", 34, RED, "black")])
                if t >= T("stop"):
                    k = eout((t - T("stop")) / .3)
                    d.rounded_rectangle((360, 552 - (1 - k) * 12, 940, 616 - (1 - k) * 12), 16, fill=(255, 225, 220), outline=RED, width=4)
                    fr.text((380, 560 - (1 - k) * 12), "Ruko! Nakli ho sakta hai", F("black", 40), RED)
                if t >= T("b2"):
                    k = eout((t - T("b2")) / .3)
                    d.rounded_rectangle((720, 420, 950, 532), 16, fill=(225, 235, 250), outline=INK, width=3)
                    fr.text((738, 430), "Chehra toh", F("xb", 32), INK)
                    fr.text((738, 474), "bilkul same!", F("xb", 32), BLU)
            elif t < T("signs"):
                il = R.line("idea"); dd = il.t1 - il.t0
                fr.text((130, 356), "Deepfake kya hai?", F("xb", 44), INK)
                d.rounded_rectangle((130, 430, 360, 600), 18, fill=(255, 244, 214), outline=INK, width=4)
                fr.text((150, 440), "Kuch photos", F("xb", 32), INK)
                fr.text((150, 482), "+ thodi si", F("xb", 32), INK)
                fr.text((150, 524), "awaaz", F("black", 40), BLU)
                if t >= il.t0 + dd * .2:
                    arrow(d, 372, 515, 410)
                    k = eout((t - il.t0 - dd * .2) / .3)
                    rr = 60 * k + 1
                    d.ellipse((490 - rr, 515 - rr, 490 + rr, 515 + rr), fill=YEL, outline=INK, width=4)
                    if k > .6: fr.text((458, 488), "AI", F("black", 50), INK)
                if t >= il.t0 + dd * .45:
                    arrow(d, 566, 515, 604)
                    phone(fr, 630, 420, 150, 190, eout((t - il.t0 - dd * .45) / .3), t, "Nakli")
                if t >= il.t0 + dd * .7:
                    k = eout((t - il.t0 - dd * .7) / .3)
                    fr.text((800, 470 - (1 - k) * 12), "chehra", F("xb", 34), INK)
                    fr.text((800, 512 - (1 - k) * 12), "+ awaaz", F("xb", 34), INK)
                    fr.text((800, 556 - (1 - k) * 12), "NAKLI", F("black", 38), RED)
            else:
                sl = R.line("signs"); dd = sl.t1 - sl.t0
                fr.text((130, 356), "Nakli call ke 3 nishaan", F("xb", 44), INK)
                for i, (txt, f) in enumerate([("Aankhein nahi jhapakti", .1), ("Hoth aur awaaz match nahi", .38), ("Bas 'jaldi paise bhejo'", .7)]):
                    if t >= sl.t0 + dd * f:
                        k = eout((t - sl.t0 - dd * f) / .3)
                        yy = 424 + i * 66 - (1 - k) * 10
                        d.rounded_rectangle((130, yy, 800, yy + 56), 12, fill=(255, 225, 220), outline=INK, width=3)
                        fr.text((150, yy + 6), f"{i + 1}. {txt}", F("xb", 38), INK)
                        cross(d, 830, yy + 12, RED, 1.0)
    tp = T("tip")
    t2 = R.line("tip"); d2 = t2.t1 - t2.t0
    text_card(fr, t, tp, T("b3"), [("1. Phone kaato.", 50, RED, "black", tp),
                                   ("2. Saved number pe call back", 44, GRN, "black", t2.t0 + d2 * .15),
                                   ("3. Family code word poochho", 44, BLU, "black", t2.t0 + d2 * .4),
                                   ("Thagi? 1930 pe call karo", 44, ORG, "black", t2.t0 + d2 * .7)])
    b3, cl = T("b3"), T("cliff")
    if b3 - .1 <= t < cl:
        y = card(fr, (90, 340, 990, 632), eback((t - b3) / .5))
        if y is not None and y < 360:
            fr.text((130, 356), "Asli vs Nakli Chachu:", F("xb", 44), INK)
            phone(fr, 150, 412, 180, 205, eout((t - b3) / .4), t, "Asli", fake=False, asleep=True)
            fr.text((345, 470), "So rahe", F("black", 40), GRN)
            fr.text((345, 516), "the!", F("black", 40), GRN)
            tick(d, 350, 570, GRN, 1.0)
            if t >= T("t3"):
                k = eout((t - T("t3")) / .3)
                phone(fr, 560, 412, 180, 205, k, t, "Nakli")
                fr.text((755, 470 - (1 - k) * 12), "Paise", F("black", 40), RED)
                fr.text((755, 516 - (1 - k) * 12), "maang rahe!", F("black", 34), RED)
                cross(d, 760, 570, RED, 1.0)
    c = R.line("cliff")
    text_card(fr, t, c.t0 + .3, T("cta"), [("Tara mujhe kitna", 50, INK, "xb", c.t0 + .6),
                                           ("yaad rakhti hai?", 52, BLU, "black", c.t0 + (c.t1 - c.t0) * .4),
                                           ("Jawab sunke... chaunk gaya!", 50, RED, "black", c.t0 + (c.t1 - c.t0) * .72)],
              box=(90, 340, 990, 590), fill=(255, 235, 230))


if __name__ == "__main__":
    R, p = build("S2_AIKiKahani_ep13_NakliVideoCall", 13, "Nakli\nVideo Call", LINES, cards, "hook", sys.argv[1],
                 nudge="Family ko bhejo", cta_head="Part 14 jald", cta_body="Family group\nmein bhejo,\nsab bachenge.")
    print(p, round(R.dur, 1), "s violations:", R.violations[:8], len(R.violations))
