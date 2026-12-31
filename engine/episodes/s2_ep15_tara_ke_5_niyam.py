"""S2 AI Ki Kahani · Ep 15 · Tara ke 5 niyam (season finale recap: 5 rules for using AI safely)."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "pilots"))
from s2_kit import L, build, text_card, N, T_, B, F
from s2_tara import card
from reel import eout, ease, eback
INK, RED, ORG, GRN, YEL, BLU = (60, 35, 25), (200, 40, 40), (200, 80, 40), (40, 130, 70), (245, 190, 40), (40, 90, 170)
LINES = [
    L(N, "आज सीज़न फ़िनाले! तारा ने पूरे घर को बुलाया।",
      "Aaj season finale! Tara ne poore ghar ko bulaya.", tag="hook", sfx="whoosh", gap=.3),
    L(T_, "आज मैं लिखूँगी, मेरे पाँच नियम। हर घर के लिए!",
      "Aaj main likhungi mere 5 niyam. Har ghar ke liye!", who="TARA", pitch=.5, tag="chart", sfx="chime"),
    L(T_, "पहला: ए आई अंदाज़ा लगाता है। ज़रूरी बात हो, तो ख़ुद जाँचो।",
      "1: AI andaaza lagata hai. Zaroori baat? Khud check karo.", who="TARA", pitch=.5, speed=1.04, tag="r1", sfx="pop"),
    L(B, "जैसे तुमने वो ग़लत जवाब दिया था!", "Jaise tumne woh galat jawab diya tha!", who="BABLU", tag="b1"),
    L(T_, "दूसरा: ओ टी पी, पासवर्ड, आधार नंबर, किसी चैटबॉट को कभी नहीं।",
      "2: OTP, password, Aadhaar number... kisi chatbot ko kabhi nahi.", who="TARA", pitch=.5, speed=1.04, tag="r2", sfx="pop"),
    L(T_, "तीसरा: अजीब फ़ोटो, आवाज़, या वीडियो कॉल? फ़ोन काटो, और ख़ुद वापस कॉल करो।",
      "3: Ajeeb photo, awaaz ya video call? Phone kaato, khud wapas call karo.", who="TARA", pitch=.5, speed=1.06, tag="r3", sfx="pop"),
    L(T_, "चौथा: साफ़ बताओ, क्या चाहिए, किसके लिए, और एक उदाहरण दो।",
      "4: Saaf batao kya chahiye, kiske liye, aur ek example do.", who="TARA", pitch=.5, speed=1.06, tag="r4", sfx="pop"),
    L(T_, "पाँचवाँ: फ़ैसला तुम्हारा। ए आई सिर्फ़ मदद करता है।",
      "5: Faisla tumhara. AI sirf madad karta hai.", who="TARA", pitch=.5, tag="r5", sfx="pop"),
    L(T_, "इसका स्क्रीनशॉट लो, और फ़ैमिली ग्रुप में भेज दो!",
      "Iska screenshot lo, aur family group mein bhej do!", who="TARA", pitch=.5, tag="tip", sfx="chime"),
    L(B, "और मेरा छठा नियम: तारा से होमवर्क नहीं, सिर्फ़ जोक्स!",
      "Aur mera 6th niyam: Tara se homework nahi... sirf jokes!", who="BABLU", tag="b6"),
    L(T_, "हाहा! चलो, ये भी मंज़ूर!", "Haha! Chalo, yeh bhi manzoor!", who="TARA", pitch=.5, tag="t6", sfx="pop"),
    L(N, "नए साल में, नया किस्सा: बबलू के भैया को व्हाट्सऐप पर नौकरी मिली... वीडियो लाइक करो, पैसे कमाओ!",
      "Naye saal mein naya kissa: Bablu ke bhaiya ko WhatsApp pe job mili... 'video like karo, paise kamao!'",
      speed=1.02, pitch=-1, tag="cliff", drop=True),
    L(N, "भाग सोलह, जल्द। फ़ॉलो करो, और ये पाँच नियम उस घरवाले को भेजो, जिसे इनकी सबसे ज़्यादा ज़रूरत है।",
      "Part 16 jald. Follow karo, aur yeh 5 niyam us gharwale ko bhejo jise inki sabse zyada zaroorat hai.",
      tag="cta", sfx="pop", gap=.2),
]
PAPER, GREY = (255, 244, 214), (225, 235, 250)
CHART = (255, 252, 236)
RULES = [  # tag, colour, line 1, line 2, callback
    ("r1", BLU, "AI andaaza lagata hai", "Zaroori baat? Khud check!", "Yaad hai? Ep 2"),
    ("r2", RED, "OTP, password, Aadhaar", "Chatbot ko kabhi nahi", "Yaad hai? Ep 8"),
    ("r3", ORG, "Ajeeb photo/awaaz/call?", "Kaato, khud call karo", "Ep 5, 6, 13"),
    ("r4", GRN, "Saaf batao + example do", "Kya, kiske liye, kaisa", "Yaad hai? Ep 7"),
    ("r5", INK, "Faisla tumhara", "AI sirf madad karta hai", "Ep 10, 12"),
]


def tick(d, x, y, col=GRN, s=1.0):
    d.line([(x, y + 14 * s), (x + 12 * s, y + 28 * s), (x + 34 * s, y)], fill=col, width=int(7 * s))


def pin(d, x, y):
    d.ellipse((x - 11, y - 11, x + 11, y + 11), fill=RED, outline=INK, width=3)


def family(fr, x, y, k, t):
    """Tiny paper cut-out family (Mummy, Papa, Dadi) gathering on the card."""
    d = fr.d
    cols = [(200, 80, 120), (60, 110, 170), (230, 230, 225)]
    names = ["Mummy", "Papa", "Dadi"]
    for i in range(3):
        kk = eout(max(0, min(1, k * 3 - i)))
        if kk <= 0: continue
        cx = x + i * 150
        bob = 4 * math.sin(t * 4 + i)
        yy = y + (1 - kk) * 30 + bob
        d.ellipse((cx - 26, yy, cx + 26, yy + 52), fill=(240, 195, 150), outline=INK, width=3)
        if i == 2:
            d.arc((cx - 30, yy - 6, cx + 30, yy + 40), 180, 360, fill=(200, 200, 200), width=8)
        else:
            d.arc((cx - 28, yy - 6, cx + 28, yy + 36), 180, 360, fill=INK, width=9)
        d.ellipse((cx - 12, yy + 20, cx - 6, yy + 26), fill=INK); d.ellipse((cx + 6, yy + 20, cx + 12, yy + 26), fill=INK)
        d.arc((cx - 10, yy + 28, cx + 10, yy + 42), 0, 180, fill=INK, width=3)
        d.rounded_rectangle((cx - 40, yy + 56, cx + 40, yy + 140), 18, fill=cols[i], outline=INK, width=3)
        fr.text((cx - 44, yy + 146), names[i], F("xb", 26), INK)


def chart_head(fr, done):
    d = fr.d
    fr.text((130, 352), "Tara ke 5 niyam", F("black", 46), RED)
    for i in range(5):
        cx = 620 + i * 66
        filled = i < done
        d.ellipse((cx, 360, cx + 48, 408), fill=(RULES[i][1] if filled else CHART), outline=INK, width=3)
        fr.text((cx + 14, 362), str(i + 1), F("black", 32), (255, 250, 240) if filled else INK)


def rule_panel(fr, t, i, t0):
    d = fr.d
    tag, col, l1, l2, cb = RULES[i]
    k = eout((t - t0) / .35)
    yy = 430 + (1 - k) * 18
    d.rounded_rectangle((130, yy, 950, yy + 186), 18, fill=CHART, outline=col, width=5)
    pin(d, 150, yy + 4); pin(d, 930, yy + 4)
    d.ellipse((152, yy + 30, 262, yy + 140), fill=col, outline=INK, width=4)
    fr.text((186, yy + 36), str(i + 1), F("black", 76), (255, 250, 240))
    fr.text((290, yy + 22), l1, F("black", 42), col)
    fr.text((290, yy + 76), l2, F("xb", 38), INK)
    if t >= t0 + .6:
        kk = eout((t - t0 - .6) / .3)
        d.rounded_rectangle((290, yy + 128 - (1 - kk) * 8, 560, yy + 172 - (1 - kk) * 8), 14, fill=(255, 225, 180), outline=INK, width=2)
        fr.text((306, yy + 132 - (1 - kk) * 8), cb, F("xb", 28), INK)
        tick(d, 860, yy + 130, GRN, 1.2)


def cards(fr, t, R):
    T = R.T
    d = fr.d
    # 1. family gathers + empty chart
    p0, p1 = T("chart") - .4, T("tip")
    if p0 - .1 <= t < p1:
        y = card(fr, (90, 340, 990, 632), eback((t - p0) / .5), fill=(255, 250, 240))
        if y is not None and y < 360:
            if t < T("r1"):
                fr.text((130, 352), "Poora ghar aa gaya!", F("black", 46), INK)
                family(fr, 200, 420, (t - p0) / 1.2, t)
                if t >= T("chart"):
                    k = eout((t - T("chart")) / .4)
                    d.rounded_rectangle((640, 424 - (1 - k) * 14, 950, 610 - (1 - k) * 14), 16, fill=CHART, outline=RED, width=5)
                    pin(d, 795, 426 - (1 - k) * 14)
                    fr.text((668, 450 - (1 - k) * 14), "TARA KE", F("black", 40), RED)
                    fr.text((668, 500 - (1 - k) * 14), "5 NIYAM", F("black", 52), BLU)
                    fr.text((668, 562 - (1 - k) * 14), "har ghar ke liye", F("xb", 26), INK)
            else:
                cur = 0
                for i, r in enumerate(RULES):
                    if t >= T(r[0]): cur = i
                chart_head(fr, cur + 1)
                rule_panel(fr, t, cur, T(RULES[cur][0]))
                if T("b1") <= t < T("r2"):
                    k = eout((t - T("b1")) / .3)
                    d.rounded_rectangle((600, 548 - (1 - k) * 10, 940, 606 - (1 - k) * 10), 14, fill=GREY, outline=INK, width=3)
                    fr.text((616, 554 - (1 - k) * 10), "Bablu: 'Galat jawab!'", F("xb", 30), BLU)
    # 2. tip: screenshot summary card
    tp = T("tip"); tl = R.line("tip"); dd = tl.t1 - tl.t0
    text_card(fr, t, tp, T("b6"), [("1. AI andaaza: khud check", 42, BLU, "black", tp),
                                   ("2. OTP/password: kabhi nahi", 42, RED, "black", tp + dd * .12),
                                   ("3. Ajeeb call? Khud call karo", 42, ORG, "black", tp + dd * .24),
                                   ("4. Saaf batao + example", 42, GRN, "black", tp + dd * .36),
                                   ("5. Faisla tumhara", 42, INK, "black", tp + dd * .48)])
    if tp + dd * .55 <= t < T("b6"):
        k = eout((t - tp - dd * .55) / .3)
        d.rounded_rectangle((690, 548 - (1 - k) * 10, 960, 612 - (1 - k) * 10), 16, fill=(255, 225, 180), outline=INK, width=3)
        fr.text((708, 556 - (1 - k) * 10), "Screenshot lo!", F("black", 34), RED)
    # 3. Bablu's rule 6
    b6, cl = T("b6"), T("cliff")
    if b6 - .1 <= t < cl:
        y = card(fr, (90, 340, 990, 632), eback((t - b6) / .5))
        if y is not None and y < 360:
            fr.text((130, 352), "Bablu ka niyam 6:", F("black", 46), BLU)
            k = eout((t - b6) / .4)
            yy = 430 + (1 - k) * 14
            d.rounded_rectangle((130, yy, 950, yy + 100), 18, fill=CHART, outline=BLU, width=5)
            fr.text((156, yy + 8), "Homework nahi...", F("xb", 38), INK)
            fr.text((156, yy + 52), "sirf jokes!", F("black", 40), ORG)
            if t >= T("t6"):
                kk = eout((t - T("t6")) / .3)
                d.rounded_rectangle((560, 548 - (1 - kk) * 10, 950, 614 - (1 - kk) * 10), 16, fill=(220, 245, 220), outline=GRN, width=4)
                fr.text((580, 556 - (1 - kk) * 10), "Tara: Manzoor!", F("black", 38), GRN)
                tick(d, 900, 560 - (1 - kk) * 10, GRN, 1.0)
    # 4. cliffhanger
    c = R.line("cliff"); cd = c.t1 - c.t0
    text_card(fr, t, c.t0 + .3, T("cta"), [("Naye saal, naya kissa!", 52, RED, "black", c.t0 + .5),
                                           ("WhatsApp pe 'job' mili...", 46, BLU, "black", c.t0 + cd * .4),
                                           ("'Video like karo, paise", 44, INK, "xb", c.t0 + cd * .65),
                                           ("kamao!' Sach ya scam?", 44, INK, "xb", c.t0 + cd * .65)],
              box=(90, 340, 990, 632), fill=(255, 235, 230))


if __name__ == "__main__":
    R, p = build("S2_AIKiKahani_ep15_TaraKe5Niyam", 15, "Tara ke\n5 Niyam", LINES, cards, "cliff", sys.argv[1],
                 nudge="Family group mein bhejo", cta_head="Part 16 jald",
                 cta_body="Yeh 5 niyam us\ngharwale ko bhejo\njise zaroorat hai.")
    print(p, round(R.dur, 1), "s violations:", R.violations[:8], len(R.violations))
