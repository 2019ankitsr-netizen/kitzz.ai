"""S2 AI Ki Kahani · Ep 08 · OTP mat dena (never share OTP / password / Aadhaar / card number with a chatbot)."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "pilots"))
from s2_kit import L, build, text_card, N, T_, B, F
from s2_tara import card
from reel import eout, ease, eback
INK, RED, ORG, GRN, YEL, BLU = (60, 35, 25), (200, 40, 40), (200, 80, 40), (40, 130, 70), (245, 190, 40), (40, 90, 170)
LINES = [
    L(N, "आज एक चैटबॉट ने बबलू से उसका ओ टी पी माँग लिया!",
      "Aaj ek chatbot ne Bablu se uska OTP maang liya!", tag="hook", sfx="whoosh", gap=.3),
    L(B, "तारा, बैंक ए आई बोल रहा, ओ टी पी डालो, इनाम मिलेगा!",
      "Tara, 'bank AI' bol raha: OTP daalo, inaam milega!", who="BABLU", tag="b1", sfx="chime"),
    L(T_, "रुको बबलू! कोई असली बैंक कभी ओ टी पी नहीं माँगता।",
      "Ruko Bablu! Koi asli bank kabhi OTP nahi maangta.", who="TARA", pitch=.5, tag="stop", sfx="pop"),
    L(N, "ओ टी पी तुम्हारे घर की चाबी जैसा है। चाबी दी, तो घर खुल गया।",
      "OTP tumhare ghar ki chaabi jaisa hai. Chaabi di... toh ghar khul gaya.", speed=.95, tag="key", drop=True),
    L(N, "और चैट सेव हो सकती है, या चैटबॉट ही नकली हो सकता है।",
      "Aur chat save ho sakti hai... ya chatbot hi nakli ho sakta hai.", speed=.95, tag="fake"),
    L(B, "पर तुम भी तो चैटबॉट हो। तुम्हें बता दूँ?", "Par tum bhi toh chatbot ho... tumhe bata doon?",
      who="BABLU", tag="b2"),
    L(T_, "मुझे भी नहीं! सीधा नियम: किसी भी चैटबॉट में चार चीज़ें कभी नहीं।",
      "Mujhe bhi nahi! Seedha rule: kisi bhi chatbot mein 4 cheezein kabhi nahi.", who="TARA", pitch=.5, tag="tip", sfx="pop"),
    L(T_, "ओ टी पी, पासवर्ड, आधार नंबर, और कार्ड नंबर। गलती हो जाए, तो फ़ौरन एक नौ तीन शून्य पर कॉल करो।",
      "OTP, password, Aadhaar number, aur card number. Galti ho jaaye, toh turant 1930 pe call karo.", who="TARA", tag="tip2"),
    L(B, "ठीक है! पासवर्ड तो मैं मम्मी को भी नहीं बताता!",
      "Theek hai! Password toh main Mummy ko bhi nahi batata!", who="BABLU", tag="b3"),
    L(T_, "बस फ़ैमिली कोड वर्ड मम्मी को ज़रूर बताना!",
      "Bas family code word Mummy ko zaroor batana!", who="TARA", pitch=.5, tag="t3", sfx="pop"),
    L(N, "फिर तारा ने एक कहानी लिखी, जिसमें हर डॉक्टर आदमी था, और हर नर्स औरत।",
      "Phir Tara ne ek kahani likhi... jismein har doctor aadmi tha, aur har nurse aurat.", pre=.4, speed=.93, pitch=-1, tag="cliff", drop=True),
    L(N, "भाग नौ, जल्द। फ़ॉलो करो, और उस दोस्त को भेजो जो हर जगह ओ टी पी बता देता है।",
      "Part 9 jald. Follow karo, aur us dost ko bhejo jo har jagah OTP bata deta hai.", tag="cta", sfx="pop", gap=.2),
]

def chat_bubble(fr, x0, y0, who, txt, k, fill=(230, 230, 225)):
    s = eout(k)
    if s < .05: return
    f1, f2 = F("black", 30), F("xb", 40)
    w = max(fr.d.textlength(txt, font=f2), fr.d.textlength(who, font=f1)) + 44
    fr.d.rounded_rectangle((x0, y0, x0 + w * s, y0 + 112), 22, fill=fill)
    if s > .9:
        fr.text((x0 + 22, y0 + 10), who, f1, BLU)
        fr.text((x0 + 22, y0 + 52), txt, f2, INK)

def key_house(fr, x0, y0, t, open_):
    d = fr.d
    d.polygon([(x0, y0 + 90), (x0 + 110, y0), (x0 + 220, y0 + 90)], fill=(200, 80, 40))
    d.rectangle((x0 + 20, y0 + 90, x0 + 200, y0 + 200), fill=(245, 225, 190), outline=INK, width=4)
    dx = 30 if open_ else 0
    d.rectangle((x0 + 85, y0 + 115, x0 + 135, y0 + 200), fill=(40, 30, 25))
    d.rectangle((x0 + 85 + dx, y0 + 115, x0 + 135 + dx, y0 + 200), fill=(150, 95, 55), outline=INK, width=3)
    kx = x0 + 250 - (40 * eout(min(1, (t % 2.4) / 1.2)) if not open_ else 40)
    ky = y0 + 150
    d.ellipse((kx, ky - 22, kx + 44, ky + 22), outline=YEL, width=9)
    d.line([(kx + 44, ky), (kx + 120, ky)], fill=YEL, width=9)
    d.line([(kx + 100, ky), (kx + 100, ky + 22)], fill=YEL, width=8)
    d.line([(kx + 116, ky), (kx + 116, ky + 18)], fill=YEL, width=8)

def cards(fr, t, R):
    T = R.T
    p0, p1 = T("b1"), T("b2")
    if p0 - .1 <= t < p1:
        y = card(fr, (90, 340, 990, 632), eback((t - p0) / .5))
        if y is not None and y < 360:
            if t < T("key"):
                chat_bubble(fr, 120, 362, "Bank AI (?)", "Apna OTP bhejo, inaam lo!", (t - p0 - .3) / .4)
                if t >= T("stop"):
                    k = eout((t - T("stop")) / .3)
                    fr.text((130, 492 - (1 - k) * 15), "RUKO!", F("black", 64), RED)
                    if t >= T("stop") + .9:
                        fr.text((420, 500), "Asli bank kabhi", F("xb", 38), INK)
                        fr.text((420, 548), "OTP nahi maangta", F("black", 38), RED)
            elif t < T("fake"):
                fr.text((130, 362), "OTP = ghar ki chaabi", F("black", 56), INK)
                key_house(fr, 600, 410, t, t > T("key") + 1.6)
                if t > T("key") + 1.6:
                    fr.text((130, 470), "Chaabi di...", F("xb", 42), ORG)
                    fr.text((130, 524), "ghar khul gaya!", F("black", 42), RED)
            else:
                fr.text((130, 362), "Chatbot mein likha:", F("black", 54), INK)
                rows = [("Save ho sakta hai", ORG, T("fake") + .3),
                        ("Chatbot nakli ho sakta hai", RED, T("fake") + (R.line("fake").t1 - T("fake")) * .55)]
                for i, (txt, c, at) in enumerate(rows):
                    if t >= at:
                        k = eout((t - at) / .3)
                        fr.text((130 + (1 - k) * 20, 446 + i * 70), "- " + txt, F("black", 46), c)
                if t >= T("b2"):
                    pass
    tp = T("tip")
    t2 = R.line("tip2")
    d2 = t2.t1 - t2.t0
    text_card(fr, t, tp, T("b3"), [("Chatbot mein KABHI NAHI:", 54, INK, "black", tp),
                                   ("OTP  -  Password", 52, RED, "black", t2.t0),
                                   ("Aadhaar no.  -  Card no.", 52, RED, "black", t2.t0 + d2 * .3),
                                   ("Galti hui? Call 1930", 52, GRN, "black", t2.t0 + d2 * .62)])
    b3, cl = T("b3"), T("cliff")
    if b3 - .1 <= t < cl:
        y = card(fr, (90, 340, 990, 632), eback((t - b3) / .5))
        if y is not None and y < 360:
            fr.text((130, 370), "Password:", F("black", 52), INK)
            fr.text((450, 370), "sirf apna", F("black", 52), RED)
            if t >= T("t3"):
                k = eout((t - T("t3")) / .3)
                fr.text((130, 470 - (1 - k) * 15), "Code word:", F("black", 52), INK)
                fr.text((470, 470 - (1 - k) * 15), "family ka", F("black", 52), GRN)
                fr.text((130, 548), "(yaad hai Part 6?)", F("xb", 36), ORG)
    c = R.line("cliff")
    text_card(fr, t, c.t0 + .3, T("cta"), [("Tara ki kahani:", 48, INK, "xb", c.t0 + .6),
                                           ("Har doctor = aadmi", 58, BLU, "black", c.t0 + (c.t1 - c.t0) * .45),
                                           ("Har nurse = aurat?!", 58, RED, "black", c.t0 + (c.t1 - c.t0) * .75)],
              box=(90, 340, 990, 590), fill=(255, 235, 230))

if __name__ == "__main__":
    R, p = build("S2_AIKiKahani_ep08_OTPMatDena", 8, "OTP mat\ndena", LINES, cards, "cliff", sys.argv[1],
                 nudge="Us dost ko bhejo", cta_head="Part 9 jald", cta_body="Us dost ko bhejo\njo har jagah OTP\nbata deta hai.")
    print(p, round(R.dur, 1), "s violations:", R.violations[:8], len(R.violations))
