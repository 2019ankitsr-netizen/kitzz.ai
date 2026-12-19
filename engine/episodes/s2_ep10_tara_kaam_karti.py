"""S2 AI Ki Kahani · Ep 10 · Tara kaam karti (AI agents do tasks: let them prepare, you check before pay/send)."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "pilots"))
from s2_kit import L, build, text_card, N, T_, B, F
from s2_tara import card
from reel import eout, ease, eback
INK, RED, ORG, GRN, YEL, BLU = (60, 35, 25), (200, 40, 40), (200, 80, 40), (40, 130, 70), (245, 190, 40), (40, 90, 170)
LINES = [
    L(N, "आज तारा ने खुद बबलू का टिकट बुक किया... पर गलत दिन का!",
      "Aaj Tara ne khud Bablu ka ticket book kiya... par galat din ka!", tag="hook", sfx="whoosh", gap=.3),
    L(B, "तारा! मुझे रविवार को जाना था, तुमने शनिवार का ले लिया!",
      "Tara! Mujhe Sunday ko jaana tha, tumne Saturday ka le liya!", who="BABLU", tag="b1", sfx="chime"),
    L(T_, "ओह! तुमने वीकेंड कहा, मैंने पहला दिन चुन लिया।",
      "Oops! Tumne 'weekend' kaha, maine pehla din chun liya.", who="TARA", pitch=.5, tag="sorry", sfx="pop"),
    L(N, "ये है ए आई एजेंट। सिर्फ़ जवाब नहीं देता, खुद वेबसाइट खोलकर काम करता है।",
      "Yeh hai AI agent. Sirf jawab nahi deta, khud website kholkar kaam karta hai.", speed=.95, tag="agent", drop=True),
    L(N, "ढूँढो, चुनो, भरो, पे करो। पर एक गलतफ़हमी, और पूरा काम गलत।",
      "Dhoondho, chuno, bharo, pay karo. Par ek galatfehmi... aur poora kaam galat.", speed=.95, tag="steps"),
    L(B, "तो क्या एजेंट से काम ही ना करवाऊँ?", "Toh kya agent se kaam hi na karwaun?", who="BABLU", tag="b2"),
    L(T_, "करवाओ! पर मुझे तैयारी करने दो, और पे या सेंड से पहले तुम खुद चेक करो।",
      "Karwao! Par mujhe taiyaari karne do, aur pay ya send se pehle tum khud check karo.", who="TARA", pitch=.5, tag="tip", sfx="pop"),
    L(T_, "साफ़ बोलो: दिन, समय, बजट। और कहो: पे से पहले पूछना।",
      "Saaf bolo: din, time, budget. Aur kaho: pay se pehle poochhna.", who="TARA", tag="tip2"),
    L(B, "ठीक है! रविवार सुबह, पाँच सौ के अंदर। पहले मुझे दिखाना!",
      "Theek hai! Sunday subah, 500 ke andar. Pehle mujhe dikhana!", who="BABLU", tag="b3"),
    L(T_, "पक्का! इस बार बॉस तुम हो!", "Pakka! Is baar boss tum ho!", who="TARA", pitch=.5, tag="t3", sfx="pop"),
    L(N, "फिर बबलू ने तारा को फ़ोटो दिखाकर पूछा: ये क्या है? जवाब सुनकर सब हँस पड़े।",
      "Phir Bablu ne Tara ko photo dikhakar poochha: 'yeh kya hai?'... jawab sunke sab hans pade.", pre=.4, speed=.93, pitch=-1, tag="cliff", drop=True),
    L(N, "भाग ग्यारह, जल्द। फ़ॉलो करो, और उस दोस्त को भेजो जो बिना देखे पे दबा देता है।",
      "Part 11 jald. Follow karo, aur us dost ko bhejo jo bina dekhe 'Pay' daba deta hai.", tag="cta", sfx="pop", gap=.2),
]


def tick(d, x, y, col=GRN, s=1.0):
    d.line([(x, y + 18 * s), (x + 14 * s, y + 34 * s), (x + 42 * s, y)], fill=col, width=int(8 * s))


def cross(d, x, y, col=RED, s=1.0):
    d.line([(x, y), (x + 36 * s, y + 36 * s)], fill=col, width=int(8 * s))
    d.line([(x + 36 * s, y), (x, y + 36 * s)], fill=col, width=int(8 * s))


def ticket(fr, x, y, day, col, k):
    """Paper train ticket stub."""
    d = fr.d
    yy = y - (1 - k) * 20
    d.rounded_rectangle((x, yy, x + 330, yy + 150), 14, fill=(255, 244, 214), outline=INK, width=4)
    for i in range(6):
        d.ellipse((x + 236, yy + 8 + i * 24, x + 246, yy + 18 + i * 24), fill=INK)
    fr.text((x + 20, yy + 12), "TICKET", F("xb", 30), INK)
    fr.text((x + 20, yy + 56), day, F("black", 56), col)


def browser(fr, x, y, k):
    d = fr.d
    yy = y - (1 - k) * 20
    d.rounded_rectangle((x, yy, x + 300, yy + 190), 14, fill=(250, 250, 255), outline=INK, width=4)
    d.rectangle((x + 4, yy + 4, x + 296, yy + 38), fill=(210, 225, 245))
    for i, c in enumerate((RED, YEL, GRN)):
        d.ellipse((x + 16 + i * 28, yy + 12, x + 34 + i * 28, yy + 30), fill=c)
    for i in range(3):
        d.rounded_rectangle((x + 20, yy + 58 + i * 42, x + 280 - i * 50, yy + 84 + i * 42), 8, fill=(220, 220, 228))


def steps(fr, x0, y0, t, t0, dd):
    d = fr.d
    names = ["Dhoondho", "Chuno", "Bharo", "Pay"]
    cols = [BLU, ORG, GRN, RED]
    for i, nm in enumerate(names):
        k = eout((t - t0 - i * dd * .1) / .3)
        if k <= 0: continue
        x = x0 + i * 205
        d.rounded_rectangle((x, y0 - (1 - k) * 15, x + 185, y0 + 62 - (1 - k) * 15), 14, fill=cols[i], outline=INK, width=3)
        fr.text((x + 14, y0 + 10 - (1 - k) * 15), nm, F("xb", 34), (255, 250, 240))
    if t >= t0 + dd * .55:
        k = eout((t - t0 - dd * .55) / .3)
        cross(d, x0 + 205 + 70, y0 + 80, RED, 1.2 * k + .01)
        fr.text((x0 + 140, y0 + 140), "Ek galatfehmi = kaam galat", F("xb", 38), RED)


def cards(fr, t, R):
    T = R.T
    d = fr.d
    p0, p1 = T("b1"), T("b2")
    if p0 - .1 <= t < p1:
        y = card(fr, (90, 340, 990, 632), eback((t - p0) / .5))
        if y is not None and y < 360:
            if t < T("agent"):
                fr.text((130, 362), "Bablu ka ticket:", F("xb", 44), INK)
                ticket(fr, 130, 430, "SAT", RED, eout((t - p0) / .4))
                cross(d, 400, 470, RED, 1.3)
                if t >= T("b1") + .9:
                    k = eout((t - T("b1") - .9) / .3)
                    fr.text((520, 430 - (1 - k) * 15), "Chahiye tha:", F("xb", 40), INK)
                    fr.text((520, 480 - (1 - k) * 15), "SUNDAY", F("black", 60), GRN)
                if t >= T("sorry"):
                    k = eout((t - T("sorry")) / .3)
                    fr.text((520 + (1 - k) * 20, 560), "'Weekend' = Sat?", F("xb", 40), ORG)
            elif t < T("steps"):
                fr.text((130, 360), "AI AGENT", F("black", 72), BLU)
                al = R.line("agent"); dd = al.t1 - al.t0
                if t >= al.t0 + dd * .3:
                    k = eout((t - al.t0 - dd * .3) / .3)
                    fr.text((130, 460), "Sirf jawab nahi,", F("xb", 44), INK)
                    fr.text((130, 520), "khud KAAM karta", F("black", 48), ORG)
                if t >= al.t0 + dd * .55:
                    browser(fr, 640, 400, eout((t - al.t0 - dd * .55) / .4))
            else:
                fr.text((130, 362), "Agent ka kaam:", F("xb", 46), INK)
                sl = R.line("steps"); dd = sl.t1 - sl.t0
                steps(fr, 130, 430, t, sl.t0, dd)
    tp = T("tip")
    t2 = R.line("tip2")
    d2 = t2.t1 - t2.t0
    text_card(fr, t, tp, T("b3"), [("Agent ka rule:", 54, INK, "black", tp),
                                   ("1. Tara taiyaari kare", 48, GRN, "black", tp + .9),
                                   ("2. Din, time, budget batao", 48, BLU, "black", t2.t0 + d2 * .1),
                                   ("3. Pay/send se pehle: TUM", 48, RED, "black", t2.t0 + d2 * .55)])
    b3, cl = T("b3"), T("cliff")
    if b3 - .1 <= t < cl:
        y = card(fr, (90, 340, 990, 632), eback((t - b3) / .5))
        if y is not None and y < 360:
            fr.text((130, 362), "Bablu ka order:", F("xb", 46), INK)
            bl = R.line("b3"); dd = bl.t1 - bl.t0
            items = [("Sunday", .1), ("Subah", .25), ("500 ke andar", .4), ("Pehle dikhao!", .65)]
            for i, (txt, f) in enumerate(items):
                if t >= bl.t0 + dd * f:
                    k = eout((t - bl.t0 - dd * f) / .3)
                    yy = 430 + i * 50 - (1 - k) * 10
                    tick(d, 135, yy + 2, GRN, .9)
                    fr.text((190, yy - 4), txt, F("black", 44), INK if i < 3 else RED)
            if t >= T("t3"):
                k = eout((t - T("t3")) / .3)
                d.rounded_rectangle((600, 450 - (1 - k) * 15, 940, 570 - (1 - k) * 15), 18, fill=YEL, outline=INK, width=4)
                fr.text((625, 462 - (1 - k) * 15), "BOSS:", F("xb", 40), INK)
                fr.text((625, 508 - (1 - k) * 15), "Bablu", F("black", 50), INK)
    c = R.line("cliff")
    text_card(fr, t, c.t0 + .3, T("cta"), [("Bablu: 'Yeh kya hai?'", 52, INK, "xb", c.t0 + .6),
                                           ("Jawab sunke", 58, BLU, "black", c.t0 + (c.t1 - c.t0) * .55),
                                           ("sab hans pade!", 58, RED, "black", c.t0 + (c.t1 - c.t0) * .75)],
              box=(90, 340, 990, 590), fill=(255, 235, 230))


if __name__ == "__main__":
    R, p = build("S2_AIKiKahani_ep10_TaraKaamKarti", 10, "Tara kaam\nkarti", LINES, cards, "cliff", sys.argv[1],
                 nudge="Us dost ko bhejo", cta_head="Part 11 jald", cta_body="Us dost ko bhejo\njo bina dekhe\n'Pay' daba deta hai.")
    print(p, round(R.dur, 1), "s violations:", R.violations[:8], len(R.violations))
