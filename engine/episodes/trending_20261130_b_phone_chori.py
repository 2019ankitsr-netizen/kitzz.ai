"""Trending Today · Kaam Ki Khabar (Reel B) · Mon 30 Nov 2026 · "फ़ोन चोरी? 14 लाख को वापस मिला!" — Notebook Math (Hindi).
Sanchar Saathi (DoT): 14 lakh+ lost phones recovered and returned (Mann Ki Baat, 29 Nov 2026, via IANS 29 Nov);
Rs 5,000 cr+ fraud prevented; a blocked phone can't be used even with a new SIM (IANS). Blocking steps (Digit, Mar 2026):
police complaint/FIR number, duplicate SIM of the lost number (OTP), ID proof + purchase bill, sancharsaathi.gov.in ->
"Block lost/stolen mobile" -> Request ID; unblock with the same Request ID. *#06# shows the IMEI on any phone.
Fraud calls/messages can be reported on the same portal (Wikipedia / IANS).
No real app UI or government logos: drawn phone, generic shield, SIM card, generic browser bar.
Usage: python3 episodes/trending_20261130_b_phone_chori.py OUT_DIR
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H
import fx

V = os.environ.get("KITZZ_VOICE_B", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_B", "1.2"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"; FSB = "/home/claude/gfonts/ofl/hind/Hind-SemiBold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def HS(s): return ImageFont.truetype(FSB, s)
def blk(s): return F("black", s)

LINES = [
    Line(V, "फ़ोन चोरी? चौदह लाख लोगों को, वापस मिल गया!", "फ़ोन चोरी? 14 लाख को वापस मिला!", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "संचार साथी पोर्टल से, चौदह लाख से ज़्यादा खोए फ़ोन, लौट चुके हैं।",
         "Sanchar Saathi: 14 लाख+ फ़ोन लौटे", lang="hi", tag="what", sfx="pop"),
    Line(V, "फ़ोन ब्लॉक हो गया, तो नई सिम डालकर भी, कोई चला नहीं पाएगा।", "ब्लॉक = नई SIM से भी नहीं चलेगा", lang="hi", tag="block", sfx="tick"),
    Line(V, "फ़ोन खोते ही, तीन काम। पहला, पुलिस शिकायत, उसका नंबर संभालो।", "1. पुलिस शिकायत + उसका नंबर", lang="hi", tag="s1", sfx="pop"),
    Line(V, "दूसरा, उसी नंबर की, डुप्लिकेट सिम ले लो। ओ टी पी, उसी पर आएगा।", "2. उसी नंबर की डुप्लिकेट SIM (OTP)", lang="hi", tag="s2", sfx="tick"),
    Line(V, "तीसरा, संचार साथी डॉट जी ओ वी डॉट इन पर, ब्लॉक लॉस्ट मोबाइल चुनो।", "3. sancharsaathi.gov.in पर Block", lang="hi", tag="s3", sfx="whoosh"),
    Line(V, "फ़ोन का बिल, और आई डी पास रखो। फ़ॉर्म भरते ही, रिक्वेस्ट आई डी मिलेगी।", "बिल + ID पास रखो, Request ID लो", lang="hi", tag="docs", sfx="tick"),
    Line(V, "फ़ोन मिल गया? उसी रिक्वेस्ट आई डी से, अनब्लॉक भी हो जाता है।", "फ़ोन मिला? Request ID से Unblock", lang="hi", tag="found", sfx="chime"),
    Line(V, "टिप। आज ही, स्टार हैश ज़ीरो सिक्स हैश डायल करो, और आई एम ई आई, डायरी में लिख लो।",
         "आज ही: *#06# दबाकर IMEI लिख लो", lang="hi", tag="imei", sfx="pop"),
    Line(V, "ये मम्मी को भेजो, जिनका फ़ोन, हर बार ऑटो में छूट जाता है।", "मम्मी को भेजो, जिनका फ़ोन छूट जाता है", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि फ़ोन चोरी हो, तो वापस भी मिल सकता है।", "फ़ोन चोरी? वापस मिल सकता है!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES:
    _L.speed = SP
    if _L.gap == .35: _L.gap = .25

PAPER, LINE_C, MARGIN = (251, 247, 234), (196, 216, 234), (232, 150, 150)
INK, BLUE, RED, GREEN, HL, WHITE = (32, 30, 44), (30, 70, 170), (205, 40, 40), (30, 125, 75), (255, 228, 92), (255, 255, 255)

def base():
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    for y in range(120, H, 58): d.line((0, y, W, y), fill=LINE_C, width=2)
    d.line((70, 0, 70, H), fill=MARGIN, width=3)
    r = random.Random(30)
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

def phone(d, x, y, w=300, h=560, lock=0.0, screen=WHITE):
    d.rounded_rectangle((x + 10, y + 12, x + w + 10, y + h + 12), 44, fill=(210, 204, 190))
    d.rounded_rectangle((x, y, x + w, y + h), 44, fill=screen, outline=INK, width=7)
    d.rounded_rectangle((x + w / 2 - 45, y + 20, x + w / 2 + 45, y + 34), 7, fill=INK)
    if lock > 0:
        cx, cy = x + w / 2, y + h / 2 + 20; s = 1.0 * lock
        d.arc((cx - 55 * s, cy - 120 * s, cx + 55 * s, cy - 10 * s), 180, 360, fill=RED, width=int(16 * s) + 1)
        d.rounded_rectangle((cx - 85 * s, cy - 65 * s, cx + 85 * s, cy + 75 * s), 18, fill=RED, outline=INK, width=5)
        d.ellipse((cx - 14 * s, cy - 10 * s, cx + 14 * s, cy + 18 * s), fill=WHITE)

def sim(d, x, y, s=1.0, col=HL):
    pts = [(x, y), (x + 150 * s, y), (x + 200 * s, y + 50 * s), (x + 200 * s, y + 260 * s), (x, y + 260 * s)]
    d.polygon([(a + 8, b + 10) for a, b in pts], fill=(210, 204, 190))
    d.polygon(pts, fill=col, outline=INK, width=6)
    d.rounded_rectangle((x + 40 * s, y + 90 * s, x + 160 * s, y + 200 * s), 12, fill=(215, 175, 60), outline=INK, width=4)
    for i in range(1, 3): d.line((x + 40 * s, y + (90 + i * 37) * s, x + 160 * s, y + (90 + i * 37) * s), fill=INK, width=3)

def shield(d, cx, cy, s=1.0, col=BLUE):
    pts = [(cx, cy - 140 * s), (cx + 120 * s, cy - 95 * s), (cx + 110 * s, cy + 40 * s), (cx, cy + 150 * s), (cx - 110 * s, cy + 40 * s), (cx - 120 * s, cy - 95 * s)]
    d.polygon([(a + 8, b + 10) for a, b in pts], fill=(210, 204, 190))
    d.polygon(pts, fill=col, outline=INK, width=7)
    d.regular_polygon((cx, cy, 50 * s), 5, rotation=0, fill=HL, outline=INK)

def tag_strip(fr, d):
    d.rounded_rectangle((90, 288, 470, 348), 14, fill=INK)
    fr.text((112, 290), "काम की खबर", HB(42), HL)

def step_head(fr, d, n, text, t, t0):
    d.ellipse((100, 380, 200, 480), fill=RED, outline=INK, width=5)
    fr.text((150, 430), str(n), blk(64), WHITE, anchor="mm")
    fr.text((230, 380), text, HB(76), INK); underline(d, t, t0 + .1, 230, 230 + fr.d.textlength(text, font=HB(76)), 480)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    dur = (L.t1 - L.t0) if L else 1
    tag_strip(fr, d)
    if tag in ("hook", "loop", "cta"):
        h0 = 0.0 if tag == "hook" else (t0 if tag == "loop" else -5)
        fx.words_in(fr, t, h0, ["फ़ोन", "चोरी?"], (100, 380), size=100, col=INK, gap=.08, font=HB)
        fx.count_up(fr, t, h0 + .05, 14, (100, 520), size=260, col=RED, dur=.3, font=blk)
        fr.text((470, 575), "लाख", HB(150), RED) if t > h0 + .2 else None
        fx.verdict_pill(fr, t, h0 + .5, "वापस मिले!", (100, 840), size=88, bg=INK, fg=HL, font=HB)
    elif tag == "what":
        fr.text((100, 380), "संचार साथी", HB(110), BLUE); underline(d, t, t0 + .2, 100, 650, 520)
        if t > t0 + .6: fr.text((100, 545), "Sanchar Saathi (DoT)", blk(52), INK)
        if t > t0 + 1.2:
            fx.count_up(fr, t, t0 + 1.2, 14, (100, 650), size=170, col=RED, dur=.4, fmt="{} लाख+", font=HB)
        if t > t0 + 2.2: fr.text((110, 880), "खोए फ़ोन मालिकों को लौटे", HS(58), GREEN); tick(d, t, t0 + 2.4, 830, 920)
    elif tag == "block":
        k = eout((t - t0) / .5)
        phone(d, 120, 400, 300, 560, lock=eback((t - t0 - .4) / .35))
        sim(d, 560, 470, .9)
        fr.text((540, 740), "+ नई SIM", HB(64), INK) if t > t0 + .9 else None
        if t > t0 + 1.5:
            kk = eout((t - t0 - 1.5) / .3)
            d.line((540, 470, 540 + 260 * kk, 470 + 240 * kk), fill=RED, width=14)
            d.line((800, 470, 800 - 260 * kk, 470 + 240 * kk), fill=RED, width=14)
        if t > t0 + 2.0: fx.verdict_pill(fr, t, t0 + 2.0, "नहीं चलेगा!", (520, 840), size=64, bg=RED, fg=WHITE, font=HB)
    elif tag == "s1":
        fr.text((100, 380), "फ़ोन खोते ही:", HB(84), INK)
        fx.verdict_pill(fr, t, t0 + .3, "3 काम", (620, 380), size=72, bg=RED, fg=WHITE, font=HB)
        if t > t0 + dur * .35:
            shield(d, 280, 750, eback((t - t0 - dur * .35) / .35))
            fr.text((470, 640), "1. पुलिस", HB(80), INK); fr.text((470, 740), "शिकायत", HB(80), INK)
        if t > t0 + dur * .7:
            d.rounded_rectangle((460, 860, 890, 960), 20, fill=HL, outline=INK, width=5); fr.text((480, 868), "नंबर संभालो", HB(60), INK)
    elif tag == "s2":
        step_head(fr, d, 2, "डुप्लिकेट SIM", t, t0)
        sim(d, 130, 540, 1.1)
        if t > t0 + .7: fr.text((420, 560), "उसी नंबर की", HB(66), BLUE)
        if t > t0 + 1.5:
            d.rounded_rectangle((420, 700, 860, 830), 24, fill=WHITE, outline=INK, width=6)
            fr.text((640, 765), "OTP", blk(80), GREEN, anchor="mm"); tick(d, t, t0 + 1.8, 760, 775)
            fr.text((420, 860), "इसी पर आएगा", HS(56), INK)
    elif tag == "s3":
        step_head(fr, d, 3, "पोर्टल पर", t, t0)
        k = eout((t - t0 - .2) / .4)
        d.rounded_rectangle((100, 540, 100 + 800 * k, 640), 50, fill=WHITE, outline=INK, width=6)
        if k > .9: fr.text((140, 560), "sancharsaathi.gov.in", blk(54), BLUE)
        if t > t0 + dur * .5:
            kk = eback((t - t0 - dur * .5) / .3)
            d.rounded_rectangle((100, 700, 100 + 640 * kk, 830), 26, fill=RED, outline=INK, width=6)
            if kk > .9: fr.text((130, 720), "Block Lost Mobile", blk(56), WHITE)
        if t > t0 + dur * .75: tick(d, t, t0 + dur * .75, 770, 765)
    elif tag == "docs":
        fr.text((100, 380), "पास रखो", HB(96), INK); underline(d, t, t0, 100, 470, 505)
        items = [("फ़ोन का बिल", 0.3), ("आई डी (आधार)", 0.9)]
        for i, (s, at) in enumerate(items):
            if t < t0 + at: continue
            y = 540 + i * 120
            d.rectangle((110, y + 10, 160, y + 60), outline=INK, width=5); tick(d, t, t0 + at + .1, 115, y + 30)
            fr.text((190, y), s, HB(70), INK)
        if t > t0 + dur * .55:
            d.rounded_rectangle((100, 820, 880, 980), 26, fill=HL, outline=INK, width=6)
            fr.text((130, 830), "मिलेगा:", HB(52), INK); fr.text((130, 892), "Request ID", blk(64), RED)
            circle(d, t, t0 + dur * .6, (110, 875, 560, 975))
    elif tag == "found":
        fr.text((100, 380), "फ़ोन मिल गया?", HB(96), INK)
        lk = 1 - eout((t - t0 - 1.0) / .5)
        phone(d, 120, 520, 280, 500, lock=max(0, lk), screen=(220, 240, 225) if lk <= 0 else WHITE)
        if t > t0 + .6:
            d.rounded_rectangle((460, 560, 900, 680), 24, fill=WHITE, outline=INK, width=6); fr.text((490, 575), "Request ID", blk(56), RED)
        if t > t0 + 1.4: fx.verdict_pill(fr, t, t0 + 1.4, "Unblock", (460, 740), size=80, bg=GREEN, fg=WHITE)
    elif tag == "imei":
        fr.text((100, 380), "टिप: आज ही", HB(90), RED); underline(d, t, t0 + .1, 100, 560, 500)
        # drawn keypad
        keys = "123456789*0#"
        for i, ch in enumerate(keys):
            r_, c_ = divmod(i, 3); x = 120 + c_ * 120; y = 540 + r_ * 105
            hit = ch in "*#06" and t > t0 + .8 + "*#06#".find(ch) * .15
            d.rounded_rectangle((x, y, x + 100, y + 88), 20, fill=HL if hit else WHITE, outline=INK, width=4)
            fr.text((x + 50, y + 44), ch, blk(48), INK, anchor="mm")
        if t > t0 + 1.2:
            d.rounded_rectangle((510, 560, 900, 680), 24, fill=INK); fr.text((705, 620), "*#06#", blk(76), HL, anchor="mm")
        if t > t0 + dur * .55:
            fr.text((510, 720), "IMEI", blk(90), BLUE); fr.text((510, 830), "डायरी में लिखो", HS(50), INK)
    elif tag == "fraud":
        fr.text((100, 380), "फ़र्ज़ी कॉल?", HB(100), INK)
        k = eback((t - t0 - .3) / .35)
        d.rounded_rectangle((110, 560, 110 + 560 * k, 700), 30, fill=WHITE, outline=RED, width=7)
        if k > .9: fr.text((140, 580), "+91 ••••• •••••", blk(52), RED)
        if t > t0 + 1.0:
            d.line((120, 560, 660, 700), fill=RED, width=10)
        if t > t0 + 1.6:
            d.rounded_rectangle((110, 760, 880, 880), 26, fill=HL, outline=INK, width=6); fr.text((140, 772), "यहीं शिकायत करो", HB(66), INK)
            tick(d, t, t0 + 1.9, 800, 820)

R = Reel("Trending_20261130_B", "cctv", LINES, tone="warm", seed=30)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 60), bg=(20, 24, 40, 220), font="xb", who_fg=(255, 210, 60),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.line("s2").t0 + .3
    R.nudge = dict(text="सेव करो: 3 स्टेप", icon="save", at=s, dur=4.5, bg=(255, 210, 60), fg=(20, 20, 20), fontfile=FB)
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="मम्मी को भेजो", body="जिनका फ़ोन हर बार\nऑटो में छूट जाता है",
                 acc=(205, 40, 40), fontfile=FB)
    return s

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    R.build_audio(f"{out}/cache"); s = setup(R)
    print("duration", round(R.dur, 2), "save at", round(s, 2), f"({s / R.dur:.0%})")
    if os.environ.get("AUDIO_ONLY"): sys.exit()
    st = [0.3, 0.8, 1.4] + [R.T(L.tag) + .9 for L in LINES] + [R.dur - .5]
    print(R.render(scene, out, stills=sorted(set(round(x, 2) for x in st))))
    print("violations", R.violations[:20])
