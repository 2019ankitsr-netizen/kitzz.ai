"""Trending Today · Kaam Ki Khabar (Reel B) · Thu 10 Dec 2026 · "सर्दी की छुट्टियाँ: आपके राज्य में कब से?" — Notebook Math (Hindi).
Facts (three sources agree; Daily Jagran 6 Dec 2026 updated 10 Dec; India.com 27 Nov 2026; SSBCrack 27 Nov 2026):
- Punjab 22-31 Dec 2026 · Bihar 25-31 Dec · Madhya Pradesh 25 Dec - 4 Jan 2027
- Uttar Pradesh 31 Dec - 14 Jan · Rajasthan 31 Dec - 10 Jan
- Delhi (DoE calendar) 1-15 Jan 2027, reopen 16 Jan · Haryana 1-15 Jan
- Dates may change by district/board or be extended for cold wave/fog -> "school ka circular dekho" is spoken + shown.
No school/govt logos: drawn notebook, calendar tiles, Gantt bars, snowflakes, suitcase; state names as plain text.
Usage: python3 episodes/trending_20261210_b_sardi_chhutti.py OUT_DIR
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
    Line(V, "सर्दी की छुट्टियाँ! कहीं बाईस दिसंबर से, कहीं एक जनवरी से।", "सर्दी की छुट्टियाँ: कहीं 22 दिसंबर से, कहीं 1 जनवरी से!", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "मम्मी, ट्रिप प्लान करने से पहले, ये देख लो।", "मम्मी, ट्रिप प्लान से पहले ये देख लो", lang="hi", tag="who", sfx="pop"),
    Line(V, "एक। पंजाब में, बाईस से इकतीस दिसंबर। बिहार में, पच्चीस से इकतीस। एम पी में, पच्चीस दिसंबर से, चार जनवरी।",
         "1. पंजाब 22-31 दिसंबर · बिहार 25-31 · MP 25 दिसंबर-4 जनवरी", lang="hi", tag="t1", sfx="pop"),
    Line(V, "सेव कर लो, अपना राज्य, नीचे आ रहा है।", "सेव कर लो, आपका राज्य आ रहा है", lang="hi", tag="save", sfx="tick"),
    Line(V, "दो। यू पी और राजस्थान में, इकतीस दिसंबर से। यू पी में, चौदह जनवरी तक। राजस्थान में, दस तक।",
         "2. UP 31 दिसंबर-14 जनवरी · राजस्थान 31 दिसंबर-10 जनवरी", lang="hi", tag="t2", sfx="pop"),
    Line(V, "तीन। दिल्ली और हरियाणा में, एक से पंद्रह जनवरी। स्कूल, सोलह को खुलेंगे।",
         "3. दिल्ली + हरियाणा 1-15 जनवरी · स्कूल 16 को खुलेंगे", lang="hi", tag="t3", sfx="pop"),
    Line(V, "ठंड बढ़ी, तो छुट्टियाँ, बढ़ भी सकती हैं। स्कूल का सर्कुलर, ज़रूर देखो।",
         "ठंड बढ़ी तो छुट्टियाँ बढ़ सकती हैं · स्कूल का सर्कुलर देखो", lang="hi", tag="warn", sfx="hit"),
    Line(V, "ये रील, मम्मी को भेजो, जो नानी के घर का, प्लान बना रही हैं।", "मम्मी को भेजो, जो नानी के घर का प्लान बना रही हैं", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि पहली छुट्टी, बस बारह दिन दूर!", "क्योंकि पहली छुट्टी… बस 12 दिन दूर!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES:
    _L.speed = SP
    if _L.gap == .35: _L.gap = .22

PAPER, LINE_C, MARGIN = (250, 248, 238), (200, 214, 236), (232, 150, 150)
INK, BLUE, RED, GREEN, HL, WHITE, GREY = (32, 30, 44), (30, 70, 170), (205, 40, 40), (30, 125, 75), (255, 228, 92), (255, 255, 255), (150, 150, 160)
ICE = (120, 180, 230)
# Gantt: day index 0 = 20 Dec 2026 ... 27 = 16 Jan 2027
def di(day, mon): return day - 20 if mon == 12 else 12 + day - 1
ROWS = [  # (group, state, start, end inclusive, colour)
    (1, "पंजाब", di(22, 12), di(31, 12), RED),
    (1, "बिहार", di(25, 12), di(31, 12), RED),
    (1, "MP", di(25, 12), di(4, 1), RED),
    (2, "UP", di(31, 12), di(14, 1), BLUE),
    (2, "राजस्थान", di(31, 12), di(10, 1), BLUE),
    (3, "दिल्ली", di(1, 1), di(15, 1), GREEN),
    (3, "हरियाणा", di(1, 1), di(15, 1), GREEN),
]
GX0, GX1, GY0, RH = 300, 900, 600, 62
def gx(i): return GX0 + (GX1 - GX0) * i / 28
GROUP_TXT = {1: "पंजाब · बिहार · MP", 2: "UP · राजस्थान", 3: "दिल्ली · हरियाणा"}

def base():
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    for y in range(120, H, 58): d.line((0, y, W, y), fill=LINE_C, width=2)
    d.line((70, 0, 70, H), fill=MARGIN, width=3)
    r = random.Random(1210)
    for _ in range(900): x, y = r.randint(0, W), r.randint(0, H); d.point((x, y), fill=(232, 226, 210))
    return im
BASE = base()

def underline(d, t, t0, x0, x1, y, col=RED, w=8, dur=.35):
    if t < t0: return
    k = eout((t - t0) / dur); pts = [(x0 + (x1 - x0) * i / 20, y + math.sin(i * .9) * 4) for i in range(int(20 * k) + 1)]
    if len(pts) > 1: d.line(pts, fill=col, width=w, joint="curve")

def snowflake(d, cx, cy, r, t=0.0, col=ICE, w=6):
    a0 = t * .8
    for j in range(6):
        a = a0 + j * math.pi / 3
        x1, y1 = cx + r * math.cos(a), cy + r * math.sin(a)
        d.line((cx, cy, x1, y1), fill=col, width=w)
        for s in (.55,):
            bx, by = cx + r * s * math.cos(a), cy + r * s * math.sin(a)
            for da in (.6, -.6):
                d.line((bx, by, bx + r * .3 * math.cos(a + da), by + r * .3 * math.sin(a + da)), fill=col, width=max(2, w - 2))

def cal_tile(fr, d, x, y, top, num, col=RED, w=250, h=240):
    d.rounded_rectangle((x + 8, y + 10, x + w + 8, y + h + 10), 22, fill=(210, 204, 190))
    d.rounded_rectangle((x, y, x + w, y + h), 22, fill=WHITE, outline=INK, width=5)
    d.rounded_rectangle((x, y, x + w, y + 70), 22, fill=col); d.rectangle((x, y + 40, x + w, y + 70), fill=col)
    fr.text((x + w / 2, y + 36), top, HB(40), WHITE, anchor="mm")
    fr.text((x + w / 2, y + 156), num, blk(104), INK, anchor="mm")

def suitcase(d, x, y, s=1.0, t=0.0):
    bob = math.sin(t * 6) * 5
    d.rounded_rectangle((x + 70 * s, y - 40 * s + bob, x + 150 * s, y + bob), 14 * s, outline=INK, width=int(10 * s))
    d.rounded_rectangle((x + 8, y + 8 + bob, x + 220 * s + 8, y + 170 * s + 8 + bob), 24 * s, fill=(210, 204, 190))
    d.rounded_rectangle((x, y + bob, x + 220 * s, y + 170 * s + bob), 24 * s, fill=(240, 160, 60), outline=INK, width=int(6 * s))
    for sx in (60, 160): d.line((x + sx * s, y + bob, x + sx * s, y + 170 * s + bob), fill=INK, width=int(6 * s))

def thermo(d, x, y, t):
    d.rounded_rectangle((x, y, x + 60, y + 260), 30, fill=WHITE, outline=INK, width=6)
    d.ellipse((x - 20, y + 220, x + 80, y + 320), fill=ICE, outline=INK, width=6)
    lvl = 180 - 120 * (.5 + .5 * math.sin(t * 2.5))
    d.rounded_rectangle((x + 18, y + 40 + lvl * .6, x + 42, y + 250), 12, fill=ICE)

def tag_strip(fr, d):
    d.rounded_rectangle((90, 288, 470, 348), 14, fill=INK)
    fr.text((112, 290), "काम की खबर", HB(42), HL)

def gantt(fr, d, t, upto, active, t0):
    """persistent state rows: earlier groups stay while the next one draws"""
    # axis labels
    for lab, i in (("22 दिस", di(22, 12)), ("1 जन", di(1, 1)), ("16 जन", di(16, 1))):
        x = gx(i); d.line((x, GY0 - 14, x, GY0 + RH * 7), fill=(200, 196, 184), width=3)
        fr.text((x, GY0 - 40), lab, HS(36), GREY, anchor="mm")
    for r, (g, name, s, e, col) in enumerate(ROWS):
        if g > upto: continue
        y = GY0 + r * RH
        on = g == active
        fr.text((100, y + 2), name, HB(46), INK if on else (90, 88, 100))
        k = 1.0 if not on else eout(min(1, max(0, (t - t0 - .3 - (r - [rr for rr in range(7) if ROWS[rr][0] == g][0]) * .35) / .5)))
        if k <= 0: continue
        x0, x1 = gx(s), gx(s) + (gx(e + 1) - gx(s)) * k
        d.rounded_rectangle((x0 + 4, y + 12, x1 + 4, y + RH - 4), 14, fill=(210, 204, 190))
        d.rounded_rectangle((x0, y + 8, x1, y + RH - 8), 14, fill=col if on else tuple(int(c * .5 + 235 * .5) for c in col), outline=INK, width=3)
        if k > .95 and on:
            n = e - s + 1
            fr.text(((x0 + x1) / 2, y + RH / 2), f"{n} दिन", HB(32), WHITE, anchor="mm")

def hook_vis(fr, d, t, h0, loop=False):
    fx.words_in(fr, t, h0, ["सर्दी", "की", "छुट्टियाँ"], (100, 372), size=84, col=INK, gap=.06, font=HB)
    fx.count_up(fr, t, h0 + .08, 22, (100, 470), size=220, col=RED, dur=.25, font=blk)
    if t > h0 + .25: fr.text((390, 540), "दिसंबर से!", HB(84), INK)
    if t > h0 + .5: underline(d, t, h0 + .5, 390, 790, 660)
    fx.verdict_pill(fr, t, h0 + .6, "कहीं 1 जनवरी से", (100, 710), size=80, bg=BLUE, fg=WHITE, font=HB)
    for j, (x, y, r) in enumerate(((820, 420, 50), (700, 880, 40), (860, 960, 60))):
        if t > h0 + .3 + j * .15: snowflake(d, x, y, r, t + j)
    if t > h0 + .4:
        k = eback(min(1, (t - h0 - .4) / .35))
        suitcase(d, 140, 900 - 40 * (1 - k), .8 * max(.1, k), t)
    if loop:
        fx.verdict_pill(fr, t, h0 + .4, "बस 12 दिन दूर!", (400, 880), size=64, bg=INK, fg=HL, font=HB)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    dur = (L.t1 - L.t0) if L else 1
    tag_strip(fr, d)
    if tag == "hook":
        hook_vis(fr, d, t, 0.0)
    elif tag == "loop":
        hook_vis(fr, d, t, t0, loop=True)
    elif tag == "who":
        k = eback(min(1, (t - t0) / .35))
        if k > .05: cal_tile(fr, d, 110, 400 + (1 - k) * 80, "दिसंबर", "22")
        if t > t0 + .2: cal_tile(fr, d, 400, 400, "जनवरी", "16", col=GREEN)
        if t > t0 + .4: fr.text((690, 470), "?", blk(160), RED)
        if t > t0 + .6:
            fr.text((110, 700), "ट्रिप प्लान से पहले", HB(64), INK); underline(d, t, t0 + .7, 110, 660, 800)
            fx.verdict_pill(fr, t, t0 + .9, "3 ग्रुप, 7 राज्य", (110, 830), size=72, bg=RED, fg=WHITE, font=HB)
            suitcase(d, 660, 820, .8, t)
    elif tag == "save":
        fr.text((100, 380), "आपका राज्य:", HB(80), INK); underline(d, t, t0 + .1, 100, 560, 490)
        for j in range(7):
            y = 540 + j * 70
            d.rounded_rectangle((110, y, 280, y + 46), 14, fill=(225, 222, 210))
            d.rounded_rectangle((320, y + 6, 320 + 200 + int(160 * abs(math.sin(t * 2 + j))), y + 40), 14, fill=(225, 222, 210))
        snowflake(d, 820, 640, 60, t)
    elif tag in ("t1", "t2", "t3"):
        g = int(tag[1])
        d.rounded_rectangle((90, 380, 760, 470), 24, fill=HL, outline=INK, width=5)
        d.ellipse((104, 390, 174, 460), fill=RED); fr.text((139, 425), str(g), blk(48), WHITE, anchor="mm")
        fr.text((190, 390), GROUP_TXT[g], HB(52), INK)
        d.rounded_rectangle((790, 384, 920, 456), 20, fill=INK); fr.text((855, 420), f"{g}/3", blk(46), HL, anchor="mm")
        gantt(fr, d, t, g, g, t0)
    elif tag == "warn":
        thermo(d, 140, 420, t)
        fr.text((300, 400), "ठंड बढ़ी?", HB(84), INK)
        fx.verdict_pill(fr, t, t0 + .3, "छुट्टियाँ बढ़ सकती हैं", (300, 510), size=60, bg=BLUE, fg=WHITE, font=HB)
        for j in range(3): snowflake(d, 330 + j * 200, 700, 34, t + j, w=5)
        if t > t0 + dur * .45:
            fr.text((110, 800), "स्कूल का सर्कुलर", HB(68), RED); underline(d, t, t0 + dur * .5, 110, 640, 900)
            fr.text((110, 910), "ज़रूर देखो", HB(68), INK)
    elif tag == "cta":
        pass  # blinking save chip + send card (R.cta)

def save_chip(fr, t, t0):
    blink = int((t - t0) / .45) % 2 == 0
    bg, fg = (HL, INK) if blink else (INK, HL)
    f = HB(46); txt = "सेव: 22 · 25 · 31 दिसंबर · 1 जनवरी"
    w = fr.d.textlength(txt, font=f) + 110
    fr.d.rounded_rectangle((90, 380, 90 + w, 476), 48, fill=bg, outline=fg, width=4)
    icon(fr.d, "save", 140, 428, 24, fg)
    fr.text((180, 392), txt, f, fg)

R = Reel("Trending_20261210_B", "story", LINES, tone="warm", seed=1210)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 60), bg=(20, 24, 40, 220), font="xb", who_fg=(255, 210, 60),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def scene_all(fr, t, R):
    scene(fr, t, R)
    L = R.active(t)
    if L and L.tag == "cta": save_chip(fr, t, L.t0)

def setup(R):
    s = R.T("save") - .1
    R.nudge = dict(text="सेव कर लो: अपना राज्य देखो", icon="save", at=s, dur=4.5, bg=(255, 210, 60), fg=(20, 20, 20), fontfile=FB)
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="मम्मी को भेजो", body="जो नानी के घर का\nप्लान बना रही हैं",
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
