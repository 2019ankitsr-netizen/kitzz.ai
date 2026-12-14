"""Trending Today · Kaam Ki Khabar (Reel B) · Mon 14 Dec 2026 · "25-26-27 दिसंबर: बैंक 3 दिन बंद!" — Notebook Math (Hindi).
Facts (Free Press Journal "December 2026 Bank Holidays ... Three-Day Christmas Break"; Outlook Money "December 2026 bank holidays:
planning a branch visit? check these dates first"; Business Today 30 Nov 2026):
- Fri 25 Dec Christmas (nationwide) · Sat 26 Dec = 4th Saturday (nationwide) · Sun 27 Dec -> 3-day branch closure
- Thu 24 Dec = last banking day before the break for most of India (Meghalaya/Mizoram/Nagaland: 24 Dec also a holiday)
- Other local holidays: Punjab 14 Dec + 28 Dec, Goa 19 Dec, Meghalaya 18/30 Dec, Mizoram 31 Dec, Nagaland 30 Dec
- UPI, ATMs, mobile/net banking keep working; NEFT/RTGS run 24x7; cheque deposit, loan papers, in-person KYC need a working day.
No bank logos: drawn notebook, calendar grid with pen circles, cheque, ATM-ish box, phone with generic tick.
Usage: python3 episodes/trending_20261214_b_bank_3_din.py OUT_DIR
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
    Line(V, "पच्चीस, छब्बीस, सत्ताईस दिसंबर। बैंक, तीन दिन बंद!", "25-26-27 दिसंबर: बैंक 3 दिन बंद!", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "पापा, बैंक का कोई काम, बाकी है? तो ये देख लो।", "पापा, बैंक का काम बाकी है? ये देख लो", lang="hi", tag="who", sfx="pop"),
    Line(V, "एक। पच्चीस को क्रिसमस। छब्बीस को, चौथा शनिवार। सत्ताईस को, रविवार। पूरे देश में, ब्रांच बंद।",
         "1. 25 क्रिसमस · 26 चौथा शनिवार · 27 रविवार", lang="hi", tag="t1", sfx="pop"),
    Line(V, "सेव कर लो, आखिरी तारीख, आ रही है।", "सेव कर लो, आखिरी तारीख आ रही है", lang="hi", tag="save", sfx="tick"),
    Line(V, "दो। चेक जमा करना, लोन के कागज़, या के वाई सी। चौबीस दिसंबर तक, निपटा लो।",
         "2. चेक, लोन के कागज़, KYC: 24 दिसंबर तक निपटा लो", lang="hi", tag="t2", sfx="pop"),
    Line(V, "तीन। यू पी आई, ए टी एम, और नेट बैंकिंग, छुट्टी में भी, चलते रहेंगे।",
         "3. UPI, ATM, नेट बैंकिंग: छुट्टी में भी चालू", lang="hi", tag="t3", sfx="pop"),
    Line(V, "पंजाब, गोवा, और नॉर्थ ईस्ट में, कुछ और छुट्टियाँ भी हैं। अपनी ब्रांच से, पूछ लो।",
         "पंजाब, गोवा, नॉर्थ-ईस्ट में और छुट्टियाँ · ब्रांच से पूछ लो", lang="hi", tag="warn", sfx="hit"),
    Line(V, "ये रील, पापा को भेजो, जिनका चेक, अभी तक, जेब में पड़ा है!", "पापा को भेजो, जिनका चेक अभी तक जेब में पड़ा है!", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि पच्चीस, छब्बीस, सत्ताईस, बैंक बंद!", "क्योंकि 25, 26, 27… बैंक बंद!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

PAPER, LINE_C, MARGIN = (250, 248, 238), (200, 214, 236), (232, 150, 150)
INK, BLUE, RED, GREEN, HL, WHITE, GREY = (32, 30, 44), (30, 70, 170), (205, 40, 40), (30, 125, 75), (255, 228, 92), (255, 255, 255), (150, 150, 160)
SHADOW = (210, 204, 190)

def base():
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    for y in range(120, H, 58): d.line((0, y, W, y), fill=LINE_C, width=2)
    d.line((70, 0, 70, H), fill=MARGIN, width=3)
    r = random.Random(1214)
    for _ in range(900): x, y = r.randint(0, W), r.randint(0, H); d.point((x, y), fill=(232, 226, 210))
    return im
BASE = base()

def underline(d, t, t0, x0, x1, y, col=RED, w=8, dur=.35):
    if t < t0: return
    k = eout((t - t0) / dur); pts = [(x0 + (x1 - x0) * i / 20, y + math.sin(i * .9) * 4) for i in range(int(20 * k) + 1)]
    if len(pts) > 1: d.line(pts, fill=col, width=w, joint="curve")

def pen_circle(d, t, t0, cx, cy, rx, ry, col=RED, w=7, dur=.4):
    if t < t0: return
    k = eout((t - t0) / dur); n = int(36 * k * 1.1) + 1
    pts = [(cx + rx * math.cos(-1.9 + i * 2 * math.pi / 36) * (1 + .04 * math.sin(i)), cy + ry * math.sin(-1.9 + i * 2 * math.pi / 36)) for i in range(n)]
    if len(pts) > 1: d.line(pts, fill=col, width=w, joint="curve")

def cross(d, t, t0, x, y, s, col=RED, w=8):
    if t < t0: return
    k = eout((t - t0) / .25)
    d.line((x, y, x + s * k, y + s * k), fill=col, width=w)
    if k > .5: d.line((x + s, y, x + s - s * (k - .5) * 2, y + s * (k - .5) * 2), fill=col, width=w)

# December 2026 calendar: Dec 1 = Tuesday. Columns Mon..Sun
DAYS = ["सो", "मं", "बु", "गु", "शु", "श", "र"]
def cal_pos(day):
    idx = day - 1 + 1  # Dec 1 is Tuesday -> col 1
    return idx % 7, idx // 7
CX0, CY0, CW, CHh = 110, 600, 112, 80

def calendar(fr, d, t, t0, mode):
    """mode: 'week' highlights 21-27 row; marks 24 (green), 25-27 (red)"""
    d.rounded_rectangle((CX0 - 18 + 8, CY0 - 90 + 10, CX0 + 7 * CW + 8 + 8, CY0 + 5 * CHh - 30 + 10), 24, fill=SHADOW)
    d.rounded_rectangle((CX0 - 18, CY0 - 90, CX0 + 7 * CW + 8, CY0 + 5 * CHh - 30), 24, fill=WHITE, outline=INK, width=5)
    for c, nm in enumerate(DAYS):
        fr.text((CX0 + c * CW + CW / 2, CY0 - 50), nm, HB(36), RED if c == 6 else GREY, anchor="mm")
    for day in range(1, 32):
        c, r = cal_pos(day); x = CX0 + c * CW + CW / 2; y = CY0 + r * CHh
        if day < 14: col = (190, 188, 196)
        elif day in (25, 26, 27): col = RED
        elif day == 24: col = GREEN
        else: col = INK
        fr.text((x, y), str(day), blk(46), col, anchor="mm")
    if mode >= 1:
        for j, day in enumerate((25, 26, 27)):
            c, r = cal_pos(day); pen_circle(d, t, t0 + .3 + j * .35, CX0 + c * CW + CW / 2, CY0 + r * CHh, 46, 38)
    if mode >= 2:
        c, r = cal_pos(24); pen_circle(d, t, t0 + .2, CX0 + c * CW + CW / 2, CY0 + r * CHh, 48, 40, col=GREEN, w=9)

def cheque(fr, d, x, y, s=1.0, t=0.0):
    bob = math.sin(t * 5) * 4
    d.rounded_rectangle((x + 8, y + 10 + bob, x + 360 * s + 8, y + 160 * s + 10 + bob), 14, fill=SHADOW)
    d.rounded_rectangle((x, y + bob, x + 360 * s, y + 160 * s + bob), 14, fill=(214, 236, 224), outline=INK, width=5)
    fr.text((x + 20 * s, y + 12 * s + bob), "चेक", HB(int(40 * s)), INK)
    for k in range(3): d.line((x + 20 * s, y + (80 + k * 26) * s + bob, x + (220 - k * 40) * s, y + (80 + k * 26) * s + bob), fill=GREY, width=4)
    fr.text((x + 250 * s, y + 70 * s + bob), "₹", blk(int(56 * s)), GREEN)

def phone(fr, d, x, y, t, label, col):
    d.rounded_rectangle((x + 8, y + 10, x + 170 + 8, y + 290 + 10), 26, fill=SHADOW)
    d.rounded_rectangle((x, y, x + 170, y + 290), 26, fill=INK)
    d.rounded_rectangle((x + 14, y + 30, x + 156, y + 250), 12, fill=WHITE)
    k = eback(min(1, max(0, (t % 2.0) / .4)))
    d.ellipse((x + 85 - 44 * k, y + 120 - 44 * k, x + 85 + 44 * k, y + 120 + 44 * k), fill=col)
    if k > .7: d.line([(x + 62, y + 120), (x + 80, y + 140), (x + 110, y + 100)], fill=WHITE, width=9)
    fr.text((x + 85, y + 210), label, HB(36), INK, anchor="mm")

def tag_strip(fr, d):
    d.rounded_rectangle((90, 288, 470, 348), 14, fill=INK)
    fr.text((112, 290), "काम की खबर", HB(42), HL)

def head(fr, d, n, txt):
    d.rounded_rectangle((90, 380, 760, 470), 24, fill=HL, outline=INK, width=5)
    d.ellipse((104, 390, 174, 460), fill=RED); fr.text((139, 425), str(n), blk(48), WHITE, anchor="mm")
    fr.text((190, 390), txt, HB(52), INK)
    d.rounded_rectangle((790, 384, 920, 456), 20, fill=INK); fr.text((855, 420), f"{n}/3", blk(46), HL, anchor="mm")

def done_list(fr, d, upto, y0=980):
    labels = ["25-27 बंद", "24 तक काम", "UPI/ATM चालू"]
    x = 100
    for i in range(upto):
        f = HB(40); w = d.textlength(labels[i], font=f) + 40
        d.rounded_rectangle((x, y0, x + w, y0 + 60), 18, fill=WHITE, outline=INK, width=3)
        fr.text((x + 20, y0 + 6), labels[i], f, INK); x += w + 14

def hook_vis(fr, d, t, h0, loop=False):
    for j, n in enumerate(("25", "26", "27")):
        fx.slam_word(fr, t, h0 + j * .12, n, (120 + j * 280, 380), size=170, col=RED, font=blk)
    if t > h0 + .35: fr.text((100, 600), "दिसंबर", HB(80), INK)
    fx.verdict_pill(fr, t, h0 + .5, "बैंक 3 दिन बंद!", (100, 720), size=96, bg=RED, fg=WHITE, font=HB)
    if t > h0 + .5:
        for j in range(3): cross(d, t, h0 + .55 + j * .1, 140 + j * 280, 410, 130, col=INK, w=7)
    if t > h0 + .7:
        k = eback(min(1, (t - h0 - .7) / .35))
        # drawn bank building with shutter
        x, y = 650, 870; s = max(.1, k)
        d.polygon([(x, y), (x + 150 * s, y - 70 * s), (x + 300 * s, y)], fill=INK)
        d.rectangle((x + 10 * s, y, x + 290 * s, y + 150 * s), fill=WHITE, outline=INK, width=5)
        for i in range(6): d.line((x + 30 * s, y + (20 + i * 22) * s, x + 270 * s, y + (20 + i * 22) * s), fill=GREY, width=5)
        fr.text((x + 150 * s, y + 75 * s), "बंद", HB(int(56 * s)), RED, anchor="mm")
    if loop:
        fx.verdict_pill(fr, t, h0 + .4, "24 तक काम निपटा लो", (100, 870), size=50, bg=INK, fg=HL, font=HB)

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
        fr.text((100, 390), "पापा,", HB(90), INK)
        fr.text((100, 500), "बैंक का काम", HB(80), INK); underline(d, t, t0 + .3, 100, 560, 600)
        fx.verdict_pill(fr, t, t0 + .6, "बाकी है?", (100, 640), size=90, bg=BLUE, fg=WHITE, font=HB)
        k = eback(min(1, max(0, (t - t0 - .3) / .35)))
        if k > .05: cheque(fr, d, 520, 820, .95 * k, t)
    elif tag == "t1":
        head(fr, d, 1, "25 · 26 · 27 पूरे देश में")
        calendar(fr, d, t, t0, 1)
        if t > t0 + 1.4:
            fx.verdict_pill(fr, t, t0 + 1.4, "क्रिसमस + चौथा शनिवार + रविवार", (100, 985), size=42, bg=RED, fg=WHITE, font=HB)
    elif tag == "save":
        calendar(fr, d, t, t0 - 5, 1)
        fx.verdict_pill(fr, t, t0 + .1, "आखिरी तारीख?", (100, 380), size=80, bg=INK, fg=HL, font=HB)
    elif tag == "t2":
        head(fr, d, 2, "24 दिसंबर तक")
        calendar(fr, d, t, t0 - 5, 2)
        items = ["चेक जमा", "लोन के कागज़", "KYC"]
        for j, it in enumerate(items):
            if t < t0 + .6 + j * .45: continue
            k = eback(min(1, (t - t0 - .6 - j * .45) / .3)); x = 100 + j * 270
            f = HB(44); w = d.textlength(it, font=f) + 70
            d.rounded_rectangle((x, 980 + (1 - k) * 30, x + w, 1040 + (1 - k) * 30), 20, fill=GREEN)
            d.line([(x + 14, 1010), (x + 26, 1025), (x + 46, 993)], fill=WHITE, width=6)
            fr.text((x + 56, 984 + (1 - k) * 30), it, f, WHITE)
    elif tag == "t3":
        head(fr, d, 3, "छुट्टी में भी चालू")
        for j, (lab, col) in enumerate((("UPI", GREEN), ("ATM", BLUE), ("नेट बैंकिंग", RED))):
            if t < t0 + .3 + j * .4: continue
            x = 110 + j * 270
            phone(fr, d, x, 540, t - t0 - j * .4, lab if j < 2 else "नेट", col)
        if t > t0 + 1.6:
            fr.text((110, 880), "NEFT / RTGS भी 24x7", HB(60), INK); underline(d, t, t0 + 1.7, 110, 700, 960, col=GREEN)
    elif tag == "warn":
        fr.text((100, 390), "और छुट्टियाँ:", HB(84), INK); underline(d, t, t0 + .1, 100, 600, 500)
        rows = [("पंजाब", "14 · 28 दिसंबर"), ("गोवा", "19 दिसंबर"), ("नॉर्थ-ईस्ट", "24 · 30 · 31")]
        for j, (a, b) in enumerate(rows):
            if t < t0 + .3 + j * .35: continue
            y = 540 + j * 110
            fr.text((110, y), a, HB(60), RED); fr.text((440, y), b, HB(60), INK)
        if t > t0 + dur * .55:
            fx.verdict_pill(fr, t, t0 + dur * .55, "अपनी ब्रांच से पूछ लो", (100, 900), size=64, bg=BLUE, fg=WHITE, font=HB)
    elif tag == "cta":
        calendar(fr, d, t, t0 - 5, 2)

def save_chip(fr, t, t0):
    blink = int((t - t0) / .45) % 2 == 0
    bg, fg = (HL, INK) if blink else (INK, HL)
    f = HB(46); txt = "सेव: 24 = आखिरी दिन · 25-27 बंद"
    w = fr.d.textlength(txt, font=f) + 110
    fr.d.rounded_rectangle((90, 380, 90 + w, 476), 48, fill=bg, outline=fg, width=4)
    icon(fr.d, "save", 140, 428, 24, fg)
    fr.text((180, 392), txt, f, fg)

R = Reel("Trending_20261214_B", "story", LINES, tone="warm", seed=1214)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 60), bg=(20, 24, 40, 220), font="xb", who_fg=(255, 210, 60),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def scene_all(fr, t, R):
    L = R.active(t)
    if L and L.tag == "cta":
        fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d; tag_strip(fr, d)
        save_chip(fr, t, L.t0)
    else:
        scene(fr, t, R)

def setup(R):
    s = R.T("save") - .1
    R.nudge = dict(text="सेव कर लो: आखिरी तारीख आ रही है", icon="save", at=s, dur=4.5, bg=(255, 210, 60), fg=(20, 20, 20), fontfile=FB)
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="पापा को भेजो", body="जिनका चेक अभी तक\nजेब में पड़ा है!",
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
