"""S2 AI Ki Kahani · Ep 07 · Achha prompt (how to write a good prompt: context + example + format)."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "pilots"))
from s2_kit import L, build, text_card, N, T_, B, F
from s2_tara import card
from reel import eout, ease, eback
INK, RED, ORG, GRN, YEL = (60, 35, 25), (200, 40, 40), (200, 80, 40), (40, 130, 70), (245, 190, 40)
LINES = [
    L(N, "आज तारा ने बबलू का पोस्टर बनाया, और पोस्टर बिल्कुल बेकार निकला!",
      "Aaj Tara ne Bablu ka poster banaya... aur poster bilkul bekaar nikla!", tag="hook", sfx="whoosh", gap=.3),
    L(B, "तारा, मैंने कहा पोस्टर बना दो। ये क्या है?", "Tara, maine kaha 'poster bana do'. Ye kya hai?",
      who="BABLU", tag="b1", sfx="chime"),
    L(T_, "किसका पोस्टर? किसके लिए? कैसा? कुछ बताया ही नहीं!",
      "Kiska poster? Kiske liye? Kaisa? Kuch bataya hi nahi!", who="TARA", tag="ask"),
    L(N, "ए आई नए रसोइए जैसा है। बस खाना बना दो, तो कुछ भी बनेगा।",
      "AI naye cook jaisa hai. Bas 'khaana bana do'... toh kuch bhi banega.", speed=.95, tag="cook", drop=True),
    L(N, "पर बोलो, दो लोग, कम तीखा, पनीर वाला, तो वही मिलेगा।",
      "Par bolo 'do log, kam teekha, paneer wala'... toh wahi milega.", speed=.95, tag="cook2"),
    L(B, "तो अच्छा प्रॉम्प्ट कैसे लिखूँ?", "Toh achha prompt kaise likhoon?", who="BABLU", tag="b2"),
    L(T_, "तीन चीज़ें। पहली, पूरी बात बताओ: क्या, किसके लिए, और क्यों।",
      "Teen cheezein. Pehli, poori baat batao: kya, kiske liye, aur kyun.", who="TARA", pitch=.5, tag="tip", sfx="pop"),
    L(T_, "दूसरी, एक उदाहरण दो। तीसरी, बताओ जवाब कैसा चाहिए, जैसे तीन पॉइंट में।",
      "Doosri, ek example do. Teesri, batao jawab kaisa chahiye, jaise 3 point mein.", who="TARA", tag="tip2"),
    L(B, "ठीक है! मोहल्ला क्रिकेट मैच का पोस्टर, रविवार सुबह आठ बजे, लाल पीला!",
      "Theek hai! Mohalla cricket match ka poster, Sunday subah 8 baje, laal-peela!", who="BABLU", tag="b3"),
    L(T_, "वाह, अब मस्त! बस कोड वर्ड पोस्टर पर मत लिखना!",
      "Waah, ab mast! Bas code word poster pe mat likhna!", who="TARA", pitch=.5, tag="t3", sfx="pop"),
    L(N, "पर अगले दिन, एक चैटबॉट ने बबलू से उसका ओ टी पी माँग लिया।",
      "Par agle din... ek chatbot ne Bablu se uska OTP maang liya.", pre=.4, speed=.93, pitch=-1, tag="cliff", drop=True),
    L(N, "भाग आठ, जल्द। फ़ॉलो करो, और उस दोस्त को भेजो जो ए आई को बस एक लाइन लिखता है।",
      "Part 8 jald. Follow karo, aur us dost ko bhejo jo AI ko bas ek line likhta hai.", tag="cta", sfx="pop", gap=.2),
]

def bubble(fr, x0, y0, txt, size=40, col=INK, fill=(225, 240, 255)):
    f = F("xb", size); w = fr.d.textlength(txt, font=f)
    fr.d.rounded_rectangle((x0, y0, x0 + w + 40, y0 + size + 30), 20, fill=fill)
    fr.d.polygon([(x0 + 24, y0 + size + 28), (x0 + 44, y0 + size + 28), (x0 + 18, y0 + size + 48)], fill=fill)
    fr.text((x0 + 20, y0 + 12), txt, f, col)

def junk_poster(fr, x0, y0, t):
    d = fr.d
    d.rectangle((x0, y0, x0 + 190, y0 + 250), fill=(215, 215, 205), outline=(120, 110, 100), width=4)
    for i in range(6):
        yy = y0 + 30 + i * 36
        d.line([(x0 + 20 + 10 * math.sin(i + t * 3), yy), (x0 + 170, yy + 12 * math.sin(i * 2.1))], fill=(140, 130, 120), width=6)
    fr.text((x0 + 70, y0 + 90), "?", F("black", 80), (150, 140, 130))

def good_poster(fr, x0, y0, k):
    d = fr.d; s = eout(k)
    w, h = 300 * s, 250 * s
    if s < .05: return
    d.rectangle((x0, y0, x0 + w, y0 + h), fill=(230, 50, 45), outline=YEL, width=8)
    if s > .9:
        fr.text((x0 + 22, y0 + 18), "MOHALLA", F("black", 52), YEL)
        fr.text((x0 + 22, y0 + 76), "CRICKET", F("black", 52), (255, 250, 240))
        fr.text((x0 + 22, y0 + 134), "MATCH", F("black", 52), YEL)
        fr.text((x0 + 22, y0 + 196), "Sunday · 8 AM", F("xb", 34), (255, 250, 240))

def pot(fr, x0, y0, good, t):
    d = fr.d
    d.chord((x0, y0, x0 + 170, y0 + 120), 0, 180, fill=(120, 90, 70))
    d.rectangle((x0 - 10, y0 + 54, x0 + 180, y0 + 64), fill=(90, 65, 50))
    for i in range(3):
        sx = x0 + 40 + i * 45
        d.arc((sx, y0 - 50 + 6 * math.sin(t * 4 + i), sx + 30, y0 + 10), 200, 340, fill=(160, 150, 140), width=5)
    col = GRN if good else RED
    d.ellipse((x0 + 130, y0 - 40, x0 + 190, y0 + 20), fill=col)
    fr.text((x0 + 145 if not good else x0 + 140, y0 - 40), "?" if not good else "OK", F("black", 44 if not good else 32), (255, 250, 240))

def cards(fr, t, R):
    T = R.T
    p0, p1 = T("b1"), T("b2")
    if p0 - .1 <= t < p1:
        y = card(fr, (90, 340, 990, 632), eback((t - p0) / .5))
        if y is not None and y < 360:
            if t < T("cook"):
                bubble(fr, 130, 362, "\"poster bana do\"", 44)
                junk_poster(fr, 740, 362, t)
                if t >= T("ask"):
                    for i, (q, c) in enumerate([("Kiska?", RED), ("Kiske liye?", ORG), ("Kaisa?", GRN)]):
                        at = T("ask") + i * .7
                        if t >= at:
                            k = eout((t - at) / .3)
                            fr.text((130 + (1 - k) * 20, 470 + i * 50 - (1 - k) * 0), q, F("black", 46), c)
                else:
                    fr.text((130, 480), "Mila: bekaar", F("black", 56), RED)
                    fr.text((130, 548), "poster!", F("black", 56), RED)
            else:
                fr.text((130, 360), "AI = naya cook", F("black", 56), INK)
                pot(fr, 150, 500, False, t)
                fr.text((360, 470), "\"Khaana bana do\"", F("xb", 36), RED)
                fr.text((360, 516), "= kuch bhi", F("xb", 36), RED)
                if t >= T("cook2") + .3:
                    k = eout((t - T("cook2") - .3) / .4)
                    fr.d.rounded_rectangle((700, 440, 975, 610), 18, fill=(225, 245, 230))
                    if k > .8:
                        fr.text((718, 452), "2 log", F("xb", 40), GRN)
                        fr.text((718, 500), "kam teekha", F("xb", 40), GRN)
                        fr.text((718, 548), "paneer wala!", F("xb", 40), GRN)
    tp = T("tip")
    t2 = R.line("tip2")
    text_card(fr, t, tp, T("b3"), [("Achha prompt =", 60, INK, "black", tp),
                                   ("1. Poori baat (context)", 52, ORG, "black", tp + 1.2),
                                   ("2. Ek example", 52, ORG, "black", t2.t0),
                                   ("3. Format batao", 52, ORG, "black", t2.t0 + (t2.t1 - t2.t0) * .35)])
    b3, cl = T("b3"), T("cliff")
    if b3 - .1 <= t < cl:
        y = card(fr, (90, 340, 990, 632), eback((t - b3) / .5))
        if y is not None and y < 360:
            fr.text((130, 362), "Kya: poster", F("xb", 40), INK)
            fr.text((130, 414), "Kiske liye: mohalla", F("xb", 40), INK)
            fr.text((130, 466), "Kab: Sunday 8 AM", F("xb", 40), INK)
            fr.text((130, 518), "Kaisa: laal-peela", F("xb", 40), INK)
            good_poster(fr, 640, 362, (t - b3 - 1.2) / .5)
    c = R.line("cliff")
    text_card(fr, t, c.t0 + .3, T("cta"), [("Chatbot:", 48, INK, "xb", c.t0 + .6),
                                           ("\"Apna OTP batao\"", 60, RED, "black", c.t0 + (c.t1 - c.t0) * .45),
                                           ("Bablu... ruko!", 52, (120, 30, 30), "black", c.t0 + (c.t1 - c.t0) * .75)],
              box=(90, 340, 990, 590), fill=(255, 235, 230))

if __name__ == "__main__":
    R, p = build("S2_AIKiKahani_ep07_AchhaPrompt", 7, "Achha\nprompt", LINES, cards, "cliff", sys.argv[1],
                 nudge="Us dost ko bhejo", cta_head="Part 8 jald", cta_body="Us dost ko bhejo\njo AI ko bas ek\nline likhta hai.")
    print(p, round(R.dur, 1), "s violations:", R.violations[:8], len(R.violations))
