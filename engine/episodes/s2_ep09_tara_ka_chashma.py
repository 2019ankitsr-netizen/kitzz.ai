"""S2 AI Ki Kahani · Ep 09 · Tara ka chashma (AI bias: AI learns patterns from what it reads)."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "pilots"))
from s2_kit import L, build, text_card, N, T_, B, F
from s2_tara import card
from reel import eout, ease, eback
INK, RED, ORG, GRN, YEL, BLU = (60, 35, 25), (200, 40, 40), (200, 80, 40), (40, 130, 70), (245, 190, 40), (40, 90, 170)
LINES = [
    L(N, "आज तारा की कहानी में हर डॉक्टर आदमी था, और हर नर्स औरत!",
      "Aaj Tara ki kahani mein har doctor aadmi tha, aur har nurse aurat!", tag="hook", sfx="whoosh", gap=.3),
    L(B, "तारा, मेरी दीदी तो डॉक्टर है! ये कहानी गलत है!",
      "Tara, meri Didi toh doctor hai! Yeh kahani galat hai!", who="BABLU", tag="b1", sfx="chime"),
    L(T_, "सॉरी बबलू! मैंने जो पढ़ा, वही दोहरा दिया।",
      "Sorry Bablu! Maine jo padha, wahi dohra diya.", who="TARA", pitch=.5, tag="sorry", sfx="pop"),
    L(N, "ए आई ने लाखों किताबें और पेज पढ़े। जो बात बार बार दिखी, वही उसका चश्मा बन गई।",
      "AI ne laakhon kitaabein aur pages padhe. Jo baat baar baar dikhi... wahi uska chashma ban gayi.", speed=.95, tag="read", drop=True),
    L(N, "इसे बायस कहते हैं। पढ़ाई में जो झुकाव था, जवाब में भी वही आएगा।",
      "Ise BIAS kehte hain. Padhai mein jo jhukaav tha, jawab mein bhi wahi aayega.", speed=.95, tag="bias"),
    L(B, "तो तुम्हारा चश्मा बदलें कैसे?", "Toh tumhara chashma badlein kaise?", who="BABLU", tag="b2"),
    L(T_, "आसान है! मुझसे साफ़ बोलो: अलग अलग तरह के लोग दिखाओ।",
      "Aasaan hai! Mujhse saaf bolo: alag alag tarah ke log dikhao.", who="TARA", pitch=.5, tag="tip", sfx="pop"),
    L(T_, "और पूछो: इसमें कौन छूट गया? मेरा पहला जवाब आँख बंद करके मत मानो।",
      "Aur poochho: ismein kaun chhoot gaya? Mera pehla jawab aankh band karke mat maano.", who="TARA", tag="tip2"),
    L(B, "ठीक है! नई कहानी: डॉक्टर दीदी, और नर्स भैया!",
      "Theek hai! Nayi kahani: Doctor Didi, aur Nurse Bhaiya!", who="BABLU", tag="b3"),
    L(T_, "अब हुई ना पूरी कहानी!", "Ab hui na poori kahani!", who="TARA", pitch=.5, tag="t3", sfx="pop"),
    L(N, "फिर बबलू ने तारा को एक काम दिया: मेरे लिए टिकट बुक कर दो। और तारा ने कर भी दिया।",
      "Phir Bablu ne Tara ko ek kaam diya: 'mere liye ticket book kar do'... aur Tara ne kar bhi diya.", pre=.4, speed=.93, pitch=-1, tag="cliff", drop=True),
    L(N, "भाग दस, जल्द। फ़ॉलो करो, और उस दोस्त को भेजो जो ए आई की हर बात मान लेता है।",
      "Part 10 jald. Follow karo, aur us dost ko bhejo jo AI ki har baat maan leta hai.", tag="cta", sfx="pop", gap=.2),
]

def books(fr, x0, y0, k):
    """Stack of books, each spine saying the same pattern."""
    d = fr.d
    cols = [(200, 80, 40), (40, 90, 170), (40, 130, 70), (150, 95, 55)]
    for i in range(4):
        s = eout(k * 4 - i)
        if s <= 0: continue
        y = y0 + 150 - i * 50
        d.rounded_rectangle((x0 + i * 6, y, x0 + 250 + i * 6, y + 44), 6, fill=cols[i], outline=INK, width=3)
        if s > .8:
            fr.text((x0 + 18 + i * 6, y + 4), "doctor = he", F("xb", 28), (255, 250, 240))

def glasses(fr, cx, cy, t, tint):
    d = fr.d
    r = 62
    for dx in (-80, 80):
        d.ellipse((cx + dx - r, cy - r, cx + dx + r, cy + r), fill=tint, outline=INK, width=9)
    d.arc((cx - 30, cy - 30, cx + 30, cy + 10), 200, 340, fill=INK, width=8)
    d.line([(cx - 142, cy - 10), (cx - 190, cy - 30)], fill=INK, width=8)
    d.line([(cx + 142, cy - 10), (cx + 190, cy - 30)], fill=INK, width=8)
    for dx in (-80, 80):
        fr.text((cx + dx - 26, cy - 22), "he", F("black", 38), INK)

def cards(fr, t, R):
    T = R.T
    p0, p1 = T("b1"), T("b2")
    if p0 - .1 <= t < p1:
        y = card(fr, (90, 340, 990, 632), eback((t - p0) / .5))
        if y is not None and y < 360:
            if t < T("read"):
                fr.text((130, 362), "Tara ki kahani:", F("xb", 44), INK)
                fr.text((130, 420), "Doctor = aadmi", F("black", 52), BLU)
                fr.text((130, 488), "Nurse = aurat", F("black", 52), RED)
                if t >= T("b1") + .6:
                    k = eout((t - T("b1") - .6) / .3)
                    fr.text((600, 430 - (1 - k) * 15), "Didi =", F("xb", 44), INK)
                    fr.text((600, 486 - (1 - k) * 15), "doctor!", F("black", 52), GRN)
                if t >= T("sorry"):
                    k = eout((t - T("sorry")) / .3)
                    fr.text((130 + (1 - k) * 20, 560), "Jo padha, wahi dohraya", F("xb", 40), ORG)
            elif t < T("bias"):
                fr.text((130, 360), "Jo baar baar padha...", F("black", 48), INK)
                rl = R.line("read"); dd = rl.t1 - rl.t0
                books(fr, 130, 432, (t - rl.t0) / (dd * .45))
                if t >= rl.t0 + dd * .55:
                    k = eout((t - rl.t0 - dd * .55) / .4)
                    glasses(fr, 720, 545 - (1 - k) * 20, t, (255, 225, 170))
                    fr.text((560, 420), "= uska chashma", F("black", 40), ORG)
            else:
                fr.text((130, 362), "Ise kehte hain", F("xb", 46), INK)
                fr.text((480, 352), "BIAS", F("black", 72), RED)
                bl = R.line("bias"); dd = bl.t1 - bl.t0
                if t >= bl.t0 + dd * .4:
                    k = eout((t - bl.t0 - dd * .4) / .3)
                    fr.text((130 + (1 - k) * 20, 460), "Padhai mein jhukaav", F("black", 48), ORG)
                    fr.text((130 + (1 - k) * 20, 530), "= jawab mein jhukaav", F("black", 48), RED)
    tp = T("tip")
    t2 = R.line("tip2")
    d2 = t2.t1 - t2.t0
    text_card(fr, t, tp, T("b3"), [("Tara ka chashma badlo:", 54, INK, "black", tp),
                                   ("1. Likho: 'variety dikhao'", 48, GRN, "black", tp + .9),
                                   ("2. Pucho: 'kaun chhoot gaya?'", 48, BLU, "black", t2.t0 + d2 * .1),
                                   ("3. Pehla jawab check karo", 48, RED, "black", t2.t0 + d2 * .55)])
    b3, cl = T("b3"), T("cliff")
    if b3 - .1 <= t < cl:
        y = card(fr, (90, 340, 990, 632), eback((t - b3) / .5))
        if y is not None and y < 360:
            fr.text((130, 370), "Nayi kahani:", F("xb", 48), INK)
            bl = R.line("b3"); dd = bl.t1 - bl.t0
            if t >= bl.t0 + dd * .4:
                k = eout((t - bl.t0 - dd * .4) / .3)
                fr.text((130, 440 - (1 - k) * 15), "Doctor = Didi", F("black", 54), GRN)
            if t >= bl.t0 + dd * .7:
                k = eout((t - bl.t0 - dd * .7) / .3)
                fr.text((130, 510 - (1 - k) * 15), "Nurse = Bhaiya", F("black", 54), BLU)
            if t >= T("t3"):
                fr.text((650, 470), "Poori", F("black", 46), ORG)
                fr.text((650, 522), "kahani!", F("black", 46), ORG)
    c = R.line("cliff")
    text_card(fr, t, c.t0 + .3, T("cta"), [("Bablu: 'Ticket book kar do'", 48, INK, "xb", c.t0 + .6),
                                           ("...aur Tara ne", 58, BLU, "black", c.t0 + (c.t1 - c.t0) * .6),
                                           ("kar bhi diya!", 58, RED, "black", c.t0 + (c.t1 - c.t0) * .75)],
              box=(90, 340, 990, 590), fill=(255, 235, 230))

if __name__ == "__main__":
    R, p = build("S2_AIKiKahani_ep09_TaraKaChashma", 9, "Tara ka\nchashma", LINES, cards, "cliff", sys.argv[1],
                 nudge="Us dost ko bhejo", cta_head="Part 10 jald", cta_body="Us dost ko bhejo\njo AI ki har baat\nmaan leta hai.")
    print(p, round(R.dur, 1), "s violations:", R.violations[:8], len(R.violations))
