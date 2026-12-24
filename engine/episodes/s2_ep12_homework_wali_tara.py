"""S2 AI Ki Kahani · Ep 12 · Homework wali Tara (use AI to learn, not to copy)."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "pilots"))
from s2_kit import L, build, text_card, N, T_, B, F
from s2_tara import card
from reel import eout, ease, eback
INK, RED, ORG, GRN, YEL, BLU = (60, 35, 25), (200, 40, 40), (200, 80, 40), (40, 130, 70), (245, 190, 40), (40, 90, 170)
LINES = [
    L(N, "आज तारा ने बबलू का होमवर्क दो मिनट में कर दिया... पर टीचर ने पकड़ लिया!",
      "Aaj Tara ne Bablu ka homework 2 minute mein kar diya... par teacher ne pakad liya!", tag="hook", sfx="whoosh", gap=.3),
    L(B, "तारा, मेरा होमवर्क लिख दो ना!", "Tara, mera homework likh do na!", who="BABLU", tag="b1", sfx="chime"),
    L(T_, "ये लो, हो गया! पौधे धूप से खाना बनाते हैं।", "Yeh lo, ho gaya! Paudhe dhoop se khaana banaate hain.", who="TARA", pitch=.5, tag="done", sfx="pop"),
    L(N, "क्लास में मैम बोलीं: बबलू, ज़रा समझाओ। और बबलू... चुप!",
      "Class mein Ma'am boli: 'Bablu, zara samjhao.' Aur Bablu... chup!", speed=.95, tag="mam"),
    L(B, "तारा, तुम्हारी वजह से डाँट पड़ी!", "Tara, tumhari wajah se daant padi!", who="BABLU", tag="b2"),
    L(N, "ए आई से लिखवाओगे, तो कॉपी भरेगी, दिमाग नहीं। ए आई से समझोगे, तो सच में सीखोगे।",
      "AI se likhwaoge toh copy bharegi, dimaag nahi. AI se samjhoge, toh sach mein seekhoge.", speed=.95, tag="idea", drop=True),
    L(T_, "चलो, अब मैं तुम्हारी ट्यूटर! पहले स्टेप बाय स्टेप समझाती हूँ।",
      "Chalo, ab main tumhari tutor! Pehle step by step samjhaati hoon.", who="TARA", pitch=.5, tag="tutor", sfx="pop"),
    L(T_, "मुझसे लिख दो मत बोलो। बोलो: समझाओ, मुझसे सवाल पूछो, मेरा जवाब चेक करो।",
      "Mujhse 'likh do' mat bolo. Bolo: 'samjhao', 'mujhse sawaal poochho', 'mera jawab check karo'.", who="TARA", tag="tip"),
    L(B, "अगले दिन मैम ने पूछा, और मैंने पूरा समझा दिया!", "Agle din Ma'am ne poocha, aur maine poora samjha diya!", who="BABLU", tag="b3"),
    L(T_, "वाह! अब तो बबलू मुझे पढ़ा रहा है!", "Waah! Ab toh Bablu mujhe padha raha hai!", who="TARA", pitch=.5, tag="t3", sfx="pop"),
    L(N, "रात को बबलू के चाचू का वीडियो कॉल आया... पर चाचू की आँखें झपक ही नहीं रही थीं!",
      "Raat ko Bablu ke Chachu ka VIDEO call aaya... par Chachu ki aankhein jhapak hi nahi rahi thi!", pre=.4, speed=.93, pitch=-1, tag="cliff", drop=True),
    L(N, "भाग तेरह, जल्द। फ़ॉलो करो, और उस दोस्त को भेजो जो होमवर्क ए आई से लिखवाता है।",
      "Part 13 jald. Follow karo, aur us dost ko bhejo jo homework AI se likhwata hai.", tag="cta", sfx="pop", gap=.2),
]
PAPER, LINE_ = (255, 252, 238), (170, 200, 235)


def tick(d, x, y, col=GRN, s=1.0):
    d.line([(x, y + 18 * s), (x + 14 * s, y + 34 * s), (x + 42 * s, y)], fill=col, width=int(8 * s))


def cross(d, x, y, col=RED, s=1.0):
    d.line([(x, y), (x + 36 * s, y + 36 * s)], fill=col, width=int(8 * s))
    d.line([(x + 36 * s, y), (x, y + 36 * s)], fill=col, width=int(8 * s))


def notebook(fr, x, y, w, h, k):
    """Ruled notebook page with a red margin line."""
    d = fr.d
    yy = y - (1 - k) * 20
    d.rounded_rectangle((x, yy, x + w, yy + h), 10, fill=PAPER, outline=INK, width=4)
    for i in range(1, int(h // 40)):
        d.line([(x + 10, yy + i * 40), (x + w - 10, yy + i * 40)], fill=LINE_, width=2)
    d.line([(x + 50, yy + 6), (x + 50, yy + h - 6)], fill=(230, 120, 120), width=3)
    return yy


def scribble(d, x, y, w, p, col=BLU):
    """Handwriting squiggle that grows with p (0..1)."""
    n = max(2, int(40 * p))
    pts = [(x + w * p * i / n, y + 7 * math.sin(i * 1.3)) for i in range(n + 1)]
    d.line(pts, fill=col, width=5)


def stopwatch(fr, x, y, k, label="2 min!"):
    d = fr.d
    yy = y - (1 - k) * 15
    d.ellipse((x, yy, x + 110, yy + 110), fill=(255, 244, 214), outline=INK, width=5)
    d.rectangle((x + 45, yy - 18, x + 65, yy), fill=INK)
    d.line([(x + 55, yy + 55), (x + 55, yy + 22)], fill=RED, width=6)
    d.line([(x + 55, yy + 55), (x + 80, yy + 62)], fill=INK, width=5)
    fr.text((x + 125, yy + 28), label, F("black", 52), ORG)


def cards(fr, t, R):
    T = R.T
    d = fr.d
    p0, p1 = T("b1"), T("tip")
    if p0 - .1 <= t < p1:
        y = card(fr, (90, 340, 990, 632), eback((t - p0) / .5))
        if y is not None and y < 360:
            if t < T("mam"):
                fr.text((130, 356), "Bablu: 'Likh do na!'", F("xb", 44), INK)
                yy = notebook(fr, 130, 420, 440, 190, eout((t - p0) / .4))
                fr.text((190, yy + 6), "Homework:", F("xb", 34), INK)
                if t >= T("done"):
                    dl = R.line("done"); dd = dl.t1 - dl.t0
                    for i in range(3):
                        p = max(0., min(1., (t - dl.t0 - i * dd * .2) / (dd * .3)))
                        if p > 0: scribble(d, 190, yy + 70 + i * 40, 340, p)
                    stopwatch(fr, 620, 440, eout((t - dl.t0) / .3))
            elif t < T("idea"):
                fr.text((130, 356), "Class mein:", F("xb", 44), INK)
                ml = R.line("mam"); dd = ml.t1 - ml.t0
                d.rounded_rectangle((130, 420, 590, 500), 18, fill=(255, 244, 214), outline=INK, width=4)
                fr.text((150, 432), "Ma'am: 'Samjhao!'", F("black", 44), INK)
                if t >= ml.t0 + dd * .6:
                    k = eout((t - ml.t0 - dd * .6) / .3)
                    fr.text((150, 525 - (1 - k) * 15), "Bablu: ...", F("black", 48), BLU)
                    fr.text((420, 512 - (1 - k) * 15), "???", F("black", 64), RED)
                if t >= T("b2"):
                    k = eout((t - T("b2")) / .3)
                    d.rounded_rectangle((640, 420, 950, 600), 18, fill=(255, 225, 220), outline=INK, width=4)
                    fr.text((665, 440), "Copy bhari,", F("xb", 38), INK)
                    fr.text((665, 490), "samjha", F("xb", 38), INK)
                    fr.text((665, 538), "ZERO!", F("black", 46), RED)
                    cross(d, 870, 540, RED, 1.0 * k + .01)
            elif t < T("tutor"):
                il = R.line("idea"); dd = il.t1 - il.t0
                fr.text((130, 356), "AI ko kaise use karo?", F("xb", 44), INK)
                d.rounded_rectangle((130, 420, 530, 610), 18, fill=(255, 225, 220), outline=INK, width=4)
                fr.text((150, 432), "'Likh do'", F("black", 46), RED)
                fr.text((150, 492), "= copy bhari", F("xb", 38), INK)
                fr.text((150, 542), "dimaag khaali", F("xb", 38), INK)
                if t >= il.t0 + dd * .5:
                    k = eout((t - il.t0 - dd * .5) / .3)
                    yo = (1 - k) * 15
                    d.rounded_rectangle((560, 420 - yo, 960, 610 - yo), 18, fill=(225, 245, 225), outline=INK, width=4)
                    fr.text((580, 432 - yo), "'Samjhao'", F("black", 46), GRN)
                    fr.text((580, 492 - yo), "= sochna", F("xb", 38), INK)
                    fr.text((580, 542 - yo), "sach mein seekha", F("xb", 38), INK)
            else:
                tl = R.line("tutor"); dd = tl.t1 - tl.t0
                fr.text((130, 356), "Tara = tutor, writer nahi", F("xb", 44), INK)
                for i, (txt, f) in enumerate([("1. Samjho", .2), ("2. Khud likho", .45), ("3. Check karwao", .7)]):
                    if t >= tl.t0 + dd * f:
                        k = eout((t - tl.t0 - dd * f) / .3)
                        yy = 428 + i * 62 - (1 - k) * 10
                        d.rounded_rectangle((130, yy, 640, yy + 52), 12, fill=(255, 244, 214), outline=INK, width=3)
                        fr.text((150, yy + 4), txt, F("xb", 38), INK)
                        tick(d, 670, yy + 6, GRN, .9)
    tp = T("tip")
    t2 = R.line("tip"); d2 = t2.t1 - t2.t0
    text_card(fr, t, tp, T("b3"), [("'Likh do' mat bolo.", 52, RED, "black", tp),
                                   ("Bolo: 'Samjhao'", 48, GRN, "black", t2.t0 + d2 * .3),
                                   ("'Mujhse sawaal poochho'", 46, BLU, "black", t2.t0 + d2 * .5),
                                   ("'Mera jawab check karo'", 46, ORG, "black", t2.t0 + d2 * .72)])
    b3, cl = T("b3"), T("cliff")
    if b3 - .1 <= t < cl:
        y = card(fr, (90, 340, 990, 632), eback((t - b3) / .5))
        if y is not None and y < 360:
            fr.text((130, 356), "Agle din class mein:", F("xb", 44), INK)
            yy = notebook(fr, 130, 410, 380, 200, eout((t - b3) / .4))
            fr.text((190, yy + 6), "Bablu ne khud", F("xb", 32), INK)
            fr.text((190, yy + 46), "samjhaya!", F("xb", 32), INK)
            tick(d, 400, yy + 120, GRN, 1.4)
            if t >= T("t3"):
                k = eout((t - T("t3")) / .3)
                d.rounded_rectangle((550, 440 - (1 - k) * 15, 950, 580 - (1 - k) * 15), 18, fill=YEL, outline=INK, width=4)
                fr.text((575, 455 - (1 - k) * 15), "Ab Bablu", F("black", 48), INK)
                fr.text((575, 512 - (1 - k) * 15), "Tara ko padhata!", F("xb", 38), INK)
    c = R.line("cliff")
    text_card(fr, t, c.t0 + .3, T("cta"), [("Chachu ka video call...", 50, INK, "xb", c.t0 + .6),
                                           ("par aankhein", 52, BLU, "black", c.t0 + (c.t1 - c.t0) * .45),
                                           ("jhapak hi nahi rahi!", 56, RED, "black", c.t0 + (c.t1 - c.t0) * .75)],
              box=(90, 340, 990, 590), fill=(255, 235, 230))


if __name__ == "__main__":
    R, p = build("S2_AIKiKahani_ep12_HomeworkWaliTara", 12, "Homework\nwali Tara", LINES, cards, "cliff", sys.argv[1],
                 nudge="Us dost ko bhejo", cta_head="Part 13 jald", cta_body="Us dost ko bhejo\njo homework AI se\nlikhwata hai.")
    print(p, round(R.dur, 1), "s violations:", R.violations[:8], len(R.violations))
