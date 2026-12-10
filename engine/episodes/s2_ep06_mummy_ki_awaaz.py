"""S2 AI Ki Kahani · Ep 06 · Mummy ki awaaz (AI voice-clone call scam + family code word)."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "pilots"))
from s2_kit import L, build, text_card, N, T_, B, F
from s2_tara import card
from reel import eout, ease, eback
INK, RED, ORG, GRN = (60, 35, 25), (200, 40, 40), (200, 80, 40), (40, 130, 70)
LINES = [
    L(N, "आज रात बबलू को मम्मी की आवाज़ में कॉल आया, पर मम्मी तो रसोई में थीं!",
      "Aaj raat Bablu ko Mummy ki awaaz mein call aaya... par Mummy toh kitchen mein thi!", tag="hook", sfx="whoosh", gap=.3),
    L(N, "बबलू बेटा, जल्दी से दस हज़ार भेज दो। बहुत ज़रूरी है!", "Bablu beta, jaldi se das hazaar bhej do. Bahut zaroori hai!",
      who="PHONE", pitch=-.8, tag="call", sfx="chime"),
    L(B, "मम्मी? पर आप तो रसोई में हो!", "Mummy? Par aap toh kitchen mein ho!", who="BABLU", tag="b1"),
    L(T_, "रुको बबलू! ये मम्मी नहीं हैं। ये ए आई से बनी नकली आवाज़ है।",
      "Ruko Bablu! Ye Mummy nahi hain. Ye AI se bani nakli awaaz hai.", who="TARA", tag="fake"),
    L(N, "बस कुछ सेकंड का वॉइस नोट, और ए आई उसी आवाज़ में कुछ भी बोल सकता है।",
      "Bas kuch second ka voice note... aur AI usi awaaz mein kuch bhi bol sakta hai.", speed=.95, tag="clone", drop=True),
    L(B, "तो असली और नकली कैसे पहचानूँ?", "Toh asli aur nakli kaise pehchanoon?", who="BABLU", tag="b2"),
    L(T_, "पैसे माँगे और जल्दी मचाए, तो फ़ोन काटो। सेव किए नंबर पर ख़ुद वापस कॉल करो।",
      "Paise maange aur jaldi machaaye, toh phone kaato. Save kiye number pe khud wapas call karo.", who="TARA", pitch=.5, tag="tip", sfx="pop"),
    L(T_, "और घर का एक कोड वर्ड रखो, जो सिर्फ़ परिवार को पता हो। धोखा हो जाए, तो तुरंत उन्नीस सौ तीस पर कॉल करो।",
      "Aur ghar ka ek code word rakho, jo sirf parivaar ko pata ho. Dhokha ho jaaye, toh turant 1930 pe call karo.", who="TARA", tag="code"),
    L(B, "ठीक है! तो हमारा कोड वर्ड है, समोसा!", "Theek hai! Toh hamara code word hai... samosa!", who="BABLU", tag="b3"),
    L(T_, "बबलू! कोड वर्ड सबको सुनाकर नहीं बताते!", "Bablu! Code word sabko sunakar nahi batate!", who="TARA", pitch=.5, tag="t3", sfx="pop"),
    L(N, "अगले दिन, तारा का बनाया पोस्टर बेकार निकला। पर ग़लती, तारा की नहीं थी।",
      "Agle din, Tara ka banaya poster bekaar nikla... par galti Tara ki nahi thi.", pre=.4, speed=.93, pitch=-1, tag="cliff", drop=True),
    L(N, "भाग सात, जल्द। फ़ॉलो करो, और ये वीडियो मम्मी पापा को भेजो।",
      "Part 7 jald. Follow karo, aur ye video Mummy-Papa ko bhejo.", tag="cta", sfx="pop", gap=.2),
]

def phone(fr, x0, y0, t, ring):
    """Paper phone with an incoming 'Mummy' call; ring 0..1 shakes it and sends sound arcs."""
    d = fr.d
    sh = int(5 * math.sin(t * 40)) if ring else 0
    x0 += sh
    d.rounded_rectangle((x0, y0, x0 + 150, y0 + 250), 24, fill=(45, 45, 60))
    d.rounded_rectangle((x0 + 10, y0 + 18, x0 + 140, y0 + 232), 14, fill=(250, 236, 214))
    d.ellipse((x0 + 45, y0 + 40, x0 + 105, y0 + 100), fill=(230, 150, 120))          # caller avatar
    d.chord((x0 + 43, y0 + 32, x0 + 107, y0 + 82), 180, 360, fill=(50, 35, 35))
    fr.text((x0 + 36, y0 + 110), "Mummy", F("black", 24), INK)
    d.ellipse((x0 + 22, y0 + 172, x0 + 62, y0 + 212), fill=(210, 50, 50))
    d.ellipse((x0 + 88, y0 + 172, x0 + 128, y0 + 212), fill=(50, 160, 80))
    if ring:
        for i in range(3):
            r = 30 + i * 22 + 8 * math.sin(t * 6 + i)
            cx, cy = x0 + 150, y0 + 60
            d.arc((cx - r, cy - r, cx + r, cy + r), -50, 50, fill=ORG, width=6)

def wave(fr, x0, y0, w, h, t, col, n=26, seed=1.0):
    d = fr.d
    for i in range(n):
        a = abs(math.sin(i * 1.7 * seed + t * 5)) * .8 + .2
        bh = h * a / 2; x = x0 + i * w / n
        d.rounded_rectangle((x, y0 + h / 2 - bh, x + w / n * .6, y0 + h / 2 + bh), 3, fill=col)

def cards(fr, t, R):
    T = R.T
    p0, p1 = T("call"), T("b2")
    if p0 - .1 <= t < p1:
        y = card(fr, (90, 340, 990, 632), eback((t - p0) / .5))
        if y is not None and y < 360:
            cl = R.line("clone")
            if t < cl.t0:
                phone(fr, 130, 362, t, ring=t < T("fake"))
                if t < T("b1"):
                    fr.text((375, 385), "\"Jaldi 10,000", F("black", 56), INK); fr.text((375, 455), "bhej do!\"", F("black", 56), RED)
                elif t < T("fake"):
                    fr.text((375, 385), "Par Mummy toh", F("black", 56), INK); fr.text((375, 455), "kitchen mein hai!", F("black", 56), ORG)
                else:
                    fr.text((375, 385), "Mummy nahi...", F("black", 56), INK); fr.text((375, 455), "AI ki nakli", F("black", 56), RED)
                    fr.text((375, 525), "awaaz!", F("black", 56), RED)
            else:
                k = (t - cl.t0) / max(1, cl.t1 - cl.t0)
                fr.text((130, 360), "Kuch second ki awaaz", F("black", 48), INK)
                wave(fr, 130, 430, 260, 90, t, (90, 120, 200), n=14)
                fr.text((130, 530), "voice note", F("xb", 40), (120, 90, 70))
                if k > .25:
                    kk = eout((k - .25) / .15)
                    fr.d.rounded_rectangle((420, 440, 420 + 130 * kk, 510), 16, fill=ORG)
                    if kk > .9: fr.text((448, 448), "AI", F("black", 48), (255, 250, 240))
                if k > .5:
                    wave(fr, 590, 430, 340, 90, t, RED, n=18, seed=1.3)
                    fr.text((590, 530), "\"Mummy\" kuch bhi", F("xb", 40), RED)
                    fr.text((590, 576), "bol sakti hai", F("xb", 40), RED)
    tp = T("tip")
    text_card(fr, t, tp, T("code"), [("Paise + jaldi = khatra!", 56, RED, "black", tp),
                                     ("1. Phone kaato", 56, ORG, "black", tp + 1.2),
                                     ("2. Saved number pe", 56, ORG, "black", tp + 2.2),
                                     ("    khud call karo", 56, ORG, "black", tp + 2.2)])
    cd = R.line("code")
    text_card(fr, t, cd.t0, T("cliff"), [("Ghar ka code word", 60, INK, "black", cd.t0),
                                         ("sirf parivaar ko pata", 52, GRN, "black", cd.t0 + .8),
                                         ("Dhokha hua?", 48, INK, "xb", cd.t0 + (cd.t1 - cd.t0) * .55),
                                         ("Turant call: 1930", 60, RED, "black", cd.t0 + (cd.t1 - cd.t0) * .6)])
    c = R.line("cliff")
    text_card(fr, t, c.t0 + 1.2, T("cta"), [("Tara ka poster...", 56, (120, 30, 30), "black", c.t0 + 1.2),
                                            ("bilkul bekaar!", 56, RED, "black", c.t0 + (c.t1 - c.t0) * .45),
                                            ("Galti Tara ki nahi thi.", 48, INK, "xb", c.t0 + (c.t1 - c.t0) * .75)],
              box=(90, 340, 990, 590), fill=(255, 235, 230))

if __name__ == "__main__":
    R, p = build("S2_AIKiKahani_ep06_MummyKiAwaaz", 6, "Mummy ki\nawaaz", LINES, cards, "hook", sys.argv[1],
                 nudge="Family group mein bhejo", cta_head="Part 7 jald", cta_body="Mummy-Papa ko\nbhejo, aaj hi\ncode word rakho.")
    print(p, round(R.dur, 1), "s violations:", R.violations[:8], len(R.violations))
