"""Trending Today · Fan Buzz (Reel A) · Mon 30 Nov 2026 · "WTC ka SIX KING? Stokes NAHI!" — Pop Comic (Hinglish).
Rishabh Pant hit his 89th World Test Championship six (off Jacob Duffy, over long-on) on Sat 28 Nov 2026, day 2 of the
NZ v India 2nd Test, Hagley Oval, Christchurch, passing Ben Stokes (88 in 64 Tests). Pant: 89 in 44 WTC Tests. Next: Rohit 56,
Gill 48, Jaiswal 45 (Deccan Herald/PTI 28 Nov 15:42 IST; DD News/ANI 28 Nov). Pant made 23 off 39 in that innings.
Our maths: 89/44 = ~2.0 sixes per Test; 88/64 = 1.375; top 5 = 4 Indians.
No faces/logos: original comic bursts, bars, ball/six motifs, names as text only.
Usage: python3 episodes/trending_20261130_pant_six_king.py OUT_DIR
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw
from reel import Reel, Line, F, ease, eout, eback, W, H
import fx

V = os.environ.get("KITZZ_VOICE_A", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_A", "1.2"))

LINES = [
    Line(V, "डब्ल्यू टी सी में, सबसे ज़्यादा छक्के किसने मारे? बेन स्टोक्स ने नहीं!",
         "WTC ka SIX KING? Stokes NAHI!", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "ऋषभ पंत! क्राइस्टचर्च टेस्ट में, न्यूज़ीलैंड के ख़िलाफ़।", "Rishabh Pant! Christchurch Test vs NZ", lang="hi", tag="who", sfx="pop"),
    Line(V, "जेकब डफ़ी की गेंद, लॉन्ग ऑन के ऊपर, और ये था, नवासीवाँ छक्का।", "Duffy ki ball… long-on… 89th SIX!", lang="hi", tag="six", sfx="hit"),
    Line(V, "स्टोक्स के अठासी, पंत के नवासी। रिकॉर्ड टूट गया।", "Stokes 88 · Pant 89 · record TOOTA", lang="hi", tag="bars", sfx="whoosh"),
    Line(V, "क्रिकेट वाले दोस्त को भेजो, असली ट्विस्ट अभी बाकी है।", "Cricket dost ko bhejo, twist baaki hai", lang="hi", tag="nudge", sfx="pop"),
    Line(V, "स्टोक्स ने, चौंसठ टेस्ट लिए। पंत ने, सिर्फ़ चवालीस।", "Stokes: 64 Test · Pant: sirf 44!", lang="hi", tag="tests", sfx="hit"),
    Line(V, "यानी पंत, हर टेस्ट में, लगभग दो छक्के। स्टोक्स, डेढ़ से भी कम।", "Pant ~2 six/Test · Stokes < 1.5", lang="hi", tag="math", sfx="tick"),
    Line(V, "लिस्ट में आगे, रोहित छप्पन, गिल अड़तालीस, जायसवाल पैंतालीस।", "Rohit 56 · Gill 48 · Jaiswal 45", lang="hi", tag="list", sfx="tick"),
    Line(V, "यानी टॉप फ़ाइव में, चार इंडियन!", "Top 5 mein 4 INDIAN!", lang="hi", tag="india", sfx="hit"),
    Line(V, "और मज़े की बात? जिस पारी में रिकॉर्ड बना, उसमें पंत ने बनाए, सिर्फ़ तेईस रन।", "Record wali innings? Sirf 23 run!", lang="hi", tag="twist", sfx="whoosh"),
    Line(V, "उस दोस्त को भेजो, जो कहता है, टेस्ट क्रिकेट बोरिंग है।", "Bhejo us dost ko: 'Test boring hai'", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "तो बताओ, डब्ल्यू टी सी का सिक्स किंग, कौन?", "To batao… WTC ka SIX KING kaun?", lang="hi", tag="loop", gap=.05),
]
for _L in LINES:
    _L.speed = SP
    if _L.gap == .35: _L.gap = .25

YEL, RED, CYAN, INK, WHITE = (255, 214, 0), (230, 40, 50), (40, 190, 230), (18, 18, 24), (255, 255, 255)
PINK, GREEN, GREY, ORANGE = (255, 120, 160), (40, 170, 90), (175, 175, 182), (255, 140, 30)

def base():
    im = Image.new("RGB", (W, H), (255, 170, 110)); d = ImageDraw.Draw(im)
    for y in range(0, H, 34):            # halftone dots (orange page: new vs 24 Nov yellow / 26 Nov sky-blue / 28 Nov mint)
        for x in range((y // 34) % 2 * 17, W, 34):
            r = 3 + 3 * (y / H); d.ellipse((x - r, y - r, x + r, y + r), fill=(240, 140, 80))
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

def panel(d, box, col=WHITE, k=1.0):
    x0, y0, x1, y1 = box; x1 = x0 + (x1 - x0) * max(.01, k)
    d.rectangle((x0 + 10, y0 + 12, x1 + 10, y1 + 12), fill=INK)
    d.rectangle((x0, y0, x1, y1), fill=col, outline=INK, width=7)

def title(fr, d, text, col=INK, y=372, size=78, bg=WHITE):
    f = F("black", size); w = fr.d.textlength(text, font=f)
    panel(d, (90, y, 90 + w + 50, y + size + 34), bg)
    fr.text((115, y + 10), text, f, col)

def ball(d, x, y, r=14, col=RED):
    d.ellipse((x - r, y - r, x + r, y + r), fill=col, outline=INK, width=4)
    d.arc((x - r * .6, y - r, x + r * .6, y + r), 250, 290, fill=WHITE, width=2)

def ball_grid(fr, d, t, t0, n, per=.03, hi=(), y0=560, cols=10, col=WHITE, x0=140):
    for i in range(n):
        if t < t0 + i * per: break
        r_, c_ = divmod(i, cols); x = x0 + c_ * 74; y = y0 + r_ * 74
        ball(d, x, y, 24, RED if i in hi else col)

def bat(d, x, y, k=1.0, ang=0.0):
    ca, sa = math.cos(ang), math.sin(ang)
    def R(px, py): return (x + px * ca - py * sa, y + px * sa + py * ca)
    blade = [R(0, -30), R(220, -36), R(230, 0), R(220, 36), R(0, 30)]
    d.polygon([(a + 8, b + 10) for a, b in blade], fill=INK)
    d.polygon(blade, fill=(235, 195, 125), outline=INK, width=6)
    d.line([R(-120, 0), R(0, 0)], fill=INK, width=26); d.line([R(-115, 0), R(-5, 0)], fill=RED, width=14)

def ladder(fr, d, t, t0, hi=11, x=110, y0=500, k_all=None):
    """batting order 1..11 as stacked chips; No. 11 highlighted."""
    for n in range(1, 12):
        tt = t0 + (n - 1) * .04
        if t < tt: break
        y = y0 + (n - 1) * 46; c = YEL if n == hi else WHITE
        d.rectangle((x, y, x + 120, y + 40), fill=c, outline=INK, width=4)
        fr.text((x + 60, y + 20), str(n), F("black", 30), INK, anchor="mm")

def six_ball(d, t, t0, x0, y0, x1, y1, h=260, dur=.8):
    """ball flying over long-on in an arc with a dashed trail."""
    if t < t0: return
    k = min(1, (t - t0) / dur)
    pts = []
    for i in range(int(30 * k) + 1):
        u = i / 30; pts.append((x0 + (x1 - x0) * u, y0 + (y1 - y0) * u - h * 4 * u * (1 - u)))
    for i in range(0, len(pts) - 1, 2): d.line((pts[i], pts[i + 1]), fill=INK, width=6)
    ball(d, pts[-1][0], pts[-1][1], 26)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    dur = (L.t1 - L.t0) if L else 1
    if tag in ("hook", "loop"):
        h0 = 0.0 if tag == "hook" else t0
        fx.words_in(fr, t, h0, ["WTC", "KA"], (110, 380), size=72, col=INK, gap=.08, font=lambda s: F("black", s))
        burst(d, 500, 690, 230, YEL, eback((t - h0) / .3), rot=t * .3)
        if t > h0 + .05:
            k = eback((t - h0 - .05) / .25)
            fr.text((500, 650), "SIX", F("black", int(140 * max(.3, k))), RED, anchor="mm")
            fr.text((500, 770), "KING?", F("black", int(110 * max(.3, k))), INK, anchor="mm")
        if t > h0 + .3:
            panel(d, (100, 940, 100 + 640 * min(1, eout((t - h0 - .3) / .2)), 1030), WHITE, 1)
            if t > h0 + .4: fr.text((130, 948), "Stokes?", F("black", 66), INK)
            if t > h0 + .5: fx.strike(d, t, h0 + .5, (120, 986), (450, 986))
        fx.verdict_pill(fr, t, h0 + .65, "NAHI!", (520, 940), size=66, bg=RED, fg=WHITE)
    elif tag == "who":
        title(fr, d, "RISHABH PANT", INK, size=72)
        k = eback((t - t0) / .35)
        panel(d, (100, 520, 900, 690), YEL, min(1, k)); fr.text((140, 545), "Christchurch", F("black", 92), INK)
        if t > t0 + .9:
            panel(d, (100, 750, 700, 870), WHITE); fr.text((130, 770), "2nd Test vs NZ", F("black", 64), INK)
        if t > t0 + 1.6:
            panel(d, (100, 930, 600, 1020), CYAN); fr.text((125, 942), "28 Nov · Day 2", F("xb", 52), INK)
    elif tag == "six":
        title(fr, d, "LONG-ON KE UPAR…", INK, size=62)
        # drawn ground arc + rope
        d.arc((80, 560, 1000, 1400), 200, 340, fill=WHITE, width=12)
        bat(d, 260, 960, ang=-.6)
        six_ball(d, t, t0 + .2, 330, 900, 800, 760, h=220, dur=min(1.0, dur * .5))
        if t > t0 + dur * .55:
            burst(d, 700, 700, 170, RED, eback((t - t0 - dur * .55) / .3), n=12)
            fr.text((700, 700), "89", F("black", 140), WHITE, anchor="mm")
            fx.verdict_pill(fr, t, t0 + dur * .65, "89th SIX!", (100, 950), size=66, bg=INK, fg=YEL)
    elif tag == "bars":
        title(fr, d, "WTC: SABSE ZYADA SIX", INK, size=60)
        k1 = eout((t - t0 - .2) / .6); k2 = eout((t - t0 - dur * .4) / .6)
        full = 780
        panel(d, (100, 560, 100 + full * 88 / 89 * k1, 690), GREY, 1)
        if k1 > .6: fr.text((120, 585), "88  Stokes", F("black", 62), INK)
        if k2 > 0:
            panel(d, (100, 750, 100 + full * k2, 880), RED, 1)
            if k2 > .6: fr.text((120, 775), "89  Pant", F("black", 66), WHITE)
        if t > t0 + dur * .75:
            fx.verdict_pill(fr, t, t0 + dur * .75, "RECORD TOOTA!", (100, 940), size=64, bg=INK, fg=YEL)
    elif tag == "nudge":
        title(fr, d, "TWIST BAAKI HAI", INK)
        burst(d, 480, 760, 240, PINK, 1, rot=t * .4)
        fr.text((480, 760), "???", F("black", 150), WHITE, anchor="mm")
    elif tag == "tests":
        title(fr, d, "KITNE TEST MEIN?", INK, size=66)
        k1 = eback((t - t0 - .2) / .35); k2 = eback((t - t0 - dur * .5) / .35)
        if k1 > 0:
            panel(d, (100, 540, 470, 900), WHITE, 1)
            fr.text((285, 600), "Stokes", F("black", 54), INK, anchor="mm")
            fr.text((285, 760), "64", F("black", int(170 * max(.3, min(1, k1)))), GREY, anchor="mm")
        if k2 > 0:
            panel(d, (530, 540, 900, 900), YEL, 1)
            fr.text((715, 600), "Pant", F("black", 54), INK, anchor="mm")
            fr.text((715, 760), "44", F("black", int(170 * max(.3, min(1, k2)))), RED, anchor="mm")
        if t > t0 + dur * .7:
            fx.verdict_pill(fr, t, t0 + dur * .7, "20 TEST KAM!", (100, 940), size=64, bg=RED, fg=WHITE)
    elif tag == "math":
        title(fr, d, "HISAAB", INK)
        panel(d, (100, 520, 900, 680), WHITE); fr.text((130, 540), "89 ÷ 44 ≈ 2", F("black", 100), RED)
        if t > t0 + dur * .45:
            panel(d, (100, 730, 900, 890), WHITE); fr.text((130, 750), "88 ÷ 64 ≈ 1.4", F("black", 96), GREY)
        if t > t0 + dur * .7:
            fx.verdict_pill(fr, t, t0 + dur * .7, "HAR TEST: ~2 SIX", (100, 930), size=62, bg=INK, fg=YEL)
    elif tag in ("list", "india"):
        title(fr, d, "WTC TOP 5 · SIXES", INK, size=62)
        rows = [("Pant", 89, RED, "IND"), ("Stokes", 88, GREY, "ENG"), ("Rohit", 56, CYAN, "IND"), ("Gill", 48, CYAN, "IND"), ("Jaiswal", 45, CYAN, "IND")]
        for i, (nm, v, col, c) in enumerate(rows):
            at = 0 if (tag == "india" or i < 2) else dur * (.2 + .22 * (i - 2))
            if tag == "list" and t < t0 + at: continue
            k = 1 if tag == "india" else eout((t - t0 - at) / .4)
            y = 490 + i * 88
            panel(d, (100, y, 100 + max(340, 560 * v / 89) * k, y + 76), col, 1)
            if k > .5: fr.text((120, y + 10), f"{v}  {nm}", F("black", 50), INK if col != RED else WHITE)
            if tag == "india" and c == "IND":
                d.rounded_rectangle((690, y + 8, 830, y + 72), 16, fill=YEL, outline=INK, width=4); fr.text((760, y + 40), "IND", F("black", 40), INK, anchor="mm")
        if tag == "india":
            fx.verdict_pill(fr, t, t0 + .2, "4 INDIAN!", (100, 935), size=60, bg=RED, fg=WHITE)
    elif tag == "twist":
        title(fr, d, "MAZE KI BAAT?", RED, size=80)
        burst(d, 480, 720, 250, WHITE, eback((t - t0) / .3), n=12)
        fr.text((480, 690), "23", F("black", 160), RED, anchor="mm"); fr.text((480, 800), "run (39 ball)", F("black", 52), INK, anchor="mm")
        if t > t0 + dur * .5:
            panel(d, (100, 950, 700, 1030), YEL); fr.text((120, 958), "Record phir bhi PAKKA", F("black", 48), INK)
    elif tag == "cta":
        pass   # CTA card (reel.py) owns this scene
    d.rectangle((90, 288, 480, 346), fill=INK); fr.text((108, 292), "TRENDING TODAY", F("xb", 38), YEL)

R = Reel("Trending_20261130", "swiss", LINES, tone="bright", seed=44, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 214, 0), bg=(18, 18, 24, 225), font="xb", who_fg=(255, 214, 0))

def setup(R):
    s = R.T("nudge")
    R.nudge = dict(text="Cricket dost ko bhejo", icon="send", at=s, dur=4.5, bg=(255, 214, 0), fg=(18, 18, 24))
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="Bhejo!",
                 body="Us dost ko jo kehta hai\n\"Test cricket\nboring hai\"", acc=(230, 40, 50))
    return s

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    R.build_audio(f"{out}/cache"); s = setup(R)
    print("duration", round(R.dur, 2), "nudge at", round(s, 2), f"({s / R.dur:.0%})")
    if os.environ.get("AUDIO_ONLY"): sys.exit()
    st = [0.3, 0.8, 1.4] + [R.T(L.tag) + .9 for L in LINES] + [R.dur - .5]
    print(R.render(scene, out, stills=sorted(set(round(x, 2) for x in st))))
    print("violations", R.violations[:20])
