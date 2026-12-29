"""S2 AI Ki Kahani · Ep 14 · Tara ki yaad (chatbot memory, chat history & privacy)."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "pilots"))
from s2_kit import L, build, text_card, N, T_, B, F
from s2_tara import card
from reel import eout, ease, eback
INK, RED, ORG, GRN, YEL, BLU = (60, 35, 25), (200, 40, 40), (200, 80, 40), (40, 130, 70), (245, 190, 40), (40, 90, 170)
LINES = [
    L(N, "आज बबलू ने पूछा: तारा, तुम्हें मेरे बारे में क्या याद है?",
      "Aaj Bablu ne poocha: 'Tara, tumhe mere baare mein kya yaad hai?'", tag="hook", sfx="whoosh", gap=.3),
    L(T_, "तीन हफ़्ते पहले तुमने लिखा था: मेरी गुल्लक अलमारी के पीछे छुपी है!",
      "3 hafte pehle tumne likha tha: 'Meri gullak almaari ke peeche chhupi hai!'", who="TARA", pitch=.5, tag="mem", sfx="chime"),
    L(B, "क्या? तुम्हें वो भी याद है?", "Kya? Tumhe woh bhi yaad hai?", who="BABLU", tag="b1"),
    L(T_, "हाँ! तुम जो लिखते हो, वो सेव हो सकता है।",
      "Haan! Tum jo likhte ho, woh save ho sakta hai.", who="TARA", pitch=.5, tag="save", sfx="pop"),
    L(N, "कई ए आई ऐप चैट को कंपनी के सर्वर पर सेव करते हैं, और कुछ में मेमोरी होती है, जो तुम्हारी बातें याद रखती है।",
      "Kai AI apps chat ko company ke server pe save karte hain, aur kuch mein memory hoti hai jo tumhari baatein yaad rakhti hai.", speed=1.04, tag="idea", drop=True),
    L(B, "मतलब मेरी चैट कोई और भी देख सकता है?", "Matlab meri chat koi aur bhi dekh sakta hai?", who="BABLU", tag="b2"),
    L(T_, "हो सकता है। कुछ ऐप चैट से ए आई को बेहतर बनाना भी सीखते हैं।",
      "Ho sakta hai. Kuch apps chats se AI ko behtar banana bhi seekhte hain.", who="TARA", pitch=.5, speed=1.06, tag="train", sfx="pop"),
    L(T_, "सेटिंग्स में मेमोरी और हिस्ट्री देखो, जो नहीं चाहिए डिलीट करो। निजी बात के लिए टेम्पररी चैट, और पासवर्ड या घर का पता कभी नहीं।",
      "Settings mein Memory aur History dekho, jo nahi chahiye delete karo. Private baat? Temporary chat. Password ya ghar ka pata kabhi nahi.", who="TARA", speed=1.06, tag="tip"),
    L(B, "मैंने सब डिलीट कर दिया!", "Maine sab delete kar diya!", who="BABLU", tag="b3"),
    L(T_, "हाहा! अब तारा भूल गई... पर गुल्लक कहीं और छुपा देना!",
      "Haha! Ab Tara bhool gayi... par gullak kahin aur chhupa dena!", who="TARA", pitch=.5, speed=1.06, tag="t3", sfx="pop"),
    L(N, "अगली बार, सीज़न फ़िनाले: तारा के पाँच नियम, जो हर घर को पता होने चाहिए!",
      "Agli baar, season finale: Tara ke 5 niyam, jo har ghar ko pata hone chahiye!", speed=1.0, pitch=-1, tag="cliff", drop=True),
    L(N, "भाग पंद्रह, जल्द। फ़ॉलो करो, और उस दोस्त को भेजो जो चैटबॉट को सब कुछ बता देता है।",
      "Part 15 jald. Follow karo, aur us dost ko bhejo jo chatbot ko sab bata deta hai.", tag="cta", sfx="pop", gap=.2),
]
PAPER, GREY = (255, 244, 214), (225, 235, 250)


def cross(d, x, y, col=RED, s=1.0):
    d.line([(x, y), (x + 30 * s, y + 30 * s)], fill=col, width=int(7 * s))
    d.line([(x + 30 * s, y), (x, y + 30 * s)], fill=col, width=int(7 * s))


def arrow(d, x0, y, x1, col=INK):
    d.line([(x0, y), (x1, y)], fill=col, width=6)
    d.polygon([(x1 + 14, y), (x1 - 4, y - 12), (x1 - 4, y + 12)], fill=col)


def chat_phone(fr, x, y, w, h, k):
    d = fr.d
    yy = y + (1 - k) * 20
    d.rounded_rectangle((x, yy, x + w, yy + h), 20, fill=INK)
    d.rounded_rectangle((x + 10, yy + 18, x + w - 10, yy + h - 14), 12, fill=(250, 250, 245))
    for i in range(3):
        bw = w * (.62 if i % 2 == 0 else .48)
        bx = x + 20 if i % 2 == 0 else x + w - 20 - bw
        col = GREY if i % 2 == 0 else (255, 225, 180)
        d.rounded_rectangle((bx, yy + 32 + i * 38, bx + bw, yy + 60 + i * 38), 10, fill=col, outline=INK, width=2)


def server(fr, x, y, k, t):
    d = fr.d
    for i in range(3):
        yy = y + i * 46 + (1 - k) * 16
        d.rounded_rectangle((x, yy, x + 150, yy + 38), 8, fill=(90, 110, 140), outline=INK, width=3)
        for j in range(3):
            on = (int(t * 4) + i + j) % 3 == 0
            d.ellipse((x + 14 + j * 20, yy + 13, x + 26 + j * 20, yy + 25), fill=(120, 230, 120) if on else (40, 60, 60))
        d.line([(x + 90, yy + 19), (x + 136, yy + 19)], fill=(200, 210, 225), width=4)


def notebook(fr, x, y, k):
    d = fr.d
    yy = y + (1 - k) * 16
    d.rounded_rectangle((x, yy, x + 190, yy + 150), 10, fill=PAPER, outline=INK, width=4)
    for i in range(5):
        d.ellipse((x - 9, yy + 14 + i * 27, x + 9, yy + 30 + i * 27), outline=INK, width=3)
    fr.text((x + 22, yy + 8), "MEMORY", F("black", 30), BLU)
    fr.text((x + 22, yy + 50), "Bablu:", F("xb", 28), INK)
    fr.text((x + 22, yy + 86), "gullak =", F("xb", 28), INK)
    fr.text((x + 22, yy + 116), "almaari", F("black", 28), RED)


def bin_(fr, x, y, k, t):
    d = fr.d
    lid = -18 * (1 - k)
    d.polygon([(x, y + 40), (x + 140, y + 40), (x + 124, y + 190), (x + 16, y + 190)], fill=(150, 160, 175), outline=INK)
    for i in range(3):
        d.line([(x + 40 + i * 30, y + 60), (x + 38 + i * 30, y + 172)], fill=INK, width=4)
    d.rounded_rectangle((x - 10, y + 22 + lid, x + 150, y + 40 + lid), 6, fill=(120, 130, 150), outline=INK, width=3)
    if k > .3:
        bob = 6 * math.sin(t * 5)
        d.rounded_rectangle((x + 30, y - 8 + bob, x + 110, y + 34 + bob), 8, fill=PAPER, outline=INK, width=3)
        fr.text((x + 42, y - 4 + bob), "chat", F("xb", 26), INK)


def cards(fr, t, R):
    T = R.T
    d = fr.d
    p0, p1 = T("mem"), T("tip")
    if p0 - .1 <= t < p1:
        y = card(fr, (90, 340, 990, 632), eback((t - p0) / .5))
        if y is not None and y < 360:
            if t < T("idea"):
                fr.text((130, 356), "Tara ki yaad:", F("xb", 44), INK)
                k = eout((t - p0) / .4)
                yy = 420 + (1 - k) * 14
                d.rounded_rectangle((130, yy, 620, yy + 118), 18, fill=PAPER, outline=INK, width=4)
                fr.text((150, yy + 8), "3 hafte pehle, Bablu:", F("xb", 28), ORG)
                fr.text((150, yy + 42), "'Meri gullak almaari", F("xb", 32), INK)
                fr.text((150, yy + 78), "ke peeche hai!'", F("xb", 32), INK)
                if t >= T("b1"):
                    k = eout((t - T("b1")) / .3)
                    d.rounded_rectangle((660, 420 - (1 - k) * 12, 950, 538 - (1 - k) * 12), 16, fill=GREY, outline=INK, width=3)
                    fr.text((680, 432 - (1 - k) * 12), "Tumhe woh", F("xb", 34), INK)
                    fr.text((680, 478 - (1 - k) * 12), "bhi yaad?!", F("black", 36), BLU)
                if t >= T("save"):
                    k = eout((t - T("save")) / .3)
                    d.rounded_rectangle((130, 556 - (1 - k) * 12, 950, 618 - (1 - k) * 12), 16, fill=(255, 225, 220), outline=RED, width=4)
                    fr.text((150, 564 - (1 - k) * 12), "Jo likho, woh save ho sakta hai", F("black", 38), RED)
            else:
                il = R.line("idea"); dd = il.t1 - il.t0
                fr.text((130, 356), "Tumhari chat kahan jaati hai?", F("xb", 42), INK)
                chat_phone(fr, 130, 418, 150, 150, eout((t - il.t0) / .4))
                fr.text((140, 574), "Tumhari chat", F("xb", 26), INK)
                if t >= il.t0 + dd * .2:
                    arrow(d, 300, 490, 346)
                    server(fr, 375, 420, eout((t - il.t0 - dd * .2) / .3), t)
                    fr.text((370, 574), "Company server", F("xb", 26), INK)
                if t >= il.t0 + dd * .55:
                    arrow(d, 545, 490, 590)
                    notebook(fr, 625, 418, eout((t - il.t0 - dd * .55) / .3))
                if t >= T("b2"):
                    k = eout((t - T("b2")) / .3)
                    d.rounded_rectangle((835, 420 - (1 - k) * 10, 955, 500 - (1 - k) * 10), 14, fill=GREY, outline=INK, width=3)
                    fr.text((850, 424 - (1 - k) * 10), "Koi", F("xb", 30), INK)
                    fr.text((850, 458 - (1 - k) * 10), "aur?", F("black", 32), BLU)
                if t >= T("train"):
                    k = eout((t - T("train")) / .3)
                    d.rounded_rectangle((835, 512 - (1 - k) * 10, 955, 600 - (1 - k) * 10), 14, fill=(255, 225, 220), outline=RED, width=3)
                    fr.text((848, 518 - (1 - k) * 10), "Ho", F("black", 32), RED)
                    fr.text((848, 554 - (1 - k) * 10), "sakta!", F("black", 30), RED)
    tp = T("tip")
    t2 = R.line("tip"); d2 = t2.t1 - t2.t0
    text_card(fr, t, tp, T("b3"), [("1. Settings: Memory dekho", 48, BLU, "black", tp),
                                   ("2. Jo nahi chahiye, delete", 46, RED, "black", t2.t0 + d2 * .2),
                                   ("3. Private? Temporary chat", 46, GRN, "black", t2.t0 + d2 * .45),
                                   ("4. Password, pata: kabhi nahi", 44, ORG, "black", t2.t0 + d2 * .72)])
    b3, cl = T("b3"), T("cliff")
    if b3 - .1 <= t < cl:
        y = card(fr, (90, 340, 990, 632), eback((t - b3) / .5))
        if y is not None and y < 360:
            fr.text((130, 356), "Memory: delete!", F("xb", 44), INK)
            bin_(fr, 160, 432, eout((t - b3) / .5), t)
            fr.text((360, 446), "Sab saaf!", F("black", 44), GRN)
            if t >= T("t3"):
                k = eout((t - T("t3")) / .3)
                d.rounded_rectangle((360, 520 - (1 - k) * 12, 950, 614 - (1 - k) * 12), 16, fill=PAPER, outline=INK, width=3)
                fr.text((380, 526 - (1 - k) * 12), "Tara bhool gayi...", F("xb", 36), INK)
                fr.text((380, 568 - (1 - k) * 12), "gullak kahin aur chhupao!", F("black", 34), RED)
    c = R.line("cliff")
    text_card(fr, t, c.t0 + .3, T("cta"), [("Season finale!", 54, RED, "black", c.t0 + .5),
                                           ("Tara ke 5 niyam", 52, BLU, "black", c.t0 + (c.t1 - c.t0) * .35),
                                           ("jo har ghar ko pata hon", 46, INK, "xb", c.t0 + (c.t1 - c.t0) * .65)],
              box=(90, 340, 990, 590), fill=(255, 235, 230))


if __name__ == "__main__":
    R, p = build("S2_AIKiKahani_ep14_TaraKiYaad", 14, "Tara ki\nYaad", LINES, cards, "cliff", sys.argv[1],
                 nudge="Us dost ko bhejo", cta_head="Part 15 jald", cta_body="Us dost ko bhejo\njo chatbot ko\nsab bata deta hai.")
    print(p, round(R.dur, 1), "s violations:", R.violations[:8], len(R.violations))
