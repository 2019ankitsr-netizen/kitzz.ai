"""S2 AI Ki Kahani · Ep 16 · Nakli naukri (online 'task job' scam run through AI chats)."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "pilots"))
from s2_kit import L, build, text_card, N, T_, B, F
from s2_tara import card
from reel import eout, ease, eback
INK, RED, ORG, GRN, YEL, BLU = (60, 35, 25), (200, 40, 40), (200, 80, 40), (40, 130, 70), (245, 190, 40), (40, 90, 170)
LINES = [
    L(N, "आज बबलू के भैया बोले: वीडियो लाइक करके, मैंने पाँच सौ रुपये कमा लिए!",
      "Aaj Bablu ke bhaiya bole: video like karke maine Rs 500 kama liye!", tag="hook", sfx="whoosh", gap=.3),
    L(B, "तारा, अब बड़ा टास्क है! बस दो हज़ार जमा करो, दस हज़ार मिलेंगे!",
      "Tara, ab bada task hai! Bas Rs 2000 jama karo, Rs 10,000 milenge!", who="BABLU", tag="chat", sfx="pop"),
    L(T_, "रुको बबलू! ये नौकरी नहीं, टास्क स्कैम है।",
      "Ruko Bablu! Yeh naukri nahi... task scam hai.", who="TARA", pitch=.5, tag="scam", sfx="chime"),
    L(T_, "पहले छोटा इनाम, ताकि भरोसा हो जाए।",
      "Pehle chhota inaam, taaki bharosa ho jaaye.", who="TARA", pitch=.5, tag="s1", sfx="pop"),
    L(T_, "फिर कहते हैं, पैसे जमा करो। हर बार, थोड़ा और।",
      "Phir kehte hain: paise jama karo. Har baar thoda aur.", who="TARA", pitch=.5, tag="s2", sfx="pop"),
    L(T_, "आख़िर में, कमाई स्क्रीन पर दिखती है, पर निकलती कभी नहीं।",
      "Aakhir mein kamaai screen pe dikhti hai... par nikalti kabhi nahi.", who="TARA", pitch=.5, speed=1.04, tag="s3", sfx="pop"),
    L(B, "पर चैट वाली दीदी तो, बहुत प्यार से बात करती हैं!",
      "Par chat wali didi toh bahut pyaar se baat karti hain!", who="BABLU", tag="didi"),
    L(T_, "वो चैट, ए आई बॉट भी हो सकता है। एक साथ, हज़ारों लोगों से यही बात।",
      "Woh chat AI bot bhi ho sakta hai. Ek saath hazaaron logon se yahi baat.", who="TARA", pitch=.5, speed=1.04, tag="bot", sfx="chime"),
    L(T_, "याद रखो: असली नौकरी, कभी पैसे नहीं माँगती। ठगी हो, तो फ़ौरन उन्नीस सौ तीस पर कॉल करो।",
      "Yaad rakho: asli naukri kabhi paise nahi maangti. Thagi ho? Turant 1930 pe call karo.", who="TARA", pitch=.5, speed=1.04, tag="tip", sfx="chime"),
    L(B, "भैया ने ग्रुप छोड़ दिया! अब वो सिर्फ़ मेरी वीडियो लाइक करेंगे, फ़्री में!",
      "Bhaiya ne group chhod diya! Ab woh sirf meri video like karenge... free mein!", who="BABLU", tag="b6", sfx="pop"),
    L(N, "अगली बार: तारा ने लिखी, दादी की इंग्लिश चिट्ठी... पर एक शब्द ने सबको हँसा दिया!",
      "Agli baar: Tara ne likhi Dadi ki English chitthi... par ek shabd ne sabko hansa diya!",
      speed=1.02, pitch=-1, tag="cliff", drop=True),
    L(N, "भाग सत्रह, जल्द। फ़ॉलो करो, और ये उस दोस्त को भेजो, जो घर बैठे कमाई ढूँढ रहा है।",
      "Part 17 jald. Follow karo, aur yeh us dost ko bhejo jo 'ghar baithe kamaai' dhoondh raha hai.",
      tag="cta", sfx="pop", gap=.2),
]
PAPER, GREY, CHAT = (255, 244, 214), (225, 235, 250), (220, 248, 205)


def bubble(fr, x, y, w, txt, size, col, fill, k=1.0):
    d = fr.d
    yy = y + (1 - k) * 14
    d.rounded_rectangle((x, yy, x + w, yy + size + 26), 16, fill=fill, outline=INK, width=3)
    fr.text((x + 16, yy + 8), txt, F("xb", size), col)


def phone(d, x, y, w, h, col=INK):
    d.rounded_rectangle((x, y, x + w, y + h), 12, fill=(250, 250, 245), outline=col, width=3)
    d.rectangle((x + 6, y + 10, x + w - 6, y + 18), fill=(40, 160, 90))


def robot(d, cx, cy, s, t):
    d.rounded_rectangle((cx - 50 * s, cy - 40 * s, cx + 50 * s, cy + 40 * s), int(16 * s), fill=(200, 215, 235), outline=INK, width=4)
    blink = (t * 1.3) % 3 < .12
    for ex in (-22, 22):
        if blink: d.line([(cx + (ex - 10) * s, cy - 6 * s), (cx + (ex + 10) * s, cy - 6 * s)], fill=INK, width=4)
        else: d.ellipse((cx + (ex - 10) * s, cy - 16 * s, cx + (ex + 10) * s, cy + 4 * s), fill=RED, outline=INK, width=3)
    d.arc((cx - 20 * s, cy + 2 * s, cx + 20 * s, cy + 26 * s), 0, 180, fill=INK, width=4)
    d.line([(cx, cy - 40 * s), (cx, cy - 62 * s)], fill=INK, width=4)
    d.ellipse((cx - 9 * s, cy - 76 * s, cx + 9 * s, cy - 58 * s), fill=YEL, outline=INK, width=3)


def lock(d, x, y):
    d.arc((x + 8, y - 26, x + 44, y + 12), 180, 360, fill=INK, width=7)
    d.rounded_rectangle((x, y - 6, x + 52, y + 40), 8, fill=YEL, outline=INK, width=4)
    d.ellipse((x + 20, y + 8, x + 32, y + 20), fill=INK)


def cards(fr, t, R):
    T = R.T
    d = fr.d
    # 1. WhatsApp "job" chat
    p0, p1 = T("chat") - .2, T("scam")
    if p0 - .1 <= t < p1:
        y = card(fr, (90, 340, 990, 632), eback((t - p0) / .5), fill=CHAT)
        if y is not None and y < 360:
            fr.text((130, 352), "Bhaiya ka 'job' group", F("black", 44), GRN)
            dd = p1 - p0
            rows = [(0.0, 130, "Job! Video like karo, kamao", 40, INK, (255, 255, 255), 640),
                    (.25, 130, "Rs 500 credited!", 40, GRN, (235, 255, 225), 400),
                    (.5, 190, "Ab Rs 2000 jama > Rs 10,000!", 40, RED, (255, 255, 255), 760)]
            for i, (a, x, txt, s, col, fl, w) in enumerate(rows):
                ta = p0 + dd * a
                if t >= ta:
                    bubble(fr, x, 416 + i * 72, w, txt, s, col, fl, eout((t - ta) / .3))
    # 2. scam ladder
    s0, s1 = T("scam"), T("didi")
    if s0 - .1 <= t < s1:
        y = card(fr, (90, 340, 990, 632), eback((t - s0) / .5), fill=(255, 250, 240))
        if y is not None and y < 360:
            k = eout((t - s0) / .3)
            fr.text((130, 352), "TASK SCAM", F("black", 52), RED)
            fr.text((480, 362), "ki seedhi", F("xb", 40), INK)
            if t < T("s1"):
                sc = 1 + .06 * math.sin(t * 9)
                d.rounded_rectangle((180, 450, 900, 580), 22, fill=(255, 225, 220), outline=RED, width=6)
                fr.text((230, 470), "Naukri nahi, jaal hai!", F("black", int(54 * sc)), RED)
            else:
                steps = [("s1", GRN, "1. Inaam", "Rs 500 = bharosa"),
                         ("s2", ORG, "2. Jama karo", "2k > 5k > 20k..."),
                         ("s3", RED, "3. Paisa atka", "Nikalta nahi!")]
                for i, (tg, col, a, b) in enumerate(steps):
                    if t < T(tg): continue
                    kk = eout((t - T(tg)) / .35)
                    x = 120 + i * 285; h = 100 + i * 36
                    top = 620 - h - (1 - kk) * 20
                    d.rounded_rectangle((x, top, x + 275, 620), 16, fill=col, outline=INK, width=4)
                    fr.text((x + 12, top + 8), a, F("black", 36), (255, 250, 240))
                    fr.text((x + 12, top + 52), b, F("xb", 30), (255, 250, 240))
                if t >= T("s1"):
                    # cheese on the first step: the bait
                    cx, cy = 230, 470
                    if t < T("s2"):
                        d.polygon([(cx, cy + 40), (cx + 90, cy + 40), (cx + 90, cy)], fill=YEL, outline=INK)
                        for hx, hy in ((cx + 60, cy + 28), (cx + 76, cy + 16)): d.ellipse((hx - 5, hy - 5, hx + 5, hy + 5), fill=(220, 160, 30))
                        fr.text((cx + 110, cy + 6), "chaara!", F("xb", 30), ORG)
                if t >= T("s3"):
                    kk = eout((t - T("s3") - .4) / .3)
                    if kk > 0:
                        oy = (1 - kk) * 10
                        d.rounded_rectangle((706, 552 - oy, 846, 596 - oy), 10, fill=(240, 240, 240), outline=INK, width=2)
                        fr.text((718, 558 - oy), "Withdraw", F("xb", 26), INK)
                        d.line([(706, 552 - oy), (846, 596 - oy)], fill=INK, width=5); d.line([(706, 596 - oy), (846, 552 - oy)], fill=INK, width=5)
                        lock(d, 870, 552 - oy)
    # 3. Bablu: "didi" + AI bot sending same chat to many phones
    b0, b1 = T("didi"), T("tip")
    if b0 - .1 <= t < b1:
        y = card(fr, (90, 340, 990, 632), eback((t - b0) / .5), fill=GREY)
        if y is not None and y < 360:
            if t < T("bot"):
                fr.text((130, 352), "Chat wali 'didi'", F("black", 46), BLU)
                k = eout((t - b0) / .3)
                bubble(fr, 130, 430, 720, "Hello ji! Aap bahut smart ho :)", 40, INK, (255, 255, 255), k)
                bubble(fr, 210, 520, 720, "Bas ek aur task, pakka paisa!", 40, RED, (255, 255, 255), eout((t - b0 - .6) / .3))
            else:
                fr.text((130, 352), "1 AI bot, 1000 chats", F("black", 46), BLU)
                robot(d, 250, 500, 1.2, t)
                kk = (t - T("bot")) / 1.6
                for i in range(8):
                    c, r = i % 4, i // 4
                    px, py = 470 + c * 125, 420 + r * 100
                    a = eout(max(0, min(1, kk * 8 - i)))
                    if a <= 0: continue
                    d.line([(310, 500), (px, py + 40)], fill=(150, 160, 190), width=2)
                    phone(d, px, py + (1 - a) * 10, 90, 84)
                    d.rounded_rectangle((px + 10, py + 30, px + 80, py + 56), 8, fill=(235, 255, 225), outline=INK, width=2)
                    fr.text((px + 14, py + 32), "Hi ji!", F("xb", 18), INK)
    # 4. tip
    tp = T("tip"); tl = R.line("tip"); dd = tl.t1 - tl.t0
    text_card(fr, t, tp, T("b6"), [("Asli naukri kabhi", 50, INK, "black", tp),
                                   ("paise nahi maangti!", 50, RED, "black", tp + dd * .12),
                                   ("Thagi? Turant call 1930", 44, BLU, "black", tp + dd * .5),
                                   ("ya cybercrime.gov.in", 40, GRN, "xb", tp + dd * .6)])
    # 5. callback: free like
    c0, c1 = T("b6"), T("cliff")
    if c0 - .1 <= t < c1:
        y = card(fr, (90, 340, 990, 632), eback((t - c0) / .5), fill=(255, 235, 240))
        if y is not None and y < 360:
            fr.text((130, 352), "Bhaiya: group chhoda!", F("black", 46), GRN)
            k = eout((t - c0) / .4)
            cx, cy = 280, 500 + (1 - k) * 14
            pulse = 5.2 * (1 + .08 * math.sin(t * 8))
            pts = [(cx + pulse * 16 * math.sin(a) ** 3,
                    cy - pulse * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)))
                   for a in [i * 2 * math.pi / 80 for i in range(80)]]
            d.polygon(pts, fill=RED, outline=INK, width=4)
            fr.text((460, 430), "Free ka like!", F("black", 52), RED)
            fr.text((460, 500), "Scam group: BLOCK", F("xb", 42), INK)
    # 6. cliffhanger
    c = R.line("cliff"); cd = c.t1 - c.t0
    text_card(fr, t, c.t0 + .3, T("cta"), [("Agli baar: Dadi ki", 52, RED, "black", c.t0 + .5),
                                           ("English chitthi!", 52, BLU, "black", c.t0 + cd * .35),
                                           ("Par ek shabd ne", 44, INK, "xb", c.t0 + cd * .65),
                                           ("sabko hansa diya...", 44, INK, "xb", c.t0 + cd * .65)],
              box=(90, 340, 990, 632), fill=(255, 235, 230))


if __name__ == "__main__":
    R, p = build("S2_AIKiKahani_ep16_NakliNaukri", 16, "Nakli\nNaukri", LINES, cards, "cliff", sys.argv[1],
                 nudge="Us dost ko bhejo", cta_head="Part 17 jald",
                 cta_body="Us dost ko bhejo jo\n'ghar baithe kamaai'\ndhoondh raha hai.")
    print(p, round(R.dur, 1), "s violations:", R.violations[:8], len(R.violations))
