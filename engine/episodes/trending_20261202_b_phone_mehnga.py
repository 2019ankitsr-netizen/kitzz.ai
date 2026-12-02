"""Trending Today · Kaam Ki Khabar (Reel B) · Wed 2 Dec 2026 · "नया फ़ोन? ₹10,000 तक महँगा!" — Notebook Math (Hindi).
From 1 Dec 2026 smartphone prices rose in India (NewsBytes 1 Dec 15:29; The Open Press 1 Dec 12:31 IST; PCQuest 1 Dec 15:31 IST;
AajTak via Google Trends 1 Dec "सैमसंग"):
- Samsung: 29 models revised, up to Rs 10,000 (Galaxy S25 Ultra 12/256: Rs 1,19,999 -> 1,29,999); earlier hike 16 Nov (up to Rs 2,000)
- Motorola: Moto Edge 70 Fusion 8/128 Rs 30,999 -> 37,999 (+Rs 7,000, ~22.6%)
- OnePlus: Nord 6 / CE 6 / CE 6 Lite up Rs 1,000-2,000 (Nord 6 12/256 unchanged at Rs 52,999); Poco up to Rs 1,000
- Why: memory chip shortage, AI data centres absorbing DRAM/NAND; Counterpoint: memory up to 43% of a low-end phone's cost
  (13% in Q1 2025); memory prices expected to keep rising through Q1 2027; makers may change RAM/storage configs.
Tips (from PCQuest): check price per variant; don't count on a sale/launch; compare RAM/storage when models change.
No brand logos or real phone designs: drawn generic phone, chip, price tags, names as plain text only.
Usage: python3 episodes/trending_20261202_b_phone_mehnga.py OUT_DIR
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_B", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_B", "1.25"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"; FSB = "/home/claude/gfonts/ofl/hind/Hind-SemiBold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def HS(s): return ImageFont.truetype(FSB, s)
def blk(s): return F("black", s)

LINES = [
    Line(V, "नया फ़ोन? एक दिसंबर से, दस हज़ार रुपये तक महँगा!", "नया फ़ोन? 1 दिसंबर से ₹10,000 तक महँगा!", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "सैमसंग, मोटोरोला, वनप्लस, पोको। सबके दाम बढ़े।",
         "Samsung (29 मॉडल) · Motorola · OnePlus · Poco", lang="hi", tag="who", sfx="pop"),
    Line(V, "एक फ़ोन, इकतीस हज़ार से, सीधे अड़तीस हज़ार!",
         "₹30,999 से ₹37,999 = 22% महँगा!", lang="hi", tag="math", sfx="hit"),
    Line(V, "वजह? ए आई डेटा सेंटर, मेमोरी चिप खा रहे हैं।", "वजह? AI डेटा सेंटर मेमोरी चिप खा रहे हैं", lang="hi", tag="why", sfx="whoosh"),
    Line(V, "सस्ते फ़ोन की लागत में, मेमोरी, तैंतालीस परसेंट तक!",
         "सस्ते फ़ोन की लागत में मेमोरी: 43% तक!", lang="hi", tag="mem", sfx="tick"),
    Line(V, "खरीदने से पहले, तीन बातें, सेव कर लो।", "खरीदने से पहले 3 बातें, सेव कर लो", lang="hi", tag="save", sfx="pop"),
    Line(V, "एक। हर वेरिएंट का दाम, अलग देखो। कुछ, पुराने दाम पर हैं।",
         "1. हर variant का दाम अलग देखो", lang="hi", tag="t1", sfx="pop"),
    Line(V, "दो। सेल का इंतज़ार? मेमोरी, मार्च तक महँगी होती रहेगी।",
         "2. सेल का इंतज़ार? मेमोरी मार्च 2027 तक महँगी", lang="hi", tag="t2", sfx="tick"),
    Line(V, "तीन। रैम और स्टोरेज मिलाओ। दाम वही, मेमोरी कम हो सकती है।",
         "3. RAM-स्टोरेज मिलाओ: दाम वही, मेमोरी कम?", lang="hi", tag="t3", sfx="pop"),
    Line(V, "पापा को भेजो, जो बोलते हैं, सेल में ले लेंगे।", "पापा को भेजो, जो बोलते हैं 'सेल में ले लेंगे'", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि नया फ़ोन, अब दस हज़ार तक महँगा।", "क्योंकि नया फ़ोन… ₹10,000 तक महँगा!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES:
    _L.speed = SP
    if _L.gap == .35: _L.gap = .25

PAPER, LINE_C, MARGIN = (250, 248, 238), (200, 214, 236), (232, 150, 150)
INK, BLUE, RED, GREEN, HL, WHITE, GREY = (32, 30, 44), (30, 70, 170), (205, 40, 40), (30, 125, 75), (255, 228, 92), (255, 255, 255), (150, 150, 160)
TIPS = [("1", "हर variant का दाम अलग"), ("2", "सेल? मार्च 2027 तक महँगा"), ("3", "RAM-स्टोरेज मिलाओ")]

def base():
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    for y in range(120, H, 58): d.line((0, y, W, y), fill=LINE_C, width=2)
    d.line((70, 0, 70, H), fill=MARGIN, width=3)
    r = random.Random(1202)
    for _ in range(900): x, y = r.randint(0, W), r.randint(0, H); d.point((x, y), fill=(232, 226, 210))
    return im
BASE = base()

def underline(d, t, t0, x0, x1, y, col=RED, w=8, dur=.35):
    if t < t0: return
    k = eout((t - t0) / dur); pts = [(x0 + (x1 - x0) * i / 20, y + math.sin(i * .9) * 4) for i in range(int(20 * k) + 1)]
    if len(pts) > 1: d.line(pts, fill=col, width=w, joint="curve")

def circle(d, t, t0, box, col=RED, w=7, dur=.45):
    if t < t0: return
    k = eout((t - t0) / dur); d.arc(box, -100, -100 + 370 * k, fill=col, width=w)

def tick(d, t, t0, x, y, s=40, col=GREEN, w=10):
    if t < t0: return
    k = eout((t - t0) / .25)
    p = [(x, y), (x + s * .4, y + s * .45), (x + s, y - s * .5)]
    if k < .5: d.line((p[0], (p[0][0] + (p[1][0] - p[0][0]) * k * 2, p[0][1] + (p[1][1] - p[0][1]) * k * 2)), fill=col, width=w)
    else:
        kk = (k - .5) * 2; d.line((p[0], p[1]), fill=col, width=w)
        d.line((p[1], (p[1][0] + (p[2][0] - p[1][0]) * kk, p[1][1] + (p[2][1] - p[1][1]) * kk)), fill=col, width=w)

def phone(d, x, y, w=240, h=440, screen=WHITE):
    d.rounded_rectangle((x + 10, y + 12, x + w + 10, y + h + 12), 38, fill=(210, 204, 190))
    d.rounded_rectangle((x, y, x + w, y + h), 38, fill=screen, outline=INK, width=7)
    d.rounded_rectangle((x + w / 2 - 36, y + 18, x + w / 2 + 36, y + 30), 6, fill=INK)

def price_tag(fr, d, x, y, text, col=RED, k=1.0, size=64, font=None):
    if k <= 0: return
    f = (font or blk)(int(size * max(.4, min(1.1, k)))); w = fr.d.textlength(text, font=f) + 70
    pts = [(x, y + 45), (x + 40, y), (x + w, y), (x + w, y + 90), (x + 40, y + 90)]
    d.polygon([(a + 7, b + 9) for a, b in pts], fill=(210, 204, 190))
    d.polygon(pts, fill=col, outline=INK, width=5)
    d.ellipse((x + 22, y + 37, x + 38, y + 53), fill=PAPER, outline=INK, width=3)
    fr.text((x + 55, y + 45), text, f, WHITE, anchor="lm")

def chip(d, cx, cy, s=1.0, col=(60, 70, 90), k=1.0):
    s *= max(.01, k)
    d.rounded_rectangle((cx - 110 * s + 8, cy - 110 * s + 10, cx + 110 * s + 8, cy + 110 * s + 10), 18, fill=(210, 204, 190))
    for i in range(5):
        o = -80 + i * 40
        for a, b, c_, e in ((cx + o * s, cy - 140 * s, cx + o * s, cy - 110 * s), (cx + o * s, cy + 110 * s, cx + o * s, cy + 140 * s),
                            (cx - 140 * s, cy + o * s, cx - 110 * s, cy + o * s), (cx + 110 * s, cy + o * s, cx + 140 * s, cy + o * s)):
            d.line((a, b, c_, e), fill=INK, width=max(2, int(8 * s)))
    d.rounded_rectangle((cx - 110 * s, cy - 110 * s, cx + 110 * s, cy + 110 * s), 18, fill=col, outline=INK, width=6)

def server(d, x, y, t, k=1.0):
    if k <= 0: return
    h = 330 * k
    d.rectangle((x + 8, y + 10, x + 200 + 8, y + h + 10), fill=(210, 204, 190))
    d.rectangle((x, y, x + 200, y + h), fill=(70, 80, 110), outline=INK, width=6)
    for i in range(int(5 * k)):
        yy = y + 20 + i * 62
        d.rectangle((x + 18, yy, x + 182, yy + 44), fill=(40, 46, 66))
        on = int(t * 6 + i) % 3 != 0
        d.ellipse((x + 140, yy + 14, x + 158, yy + 32), fill=(90, 230, 130) if on else (40, 80, 50))

def tag_strip(fr, d):
    d.rounded_rectangle((90, 288, 470, 348), 14, fill=INK)
    fr.text((112, 290), "काम की खबर", HB(42), HL)

def tip_list(fr, d, t, upto, active, t0):
    """persistent numbered tips: each stays while the next one builds"""
    for i in range(upto):
        n, txt = TIPS[i]; y = 560 + i * 140
        on = i == active
        k = eback(min(1, (t - t0) / .35)) if on else 1
        d.rounded_rectangle((100 + 6, y + 8, 100 + 780 * k + 6, y + 118), 26, fill=(210, 204, 190))
        d.rounded_rectangle((100, y, 100 + 780 * k, y + 110), 26, fill=HL if on else WHITE, outline=INK, width=5)
        if k > .8:
            d.ellipse((118, y + 15, 198, y + 95), fill=RED); fr.text((158, y + 55), n, blk(54), WHITE, anchor="mm")
            fr.text((225, y + 18), txt, HB(58), INK)
            if not on: tick(d, t, -1, 820, y + 55)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    dur = (L.t1 - L.t0) if L else 1
    tag_strip(fr, d)
    if tag in ("hook", "loop"):
        h0 = 0.0 if tag == "hook" else t0
        fx.words_in(fr, t, h0, ["नया", "फ़ोन?"], (100, 380), size=100, col=INK, gap=.08, font=HB)
        fx.count_up(fr, t, h0 + .05, 10000, (100, 530), size=165, col=RED, dur=.35, fmt="₹{:,}", font=blk)
        if t > h0 + .3: fr.text((110, 760), "तक महँगा!", HB(110), RED)
        fx.verdict_pill(fr, t, h0 + .55, "1 दिसंबर से", (100, 930), size=72, bg=INK, fg=HL, font=HB)
        if t > h0 + .8:
            phone(d, 730, 330, 150, 190)
            price_tag(fr, d, 660, 785, "+₹", RED, eback((t - h0 - .8) / .3), size=60)
    elif tag == "who":
        fr.text((100, 380), "1 दिसंबर से महँगे", HB(84), INK); underline(d, t, t0 + .1, 100, 760, 495)
        rows = [("Samsung", "29 मॉडल · ₹10,000 तक"), ("Motorola", "₹7,000 तक"), ("OnePlus", "₹2,000 तक"), ("Poco", "₹1,000 तक")]
        for i, (nm, v) in enumerate(rows):
            at = .2 + i * .35
            if t < t0 + at: continue
            y = 540 + i * 115
            fr.text((110, y), nm, blk(60), BLUE)
            fr.text((470, y + 4), v, HB(56), RED)
            underline(d, t, t0 + at + .1, 110, 440, y + 80, col=GREY, w=4)
    elif tag == "math":
        fr.text((100, 380), "एक मिड-रेंज फ़ोन:", HB(76), INK)
        fr.text((100, 480), "(Moto Edge 70 Fusion 8/128)", blk(40), GREY)
        fr.text((110, 560), "₹30,999", blk(110), GREY)
        if t > t0 + .9: fx.strike(d, t, t0 + .9, (100, 625), (560, 625))
        if t > t0 + 1.3:
            d.line((150, 720, 150, 790), fill=INK, width=8); d.polygon([(150, 815), (128, 785), (172, 785)], fill=INK)
            fx.count_up(fr, t, t0 + 1.3, 37999, (110, 820), size=120, col=RED, dur=.5, fmt="₹{:,}", font=blk)
        if t > t0 + dur * .6:
            fx.verdict_pill(fr, t, t0 + dur * .6, "+22%", (590, 830), size=80, bg=RED, fg=WHITE)
            circle(d, t, t0 + dur * .65, (570, 805, 900, 960))
    elif tag == "why":
        fr.text((100, 380), "वजह?", HB(100), INK)
        fx.verdict_pill(fr, t, t0 + .3, "AI!", (390, 385), size=96, bg=RED, fg=WHITE)
        server(d, 110, 560, t, eout((t - t0 - .5) / .4))
        if t > t0 + 1.0:
            chip(d, 700, 700, .9, k=eback((t - t0 - 1.0) / .3))
            fr.text((700, 700), "RAM", blk(56), WHITE, anchor="mm")
        if t > t0 + 1.6:
            fx.travel(d, t, t0 + 1.6, [(600, 700), (480, 700), (330, 700)], dur=.8, col=RED)
            fr.text((110, 930), "डेटा सेंटर मेमोरी खा रहे", HB(60), RED)
    elif tag == "mem":
        fr.text((100, 380), "सस्ते फ़ोन की लागत", HB(80), INK); underline(d, t, t0 + .1, 100, 760, 490)
        # bar: memory share 13% -> 43%
        k = eout((t - t0 - .4) / .9)
        share = 13 + 30 * k
        d.rectangle((110, 560, 890, 700), fill=WHITE, outline=INK, width=6)
        d.rectangle((113, 563, 113 + 774 * share / 100, 697), fill=RED)
        fr.text((130, 590), f"मेमोरी {share:.0f}%", HB(66), WHITE if share > 30 else INK)
        fr.text((110, 730), "2025: 13%", blk(60), GREY)
        if k > .95:
            fr.text((110, 820), "अब: 43% तक!", HB(84), RED)
            circle(d, t, t0 + 1.5, (90, 810, 620, 940))
    elif tag == "save":
        fr.text((100, 380), "खरीदने से पहले:", HB(84), INK); underline(d, t, t0 + .1, 100, 700, 495)
        fx.verdict_pill(fr, t, t0 + .2, "3 बातें", (100, 560), size=110, bg=RED, fg=WHITE, font=HB)
        for j in range(3):
            y = 760 + j * 90
            d.ellipse((110, y, 170, y + 60), fill=GREY); fr.text((140, y + 30), str(j + 1), blk(40), WHITE, anchor="mm")
            d.rounded_rectangle((200, y + 14, 200 + 380 + int(60 * math.sin(t * 5 + j)), y + 46), 16, fill=(225, 222, 210))
    elif tag in ("t1", "t2", "t3"):
        i = int(tag[1]) - 1
        fr.text((100, 380), "खरीदने से पहले", HB(70), INK)
        d.rounded_rectangle((760, 384, 900, 456), 20, fill=INK); fr.text((830, 420), f"{i + 1}/3", blk(46), HL, anchor="mm")
        tip_list(fr, d, t, i + 1, i, t0)
        if tag == "t1" and t > t0 + 1.4:
            price_tag(fr, d, 110, 720, "8/256: +₹2,000", RED, 1, 46)
            if t > t0 + 2.0: price_tag(fr, d, 110, 830, "12/256: वही दाम", GREEN, 1, 46, font=HB)
        if tag == "t2" and t > t0 + 1.2:
            fr.text((110, 860), "सेल = सस्ता? नहीं!", HB(64), RED); underline(d, t, t0 + 1.4, 110, 640, 945)
        if tag == "t3" and t > t0 + 1.2:
            fr.text((110, 962), "8GB? 6GB? मिलाओ!", HB(56), BLUE)

def save_chip(fr, t, t0):
    blink = int((t - t0) / .45) % 2 == 0
    bg, fg = (HL, INK) if blink else (INK, HL)
    f = HB(50); txt = "सेव कर लो: ₹10,000 · 22% · 3 बातें"
    w = fr.d.textlength(txt, font=f) + 120
    fr.d.rounded_rectangle((90, 390, 90 + w, 490), 50, fill=bg, outline=fg, width=4)
    icon(fr.d, "save", 140, 440, 26, fg)
    fr.text((180, 404), txt, f, fg)

R = Reel("Trending_20261202_B", "cctv", LINES, tone="warm", seed=1202)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 60), bg=(20, 24, 40, 220), font="xb", who_fg=(255, 210, 60),
                   fontfile=FB, size=50, lh=62, maxchars=24)

_scene = scene
def scene_all(fr, t, R):
    _scene(fr, t, R)
    L = R.active(t)
    if L and L.tag == "cta": save_chip(fr, t, L.t0)

def setup(R):
    s = R.T("save") - .1
    R.nudge = dict(text="सेव कर लो: 3 बातें आ रही हैं", icon="save", at=s, dur=4.5, bg=(255, 210, 60), fg=(20, 20, 20), fontfile=FB)
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="पापा को भेजो", body="जो बोलते हैं\n'सेल में ले लेंगे'",
                 acc=(205, 40, 40), fontfile=FB)
    return s

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    R.build_audio(f"{out}/cache"); s = setup(R)
    print("duration", round(R.dur, 2), "save at", round(s, 2), f"({s / R.dur:.0%})")
    if os.environ.get("AUDIO_ONLY"): sys.exit()
    st = [0.3, 0.8, 1.4] + [R.T(L.tag) + .9 for L in LINES] + [R.T(L.tag) + 2.0 for L in LINES] + [R.dur - .5]
    print(R.render(scene_all, out, stills=sorted(set(round(x, 2) for x in st))))
    print("violations", R.violations[:20])
