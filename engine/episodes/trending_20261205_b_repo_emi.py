"""Trending Today · Kaam Ki Khabar (Reel B) · Sat 5 Dec 2026 · "रेपो रेट 6%: EMI +₹785/महीना" — Notebook Math (Hindi).
RBI MPC, Fri 4 Dec 2026: repo rate raised by 50 bps to 6.00% (5-1 vote), stance "calibrated tightening";
headline inflation above the 6% upper tolerance level (Upstox live blog 4 Dec; TaxGuru; DailyFinancial; DT Next recap 4 Dec).
EMI maths (own calculation, matches DailyFinancial's table): Rs 25 lakh, 20 years, 8.0% -> 8.5% (full 50 bp pass-through, illustrative)
  EMI 20,911 -> 21,696 = +785/month; extra interest over 20 yrs ~1.88 lakh; same EMI kept -> ~266 months (~22 years) instead of 240.
Who is hit: repo-linked floating loans at next reset (often within ~3 months); MCLR on bank's own reset; fixed-rate not during fixed period.
FD rates may rise bank-by-bank; compare before renewing.
No bank logos/branding: drawn house, calendar, rupee notes; names as plain text.
Usage: python3 episodes/trending_20261205_b_repo_emi.py OUT_DIR
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_B", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_B", "1.3"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"; FSB = "/home/claude/gfonts/ofl/hind/Hind-SemiBold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def HS(s): return ImageFont.truetype(FSB, s)
def blk(s): return F("black", s)

LINES = [
    Line(V, "होम लोन है? ई एम आई बढ़ने वाली है! रेपो रेट, अब छह परसेंट।", "होम लोन है? EMI बढ़ेगी! रेपो रेट अब 6%", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "चार दिसंबर, आर बी आई ने, आधा परसेंट बढ़ाया। महँगाई, छह के पार।",
         "RBI: +0.50% · महँगाई 6% के पार", lang="hi", tag="what", sfx="pop"),
    Line(V, "पच्चीस लाख, बीस साल का लोन। आठ से साढ़े आठ परसेंट, यानी, सात सौ पचासी रुपये, हर महीने ज़्यादा।",
         "₹25 लाख, 20 साल: 8% से 8.5% = +₹785/महीना", lang="hi", tag="math", sfx="hit"),
    Line(V, "बीस साल में, करीब एक लाख, अठासी हज़ार।", "20 साल में ~₹1.88 लाख ज़्यादा ब्याज", lang="hi", tag="total", sfx="tick"),
    Line(V, "तीन काम करो, सेव कर लो।", "अब 3 काम करो, सेव कर लो", lang="hi", tag="save", sfx="pop"),
    Line(V, "एक। लोन रेपो से जुड़ा है? तो अगले रीसेट पर, बढ़ेगी।",
         "1. लोन रेपो से जुड़ा? अगले रीसेट पर बढ़ेगा", lang="hi", tag="t1", sfx="pop"),
    Line(V, "दो। ई एम आई वही रखी, तो लोन, करीब दो साल लंबा।",
         "2. EMI वही? तो लोन ~2 साल लंबा!", lang="hi", tag="t2", sfx="tick"),
    Line(V, "तीन। एफ डी रिन्यू से पहले, रेट मिलाओ।", "3. FD रिन्यू? पहले रेट मिलाओ", lang="hi", tag="t3", sfx="pop"),
    Line(V, "पापा को भेजो, जिनकी ई एम आई चल रही है।", "पापा को भेजो, जिनकी EMI चल रही है", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि रेपो रेट छह परसेंट, और ई एम आई…", "क्योंकि रेपो रेट 6%… और EMI?", lang="hi", tag="loop", gap=.05),
]
for _L in LINES:
    _L.speed = SP
    if _L.gap == .35: _L.gap = .25

PAPER, LINE_C, MARGIN = (250, 248, 238), (200, 214, 236), (232, 150, 150)
INK, BLUE, RED, GREEN, HL, WHITE, GREY = (32, 30, 44), (30, 70, 170), (205, 40, 40), (30, 125, 75), (255, 228, 92), (255, 255, 255), (150, 150, 160)
TIPS = [("1", "लोन रेपो से जुड़ा? रीसेट देखो"), ("2", "EMI वही = ~2 साल लंबा"), ("3", "FD रिन्यू: रेट मिलाओ")]

def base():
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    for y in range(120, H, 58): d.line((0, y, W, y), fill=LINE_C, width=2)
    d.line((70, 0, 70, H), fill=MARGIN, width=3)
    r = random.Random(1205)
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

def house(d, x, y, s=1.0, k=1.0):
    """flat doodle house with an EMI tag"""
    if k <= 0: return
    s *= max(.05, k)
    d.rectangle((x + 8, y + 90 * s + 10, x + 220 * s + 8, y + 240 * s + 10), fill=(210, 204, 190))
    d.rectangle((x, y + 90 * s, x + 220 * s, y + 240 * s), fill=WHITE, outline=INK, width=6)
    d.polygon([(x - 20 * s, y + 95 * s), (x + 110 * s, y), (x + 240 * s, y + 95 * s)], fill=RED, outline=INK)
    d.line([(x - 20 * s, y + 95 * s), (x + 110 * s, y), (x + 240 * s, y + 95 * s)], fill=INK, width=6)
    d.rectangle((x + 85 * s, y + 160 * s, x + 135 * s, y + 240 * s), fill=BLUE, outline=INK, width=5)
    d.rectangle((x + 25 * s, y + 120 * s, x + 65 * s, y + 160 * s), fill=HL, outline=INK, width=4)
    d.rectangle((x + 155 * s, y + 120 * s, x + 195 * s, y + 160 * s), fill=HL, outline=INK, width=4)

def arrow_up(d, x, y, h, col=RED, w=14):
    d.line((x, y, x, y - h), fill=col, width=w)
    d.polygon([(x, y - h - 30), (x - 26, y - h + 4), (x + 26, y - h + 4)], fill=col)

def tag_strip(fr, d):
    d.rounded_rectangle((90, 288, 470, 348), 14, fill=INK)
    fr.text((112, 290), "काम की खबर", HB(42), HL)

def tip_list(fr, d, t, upto, active, t0):
    """persistent numbered tips: each stays while the next one builds"""
    for i in range(upto):
        n, txt = TIPS[i]; y = 520 + i * 140
        on = i == active
        k = eback(min(1, (t - t0) / .35)) if on else 1
        d.rounded_rectangle((100 + 6, y + 8, 100 + 780 * k + 6, y + 118), 26, fill=(210, 204, 190))
        d.rounded_rectangle((100, y, 100 + 780 * k, y + 110), 26, fill=HL if on else WHITE, outline=INK, width=5)
        if k > .8:
            d.ellipse((118, y + 15, 198, y + 95), fill=RED); fr.text((158, y + 55), n, blk(54), WHITE, anchor="mm")
            fr.text((222, y + 22), txt, HB(52), INK)
            if not on: tick(d, t, -1, 830, y + 55)

def hook_vis(fr, d, t, h0, loop=False):
    fx.words_in(fr, t, h0, ["होम", "लोन?"], (100, 380), size=96, col=INK, gap=.07, font=HB)
    fr_y = 510
    if t > h0 + .15: fr.text((100, fr_y), "रेपो रेट", HB(84), INK)
    fx.count_up(fr, t, h0 + .2, 6, (420, fr_y - 40), size=190, col=RED, dur=.3, fmt="{}%", font=blk)
    if t > h0 + .55: underline(d, t, h0 + .55, 410, 720, 700)
    fx.verdict_pill(fr, t, h0 + .6, "EMI बढ़ेगी!", (100, 740), size=86, bg=RED, fg=WHITE, font=HB)
    if t > h0 + .9:
        house(d, 640, 760, .95, eback((t - h0 - .9) / .3))
    if loop:
        fx.verdict_pill(fr, t, h0 + .4, "+₹785 हर महीना", (100, 900), size=64, bg=INK, fg=HL, font=HB)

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
        fr.text((100, 380), "RBI · 4 दिसंबर", HB(80), INK); underline(d, t, t0 + .1, 100, 640, 490)
        # rate staircase: + 0.50 step to 6%
        k = eout((t - t0 - .3) / .6)
        d.rectangle((110, 720, 400, 860), fill=WHITE, outline=INK, width=6)
        fr.text((255, 790), "पहले", HB(56), GREY, anchor="mm")
        h = 140 + 120 * k
        d.rectangle((430, 860 - h, 720, 860), fill=RED, outline=INK, width=6)
        if k > .9: fr.text((575, 860 - h / 2), "6%", blk(96), WHITE, anchor="mm")
        if t > t0 + .8:
            fx.verdict_pill(fr, t, t0 + .8, "+0.50%", (600, 540), size=72, bg=INK, fg=HL, font=blk)
        if t > t0 + dur * .5:
            fr.text((110, 900), "महँगाई 6% के पार", HB(66), RED)
            circle(d, t, t0 + dur * .55, (90, 885, 690, 1000))
    elif tag == "math":
        fr.text((100, 380), "₹25 लाख · 20 साल", HB(80), INK); underline(d, t, t0 + .1, 100, 760, 490)
        fr.text((110, 530), "8%:", blk(64), GREY); fr.text((330, 530), "₹20,911", blk(64), GREY)
        if t > t0 + 1.4: fx.strike(d, t, t0 + 1.4, (320, 572), (610, 572), width=12)
        if t > t0 + 1.8:
            fr.text((110, 640), "8.5%:", blk(64), INK)
            fx.count_up(fr, t, t0 + 1.8, 21696, (330, 640), size=64, col=INK, dur=.5, fmt="₹{:,}", font=blk)
        if t > t0 + dur * .55:
            arrow_up(d, 150, 960, 120)
            fx.count_up(fr, t, t0 + dur * .55, 785, (210, 780), size=150, col=RED, dur=.45, fmt="+₹{}", font=blk)
            if t > t0 + dur * .55 + .4: fr.text((640, 840), "/महीना", HB(70), RED)
            circle(d, t, t0 + dur * .7, (180, 770, 880, 980))
        house(d, 700, 470, .65)
    elif tag == "total":
        fr.text((100, 380), "पूरे 20 साल में", HB(80), INK); underline(d, t, t0 + .1, 100, 640, 490)
        # stack of notes growing
        n = int(min(9, (t - t0) / .12))
        for i in range(n):
            y = 860 - i * 26
            d.rounded_rectangle((120 + 6, y + 6, 420 + 6, y + 60 + 6), 10, fill=(210, 204, 190))
            d.rounded_rectangle((120, y, 420, y + 60), 10, fill=(170, 220, 170), outline=INK, width=4)
            d.ellipse((250, y + 12, 290, y + 48), outline=INK, width=3)
        fx.slam_word(fr, t, t0 + .3, "~₹1.88", (470, 560), size=130, col=RED, font=blk)
        if t > t0 + .9: fr.text((480, 720), "लाख ज़्यादा", HB(70), RED); fr.text((480, 810), "ब्याज", HB(70), INK)
        fr.text((110, 960), "(उदाहरण: पूरा 0.50% बढ़े तो)", HS(44), GREY)
    elif tag == "save":
        fr.text((100, 380), "अब क्या करें?", HB(84), INK); underline(d, t, t0 + .1, 100, 640, 495)
        fx.verdict_pill(fr, t, t0 + .2, "3 काम", (100, 560), size=110, bg=RED, fg=WHITE, font=HB)
        for j in range(3):
            y = 760 + j * 90
            d.ellipse((110, y, 170, y + 60), fill=GREY); fr.text((140, y + 30), str(j + 1), blk(40), WHITE, anchor="mm")
            d.rounded_rectangle((200, y + 14, 200 + 380 + int(60 * math.sin(t * 5 + j)), y + 46), 16, fill=(225, 222, 210))
    elif tag in ("t1", "t2", "t3"):
        i = int(tag[1]) - 1
        fr.text((100, 380), "अब 3 काम", HB(70), INK)
        d.rounded_rectangle((760, 384, 900, 456), 20, fill=INK); fr.text((830, 420), f"{i + 1}/3", blk(46), HL, anchor="mm")
        tip_list(fr, d, t, i + 1, i, t0)
        if tag == "t1" and t > t0 + 1.2:
            d.rounded_rectangle((110, 680, 520, 800), 16, fill=WHITE, outline=INK, width=4)
            fr.text((130, 690), "लोन पेपर:", HB(44), GREY); fr.text((130, 740), "Repo-linked?", blk(40), BLUE)
            if t > t0 + 2.0: fx.verdict_pill(fr, t, t0 + 2.0, "~3 महीने में", (560, 700), size=56, bg=RED, fg=WHITE, font=HB)
        if tag == "t2" and t > t0 + 1.2:
            k = eout((t - t0 - 1.2) / .8)
            d.rectangle((110, 860, 110 + 600, 920), fill=BLUE, outline=INK, width=5)
            d.rectangle((710, 860, 710 + 60 * k, 920), fill=RED, outline=INK, width=5)
            fr.text((130, 862), "20 साल", HB(46), WHITE)
            if k > .9: fr.text((560, 950), "+2 साल!", HB(60), RED)
        if tag == "t3" and t > t0 + 1.0:
            fr.text((110, 960), "FD: बैंक-बैंक मिलाओ", HB(56), GREEN); underline(d, t, t0 + 1.3, 110, 640, 1035, col=GREEN)
    elif tag == "cta":
        tip_list(fr, d, t, 3, -1, t0)

def save_chip(fr, t, t0):
    blink = int((t - t0) / .45) % 2 == 0
    bg, fg = (HL, INK) if blink else (INK, HL)
    f = HB(48); txt = "सेव कर लो: 6% · +₹785 · 3 काम"
    w = fr.d.textlength(txt, font=f) + 120
    fr.d.rounded_rectangle((90, 380, 90 + w, 480), 50, fill=bg, outline=fg, width=4)
    icon(fr.d, "save", 140, 430, 26, fg)
    fr.text((180, 396), txt, f, fg)

R = Reel("Trending_20261205_B", "swiss", LINES, tone="warm", seed=1205)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 60), bg=(20, 24, 40, 220), font="xb", who_fg=(255, 210, 60),
                   fontfile=FB, size=50, lh=62, maxchars=24)

_scene = scene
def scene_all(fr, t, R):
    _scene(fr, t, R)
    L = R.active(t)
    if L and L.tag == "cta": save_chip(fr, t, L.t0)

def setup(R):
    s = R.T("total") + .3
    R.nudge = dict(text="सेव कर लो: 3 काम आ रहे हैं", icon="save", at=s, dur=4.5, bg=(255, 210, 60), fg=(20, 20, 20), fontfile=FB)
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="पापा को भेजो", body="जिनकी होम लोन की\nEMI चल रही है",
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
