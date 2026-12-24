"""पिंटू पेंटर · Ep 05 · "कितना पेंट लगेगा?" (how to work out how many litres of wall paint to buy)
Facts (checked 24 Dec 2026):
- Wall area = 2 x (length + width) x height, i.e. perimeter x height; subtract doors and windows
  (nobroker.in "how much paint is required to paint a room"; nerolac.com "what is paint coverage"; homebuilding.co.uk).
- Litres = paintable area / coverage per litre, x number of coats (nerolac.com; asianpaints.com blog).
- Coverage varies with paint type, sheen and surface: interior emulsion first coat ~120-160 sq ft per litre
  (nobroker.in chart), standard emulsion ~12-14 m2 (~130-150 sq ft) per litre (homebuilding.co.uk); read the can / data sheet (nerolac.com).
- Usually 2 coats, sometimes 3 over dark colours (nobroker.in; homebuilding.co.uk); buy a little extra for touch-ups/wastage
  (nerolac.com; homebuilding.co.uk).
- Worked example: 10 x 12 ft room, 10 ft high: perimeter 44 ft x 10 = 440 sq ft; minus ~40 sq ft door + window = 400;
  2 coats = 800 sq ft; at an example 130 sq ft/L = ~6.2 L; +10 % = ~7 L. Walls only (ceiling separate).
- Myth "extra water makes paint go further": adding water diminishes coverage and hide (valspar.com "get the best paint
  coverage"); a thin film gives poor coverage (tikkurila.co.uk). Thin only as the can says.
Usage: python3 ep05.py OUT_DIR   (AUDIO_ONLY=1 for timing only)
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from kit import *

V = os.environ.get("PINTU_VOICE", "hm_psi"); SP = float(os.environ.get("PINTU_SPEED", "1.28"))
BASE_NAME = "Painter_Ep05_KitnaPaintLagega_HI"

def Lx(say, cap, tag, sfx=None, gap=.25, pre=0): return Line(V, say, cap, speed=SP, lang="hi", tag=tag, sfx=sfx, gap=gap, pre=pre)
LINES = [
    Lx("पेंट हर बार कम पड़ता है, या बच जाता है। क्यों, भाई?", "पेंट हर बार कम या ज़्यादा? क्यों?", "hook", "hit", .15),
    Lx("मैं हूँ, पिंटू पेंटर। आज पेंट का हिसाब, एक मिनट में।",
       "मैं हूँ पिंटू पेंटर। पेंट का हिसाब", "intro", "whoosh"),
    Lx("पहले दीवारों का एरिया। चारों दीवारों की लंबाई जोड़ो, यानी घेरा, और उसे ऊँचाई से गुणा करो।",
       "एरिया = घेरा x ऊँचाई", "how", "pop"),
    Lx("फिर डिब्बे पे कवरेज पढ़ो। एक लीटर, एक कोट में, कितने स्क्वेयर फ़ीट। ये पेंट और दीवार से बदलता है।",
       "डिब्बे पे पढ़ो: 1 लीटर कितने sq ft?", "cover", "pop"),
    Lx("सेव कर लो, अब असली हिसाब।", "सेव कर लो: असली हिसाब", "save", "tick"),
    Lx("एक, नापो। दस बाई बारह का कमरा, दस फ़ीट ऊँचा। घेरा चवालीस फ़ीट, गुणा दस, चार सौ चालीस स्क्वेयर फ़ीट।",
       "1. घेरा 44 फ़ीट x 10 = 440 sq ft", "s1", "pop"),
    Lx("दो, दरवाज़ा और खिड़की घटाओ, क़रीब चालीस। बचे चार सौ। दो कोट लगेंगे, तो आठ सौ।",
       "2. 440 - 40 = 400, दो कोट = 800", "s2", "pop"),
    Lx("तीन, कवरेज से भाग दो। मान लो एक सौ तीस, तो क़रीब छह लीटर। थोड़ा एक्स्ट्रा रखो, यानी सात लीटर।",
       "3. 800 / 130 = करीब 6 लीटर, लो 7", "s3", "pop"),
    Lx("पानी ज़्यादा, तो पेंट ज़्यादा चलेगा? नहीं भाई! पतला पेंट ढकता नहीं, कोट बढ़ेंगे। पानी उतना, जितना डिब्बे पे लिखा।",
       "ज़्यादा पानी = कम ढकेगा, ज़्यादा कोट", "myth", "hit"),
    Lx("ये उसे भेजो, जो पेंट ख़रीदने जा रहा है।",
       "उसे भेजो जो पेंट ख़रीदने जा रहा है", "cta", "chime"),
    Lx("वरना पेंट, फिर से कम या ज़्यादा…", "वरना फिर से कम या ज़्यादा…", "loop", None, .05),
]

PANEL = (90, 500, 990, 890)            # hero panel (y < 900, so the right rail stays clear)
WALLC = (255, 226, 160); WALL2 = (250, 206, 120); FLOOR = (210, 170, 120)
DOOR = (150, 96, 56); GLASS = (170, 220, 250); TAPE = (255, 210, 40); STEEL = (170, 180, 196)
PAINT = (90, 170, 230); THIN = (190, 222, 240)

# ---------------- original props ----------------
def tape_measure(d, x, y, ext, s=1.0):
    """Yellow tape-measure case with blade pulled out to the right by `ext` px."""
    if ext > 4:
        d.rectangle((x + 60 * s, y + 52 * s, x + 60 * s + ext, y + 74 * s), fill=TAPE, outline=INK, width=3)
        for i in range(0, int(ext), 22):
            h = 12 if (i // 22) % 5 == 0 else 7
            d.line((x + 60 * s + i, y + 52 * s, x + 60 * s + i, y + 52 * s + h), fill=INK, width=2)
        d.rectangle((x + 56 * s + ext, y + 46 * s, x + 66 * s + ext, y + 80 * s), fill=STEEL, outline=INK, width=3)
    d.rounded_rectangle((x - 40 * s, y, x + 70 * s, y + 110 * s), 26, fill=TAPE, outline=INK, width=6)
    d.ellipse((x - 14 * s, y + 26 * s, x + 44 * s, y + 84 * s), fill=(60, 60, 70), outline=INK, width=4)

def room_plan(fr, box, k=1.0, lab=True):
    """Top view of a 10 x 12 ft room (thick walls), dimensions appearing."""
    d = fr.d; x0, y0, x1, y1 = box
    d.rectangle(box, fill=FLOOR, outline=INK, width=16)
    d.rectangle((x0 + 16, y0 + 16, x1 - 16, y1 - 16), outline=(180, 140, 96), width=3)
    if lab and k > .3:
        label(fr, ((x0 + x1) / 2, y0 - 66), "12 फ़ीट", 34, NAVY, WHITE, anchor="c")
    if lab and k > .6:
        label(fr, (x1 + 14, (y0 + y1) / 2 - 26), "10", 34, NAVY, WHITE)

def wall_strip(fr, box, k=1.0, holes=False, hole_k=1.0):
    """Four walls unrolled into one long strip (perimeter x height); optional door + window cut out."""
    d = fr.d; x0, y0, x1, y1 = box
    xe = x0 + (x1 - x0) * k
    widths = [12, 10, 12, 10]; tot = sum(widths); x = x0
    for i, wd in enumerate(widths):
        w = (x1 - x0) * wd / tot
        if x >= xe: break
        d.rectangle((x, y0, min(x + w, xe), y1), fill=WALLC if i % 2 == 0 else WALL2, outline=INK, width=5)
        if min(x + w, xe) - x > 60: fr.text((x + w / 2, y1 + 32), str(wd), HB(34), INK, anchor="mm")
        x += w
    if holes:
        a = hole_k
        dx = x0 + (x1 - x0) * .14; wx = x0 + (x1 - x0) * .58
        dh = (y1 - y0) * .72; wh = (y1 - y0) * .36
        if a > 0:
            d.rectangle((dx, y1 - dh, dx + 70, y1), fill=DOOR if a < .5 else (230, 240, 255), outline=INK, width=5)
            d.rectangle((wx, y0 + 34, wx + 110, y0 + 34 + wh), fill=GLASS if a < .5 else (230, 240, 255), outline=INK, width=5)
            if a < .5:
                d.line((wx + 55, y0 + 34, wx + 55, y0 + 34 + wh), fill=INK, width=4)
                d.ellipse((dx + 50, y1 - dh / 2 - 6, dx + 62, y1 - dh / 2 + 6), fill=SUN)
            else:
                for (px, py, ww, hh) in ((dx, y1 - dh, 70, dh), (wx, y0 + 34, 110, wh)):
                    for i in range(0, int(ww + hh), 22):
                        d.line((px + max(0, i - hh), py + min(hh, i), px + min(ww, i), py + max(0, i - ww)), fill=RED, width=3)

def can_label(fr, x, y, k, t):
    """Big paint can; its label shows the coverage line being read with a magnifier."""
    d = fr.d
    paint_can(d, x, y, PAINT, 1.6)
    d.rectangle((x + 12, y + 70, x + 228, y + 186), fill=WHITE, outline=INK, width=4)
    fr.text((x + 120, y + 100), "कवरेज", HB(34), INK, anchor="mm")
    fr.text((x + 120, y + 150), "1 L = ? sq ft", HB(32), NAVY, anchor="mm")
    if k > 0:
        mx = x + 60 + 120 * k + math.sin(t * 6) * 6; my = y + 150
        d.ellipse((mx - 52, my - 52, mx + 52, my + 52), outline=INK, width=9)
        d.line((mx + 36, my + 36, mx + 92, my + 92), fill=INK, width=14)

def jug(d, x, y, s=1.0, tilt=0):
    c, sn = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    def rot(px, py): return (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s)
    d.polygon([rot(-50, -70), rot(50, -70), rot(60, 70), rot(-60, 70)], fill=(200, 230, 255), outline=INK, width=6)
    d.polygon([rot(-50, -20), rot(50, -20), rot(60, 70), rot(-60, 70)], fill=WATER)
    d.polygon([rot(50, -70), rot(86, -88), rot(56, -50)], fill=(200, 230, 255), outline=INK, width=5)
    d.arc((x - 110 * s, y - 50 * s, x - 30 * s, y + 40 * s), 90, 270, fill=INK, width=8)

# ---------------- scenes ----------------
def hook_scene(fr, t, k=1.0):
    """Two paint shop outcomes: too little (half-painted wall) vs too much (stack of leftover cans)."""
    d = fr.d
    panel(fr, PANEL, (232, 240, 255))
    # left: half-painted wall, empty can
    d.rectangle((130, 560, 520, 860), fill=(236, 232, 224), outline=INK, width=6)
    hk = min(1, k)
    d.rectangle((136, 566, 136 + 260 * hk, 854), fill=PAINT)
    d.line((136 + 260 * hk, 566, 136 + 260 * hk, 854), fill=INK, width=4)
    label(fr, (150, 580), "कम", 40, RED, WHITE)
    # right: too many cans
    for i, (cx, cy) in enumerate([(600, 720), (760, 720), (680, 560)]):
        if t > .15 + i * .12: paint_can(d, cx, cy, PAINT, .9)
    label(fr, (780, 810), "ज़्यादा", 40, RED, WHITE)

def intro_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, CREAM)
    items = [("फ़ीता", 230), ("डिब्बा", 470), ("हिसाब", 720)]
    for i, (name, x) in enumerate(items):
        ts = t0 + .3 + i * .4
        if t < ts: continue
        k = eback(min(1, (t - ts) / .3)); y = 700 + (1 - k) * 120
        if i == 0: tape_measure(d, x - 40, y - 40, 60)
        elif i == 1: paint_can(d, x - 75, y - 60, PAINT, 1.0)
        else:
            d.rounded_rectangle((x - 80, y - 90, x + 80, y + 100), 18, fill=(60, 64, 80), outline=INK, width=6)
            d.rectangle((x - 60, y - 70, x + 60, y - 20), fill=(190, 230, 190), outline=INK, width=3)
            fr.text((x + 52, y - 45), "7", HB(40), INK, anchor="rm")
            for r in range(3):
                for c in range(3):
                    d.rounded_rectangle((x - 60 + c * 42, y - 6 + r * 34, x - 26 + c * 42, y + 20 + r * 34), 6, fill=SUN if c == 2 else WHITE, outline=INK, width=2)
        fr.text((x, 580), name, HB(42), INK, anchor="mm")

def area_scene(fr, t, t0, dur):
    """Room plan unrolls into one long strip of four walls: perimeter x height."""
    d = fr.d
    panel(fr, PANEL, (232, 246, 236))
    k = min(1, max(0, (t - t0 - .3) / (dur * .5)))
    wall_strip(fr, (130, 600, 950, 800), k)
    if k > 0:
        tape_measure(d, 110, 520, (820 - 60) * k * .98, .7)
    if k >= 1:
        label(fr, (330, 830), "घेरा x ऊँचाई", 36, INK, WHITE)
        d.line((965, 600, 965, 800), fill=INK, width=5)

def cover_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (255, 240, 220))
    k = min(1, max(0, (t - t0 - .4) / (dur * .4)))
    can_label(fr, 150, 560, k, t)
    rows = ["पेंट की किस्म", "दीवार खुरदरी?", "रंग गहरा?"]
    fr.text((560, 540), "बदलता है:", HB(40), INK)
    for i, r in enumerate(rows):
        if t > t0 + dur * .45 + i * .35:
            label(fr, (560, 610 + i * 86), r, 36, NAVY, WHITE)

def s1_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (232, 240, 255))
    room_plan(fr, (300, 600, 520, 840), min(1, (t - t0) / 1.2))
    if t > t0 + dur * .3:
        fr.text((620, 560), "44 x 10", HB(56), INK)
    if t > t0 + dur * .55:
        fx.count_up(fr, t, t0 + dur * .55, 440, (620, 640), size=130, col=NAVY, font=HB)
        if t > t0 + dur * .55 + .6: fr.text((640, 800), "sq ft", HB(44), INK)

def s2_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (255, 236, 236))
    hk = min(1, max(0, (t - t0 - .5) / (dur * .3)))
    wall_strip(fr, (130, 560, 950, 720), 1.0, holes=True, hole_k=hk)
    if t > t0 + dur * .35: label(fr, (300, 780), "- 40 = 400", 40, RED, WHITE)
    if t > t0 + dur * .65:
        x = label(fr, (530, 780), "दो कोट", 40, INK, WHITE)
        label(fr, (x + 16, 780), "= 800", 40, GREEN, WHITE)

def s3_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (232, 246, 236))
    fr.text((130, 540), "800 / 130", HB(64), INK)
    if t > t0 + dur * .35:
        fr.text((130, 640), "करीब 6 लीटर", HB(56), NAVY)
    n = 7 if t > t0 + dur * .7 else (6 if t > t0 + dur * .35 else 0)
    for i in range(n):
        x = 560 + (i % 4) * 100; y = 560 + (i // 4) * 160
        paint_can(d, x, y, GREEN if i == 6 else PAINT, .55)
    if t > t0 + dur * .7: label(fr, (300, 800), "7 लीटर लो", 40, GREEN, WHITE)

def myth_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (255, 236, 236))
    fr.text((130, 528), "ज़्यादा पानी", HB(54), INK)
    if t > t0 + .8: fx.strike(d, t, t0 + .8, (122, 572), (420, 566), col=RED, width=14)
    k = min(1, max(0, (t - t0 - 1.0) / (dur * .4)))
    jug(d, 330, 690, .75, -40 * k)
    # wall swatches: thick coat hides the old dark patch, thin coat lets it show through
    d.rectangle((460, 620, 680, 860), fill=(110, 90, 80), outline=INK, width=5)
    d.rectangle((720, 620, 940, 860), fill=(110, 90, 80), outline=INK, width=5)
    d.rectangle((466, 626, 674, 626 + 228 * min(1, k * 1.5)), fill=PAINT)
    th = Image.new("RGBA", (208, 228), THIN + (150,))
    if k > .3: fr.img.paste(th, (726, 626), th)
    fr.text((570, 600), "सही", HB(34), GREEN, anchor="mm"); fr.text((830, 600), "पतला", HB(34), RED, anchor="mm")
    if t > t0 + dur * .7:
        fx.verdict_pill(fr, t, t0 + dur * .7, "कम ढकेगा", (600, 700), size=44, bg=RED, fg=WHITE, font=HB)

def scene(fr, t, R):
    fr.img = BG.copy(); fr.d = ImageDraw.Draw(fr.img)
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0; dur = (L.t1 - L.t0) if L else 2
    header(fr, ep="एपिसोड 5")
    heads = {"hook": "पेंट कम या ज़्यादा? क्यों?", "intro": "पेंट का हिसाब", "how": "पहले एरिया",
             "cover": "फिर कवरेज", "save": "फिर कवरेज", "s1": "1: नापो",
             "s2": "2: दरवाज़ा-खिड़की घटाओ", "s3": "3: कवरेज से भाग दो", "myth": "ज़्यादा पानी?",
             "cta": "पेंट कम या ज़्यादा? क्यों?", "loop": "पेंट कम या ज़्यादा? क्यों?"}
    hl_t0 = 0 if tag == "hook" else (R.T("cover") if tag == "save" else t0)
    headline(fr, t, hl_t0, heads[tag], hi=("कम", "ज़्यादा", "एरिया", "कवरेज", "पानी?", "क्यों"))
    if tag in ("hook", "cta", "loop"):
        hook_scene(fr, t, min(1, t / .5) if tag == "hook" else 1.0)
        if tag == "hook" and t > .4: label(fr, (430, 520), "क्यों?", 44, RED, WHITE)
    elif tag == "intro": intro_scene(fr, t, t0, dur)
    elif tag == "how": area_scene(fr, t, t0, dur)
    elif tag in ("cover", "save"): cover_scene(fr, t, R.T("cover"), R.line("cover").t1 - R.T("cover"))
    elif tag == "s1": s1_scene(fr, t, t0, dur)
    elif tag == "s2": s2_scene(fr, t, t0, dur)
    elif tag == "s3": s3_scene(fr, t, t0, dur)
    elif tag == "myth": myth_scene(fr, t, t0, dur)
    if tag not in ("save",) and L and tag != "hook":
        roller_wipe(fr, t, t0, PANEL, SCENE_BG[LINES.index(L) % len(SCENE_BG)])
    mood = "shock" if tag in ("hook", "myth") else "happy"
    arm = "thumb" if tag in ("save", "s3", "cta") else "roller"
    draw_pintu(fr, t, R, (58, 748), .8, mood, arm)
    if tag == "save": chip(fr, t, t0, "सेव कर लो: असली हिसाब", "save", y=900, dur=max(1.6, dur + .25), slide=20)

R = make_reel(BASE_NAME, LINES, seed=2025)
R.music_style = "xray"
R.nat_speed = float(os.environ.get("PINTU_NAT_SPEED", "1.18"))   # gentle pace-up for the Parler voice
BG = Image.new("RGB", (W, H), (255, 214, 150))
_d = ImageDraw.Draw(BG)
for i in range(0, W, 60): _d.line((i, 0, i - 400, H), fill=(248, 202, 136), width=22)   # soft diagonal roller texture

def setup(R):
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .05, icon="send", head="इसे भेजो",
                 body="जो पेंट ख़रीदने\nजा रहा है!", acc=(215, 45, 45), fontfile=FB)
    return R.T("save")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    R.build_audio(f"{out}/cache"); s = setup(R)
    print("duration", round(R.dur, 2), "save at", round(s, 2), f"({s / R.dur:.0%})")
    if os.environ.get("AUDIO_ONLY"): sys.exit()
    if os.environ.get("STILLS"):
        ts = [float(x) for x in os.environ["STILLS"].split(",")]
        from style_frames import Frame
        for tt in ts:
            fr = Frame(R.name, Image.new("RGB", (W, H))); scene(fr, tt, R); R.draw_nudge(fr, tt); R.draw_cta(fr, tt); R.caption(fr, tt)
            fr.img.save(f"{out}/still_{tt:05.1f}.png"); print(tt, fr.check())
        sys.exit()
    st = [0.3, 0.8, 1.4] + [R.T(L.tag) + .9 for L in LINES] + [R.T(L.tag) + 2.4 for L in LINES] + [R.dur - .5]
    print(R.render(scene, out, stills=sorted(set(round(x, 2) for x in st))))
    print("violations", R.violations[:20])
