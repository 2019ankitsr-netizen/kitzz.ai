"""पिंटू पेंटर · Ep 04 · "ग्राउटिंग का खेल" (why the lines between bathroom tiles turn black; cement vs epoxy grout)
Facts (checked 23 Dec 2026):
- Grout fills the joints between tiles and keeps them watertight (mapei.com "types of grouts"; toppstiles.co.uk).
- Cement grout (cement, sand, water) has capillary pores: dirt, water and soap get trapped, causing stains, mould and
  mildew; it is not a waterproof barrier and needs sealing (mapei.com; angi.com "epoxy vs cement grout").
- Epoxy grout is non-porous / waterproof, stain and chemical resistant, suits bathrooms, showers, kitchen backsplashes;
  costs considerably more and sets fast, needs precise mixing (mapei.com; angi.com).
- Spacers keep joints even (2-6 mm typical; 2-3 mm for small rectified tiles, 3-5 mm larger)
  (housing.com "tile spacers"; toppstiles.co.uk).
- Cure before water: cement grout ~48-72 h (leave a shower at least 72 h); epoxy ~24 h; follow the pack
  (homebuilding.co.uk "how long does grout take to dry"; bobvila.com).
- Myth "tiles butted with no gap look better": the joint lets the floor/tiles move and expand so they don't crack
  (toppstiles.co.uk; housing.com).
Usage: python3 ep04.py OUT_DIR   (AUDIO_ONLY=1 for timing only)
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from kit import *

V = os.environ.get("PINTU_VOICE", "hm_psi"); SP = float(os.environ.get("PINTU_SPEED", "1.28"))
BASE_NAME = "Painter_Ep04_GroutingKaKhel_HI"

def Lx(say, cap, tag, sfx=None, gap=.25, pre=0): return Line(V, say, cap, speed=SP, lang="hi", tag=tag, sfx=sfx, gap=gap, pre=pre)
LINES = [
    Lx("बाथरूम की टाइल्स के बीच, ये काली लाइनें क्यों, भाई?", "टाइल्स के बीच काली लाइनें? क्यों?", "hook", "hit", .15),
    Lx("मैं हूँ, पिंटू पेंटर। आज समझो, ग्राउट का खेल।",
       "मैं हूँ पिंटू पेंटर। ग्राउट का खेल", "intro", "whoosh"),
    Lx("टाइल्स के बीच गैप में भरा मसाला, ग्राउट है। ये पानी और गंदगी को, टाइल के नीचे जाने से रोकता है।",
       "ग्राउट: गैप भरकर पानी और गंदगी रोकता है", "how", "pop"),
    Lx("पर सीमेंट वाला ग्राउट, स्पंज जैसा होता है। साबुन, पानी और गंदगी अंदर बैठती है, और फफूँद से लाइनें काली।",
       "सीमेंट ग्राउट पानी-गंदगी सोखता है, फफूँद से काला", "black", "pop"),
    Lx("सेव कर लो, अब सही तरीका।", "सेव कर लो: सही तरीका", "save", "tick"),
    Lx("एक, टाइल लगाते वक़्त स्पेसर लगाओ, ताकि हर गैप बराबर रहे।",
       "1. स्पेसर लगाओ, हर गैप बराबर", "s1", "pop"),
    Lx("दो, बाथरूम और किचन में, एपॉक्सी ग्राउट। पानी और दाग़ नहीं सोखता, महँगा है पर टिकाऊ। सूखे कमरों में सीमेंट चलेगा।",
       "2. गीली जगह एपॉक्सी, सूखे कमरे में सीमेंट", "s2", "pop"),
    Lx("तीन, ग्राउट को सूखने दो। सीमेंट ग्राउट पे तीन दिन, एपॉक्सी पे कम से कम एक दिन, पानी मत डालो।",
       "3. सीमेंट 3 दिन, एपॉक्सी 1 दिन: पानी नहीं", "s3", "pop"),
    Lx("टाइल्स बिना गैप सटा दो, ज़्यादा सुंदर? नहीं भाई! टाइलें थोड़ा फैलती सिकुड़ती हैं। गैप नहीं, तो टाइल चटकेगी।",
       "गैप नहीं तो टाइल चटकेगी। गैप ज़रूरी!", "myth", "hit"),
    Lx("ये उसे भेजो, जो घर में बाथरूम की टाइल्स रगड़ता है।",
       "उसे भेजो जो बाथरूम की टाइल्स रगड़ता है", "cta", "chime"),
    Lx("वरना टाइल्स के बीच, फिर से काली लाइनें…", "वरना फिर से काली लाइनें…", "loop", None, .05),
]

PANEL = (90, 500, 990, 890)            # hero panel (y < 900, so the right rail stays clear)
TILE = (236, 246, 250); TILE_S = (200, 226, 236); AQUA = (70, 190, 200)
GROUT = (214, 210, 200); GROUT_D = (52, 52, 50); MOULD = (40, 70, 50)
EPOXY = (120, 200, 230); STEEL = (170, 180, 196); WOOD = (176, 112, 64)

# ---------------- original props ----------------
def tile_grid(d, box, n=(5, 3), gap=12, dirt=0.0, grout=GROUT, tile=TILE, seed=4):
    """Bathroom tile wall: n tiles with grout joints; `dirt` 0..1 darkens joints with mould blotches."""
    import random as _r
    x0, y0, x1, y1 = box; cols, rows = n
    d.rectangle(box, fill=grout)
    tw = (x1 - x0 - gap * (cols + 1)) / cols; th = (y1 - y0 - gap * (rows + 1)) / rows
    if dirt > 0:
        rr = _r.Random(seed)
        for j in range(60):
            if rr.random() > dirt: continue
            if rr.random() < .5:   # vertical joint blotch
                cx = x0 + gap / 2 + (rr.randint(0, cols)) * (tw + gap); cy = rr.uniform(y0, y1)
                d.rectangle((cx - gap / 2, cy - 30, cx + gap / 2, cy + 30), fill=GROUT_D)
            else:
                cy = y0 + gap / 2 + (rr.randint(0, rows)) * (th + gap); cx = rr.uniform(x0, x1)
                d.rectangle((cx - 34, cy - gap / 2, cx + 34, cy + gap / 2), fill=GROUT_D)
        if dirt > .6:
            d.rectangle(box, outline=GROUT_D, width=int(gap))
    for i in range(cols):
        for j in range(rows):
            tx = x0 + gap + i * (tw + gap); ty = y0 + gap + j * (th + gap)
            d.rounded_rectangle((tx, ty, tx + tw, ty + th), 6, fill=tile, outline=INK, width=3)
            d.line((tx + 12, ty + 14, tx + 40, ty + 14), fill=WHITE, width=5)     # glaze shine
    d.rectangle(box, outline=INK, width=6)

def spacer(d, x, y, s=1.0, col=(255, 120, 40)):
    a = 22 * s; b = 6 * s
    d.rectangle((x - a, y - b, x + a, y + b), fill=col, outline=INK, width=3)
    d.rectangle((x - b, y - a, x + b, y + a), fill=col, outline=INK, width=3)
    d.rectangle((x - b + 2, y - b + 2, x + b - 2, y + b - 2), fill=col)

def float_tool(d, x, y, s=1.0, ang=0):
    """Rubber grout float (flat pad + handle)."""
    c, sn = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def rot(px, py): return (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s)
    d.polygon([rot(-90, 0), rot(90, 0), rot(90, -26), rot(-90, -26)], fill=(60, 60, 70), outline=INK, width=5)
    d.polygon([rot(-80, -26), rot(80, -26), rot(80, -44), rot(-80, -44)], fill=STEEL, outline=INK, width=4)
    d.polygon([rot(-50, -44), rot(50, -44), rot(40, -96), rot(-40, -96)], fill=SUN, outline=INK, width=5)

def bucket(d, x, y, col, s=1.0):
    d.polygon([(x, y), (x + 160 * s, y), (x + 140 * s, y + 150 * s), (x + 20 * s, y + 150 * s)], fill=(90, 150, 210), outline=INK, width=6)
    d.ellipse((x - 4, y - 20 * s, x + 164 * s, y + 20 * s), fill=col, outline=INK, width=6)
    d.arc((x + 10, y - 80 * s, x + 150 * s, y + 30 * s), 190, 350, fill=INK, width=6)

def clock(d, x, y, r, t):
    d.ellipse((x - r, y - r, x + r, y + r), fill=WHITE, outline=INK, width=6)
    a = t * 4; d.line((x, y, x + math.sin(a) * r * .75, y - math.cos(a) * r * .75), fill=INK, width=6)
    d.line((x, y, x + math.sin(a / 12) * r * .5, y - math.cos(a / 12) * r * .5), fill=RED, width=7)

def no_water(d, x, y, r=30):
    drop(d, x, y, r * .7, WATER)
    d.ellipse((x - r, y - r - 6, x + r, y + r - 6), outline=RED, width=7)
    d.line((x - r * .7, y - r * .7 - 6, x + r * .7, y + r * .7 - 6), fill=RED, width=7)

# ---------------- scenes ----------------
def hook_wall(fr, t, k=1.0):
    d = fr.d
    panel(fr, PANEL, (220, 236, 244))
    tile_grid(d, (120, 520, 960, 870), (5, 3), 14, dirt=min(1, k))
    # a scrub brush working on one joint
    bx = 560 + math.sin(t * 14) * 30
    d.rounded_rectangle((bx - 70, 690, bx + 70, 730), 12, fill=SUN, outline=INK, width=5)
    for i in range(-60, 61, 14): d.line((bx + i, 730, bx + i, 750), fill=INK, width=4)

def intro_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, CREAM)
    items = [("टाइल", 230), ("स्पेसर", 430), ("ग्राउट", 640), ("फ़्लोट", 850)]
    for i, (name, x) in enumerate(items):
        ts = t0 + .3 + i * .35
        if t < ts: continue
        k = eback(min(1, (t - ts) / .3)); y = 700 + (1 - k) * 120
        if i == 0:
            d.rounded_rectangle((x - 75, y - 70, x + 75, y + 80), 10, fill=TILE, outline=INK, width=6)
            d.line((x - 55, y - 50, x - 15, y - 50), fill=WHITE, width=6)
        elif i == 1: spacer(d, x, y, 2.0)
        elif i == 2: bucket(d, x - 80, y - 20, GROUT, .95)
        else: float_tool(d, x, y + 60, .8)
        fr.text((x, 580), name, HB(42), INK, anchor="mm")

def cutaway(fr, t, t0, dur):
    """Side cut: wall | adhesive | tiles with a grout-filled joint. Water drops bounce off the joint."""
    d = fr.d
    panel(fr, PANEL, (230, 240, 255))
    bricks(d, (110, 520, 300, 870))
    d.rectangle((300, 520, 350, 870), fill=PLASTER, outline=INK, width=4)           # adhesive bed
    k = min(1, max(0, (t - t0 - .3) / (dur * .4)))
    for (y0, y1) in [(520, 680), (710, 870)]:
        d.rectangle((350, y0, 420, y1), fill=TILE, outline=INK, width=5)            # tiles (seen edge-on)
        d.rectangle((414, y0, 420, y1), fill=AQUA)
    # joint between the two tiles
    d.rectangle((350, 680, 420, 710), fill=(230, 240, 255), outline=INK, width=3)
    if k > .05: d.rectangle((350 + 68 * (1 - k), 682, 418, 708), fill=GROUT)
    if k < 1: float_tool(d, 470, 760 - 60 * k, .6, -90)
    for j in range(4):
        ph = (t * 1.1 + j * .25) % 1
        y = 600 + j * 60; x = 760 - ph * 300
        if k >= 1 and x < 470: x = 470 + (470 - x)
        drop(d, x, y, 15, WATER)
    label(fr, (120, 812), "दीवार", 32, BRICK2, WHITE)
    label(fr, (520, 540), "गैप में ग्राउट", 38, INK, WHITE)
    if t > t0 + dur * .5: label(fr, (520, 800), "पानी बाहर", 38, GREEN, WHITE)

def pores_scene(fr, t, t0, dur):
    """Magnified cement grout: a porous sponge; soap/water/dirt sink in, mould spots grow dark."""
    d = fr.d
    panel(fr, PANEL, (255, 240, 220))
    d.rounded_rectangle((150, 600, 930, 760), 40, fill=GROUT, outline=INK, width=8)
    d.rectangle((150, 540, 930, 600), fill=TILE, outline=INK, width=5); d.rectangle((150, 760, 930, 820), fill=TILE, outline=INK, width=5)
    import random as _r
    rr = _r.Random(12)
    pores = [(rr.uniform(190, 890), rr.uniform(625, 740), rr.uniform(8, 18)) for _ in range(30)]
    k = min(1, max(0, (t - t0 - .4) / (dur * .7)))
    for i, (px, py, r) in enumerate(pores):
        dark = k > i / len(pores)
        d.ellipse((px - r, py - r * .7, px + r, py + r * .7), fill=MOULD if dark else (150, 146, 138))
    names = [("साबुन", PINK), ("पानी", WATER), ("गंदगी", (120, 90, 60))]
    for j, (nm, col) in enumerate(names):
        ph = (t * .9 + j * .33) % 1
        x = 260 + j * 260; y = 520 + ph * 160
        if ph < .75: drop(d, x, y, 16, col)
    label(fr, (120, 520), "सीमेंट ग्राउट = स्पंज", 36, INK, WHITE)
    if k > .5: label(fr, (560, 830), "फफूँद = काला", 36, RED, WHITE)

def spacer_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (232, 246, 236))
    n = 4; tw = 170; gap = 26; x0 = 170; y0 = 545
    for i in range(n):
        ts = t0 + .2 + i * .4
        if t < ts: continue
        k = eback(min(1, (t - ts) / .3))
        x = x0 + i * (tw + gap)
        for j in range(2):
            y = y0 + j * (tw - 40 + gap) - (1 - k) * 80
            d.rounded_rectangle((x, y, x + tw, y + tw - 40), 8, fill=TILE, outline=INK, width=4)
        if i > 0: spacer(d, x - gap / 2, y0 + tw - 40 + gap / 2, 1.0)
    if t > t0 + dur * .55:
        label(fr, (560, 830), "हर गैप बराबर", 36, GREEN, WHITE)

def grout_compare(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, CREAM)
    cards = [("एपॉक्सी", ["बाथरूम, किचन", "पानी, दाग़ नहीं", "महँगा, टिकाऊ"], EPOXY, 320),
             ("सीमेंट", ["सूखे कमरे", "सस्ता", "पानी सोखता"], GROUT, 660)]
    for i, (nm, rows, col, x) in enumerate(cards):
        ts = t0 + .3 + i * (dur * .45)
        if t < ts: continue
        k = eback(min(1, (t - ts) / .35)); y = 530 + (1 - k) * 60
        d.rounded_rectangle((x, y, x + 315, y + 330), 28, fill=col, outline=INK, width=6)
        fr.text((x + 157, y + 50), nm, HB(50), INK, anchor="mm")
        for r, row in enumerate(rows):
            if t > ts + .3 + r * .3: fr.text((x + 22, y + 100 + r * 68), row, HB(36), NAVY)

def cure_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (232, 240, 255))
    tile_grid(d, (130, 530, 470, 860), (2, 2), 16)
    clock(d, 300, 695, 70, t)
    rows = [("सीमेंट ग्राउट", "3 दिन", GROUT), ("एपॉक्सी ग्राउट", "1 दिन", EPOXY)]
    for i, (nm, days, col) in enumerate(rows):
        ts = t0 + .5 + i * dur * .3
        if t < ts: continue
        y = 545 + i * 150
        d.rounded_rectangle((500, y, 960, y + 130), 24, fill=col, outline=INK, width=5)
        fr.text((525, y + 10), nm, HB(36), INK); fr.text((525, y + 62), days, HB(46), NAVY)
        no_water(d, 900, y + 70, 28)
    if t > t0 + dur * .75: label(fr, (500, 830), "पानी नहीं", 34, RED, WHITE)

def myth_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (255, 236, 236))
    fr.text((130, 528), "बिना गैप टाइल्स", HB(50), INK)
    if t > t0 + .8: fx.strike(d, t, t0 + .8, (122, 566), (500, 560), col=RED, width=14)
    k = min(1, max(0, (t - t0 - 1.2) / (dur * .4)))
    # two butted tiles pushing up into a tent and cracking
    lift = 60 * k
    d.polygon([(200, 830), (500, 830 - lift), (500, 760 - lift), (200, 760)], fill=TILE, outline=INK, width=5)
    d.polygon([(500, 830 - lift), (800, 830), (800, 760), (500, 760 - lift)], fill=TILE, outline=INK, width=5)
    if k > .6:
        d.line([(500, 760 - lift), (470, 790 - lift * .5), (510, 810 - lift * .6), (480, 830 - lift * .3)], fill=RED, width=6)
        label(fr, (560, 640), "चटकेगी", 38, RED, WHITE)
    for sx in (190, 810):
        dirx = 1 if sx < 500 else -1
        d.polygon([(sx - 40 * dirx, 790), (sx - 10 * dirx, 770), (sx - 10 * dirx, 810)], fill=ORANGE, outline=INK)
    if t > t0 + dur * .7:
        fx.verdict_pill(fr, t, t0 + dur * .7, "गैप ज़रूरी", (500, 600), size=44, bg=GREEN, fg=WHITE, font=HB)

def scene(fr, t, R):
    fr.img = BG.copy(); fr.d = ImageDraw.Draw(fr.img)
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0; dur = (L.t1 - L.t0) if L else 2
    header(fr, ep="एपिसोड 4")
    heads = {"hook": "टाइल्स के बीच काला क्यों?", "intro": "ग्राउट का खेल", "how": "ग्राउट क्या करता है?",
             "black": "लाइनें काली क्यों?", "save": "लाइनें काली क्यों?", "s1": "1: स्पेसर लगाओ",
             "s2": "2: सही ग्राउट चुनो", "s3": "3: सूखने दो", "myth": "बिना गैप टाइल्स?",
             "cta": "टाइल्स के बीच काला क्यों?", "loop": "टाइल्स के बीच काला क्यों?"}
    hl_t0 = 0 if tag == "hook" else (R.T("black") if tag == "save" else t0)
    headline(fr, t, hl_t0, heads[tag], hi=("काला", "काली", "ग्राउट", "स्पेसर", "गैप"))
    if tag in ("hook", "cta", "loop"):
        hook_wall(fr, t, min(1, t / .5) if tag == "hook" else 1.0)
        if tag == "hook" and t > .4: label(fr, (130, 520), "क्यों?", 44, RED, WHITE)
    elif tag == "intro": intro_scene(fr, t, t0, dur)
    elif tag == "how": cutaway(fr, t, t0, dur)
    elif tag in ("black", "save"): pores_scene(fr, t, R.T("black"), R.line("black").t1 - R.T("black"))
    elif tag == "s1": spacer_scene(fr, t, t0, dur)
    elif tag == "s2": grout_compare(fr, t, t0, dur)
    elif tag == "s3": cure_scene(fr, t, t0, dur)
    elif tag == "myth": myth_scene(fr, t, t0, dur)
    if tag not in ("save",) and L and tag != "hook":
        roller_wipe(fr, t, t0, PANEL, SCENE_BG[LINES.index(L) % len(SCENE_BG)])
    mood = "shock" if tag in ("hook", "black", "myth") else "happy"
    arm = "thumb" if tag in ("save", "s3", "cta") else "roller"
    draw_pintu(fr, t, R, (58, 748), .8, mood, arm)
    if tag == "save": chip(fr, t, t0, "सेव कर लो: सही तरीका", "save", y=900, dur=max(1.6, dur + .25), slide=20)

R = make_reel(BASE_NAME, LINES, seed=2024)
R.music_style = "xray"
R.nat_speed = float(os.environ.get("PINTU_NAT_SPEED", "1.1"))   # gentle pace-up for the Parler voice
BG = Image.new("RGB", (W, H), (150, 220, 230))
_d = ImageDraw.Draw(BG)
for i in range(0, W, 60): _d.line((i, 0, i - 400, H), fill=(138, 208, 220), width=22)   # soft diagonal roller texture

def setup(R):
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .05, icon="send", head="इसे भेजो",
                 body="जो बाथरूम की\nटाइल्स रगड़ता है!", acc=(215, 45, 45), fontfile=FB)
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
