"""S2 AI Ki Kahani · Ep 05 · Nakli tasveer (AI-generated photos and how to spot them)."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "pilots"))
from s2_kit import L, build, text_card, N, T_, B, F
from s2_tara import card
from reel import eout, ease, eback
INK, RED, ORG = (60, 35, 25), (200, 40, 40), (200, 80, 40)
LINES = [
    L(N, "आज तारा ने बबलू की एक ऐसी फ़ोटो दिखाई, जो कभी खींची ही नहीं गई।", "Aaj Tara ne Bablu ki ek aisi photo dikhayi, jo kabhi kheenchi hi nahi gayi.", tag="hook", sfx="whoosh", gap=.3),
    L(T_, "देखो बबलू! तुम, चाँद पर!", "Dekho Bablu! Tum... chaand par!", who="TARA", tag="photo", sfx="chime"),
    L(B, "वाह! मैं अभी फ़ैमिली ग्रुप में भेजता हूँ!", "Waah! Main abhi family group mein bhejta hoon!", who="BABLU", tag="b1"),
    L(T_, "ये फ़ोटो खींची नहीं गई, मैंने बनाई है। लाखों तस्वीरें देखकर, अंदाज़े से।",
      "Ye photo kheenchi nahi gayi, maine banayi hai. Laakhon tasveerein dekhkar, andaaze se.", who="TARA", tag="make"),
    L(N, "जैसे अगला शब्द, वैसे ही अगला पिक्सेल। ऐसे बनती है पूरी तस्वीर।",
      "Jaise agla shabd, waise hi agla pixel. Aise banti hai poori tasveer.", speed=.95, tag="pixel", drop=True),
    L(B, "तो असली और नकली में फ़र्क कैसे करूँ?", "Toh asli aur nakli mein fark kaise karoon?", who="BABLU", tag="b2"),
    L(T_, "हाथ, उँगलियाँ, और पीछे लिखे शब्द देखो। पर ए आई अब इनमें भी सुधर रहा है।",
      "Haath, ungliyan aur peeche likhe shabd dekho. Par AI ab inmein bhi sudhar raha hai.", who="TARA", tag="clues"),
    L(T_, "सबसे पक्का तरीका: गूगल लेंस से, फ़ोटो का असली सोर्स ढूँढो। सोर्स नहीं, तो फ़ॉरवर्ड नहीं।",
      "Sabse pakka tareeka: Google Lens se photo ka asli source dhoondho. Source nahi, toh forward nahi.", who="TARA", pitch=.5, tag="tip", sfx="pop"),
    L(B, "ओह! ग्रुप से फ़ोटो हटाता हूँ।", "Oh! Group se photo hatata hoon.", who="BABLU", tag="b3"),
    L(T_, "और साथ में, चाय बिस्कुट की फ़ोटो भेजो। वो असली है!", "Aur saath mein chai-biscuit ki photo bhejo. Woh asli hai!", who="TARA", pitch=.5, tag="t3", sfx="pop"),
    L(N, "पर उसी रात, मम्मी की आवाज़ में कॉल आया। जबकि मम्मी, पास ही बैठी थीं।",
      "Par usi raat, Mummy ki awaaz mein call aaya... jabki Mummy paas hi baithi thi.", pre=.4, speed=.93, pitch=-1, tag="cliff", drop=True),
    L(N, "भाग छह, जल्द। फ़ॉलो करो, और उस दोस्त को भेजो, जो हर फ़ोटो फ़ॉरवर्ड करता है।",
      "Part 6 jald. Follow karo, aur us dost ko bhejo jo har photo forward karta hai.", tag="cta", sfx="pop", gap=.2),
]

def moon_photo(fr, x0, y0, t, reveal):
    """Paper polaroid: night sky, moon surface, tiny Bablu with a flag. reveal 0..1 = pixel grid fills in."""
    d = fr.d
    d.rectangle((x0, y0, x0 + 270, y0 + 250), fill=(252, 250, 244), outline=(200, 190, 170), width=3)
    sx0, sy0, sx1, sy1 = x0 + 15, y0 + 15, x0 + 255, y0 + 205
    d.rectangle((sx0, sy0, sx1, sy1), fill=(25, 28, 55))
    for i in range(14):
        px, py = sx0 + (i * 53) % 236, sy0 + (i * 37) % 110
        d.ellipse((px, py, px + 3, py + 3), fill=(255, 245, 210))
    d.ellipse((sx1 - 70, sy0 + 12, sx1 - 25, sy0 + 57), fill=(90, 150, 220))      # earth
    cx_, rx_, top_ = (sx0 + sx1) / 2, (sx1 - sx0) / 2 + 60, sy0 + 140      # moon surface, clipped to the photo
    d.polygon([(sx0, sy1)] + [(x, max(sy0, top_ + 40 * ((x - cx_) / rx_) ** 2)) for x in range(sx0, sx1 + 1, 6)] + [(sx1, sy1)], fill=(200, 196, 190))
    for cx, cy, r in ((sx0 + 40, sy0 + 160, 14), (sx0 + 190, sy0 + 172, 10)):
        d.ellipse((cx - r, cy - r // 2, cx + r, cy + r // 2), fill=(170, 165, 160))
    bx, by = sx0 + 110, sy0 + 110 + int(3 * math.sin(t * 4))
    d.ellipse((bx - 16, by - 16, bx + 16, by + 16), fill=(214, 160, 120)); d.chord((bx - 17, by - 19, bx + 17, by + 6), 180, 360, fill=(40, 30, 30))
    d.rounded_rectangle((bx - 20, by + 16, bx + 20, by + 58), 10, fill=(235, 130, 50))
    d.line((bx + 30, by - 20, bx + 30, by + 58), fill=(90, 80, 70), width=3); d.polygon([(bx + 31, by - 20), (bx + 68, by - 10), (bx + 31, by)], fill=(255, 160, 60))
    if reveal < 1:   # unbuilt pixels: a paper grid that fills in, cell by cell
        cols, rows = 12, 10; cw, ch = (sx1 - sx0) / cols, (sy1 - sy0) / rows; n = int(cols * rows * max(0, reveal))
        for k in range(n, cols * rows):
            c, r = k % cols, k // cols
            d.rectangle((sx0 + c * cw, sy0 + r * ch, sx0 + (c + 1) * cw - 1, sy0 + (r + 1) * ch - 1), fill=(236, 226, 205), outline=(210, 196, 170))

def cards(fr, t, R):
    T = R.T
    p0, p1 = T("photo"), T("b2")
    if p0 - .1 <= t < p1:
        y = card(fr, (90, 340, 990, 632), eback((t - p0) / .5))
        if y is not None and y < 360:
            pix = R.line("pixel")
            reveal = 1.0 if t < pix.t0 else min(1.0, (t - pix.t0) / max(.5, (pix.t1 - pix.t0) * .8))
            moon_photo(fr, 120, 362, t, reveal)
            if t < T("make"):
                fr.text((430, 380), "Bablu", F("black", 60), INK); fr.text((430, 450), "chaand par!?", F("black", 60), ORG)
            elif t < pix.t0:
                fr.text((430, 380), "Camera se nahi,", F("black", 52), INK)
                fr.text((430, 450), "AI ne banayi.", F("black", 56), RED)
            else:
                fr.text((430, 380), "Agla shabd?", F("black", 54), INK); fr.text((430, 448), "Agla pixel!", F("black", 54), INK)
                if reveal >= 1: fr.text((430, 520), "= nakli photo", F("xb", 48), RED)
    c0 = T("clues")
    text_card(fr, t, c0, T("tip"), [("Clue dhoondo:", 56, INK, "black", c0),
                                    ("1. Haath, ungliyan", 56, ORG, "black", c0 + .5),
                                    ("2. Peeche likhe shabd", 56, ORG, "black", c0 + 1.2),
                                    ("(AI ab behtar ho raha hai)", 40, (120, 90, 70), "xb", c0 + 3.0)])
    text_card(fr, t, T("tip"), T("t3") + 1.4, [("Sabse pakka tareeka:", 48, INK, "black", T("tip")),
                                               ("Google Lens se", 60, ORG, "black", T("tip") + .5),
                                               ("asli source dhoondo.", 60, ORG, "black", T("tip") + 1.0),
                                               ("Source nahi = forward nahi", 46, RED, "black", R.line("tip").t0 + 3.6)])
    c = R.line("cliff")
    text_card(fr, t, c.t0 + 1.2, T("cta"), [("Mummy ki awaaz mein call...", 52, (120, 30, 30), "black", c.t0 + 1.2),
                                            ("par Mummy toh yahin thi!", 56, RED, "black", c.t0 + (c.t1 - c.t0) * .6)],
              box=(90, 340, 990, 560), fill=(255, 235, 230))

if __name__ == "__main__":
    R, p = build("S2_AIKiKahani_ep05_NakliTasveer", 5, "Nakli\ntasveer", LINES, cards, "cliff", sys.argv[1],
                 nudge="Family group ko bhejo", cta_head="Part 6 jald", cta_body="Us dost ko bhejo\njo har photo\nforward karta hai.")
    print(p, round(R.dur, 1), "s violations:", R.violations[:8], len(R.violations))
