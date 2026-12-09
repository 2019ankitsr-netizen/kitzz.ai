"""Trending Today · Fan Buzz (Reel A) · Wed 9 Dec 2026 · "IPL Auction: 282 खिलाड़ी, सीट सिर्फ 66!" — Pop Comic (Hindi-first).
IPL 2027 mini-auction, Wed 16 Dec 2026, ITC Grand Goa, 11 AM IST (Udayavani 4 Dec 2026; CricTracker; Outlook India):
- 1,220 registered -> 282 shortlisted (208 Indian, 74 overseas) for 66 vacant slots (25 overseas) (Udayavani; possible11)
- purse: Lucknow Super Giants highest ₹47.45 cr, Gujarat Titans lowest ₹8.75 cr (Udayavani)
- 196 uncapped Indians, ₹30 lakh base = 196 players; youngest shortlisted Vikalp Tiwari, 17 (Udayavani)
- India twist: same day as India vs Sri Lanka 2nd ODI in Bengaluru (CricTracker) - in caption
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
No player faces, no team/league logos, kits or broadcaster marks: drawn generic gavel, money bags, ball; names as text only.
Usage: python3 episodes/trending_20261209_ipl_auction_66.py OUT_DIR
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_A", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_A", "1.35"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "आई पी एल ऑक्शन! दो सौ बयासी खिलाड़ी, सीट सिर्फ़ छियासठ!",
         "IPL Auction: 282 खिलाड़ी, सीट सिर्फ़ 66!", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। बारह सौ बीस नाम, और सीटें, बस छियासठ।",
         "1. 1,220 नाम · 282 चुने · सिर्फ़ 66 सीट", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, लिस्ट आ रही है।", "सेव कर लो, लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। लखनऊ के पास, सैंतालीस करोड़। गुजरात के पास, नौ भी नहीं!",
         "2. LSG ₹47.45 करोड़ · GT ₹8.75 करोड़", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। एक सौ छियानवे अनकैप्ड भारतीय। सबसे छोटा, सत्रह साल का!",
         "3. 196 अनकैप्ड भारतीय · सबसे छोटा 17 साल!", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "सोलह दिसंबर! उस दोस्त को भेजो, जो हर ऑक्शन में, टीम बनाता है!",
         "16 दिसंबर! उस दोस्त को भेजो जो हर ऑक्शन में टीम बनाता है", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "छियासठ सीटें, किसकी?", "66 सीटें… किसकी?", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# sky-blue halftone comic page (new vs 7 Dec orange / 4 Dec mint / 2 Dec lilac)
PAGE, DOT = (150, 205, 250), (128, 188, 240)
YEL, RED, CYAN, INK, WHITE = (255, 222, 30), (225, 40, 50), (40, 190, 230), (18, 18, 24), (255, 255, 255)
PINK, GREEN, GREY, BLUE, PURPLE, BROWN = (255, 120, 160), (40, 170, 90), (175, 175, 182), (60, 110, 230), (150, 90, 220), (150, 95, 50)
POINTS = [("1", "282 चुने, सीट सिर्फ़ 66", YEL), ("2", "LSG ₹47.45 cr · GT ₹8.75 cr", GREEN), ("3", "196 अनकैप्ड भारतीय", PINK)]

def base():
    im = Image.new("RGB", (W, H), PAGE); d = ImageDraw.Draw(im)
    for y in range(0, H, 34):
        for x in range((y // 34) % 2 * 17, W, 34):
            r = 3 + 3 * (y / H); d.ellipse((x - r, y - r, x + r, y + r), fill=DOT)
    return im
BASE = base()

def burst(d, cx, cy, r, col, k=1.0, n=14, rot=0.0):
    if k <= 0: return
    pts = []
    for i in range(n * 2):
        a = rot + i * math.pi / n; rr = r * k * (1 if i % 2 == 0 else .68)
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon([(x + 10, y + 12) for x, y in pts], fill=INK)
    d.polygon(pts, fill=col, outline=INK, width=7)

def panel(d, box, col=WHITE):
    x0, y0, x1, y1 = box
    d.rectangle((x0 + 10, y0 + 12, x1 + 10, y1 + 12), fill=INK)
    d.rectangle((x0, y0, x1, y1), fill=col, outline=INK, width=7)

def gavel(d, cx, cy, s=1.0, ang=0.0):
    """generic auction hammer, rotated by ang (radians) around the handle end"""
    def rot(px, py):
        ca, sa = math.cos(ang), math.sin(ang)
        return (cx + px * ca - py * sa, cy + px * sa + py * ca)
    def poly(pts, fill):
        d.polygon([rot(px * s, py * s) for px, py in pts], fill=fill, outline=INK, width=5)
    poly([(-10, 0), (10, 0), (10, -150), (-10, -150)], BROWN)                      # handle
    poly([(-70, -150), (70, -150), (70, -215), (-70, -215)], BROWN)                 # head
    poly([(-80, -145), (-62, -145), (-62, -220), (-80, -220)], YEL)
    poly([(62, -145), (80, -145), (80, -220), (62, -220)], YEL)

def block(d, cx, by, s=1.0):
    d.rectangle((cx - 90 * s + 8, by - 40 * s + 10, cx + 90 * s + 8, by + 10), fill=INK)
    d.rectangle((cx - 90 * s, by - 40 * s, cx + 90 * s, by), fill=BROWN, outline=INK, width=5)

def bag(fr, d, cx, cy, r, col, label):
    d.ellipse((cx - r + 8, cy - r * .9 + 10, cx + r + 8, cy + r + 10), fill=INK)
    d.ellipse((cx - r, cy - r * .9, cx + r, cy + r), fill=col, outline=INK, width=6)
    d.polygon([(cx - r * .35, cy - r * .85), (cx + r * .35, cy - r * .85), (cx + r * .55, cy - r * 1.3), (cx - r * .55, cy - r * 1.3)], fill=col, outline=INK)
    d.line((cx - r * .4, cy - r * .9, cx + r * .4, cy - r * .9), fill=INK, width=8)
    fr.text((cx, cy + r * .1), "₹", BK(int(r * .9)), INK, anchor="mm")
    fr.text((cx, cy + r + 40), label, BK(44), INK, anchor="mm")

def header(fr, d, idx):
    d.rectangle((90, 288, 480, 346), fill=INK); fr.text((108, 292), "TRENDING TODAY", F("xb", 38), YEL)
    if idx:
        d.rounded_rectangle((760, 284, 1000, 346), 18, fill=WHITE, outline=INK, width=4)
        fr.text((880, 315), f"{idx}/3", BK(46), INK, anchor="mm")

def compact(fr, d, upto, y0=380):
    for i in range(upto):
        n, txt, col = POINTS[i]; y = y0 + i * 78
        d.rectangle((90 + 6, y + 7, 900 + 6, y + 68 + 7), fill=INK)
        d.rectangle((90, y, 900, y + 68), fill=WHITE, outline=INK, width=5)
        d.ellipse((102, y + 6, 158, y + 62), fill=col, outline=INK, width=4); fr.text((130, y + 34), n, BK(36), INK, anchor="mm")
        fr.text((176, y + 4), txt, HB(50), INK)

def bigcard(fr, d, t, t0, i, y0=640, y1=1040, col_bg=WHITE):
    n, txt, col = POINTS[i]; k = eback(min(1, (t - t0) / .35)); dy = (1 - k) * 160
    panel(d, (90, y0 + dy, 900, y1 + dy), col_bg)
    burst(d, 165, y0 + dy + 80, 70, col, 1, n=10)
    fr.text((165, y0 + dy + 80), n, BK(80), INK, anchor="mm")
    return dy

def hook_vis(fr, d, t, h0, loop=False):
    burst(d, 300, 600, 230, YEL, eback((t - h0) / .3), rot=t * .3)
    fx.slam_word(fr, t, h0 + .02, "IPL", (190, 440), size=150, col=RED)
    if t > h0 + .15:
        d.rounded_rectangle((130, 640, 480, 726), 20, fill=WHITE, outline=INK, width=5)
        fr.text((305, 681), "Auction!", BK(56), INK, anchor="mm")
    if t > h0 + .3:
        k = eback((t - h0 - .3) / .3)
        panel(d, (580, 390, 580 + 330 * min(1, k), 800), WHITE)
        if k > .8:
            fx.count_up(fr, t, h0 + .4, 282, (618, 398), size=108, col=INK, dur=.35, font=BK)
            fr.text((745, 556), "खिलाड़ी", HB(50), INK, anchor="mm")
            d.line((620, 596, 870, 596), fill=INK, width=5)
            fx.count_up(fr, t, h0 + .7, 66, (672, 604), size=108, col=RED, dur=.3, font=BK)
            fr.text((745, 762), "सीट!", HB(54), RED, anchor="mm")
    if loop:
        fx.verdict_pill(fr, t, h0 + .2, "66 सीटें, किसकी?", (100, 870), size=70, bg=INK, fg=YEL, font=HB)
    else:
        fx.verdict_pill(fr, t, h0 + .6, "16 दिसंबर · Goa", (100, 870), size=70, bg=RED, fg=WHITE, font=HB)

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
        dy = bigcard(fr, d, t, t0, 0, y0=380, y1=1040)
        fr.text((260, 400 + dy), "कितनों में से कितने?", HB(50), INK)
        if dy < 5:
            # funnel bars 1220 -> 282 -> 66
            rows = [(1220, "नाम दिया", GREY, .15), (282, "चुने गए", CYAN, .75), (66, "सीटें!", RED, 1.35)]
            for j, (v, lab, col, dl) in enumerate(rows):
                if t < t0 + dl: continue
                y = 520 + j * 160; k = eout((t - t0 - dl) / .35)
                wmax = 720 * (v / 1220) ** .45
                d.rectangle((140 + 8, y + 10, 140 + wmax * k + 8, y + 120 + 10), fill=INK)
                d.rectangle((140, y, 140 + wmax * k, y + 120), fill=col, outline=INK, width=6)
                fx.count_up(fr, t, t0 + dl, v, (160, y + 6), size=92, col=WHITE if j == 2 else INK, dur=.3, fmt="{:,}", font=BK)
                if k > .9: fr.text((140 + wmax + 20 if j else 560, y + 30), lab, HB(54), INK)
    elif tag == "nudge":
        compact(fr, d, 1)
        panel(d, (90, 520, 900, 1040), WHITE)
        for j in range(3):
            y = 560 + j * 150; ok = j == 0
            burst(d, 170, y + 50, 55, POINTS[j][2] if ok else GREY, 1, n=10)
            fr.text((170, y + 50), str(j + 1), BK(56), INK, anchor="mm")
            if ok: fr.text((250, y + 18), "282 चुने, सीट सिर्फ़ 66", HB(54), INK)
            else: d.rounded_rectangle((250, y + 30, 250 + 460 + int(50 * math.sin(t * 6 + j)), y + 72), 20, fill=(225, 225, 232))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, y0=480, y1=1040)
        fr.text((260, 500 + dy), "किसकी जेब में कितना?", HB(54), INK)
        if dy < 5:
            if t > t0 + .2:
                k = eback((t - t0 - .2) / .35)
                bag(fr, d, 300, 730, 120 * k, GREEN, "LSG" if k > .9 else "")
                if k > .9: fr.text((300, 940), "₹47.45 करोड़", HB(54), GREEN, anchor="mm")
            if t > t0 + 1.2:
                k = eback((t - t0 - 1.2) / .35)
                bag(fr, d, 690, 760, 70 * k, GREY, "GT" if k > .9 else "")
                if k > .9: fr.text((690, 940), "₹8.75 करोड़", HB(54), RED, anchor="mm")
            if t > t0 + 1.9:
                burst(d, 790, 610, 70, YEL, eback((t - t0 - 1.9) / .3), n=10, rot=t * .5)
                fr.text((790, 610), "5x!", BK(46), RED, anchor="mm")
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, y0=560, y1=1040)
        fr.text((260, 580 + dy), "India का अगला स्टार?", HB(54), INK)
        if dy < 5 and t > t0 + .2:
            fx.count_up(fr, t, t0 + .2, 196, (130, 660), size=150, col=RED, dur=.4, font=BK)
            if t > t0 + .6: fr.text((450, 690), "अनकैप्ड", HB(58), INK); fr.text((450, 755), "भारतीय", HB(58), INK)
            if t > t0 + 1.2:
                fx.verdict_pill(fr, t, t0 + 1.2, "बेस ₹30 लाख", (130, 850), size=56, bg=INK, fg=YEL, font=HB)
            if t > t0 + 2.0:
                burst(d, 770, 920, 95, YEL, eback((t - t0 - 2.0) / .3), n=12, rot=t * .4)
                fr.text((770, 900), "17", BK(64), RED, anchor="mm"); fr.text((770, 955), "साल", HB(36), INK, anchor="mm")
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (YEL, INK) if blink else (INK, YEL)
        txt = "सेव: 16 दिसंबर · 11 AM · Goa"; f = HB(46); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=INK, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 392), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        panel(d, (90, 760 + dy, 900, 1040 + dy), WHITE)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "उस दोस्त को भेजो", HB(56), RED)
        fr.text((120, 870 + dy), "जो हर ऑक्शन में", HB(54), INK)
        fr.text((120, 940 + dy), "अपनी टीम बनाता है!", HB(54), INK)
        wob = math.sin(t * 6) * 10
        d.line((770 + wob, 950 + dy, 850 + wob, 950 + dy), fill=RED, width=12)
        d.polygon([(880 + wob, 950 + dy), (845 + wob, 924 + dy), (845 + wob, 976 + dy)], fill=RED)

R = Reel("Trending_20261209", "xray", LINES, tone="bright", seed=1209, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 222, 30), bg=(18, 18, 24, 230), font="xb", who_fg=(255, 222, 30),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("nudge") - .1
    R.nudge = dict(text="सेव कर लो, पूरी लिस्ट आ रही है", icon="save", at=s, dur=3.0, bg=(255, 222, 30), fg=(18, 18, 24), fontfile=FB)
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
