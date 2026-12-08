"""Trending Today · Kaam Ki Khabar (Reel B) · Tue 8 Dec 2026 · "ऑनलाइन फ़्रॉड? 5 दिन के अंदर 1930!" — Notebook Math (Hindi).
Facts (verified):
- RBI amendment directions on limiting customer liability in digital transactions (issued 24 Jun 2026) apply to electronic
  banking transactions on or after 1 Jan 2027 (MediaNama Jun 2026; Geekman 6 Dec 2026).
  * zero liability: bank negligence (any time) OR third-party breach reported within 5 calendar days
  * report within 5 calendar days to the bank AND to 1930 / cybercrime.gov.in
  * customer-negligence cases: one-time (once per customer) compensation of 85% of net loss or Rs 25,000, whichever is lower,
    for losses up to Rs 50,000; bank must resolve complaints in 45 days (60 cross-border)
- Supreme Court, Mon 30 Nov 2026: banks must release frozen/lien-marked cyber-fraud money within 48 hours of a competent
  authority's release/refund order (Deccan Herald 30 Nov 2026; Free Press Journal).
No bank/RBI/govt logos or app UI: drawn notebook, phone, calendar, clock; names as plain text.
Usage: python3 episodes/trending_20261208_b_fraud_5_din.py OUT_DIR
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_B", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_B", "1.4"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"; FSB = "/home/claude/gfonts/ofl/hind/Hind-SemiBold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def HS(s): return ImageFont.truetype(FSB, s)
def blk(s): return F("black", s)

LINES = [
    Line(V, "ऑनलाइन फ़्रॉड हुआ? पाँच दिन के अंदर, उन्नीस सौ तीस!", "ऑनलाइन फ़्रॉड? 5 दिन के अंदर 1930!", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "एक जनवरी से, आर बी आई का नया नियम। पैसा वापसी के, साफ़ नियम।",
         "1 जनवरी 2027 से RBI का नया नियम: पैसा वापसी के साफ़ नियम", lang="hi", tag="what", sfx="pop"),
    Line(V, "तीन बातें, सेव कर लो।", "3 बातें, सेव कर लो", lang="hi", tag="save", sfx="pop"),
    Line(V, "एक। पाँच दिन के अंदर, बैंक को बताओ। और उन्नीस सौ तीस पर, या साइबर क्राइम पोर्टल पर, शिकायत करो।",
         "1. 5 दिन में: बैंक + 1930 या cybercrime.gov.in", lang="hi", tag="t1", sfx="pop"),
    Line(V, "दो। गलती बैंक की हो, तो आपका नुकसान, ज़ीरो। बाहर वाले ने ठगा, और पाँच दिन में बताया, तब भी ज़ीरो।",
         "2. गलती बैंक की? नुकसान ज़ीरो · बाहर वाला + 5 दिन में बताया? ज़ीरो", lang="hi", tag="t2", sfx="tick"),
    Line(V, "तीन। चूक आपसे हुई? पचास हज़ार तक के नुकसान पर, पचासी परसेंट, ज़्यादा से ज़्यादा, पच्चीस हज़ार। एक ही बार।",
         "3. चूक आपकी? ₹50,000 तक के नुकसान पर 85%, ज़्यादा से ज़्यादा ₹25,000 (एक बार)", lang="hi", tag="t3", sfx="pop"),
    Line(V, "और सुप्रीम कोर्ट का आदेश। पैसा फ़्रीज़ है, और वापसी का ऑर्डर आया? तो बैंक, अड़तालीस घंटे में लौटाए।",
         "Supreme Court: वापसी का ऑर्डर आया? बैंक 48 घंटे में लौटाए", lang="hi", tag="sc", sfx="hit"),
    Line(V, "पापा को भेजो, जो हर पेमेंट, यू पी आई से करते हैं।", "पापा को भेजो, जो हर पेमेंट UPI से करते हैं", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि फ़्रॉड के बाद, घड़ी चलती है। सिर्फ़ पाँच दिन…", "क्योंकि फ़्रॉड के बाद… सिर्फ़ 5 दिन!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES:
    _L.speed = SP
    if _L.gap == .35: _L.gap = .22

PAPER, LINE_C, MARGIN = (250, 248, 238), (200, 214, 236), (232, 150, 150)
INK, BLUE, RED, GREEN, HL, WHITE, GREY = (32, 30, 44), (30, 70, 170), (205, 40, 40), (30, 125, 75), (255, 228, 92), (255, 255, 255), (150, 150, 160)
TIPS = [("1", "5 दिन में: बैंक + 1930"), ("2", "गलती बैंक की = ज़ीरो नुकसान"), ("3", "चूक आपकी: 85%, मैक्स ₹25k")]

def base():
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    for y in range(120, H, 58): d.line((0, y, W, y), fill=LINE_C, width=2)
    d.line((70, 0, 70, H), fill=MARGIN, width=3)
    r = random.Random(1208)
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

def phone(d, x, y, s=1.0, warn=True, t=0.0):
    """generic doodle phone with a warning badge (no app UI)"""
    w, h = 220 * s, 400 * s
    d.rounded_rectangle((x + 8, y + 10, x + w + 8, y + h + 10), 34 * s, fill=(210, 204, 190))
    d.rounded_rectangle((x, y, x + w, y + h), 34 * s, fill=INK)
    d.rounded_rectangle((x + 14 * s, y + 40 * s, x + w - 14 * s, y + h - 40 * s), 14 * s, fill=WHITE)
    d.rounded_rectangle((x + 80 * s, y + 14 * s, x + w - 80 * s, y + 24 * s), 4, fill=GREY)
    # rupee going out
    cx, cy = x + w / 2, y + h / 2
    d.ellipse((cx - 60 * s, cy - 60 * s, cx + 60 * s, cy + 60 * s), fill=(255, 236, 236), outline=RED, width=int(6 * s))
    d.text((cx, cy + 4 * s), "₹", font=blk(int(80 * s)), fill=RED, anchor="mm")
    if warn:
        k = .5 + .5 * math.sin(t * 9)
        r = 46 * s * (1 + .08 * k)
        bx, by = x + w - 6 * s, y + 18 * s
        d.polygon([(bx, by - r), (bx - r, by + r * .8), (bx + r, by + r * .8)], fill=RED, outline=INK)
        d.text((bx, by + r * .2), "!", font=blk(int(56 * s)), fill=WHITE, anchor="mm")

def cal_tile(fr, d, x, y, top, num, col=RED, w=260, h=250):
    d.rounded_rectangle((x + 8, y + 10, x + w + 8, y + h + 10), 22, fill=(210, 204, 190))
    d.rounded_rectangle((x, y, x + w, y + h), 22, fill=WHITE, outline=INK, width=5)
    d.rounded_rectangle((x, y, x + w, y + 70), 22, fill=col); d.rectangle((x, y + 40, x + w, y + 70), fill=col)
    d.rectangle((x, y, x + w, y + h), outline=None)
    fr.text((x + w / 2, y + 36), top, HB(42), WHITE, anchor="mm")
    fr.text((x + w / 2, y + 160), num, blk(110), INK, anchor="mm")

def clock(d, cx, cy, r, t, col=RED):
    d.ellipse((cx - r + 6, cy - r + 8, cx + r + 6, cy + r + 8), fill=(210, 204, 190))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=WHITE, outline=INK, width=7)
    for i in range(12):
        a = i * math.pi / 6; d.line((cx + r * .82 * math.cos(a), cy + r * .82 * math.sin(a), cx + r * .92 * math.cos(a), cy + r * .92 * math.sin(a)), fill=INK, width=4)
    a = t * 4 - math.pi / 2
    d.line((cx, cy, cx + r * .75 * math.cos(a), cy + r * .75 * math.sin(a)), fill=col, width=8)
    d.line((cx, cy, cx + r * .45 * math.cos(a / 12), cy + r * .45 * math.sin(a / 12)), fill=INK, width=10)
    d.ellipse((cx - 10, cy - 10, cx + 10, cy + 10), fill=INK)

def tag_strip(fr, d):
    d.rounded_rectangle((90, 288, 470, 348), 14, fill=INK)
    fr.text((112, 290), "काम की खबर", HB(42), HL)

def tip_list(fr, d, t, upto, active, t0, y0=520):
    """persistent numbered tips: each stays while the next one builds"""
    for i in range(upto):
        n, txt = TIPS[i]; y = y0 + i * 130
        on = i == active
        k = eback(min(1, (t - t0) / .35)) if on else 1
        d.rounded_rectangle((100 + 6, y + 8, 100 + 790 * k + 6, y + 112), 26, fill=(210, 204, 190))
        d.rounded_rectangle((100, y, 100 + 790 * k, y + 104), 26, fill=HL if on else WHITE, outline=INK, width=5)
        if k > .8:
            d.ellipse((116, y + 14, 192, y + 90), fill=RED); fr.text((154, y + 52), n, blk(50), WHITE, anchor="mm")
            fr.text((212, y + 18), txt, HB(50), INK)
            if not on: tick(d, t, -1, 840, y + 52)

def hook_vis(fr, d, t, h0, loop=False):
    fx.words_in(fr, t, h0, ["ऑनलाइन", "फ़्रॉड?"], (100, 372), size=92, col=INK, gap=.07, font=HB)
    fx.count_up(fr, t, h0 + .08, 5, (100, 470), size=230, col=RED, dur=.25, font=blk)
    if t > h0 + .25: fr.text((260, 560), "दिन के अंदर", HB(84), INK)
    if t > h0 + .5: underline(d, t, h0 + .5, 250, 760, 680)
    fx.verdict_pill(fr, t, h0 + .55, "1930 पर कॉल!", (100, 720), size=96, bg=RED, fg=WHITE, font=HB)
    if t > h0 + .3:
        k = eback(min(1, (t - h0 - .3) / .35))
        phone(d, 640, 860 - 60 * (1 - k), .62 * max(.1, k), t=t)
    if loop:
        fx.verdict_pill(fr, t, h0 + .4, "घड़ी चल रही है…", (100, 900), size=64, bg=INK, fg=HL, font=HB)
    elif t > h0 + 1.0:
        fr.text((110, 900), "बैंक को भी बताओ", HS(56), BLUE); underline(d, t, h0 + 1.1, 110, 540, 975, col=BLUE, w=6)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    dur = (L.t1 - L.t0) if L else 1
    tag_strip(fr, d)
    if tag == "hook":
        hook_vis(fr, d, t, 0.0)
    elif tag == "loop":
        hook_vis(fr, d, t, t0, loop=True)
    elif tag == "what":
        k = eback(min(1, (t - t0) / .35))
        if k > .05: cal_tile(fr, d, 110, 400 + (1 - k) * 80, "जनवरी 2027", "1")
        if t > t0 + .4:
            fr.text((420, 410), "RBI का", HB(76), INK)
            fr.text((420, 500), "नया नियम", HB(84), RED); underline(d, t, t0 + .6, 420, 800, 610)
        if t > t0 + dur * .45:
            fr.text((110, 700), "पैसा वापसी:", HB(70), INK)
            fx.verdict_pill(fr, t, t0 + dur * .5, "साफ़ नियम", (520, 690), size=70, bg=GREEN, fg=WHITE, font=HB)
            phone(d, 640, 820, .5, t=t)
            fr.text((110, 830), "UPI · कार्ड", HS(56), GREY)
            fr.text((110, 910), "नेट बैंकिंग", HS(56), GREY)
    elif tag == "save":
        fr.text((100, 380), "याद रखो:", HB(84), INK); underline(d, t, t0 + .1, 100, 470, 495)
        fx.verdict_pill(fr, t, t0 + .15, "3 बातें", (100, 560), size=110, bg=RED, fg=WHITE, font=HB)
        for j in range(3):
            y = 760 + j * 90
            d.ellipse((110, y, 170, y + 60), fill=GREY); fr.text((140, y + 30), str(j + 1), blk(40), WHITE, anchor="mm")
            d.rounded_rectangle((200, y + 14, 200 + 380 + int(60 * math.sin(t * 5 + j)), y + 46), 16, fill=(225, 222, 210))
    elif tag in ("t1", "t2", "t3"):
        i = int(tag[1]) - 1
        fr.text((100, 380), "3 बातें", HB(70), INK)
        d.rounded_rectangle((760, 384, 900, 456), 20, fill=INK); fr.text((830, 420), f"{i + 1}/3", blk(46), HL, anchor="mm")
        tip_list(fr, d, t, i + 1, i, t0, y0=490)
        ye = 490 + (i + 1) * 130 + 20
        if tag == "t1" and t > t0 + .9:
            # two boxes: bank + 1930
            for j, (a, b, col) in enumerate((("बैंक", "हेल्पलाइन", BLUE), ("1930", "या पोर्टल", RED))):
                x = 110 + j * 400; k = eback(min(1, (t - t0 - .9 - j * .5) / .3))
                if k <= 0: continue
                d.rounded_rectangle((x + 6, ye + 8, x + 340 * k + 6, ye + 190 + 8), 22, fill=(210, 204, 190))
                d.rounded_rectangle((x, ye, x + 340 * k, ye + 190), 22, fill=WHITE, outline=col, width=6)
                if k > .9:
                    fr.text((x + 170, ye + 70), a, blk(76) if a.isdigit() else HB(76), col, anchor="mm")
                    fr.text((x + 170, ye + 148), b, HS(46), INK, anchor="mm")
            if t > t0 + 1.6: fr.text((448, ye + 60), "+", blk(80), INK)
        if tag == "t2" and t > t0 + .9:
            fr.text((110, ye), "आपका नुकसान:", HB(62), INK)
            fx.count_up(fr, t, t0 + 1.0, 0, (560, ye - 40), size=150, col=GREEN, dur=.2, fmt="₹{}", font=blk)
            circle(d, t, t0 + 1.4, (540, ye - 40, 830, ye + 140), col=GREEN)
        if tag == "t3" and t > t0 + .9:
            ye = 880
            fr.text((110, ye), "₹50,000 तक:", HB(60), INK)
            fx.count_up(fr, t, t0 + 1.2, 85, (480, ye - 26), size=110, col=RED, dur=.35, fmt="{}%", font=blk)
            if t > t0 + 2.0:
                fx.verdict_pill(fr, t, t0 + 2.0, "मैक्स ₹25,000 · एक बार", (110, ye + 95), size=52, bg=INK, fg=HL, font=HB)
    elif tag == "sc":
        fr.text((100, 380), "Supreme Court", blk(76), INK); underline(d, t, t0 + .1, 100, 660, 480)
        fr.text((100, 500), "वापसी का ऑर्डर आया?", HB(64), INK)
        clock(d, 260, 780, 140, t)
        fx.count_up(fr, t, t0 + .6, 48, (450, 640), size=200, col=RED, dur=.45, font=blk)
        if t > t0 + 1.0: fr.text((470, 860), "घंटे में", HB(80), INK)
        if t > t0 + dur * .6:
            fx.verdict_pill(fr, t, t0 + dur * .6, "बैंक पैसा लौटाए", (110, 960), size=62, bg=GREEN, fg=WHITE, font=HB)
    elif tag == "cta":
        pass  # blinking save chip (scene_all) + send card (R.cta) only

def save_chip(fr, t, t0):
    blink = int((t - t0) / .45) % 2 == 0
    bg, fg = (HL, INK) if blink else (INK, HL)
    f = HB(48); txt = "सेव कर लो: 5 दिन · 1930 · 48 घंटे"
    w = fr.d.textlength(txt, font=f) + 120
    fr.d.rounded_rectangle((90, 380, 90 + w, 480), 50, fill=bg, outline=fg, width=4)
    icon(fr.d, "save", 140, 430, 26, fg)
    fr.text((180, 396), txt, f, fg)

R = Reel("Trending_20261208_B", "cctv", LINES, tone="warm", seed=1208)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 60), bg=(20, 24, 40, 220), font="xb", who_fg=(255, 210, 60),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def scene_all(fr, t, R):
    scene(fr, t, R)
    L = R.active(t)
    if L and L.tag == "cta": save_chip(fr, t, L.t0)

def setup(R):
    s = R.T("t2") - .2
    R.nudge = dict(text="सेव कर लो: ये 3 बातें", icon="save", at=s, dur=4.5, bg=(255, 210, 60), fg=(20, 20, 20), fontfile=FB)
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="पापा को भेजो", body="जो हर पेमेंट\nUPI से करते हैं",
                 acc=(205, 40, 40), fontfile=FB)
    return s

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    R.build_audio(f"{out}/cache"); s = setup(R)
    print("duration", round(R.dur, 2), "save at", round(s, 2), f"({s / R.dur:.0%})")
    if os.environ.get("AUDIO_ONLY"): sys.exit()
    st = [0.3, 0.8, 1.4] + [R.T(L.tag) + .9 for L in LINES] + [R.T(L.tag) + 2.2 for L in LINES] + [R.dur - .5]
    print(R.render(scene_all, out, stills=sorted(set(round(x, 2) for x in st))))
    print("violations", R.violations[:20])
