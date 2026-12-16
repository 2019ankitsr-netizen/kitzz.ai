"""Trending Today · Fan Buzz (Reel A) · Wed 16 Dec 2026 · posts 6:13 PM IST · Notebook Math (Hindi-first).
"फ़िल्म आई भी नहीं, ₹200 करोड़ के टिकट! धुरंधर 2 भी पीछे!" — Avengers: Doomsday India advance booking record, releases Thu 17 Dec.
Facts (verified):
- BusinessToday 15 Dec 2026 (Sacnilk, 15 Dec 9 AM IST): ₹225.42 cr gross incl. blocked seats / ₹203.36 cr excl., ~49.72 lakh tickets,
  59,250 shows, 1,657 cinemas, 622 cities, five show dates; Hindi ₹54.18 cr; release 17 Dec (premieres 16 Dec excluded)
- Republic World 15 Dec 2026: ₹203.28 cr advance -> "highest-grossing film by advance bookings in India", overtaking
  Dhurandhar: The Revenge (₹167.30 cr)
- Our 27 Nov 2026 reel (Sacnilk 27 Nov): Hindi ₹8.14 cr then -> ~6.6x in under 3 weeks
- Sacnilk live tracker: release Thu 17 Dec 2026, English / Hindi / Tamil / Telugu
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
No posters, characters, faces, logos or key art: drawn notebook, tickets, bars; film names as plain text only.
Usage: python3 episodes/trending_20261216_doomsday_203.py OUT_DIR
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_A", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_A", "1.38"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "फ़िल्म आई भी नहीं, और दो सौ करोड़ के टिकट! धुरंधर टू भी पीछे!",
         "फ़िल्म आई भी नहीं, ₹200 करोड़ के टिकट! धुरंधर 2 भी पीछे!", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। दो सौ तीन करोड़ का एडवांस। इंडिया का नया रिकॉर्ड!",
         "1. ₹203 करोड़ एडवांस · India का नया रिकॉर्ड!", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। करीब पचास लाख टिकट, रिलीज़ से पहले!",
         "2. करीब 50 लाख टिकट, रिलीज़ से पहले!", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। हिंदी में, चौवन करोड़। सत्ताईस नवंबर को, सिर्फ़ आठ था!",
         "3. हिंदी में ₹54 करोड़ · 27 नवंबर को सिर्फ़ ₹8!", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "उस मार्वल वाले दोस्त को भेजो, जिसने फर्स्ट डे फर्स्ट शो, पहले ही बुक कर लिया!",
         "उस Marvel वाले दोस्त को भेजो जिसने FDFS पहले ही बुक कर लिया!", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "और फ़िल्म, आई भी नहीं!", "और फ़िल्म… आई भी नहीं!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# notebook: dotted paper (new vs 12 Dec graph squares)
PAPER, DOTC, MARGIN = (252, 249, 240), (205, 205, 215), (232, 150, 150)
INK, BLUE, RED, GREEN, HL, WHITE, GREY = (32, 30, 44), (30, 70, 170), (205, 40, 40), (30, 125, 75), (255, 228, 92), (255, 255, 255), (150, 150, 160)
POINTS = [("1", "₹203 करोड़ · नया रिकॉर्ड", HL), ("2", "50 लाख टिकट बिके", (170, 215, 255)), ("3", "हिंदी: ₹8 से ₹54 करोड़", (255, 190, 150))]

def base():
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    for y in range(20, H, 40):
        for x in range(20, W, 40): d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=DOTC)
    d.line((70, 0, 70, H), fill=MARGIN, width=3)
    r = random.Random(1216)
    for _ in range(700): x, y = r.randint(0, W), r.randint(0, H); d.point((x, y), fill=(232, 226, 208))
    return im
BASE = base()

def underline(d, t, t0, x0, x1, y, col=RED, w=8, dur=.35):
    if t < t0: return
    k = eout((t - t0) / dur); pts = [(x0 + (x1 - x0) * i / 20, y + math.sin(i * .9) * 4) for i in range(int(20 * k) + 1)]
    if len(pts) > 1: d.line(pts, fill=col, width=w, joint="curve")

def circle(d, t, t0, box, col=RED, w=7, dur=.45):
    if t < t0: return
    k = eout((t - t0) / dur); d.arc(box, -100, -100 + 370 * k, fill=col, width=w)

def card(d, box, fill=WHITE):
    x0, y0, x1, y1 = box
    d.rounded_rectangle((x0 + 7, y0 + 9, x1 + 7, y1 + 9), 24, fill=(214, 208, 192))
    d.rounded_rectangle(box, 24, fill=fill, outline=INK, width=6)

def numdot(fr, d, cx, cy, r, n, col):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col, outline=INK, width=5)
    fr.text((cx, cy), n, BK(int(r * 1.15)), INK, anchor="mm")

def ticket(d, x, y, w, h, col=HL, ang=0.0):
    """generic cinema ticket stub with notches"""
    cx, cy = x + w / 2, y + h / 2; ca, sa = math.cos(ang), math.sin(ang)
    def R(px, py): return (cx + px * ca - py * sa, cy + px * sa + py * ca)
    pts = [R(-w / 2, -h / 2), R(w / 2, -h / 2), R(w / 2, -h / 6), R(w / 2 - h / 6, 0), R(w / 2, h / 6), R(w / 2, h / 2),
           R(-w / 2, h / 2), R(-w / 2, h / 6), R(-w / 2 + h / 6, 0), R(-w / 2, -h / 6)]
    d.polygon(pts, fill=col, outline=INK, width=max(2, int(h / 18)))
    d.line([R(w / 4, -h / 2 + 4), R(w / 4, h / 2 - 4)], fill=INK, width=max(2, int(h / 30)))

def header(fr, d, idx):
    d.rounded_rectangle((90, 288, 470, 348), 14, fill=INK); fr.text((110, 291), "TRENDING TODAY", F("xb", 38), HL)
    if idx:
        d.rounded_rectangle((760, 286, 900, 348), 18, fill=WHITE, outline=INK, width=4)
        fr.text((830, 317), f"{idx}/3", BK(44), INK, anchor="mm")

def compact(fr, d, upto, y0=380):
    for i in range(upto):
        n, txt, col = POINTS[i]; y = y0 + i * 78
        card(d, (90, y, 900, y + 66))
        numdot(fr, d, 128, y + 33, 26, n, col)
        fr.text((172, y + 2), txt, HB(50), INK)

def bigcard(fr, d, t, t0, i, y0, y1=1040):
    n, txt, col = POINTS[i]; k = eback(min(1, (t - t0) / .35)); dy = (1 - k) * 160
    card(d, (90, y0 + dy, 900, y1 + dy))
    numdot(fr, d, 160, y0 + dy + 70, 48, n, col)
    return dy

def bars(fr, d, t, t0, rows, y0, scale, step=150):
    """rows: (label, value, col, delay, valtxt)"""
    for j, (lab, v, col, ts, vt) in enumerate(rows):
        if t < t0 + ts: continue
        y = y0 + j * step; k = eout(min(1, (t - t0 - ts) / .5))
        fr.text((120, y), lab, HB(48), INK)
        x1 = 120 + int(scale * v * k)
        d.rounded_rectangle((120, y + 62, max(150, x1), y + 132), 16, fill=col, outline=INK, width=4)
        if k > .9: fr.text((x1 - 18, y + 97), vt, BK(50), WHITE, anchor="rm")

def hook_vis(fr, d, t, h0, loop=False):
    fr.text((105, 420), "₹", HB(170), RED)
    fx.count_up(fr, t, h0 + .02, 200, (215, 390), size=235, col=RED, dur=.4, font=BK)
    if t > h0 + .2: fr.text((110, 660), "करोड़ के टिकट!", HB(84), INK)
    circle(d, t, h0 + .35, (80, 370, 700, 680))
    for j in range(3):
        if t > h0 + .3 + j * .12:
            ticket(d, 790 + j * 10, 410 + j * 75, 130, 70, (HL, (170, 215, 255), (255, 190, 150))[j], ang=-.3 + j * .2 + .05 * math.sin(t * 5 + j))
    fx.verdict_pill(fr, t, h0 + .5, "फ़िल्म आई भी नहीं!", (100, 790), size=76, bg=INK, fg=HL, font=HB)
    if t > h0 + .9:
        fr.text((110, 920), "धुरंधर 2 भी पीछे!", HB(70), BLUE)
        underline(d, t, h0 + 1.1, 110, 640, 1015, col=BLUE, w=5)
    if t > h0 + .9 and not loop:
        fr.text((640, 925), "Avengers:", BK(48), INK); fr.text((640, 980), "Doomsday", BK(48), INK)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    idx = {"p1": 1, "nudge": 1, "p2": 2, "p3": 3, "cta": 3}.get(tag, 0)
    header(fr, d, idx)
    if tag == "hook":
        hook_vis(fr, d, t, 0.0)
    elif tag == "loop":
        hook_vis(fr, d, t, t0, loop=True)
    elif tag == "p1":
        dy = bigcard(fr, d, t, t0, 0, 380)
        fr.text((240, 396 + dy), "एडवांस बुकिंग", HB(64), INK)
        if dy < 5:
            bars(fr, d, t, t0 + .2, [("Avengers: Doomsday", 203, RED, 0, "₹203 Cr"),
                                       ("धुरंधर 2 (पिछला रिकॉर्ड)", 167, GREY, .35, "₹167 Cr")], 530, 3.6)
            if t > t0 + 1.4:
                fx.verdict_pill(fr, t, t0 + 1.4, "India का नया रिकॉर्ड!", (120, 880), size=60, bg=INK, fg=HL, font=HB)
    elif tag == "nudge":
        compact(fr, d, 1)
        card(d, (90, 520, 900, 1040))
        for j in range(3):
            y = 560 + j * 150; ok = j == 0
            numdot(fr, d, 170, y + 50, 46, str(j + 1), POINTS[j][2] if ok else (220, 220, 226))
            if ok: fr.text((240, y + 18), "₹203 करोड़", HB(60), INK)
            else: d.rounded_rectangle((240, y + 30, 240 + 460 + int(50 * math.sin(t * 6 + j)), y + 72), 20, fill=(228, 226, 216))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, 480)
        fr.text((240, 496 + dy), "टिकट बिके", HB(64), INK)
        if dy < 5:
            for j in range(50):
                ts = t0 + .15 + j * .025
                if t < ts: continue
                r, c = divmod(j, 10)
                ticket(d, 120 + c * 76, 600 + r * 48, 64, 36, (HL, (170, 215, 255), (255, 190, 150))[(r + c) % 3])
            if t > t0 + 1.0:
                fr.text((120, 870), "1 टिकट = 1 लाख", HB(48), GREY)
                fx.count_up(fr, t, t0 + 1.0, 50, (560, 840), size=100, col=RED, dur=.4, font=BK)
                fr.text((710, 862), "लाख", HB(56), RED)
            if t > t0 + 1.6:
                fx.verdict_pill(fr, t, t0 + 1.6, "रिलीज़: कल, 17 दिसंबर", (120, 955), size=50, bg=INK, fg=HL, font=HB)
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, 560)
        fr.text((240, 576 + dy), "हिंदी वर्ज़न", HB(64), INK)
        if dy < 5:
            bars(fr, d, t, t0 + .2, [("27 नवंबर", 8.14, GREY, 0, "₹8"), ("15 दिसंबर", 54.18, RED, .35, "₹54 Cr")], 680, 13.0, step=130)
            if t > t0 + 1.5:
                fx.verdict_pill(fr, t, t0 + 1.5, "3 हफ़्ते में 6 गुना+", (120, 950), size=52, bg=INK, fg=HL, font=HB)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (HL, INK) if blink else (INK, HL)
        txt = "सेव कर लो: ₹203 Cr · 50 लाख · ₹54 Cr"; f = HB(44); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=INK, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 392), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        card(d, (90, 760 + dy, 900, 1040 + dy))
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "उस Marvel वाले दोस्त को", HB(56), RED)
        fr.text((120, 870 + dy), "भेजो जिसने FDFS पहले", HB(54), INK)
        fr.text((120, 940 + dy), "ही बुक कर लिया!", HB(54), INK)
        wob = math.sin(t * 6) * 10
        d.line((770 + wob, 960 + dy, 850 + wob, 960 + dy), fill=RED, width=12)
        d.polygon([(880 + wob, 960 + dy), (845 + wob, 934 + dy), (845 + wob, 986 + dy)], fill=RED)

R = Reel("Trending_20261216", "xray", LINES, tone="bright", seed=1216, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 214, 0), bg=(24, 22, 36, 230), font="xb", who_fg=(255, 214, 0),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("nudge") - .1
    R.nudge = dict(text="सेव कर लो, पूरी लिस्ट आ रही है", icon="save", at=s, dur=3.0, bg=(255, 214, 0), fg=(18, 18, 24), fontfile=FB)
    R.cta = None
    return s

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    R.build_audio(f"{out}/cache"); s = setup(R)
    print("duration", round(R.dur, 2), "nudge at", round(s, 2), f"({s / R.dur:.0%})")
    if os.environ.get("AUDIO_ONLY"): sys.exit()
    st = [0.2, 0.5, 0.9, 1.4] + [R.T(L.tag) + .9 for L in LINES] + [R.T(L.tag) + 2.2 for L in LINES] + [R.dur - .5]
    print(R.render(scene, out, stills=sorted(set(round(x, 2) for x in st))))
    print("violations", R.violations[:20])
