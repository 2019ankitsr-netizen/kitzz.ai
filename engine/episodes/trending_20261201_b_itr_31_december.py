"""Trending Today · Kaam Ki Khabar (Reel B) · Tue 1 Dec 2026 · "31 दिसंबर: ITR का आख़िरी मौका!" — Group Chat style (Hindi).
Belated income-tax return for FY 2025-26 (AY 2026-27), s.139(4): last date 31 Dec 2026 (Dainik Jagran English 1 Dec 2026 "December 1
rules" list; CAclub India 1 Aug 2026; Bajaj Finserv; Cleartax; Outlook Money 2 Sep 2026).
Late fee s.234F: Rs 1,000 if total income up to Rs 5 lakh, Rs 5,000 above; nil if income below the basic exemption limit.
Interest s.234A: 1% per month on unpaid tax. Refund only after filing. After 31 Dec: only an updated return (ITR-U) with additional tax.
Still governed by the Income-tax Act 1961 for this year (Bajaj FAQ).
Usage: python3 episodes/trending_20261201_b_itr_31_december.py OUT_DIR
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H
import fx

V = os.environ.get("KITZZ_VOICE_B", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_B", "1.2"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"; FSB = "/home/claude/gfonts/ofl/hind/Hind-SemiBold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def HS(s): return ImageFont.truetype(FSB, s)

LINES = [
    Line(V, "इकतीस दिसंबर! आई टी आर भरने का, आख़िरी मौका।", "31 दिसंबर: ITR का आख़िरी मौका!", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "जुलाई की तारीख़ निकल गई? घबराओ मत। बिलेटेड रिटर्न, अभी भी भर सकते हो।",
         "जुलाई चूक गए? Belated ITR अभी भी भर सकते हो", lang="hi", tag="late", sfx="pop"),
    Line(V, "पर लेट फ़ीस लगेगी। पाँच लाख तक की आमदनी, तो एक हज़ार रुपये।",
         "लेट फ़ीस: ₹5 लाख तक आय = ₹1,000", lang="hi", tag="fee1", sfx="tick"),
    Line(V, "पाँच लाख से ज़्यादा, तो पाँच हज़ार रुपये।", "₹5 लाख से ज़्यादा = ₹5,000", lang="hi", tag="fee2", sfx="hit"),
    Line(V, "ये तारीख़ और फ़ीस, सेव कर लो।", "सेव कर लो: 31 दिसंबर + फ़ीस", lang="hi", tag="save", sfx="pop"),
    Line(V, "टैक्स बाकी है? तो हर महीने, एक परसेंट ब्याज भी।", "टैक्स बाकी? हर महीने 1% ब्याज", lang="hi", tag="interest", sfx="tick"),
    Line(V, "और रिफ़ंड? वो तभी आएगा, जब रिटर्न भरोगे।", "रिफ़ंड चाहिए? पहले रिटर्न भरो", lang="hi", tag="refund", sfx="chime"),
    Line(V, "आमदनी छूट की सीमा से कम है, तो लेट फ़ीस नहीं लगती।", "आय छूट सीमा से कम? लेट फ़ीस नहीं", lang="hi", tag="nofee", sfx="pop"),
    Line(V, "पर इकतीस के बाद, ये रास्ता बंद। फिर अपडेटेड रिटर्न, और ऊपर से एक्स्ट्रा टैक्स।",
         "31 के बाद: Updated Return + एक्स्ट्रा टैक्स", lang="hi", tag="after", sfx="whoosh"),
    Line(V, "पापा को भेजो, जिनका आई टी आर, अभी तक नहीं भरा।", "पापा को भेजो, जिनका ITR अभी तक नहीं भरा", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि इकतीस दिसंबर, आख़िरी मौका।", "क्योंकि 31 दिसंबर… आख़िरी मौका", lang="hi", tag="loop", gap=.05),
]
for _L in LINES:
    _L.speed = SP
    if _L.gap == .35: _L.gap = .25

BG, PAPER, INK = (228, 232, 226), (252, 252, 248), (28, 34, 44)
GREEN, RED, BLUE, GOLD, GREY = (32, 140, 90), (215, 45, 45), (40, 95, 190), (240, 175, 40), (150, 156, 166)
ME, THEM = (214, 245, 200), (255, 255, 255)

CHAT = [
    ("hook", "पापा", "ITR तो जुलाई में ही ख़त्म ना?", False),
    ("late", "बंटी", "नहीं पापा, 31 दिसंबर तक भर सकते हो", True),
    ("fee1", "पापा", "कोई जुर्माना?", False),
    ("fee2", "बंटी", "आय 5 लाख से ऊपर: ₹5,000", True),
    ("interest", "चाचा", "मेरा तो थोड़ा टैक्स बाकी है", False),
    ("refund", "मम्मी", "मेरा रिफ़ंड कब आएगा?", False),
    ("refund", "बंटी", "मम्मी, पहले रिटर्न भरना पड़ेगा", True),
    ("nofee", "मम्मी", "मेरी आमदनी तो कम है", False),
    ("nofee", "बंटी", "तो लेट फ़ीस नहीं लगेगी", True),
    ("after", "पापा", "ठीक है, इसी हफ़्ते भरता हूँ", False),
]

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for y in range(0, H, 46):
        for x in range((y // 46) % 2 * 23, W, 46): d.ellipse((x, y, x + 5, y + 5), fill=(212, 218, 208))
    return im
BASE = base()

def bubble(fr, y, who, text, mine, k):
    f = HS(48); fw = HB(28)
    tw = fr.d.textlength(text, font=f); w = min(820, tw + 60); h = 100
    x = 900 - w if mine else 80
    dy = (1 - eback(min(1, max(0, k)))) * 40
    fr.d.rounded_rectangle((x, y + dy, x + w, y + h + dy), 26, fill=ME if mine else THEM, outline=(200, 204, 210), width=2)
    fr.text((x + 30, y + 4 + dy), who, fw, GREEN if not mine else BLUE)
    fr.text((x + 30, y + 32 + dy), text, f, INK)

def tick(d, cx, cy, s, col, w=12):
    d.line([(cx - s, cy), (cx - s * .3, cy + s * .7), (cx + s, cy - s * .8)], fill=col, width=w, joint="curve")

def cross(d, cx, cy, s, col, w=12):
    d.line((cx - s, cy - s, cx + s, cy + s), fill=col, width=w); d.line((cx - s, cy + s, cx + s, cy - s), fill=col, width=w)

def chip(fr, x, y, txt, f, fg, bg, ol):
    w = fr.d.textlength(txt, font=f) + 44
    fr.d.rounded_rectangle((x, y, x + w, y + f.size + 34), 20, fill=bg, outline=ol, width=4)
    fr.text((x + 22, y + 6), txt, f, fg); return w

def date_tile(fr, t, h0, cx, cy, size=230):
    """calendar tile '31 दिसंबर' popping in"""
    d = fr.d; k = eback(min(1, max(0, (t - h0) / .25)))
    if k <= .1: return
    s = size * k
    d.rounded_rectangle((cx - s / 2 + 8, cy - s / 2 + 10, cx + s / 2 + 8, cy + s / 2 + 10), 26, fill=(196, 202, 192))
    d.rounded_rectangle((cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2), 26, fill=(255, 255, 255), outline=RED, width=7)
    d.rectangle((cx - s / 2 + 5, cy - s / 2 + 5, cx + s / 2 - 5, cy - s / 2 + s * .27), fill=RED)
    for i in (-1, 1): d.rounded_rectangle((cx + i * s * .25 - 8, cy - s / 2 - 18, cx + i * s * .25 + 8, cy - s / 2 + 18), 6, fill=INK)
    if k > .9:
        fr.text((cx, cy - s / 2 + s * .14), "दिसंबर", HB(40), (255, 255, 255), anchor="mm")
        fr.text((cx, cy + s * .14), "31", F("black", 120), INK, anchor="mm")

def form(d, x, y, s=1.0, col=BLUE):
    """generic tax-form sheet (no govt branding)"""
    d.rounded_rectangle((x, y, x + 150 * s, y + 190 * s), 12, fill=(255, 255, 255), outline=INK, width=5)
    d.rectangle((x, y, x + 150 * s, y + 36 * s), fill=col)
    for i in range(5): d.line((x + 20 * s, y + (62 + i * 25) * s, x + (130 - (i % 2) * 30) * s, y + (62 + i * 25) * s), fill=GREY, width=6)

def hero(fr, t, R, tag, t0):
    d = fr.d
    x0, y0, x1, y1 = 80, 370, 900, 700
    d.rounded_rectangle((x0 + 6, y0 + 8, x1 + 6, y1 + 8), 34, fill=(196, 202, 192))
    d.rounded_rectangle((x0, y0, x1, y1), 34, fill=PAPER, outline=INK, width=4)
    if tag in ("hook", "loop"):
        h0 = t0 if tag == "loop" else 0.0
        date_tile(fr, t, h0 + .02, x0 + 170, y0 + 175, 230)
        fx.slam_word(fr, t, h0 + .1, "ITR", (x0 + 330, y0 + 40), size=110, col=INK, font=HB)
        form(d, x0 + 600, y0 + 40, .9)
        fx.verdict_pill(fr, t, h0 + .45, "आख़िरी मौका!", (x0 + 330, y0 + 190), size=64, bg=RED, font=HB)
    elif tag == "late":
        fr.text((x0 + 40, y0 + 20), "जुलाई की तारीख़ निकल गई?", HB(56), INK)
        if t > t0 + .3:
            chip(fr, x0 + 40, y0 + 120, "31 जुलाई", HB(58), GREY, (238, 238, 238), GREY)
            fx.strike(d, t, t0 + .5, (x0 + 50, y0 + 165), (x0 + 290, y0 + 165))
        if t > t0 + 1.6:
            d.line((x0 + 330, y0 + 165, x0 + 410, y0 + 165), fill=INK, width=8)
            d.polygon([(x0 + 430, y0 + 165), (x0 + 405, y0 + 148), (x0 + 405, y0 + 182)], fill=INK)
            chip(fr, x0 + 450, y0 + 120, "31 दिसंबर", HB(58), GREEN, (225, 245, 232), GREEN)
        if t > t0 + 2.6: fr.text((x0 + 40, y0 + 240), "Belated Return: अभी भी भर सकते हो", HB(48), BLUE)
    elif tag in ("fee1", "fee2", "save"):
        fr.text((x0 + 40, y0 + 18), "लेट फ़ीस (234F)", HB(56), INK)
        k1 = 1 if tag != "fee1" else eout((t - t0 - 1.2) / .5)
        k2 = 1 if tag == "save" else (eout((t - t0 - .2) / .5) if tag == "fee2" else 0)
        rows = [("आय ₹5 लाख तक", "₹1,000", k1), ("₹5 लाख से ज़्यादा", "₹5,000", k2)]
        for i, (a, b, k) in enumerate(rows):
            if k <= 0: continue
            y = y0 + 110 + i * 105
            d.rounded_rectangle((x0 + 30, y, x0 + 30 + 760 * k, y + 90), 20, fill=(255, 240, 236) if i else (255, 248, 225), outline=RED if i else GOLD, width=4)
            if k > .7:
                fr.text((x0 + 60, y + 14), a, HB(50), INK)
                fr.text((x0 + 560, y + 8), b, F("black", 60), RED)
    elif tag == "interest":
        fr.text((x0 + 40, y0 + 20), "टैक्स बाकी है?", HB(58), INK)
        for i in range(4):
            if t < t0 + .3 + i * .35: continue
            x = x0 + 40 + i * 190
            d.rounded_rectangle((x, y0 + 120, x + 160, y0 + 270), 18, fill=(255, 255, 255), outline=INK, width=4)
            d.rectangle((x, y0 + 120, x + 160, y0 + 155), fill=RED)
            fr.text((x + 80, y0 + 215), "+1%", F("black", 54), RED, anchor="mm")
        if t > t0 + 1.9: fr.text((x0 + 40, y0 + 270), "हर महीने 1% ब्याज (234A)", HB(48), BLUE)
    elif tag == "refund":
        fr.text((x0 + 40, y0 + 20), "रिफ़ंड कब?", HB(60), INK)
        form(d, x0 + 60, y0 + 110, .9, GREEN)
        if t > t0 + .6:
            d.line((x0 + 240, y0 + 200, x0 + 380, y0 + 200), fill=INK, width=8)
            d.polygon([(x0 + 400, y0 + 200), (x0 + 375, y0 + 183), (x0 + 375, y0 + 217)], fill=INK)
        if t > t0 + 1.0:
            chip(fr, x0 + 420, y0 + 150, "₹ रिफ़ंड", HB(62), GREEN, (225, 245, 232), GREEN)
        if t > t0 + 1.8: fr.text((x0 + 420, y0 + 255), "पहले रिटर्न भरो", HB(48), BLUE)
    elif tag == "nofee":
        fr.text((x0 + 40, y0 + 20), "आय छूट सीमा से कम?", HB(58), INK)
        if t > t0 + .4:
            tick(d, x0 + 90, y0 + 175, 36, GREEN, w=14)
            fr.text((x0 + 150, y0 + 130), "लेट फ़ीस: ₹0", HB(70), GREEN)
        if t > t0 + 1.6: fr.text((x0 + 40, y0 + 250), "पर रिटर्न भरना फिर भी अच्छा", HB(46), BLUE)
    elif tag == "after":
        fr.text((x0 + 40, y0 + 20), "31 दिसंबर के बाद", HB(58), INK)
        if t > t0 + .3:
            cross(d, x0 + 90, y0 + 170, 30, RED, w=14)
            fr.text((x0 + 150, y0 + 130), "Belated रास्ता बंद", HB(58), RED)
        if t > t0 + 2.2:
            chip(fr, x0 + 40, y0 + 225, "Updated Return + एक्स्ट्रा टैक्स", HB(48), INK, (255, 243, 205), GOLD)
    elif tag == "cta":
        pass

def save_chip(fr, t, t0):
    """blinking save chip above the CTA card: the date + fee to keep"""
    blink = int((t - t0) / .45) % 2 == 0
    bg, fg = ((255, 210, 60), INK) if blink else (INK, (255, 210, 60))
    f = HB(50); txt = "सेव करो: 31 दिसंबर · ₹1,000/₹5,000"
    w = fr.d.textlength(txt, font=f) + 120
    fr.d.rounded_rectangle((90, 390, 90 + w, 490), 50, fill=bg, outline=fg, width=4)
    from reel import icon
    icon(fr.d, "save", 140, 440, 26, fg)
    fr.text((180, 404), txt, f, fg)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    d.rounded_rectangle((80, 280, 900, 352), 22, fill=GREEN)
    d.ellipse((96, 290, 148, 342), fill=(255, 255, 255)); fr.text((122, 316), "व", HB(34), GREEN, anchor="mm")
    fr.text((166, 284), "वर्मा परिवार", HB(44), (255, 255, 255))
    d.rounded_rectangle((640, 294, 886, 338), 20, fill=GOLD); fr.text((763, 316), "काम की खबर", HB(32), INK, anchor="mm")
    if tag == "cta":
        save_chip(fr, t, t0); return
    hero(fr, t, R, tag, t0)
    if tag in ("save", "loop"): return
    shown = []
    for i, (tg, who, txt, mine) in enumerate(CHAT):
        try: tt = R.T(tg)
        except KeyError: continue
        same = [c for c in CHAT if c[0] == tg]; j = same.index((tg, who, txt, mine))
        delay = (.3 if j == 0 else 1.4)
        if tg == "hook": delay = 1.0
        if t >= tt + delay: shown.append((tt + delay, who, txt, mine))
    y = 716
    for ts, who, txt, mine in shown[-3:]:
        bubble(fr, y, who, txt, mine, (t - ts) / .3); y += 110

R = Reel("Trending_20261201_B", "story", LINES, tone="warm", seed=101, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 60), bg=(20, 24, 30, 215), font="xb", who_fg=(255, 210, 60),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = max(R.T("fee2") + .3, R.T("save") - 2.0)
    R.nudge = dict(text="सेव करो: 31 दिसंबर + लेट फ़ीस", icon="save", at=s, dur=4.5, bg=(255, 210, 60), fg=(20, 20, 20), fontfile=FB)
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="पापा को भेजो", body="जिनका ITR अभी तक\nनहीं भरा",
                 acc=(215, 45, 45), fontfile=FB)
    return s

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    R.build_audio(f"{out}/cache"); s = setup(R)
    print("duration", round(R.dur, 2), "save at", round(s, 2), f"({s / R.dur:.0%})")
    if os.environ.get("AUDIO_ONLY"): sys.exit()
    st = [0.3, 0.8, 1.4] + [R.T(L.tag) + .9 for L in LINES] + [R.dur - .5]
    print(R.render(scene, out, stills=sorted(set(round(x, 2) for x in st))))
    print("violations", R.violations[:20])
