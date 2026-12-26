"""पिंटू पेंटर · Ep 07 · "खोखली टाइल" (why a floor tile sounds "dhap dhap" when you walk or tap on it)
Facts (checked 26 Dec 2026):
- A hollow-sounding tile has air voids under it: only part of its back is bonded to the adhesive/mortar
  (studiomatrx.org "flooring installation mistakes india"; ceramictilefoundation.org "eliminate spot bonding").
- The old "dot and dab" / spot-bonding method (about five blobs of mortar) leaves air gaps between the blobs
  (studiomatrx.org; ceramictilefoundation.org: voids are "fatal" for floor tile, produce hollow-sounding tile).
- Voids crack under point loads (furniture legs, heels) and trap water in wet areas
  (ceramictilefoundation.org; mapei.com "correct distribution of adhesive and double buttering"; studiomatrx.org: they can lift).
- Fix: notched trowel combed in one direction over the full area (ceramictilefoundation.org; ardex.co.nz TP002);
  back-butter / double-butter large tiles, esp. one side > 60 cm, and wet or heavy-traffic areas (mapei.com; studiomatrx.org);
  press the tile and slide it across the ridges so they collapse into a full bed (ardex.co.nz; ceramictilefoundation.org).
- Coverage targets: about 80 %+ of the tile back on residential floors, 90-95 % in wet areas
  (studiomatrx.org 80 % / 95 %; ardex.co.nz: residential floors 80 %, wet areas 90 %).
- Check: a few days later tap with a coin, a bright "tick" = solid, a deep "tock" = void; flag drummy tiles before the
  labour leaves so they can be re-set (studiomatrx.org). Small hollow spots are not always an imminent failure;
  > 20 % of a tile hollow is suspect (ardex.co.nz).
- Myth "thick blobs = stronger": the air between blobs is the weak point (ceramictilefoundation.org; studiomatrx.org).
Usage: python3 ep07.py OUT_DIR   (AUDIO_ONLY=1 for timing only)
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from kit import *

V = os.environ.get("PINTU_VOICE", "hm_psi"); SP = float(os.environ.get("PINTU_SPEED", "1.28"))
BASE_NAME = "Painter_Ep07_KhokhliTile_HI"

def Lx(say, cap, tag, sfx=None, gap=.22, pre=0): return Line(V, say, cap, speed=SP, lang="hi", tag=tag, sfx=sfx, gap=gap, pre=pre)
LINES = [
    Lx("टाइल पे चलो, तो ढप ढप? क्यों, भाई?", "टाइल बजती है ढप-ढप? क्यों?", "hook", "hit", .15),
    Lx("मैं हूँ, पिंटू पेंटर। आज, खोखली टाइल का राज़।",
       "मैं हूँ पिंटू पेंटर। खोखली टाइल का राज़", "intro", "whoosh"),
    Lx("टाइल के नीचे झाँको। मसाले के बस पाँच गोले, और बीच में हवा।",
       "नीचे बस 5 गोले, बीच में हवा", "how", "pop"),
    Lx("ठोको, तो हवा ढोल जैसी गूँजती है। भारी अलमारी रखो, तो टाइल वहीं चटकती है, और पानी भी वहीं रुकता है।",
       "हवा = ढोल जैसी गूँज, फिर दरार", "how2", "pop"),
    Lx("सेव कर लो, अब सही तरीका।", "सेव कर लो: सही तरीका", "save", "tick"),
    Lx("एक, दाँतेदार करनी से, पूरी जगह पे, एक दिशा में, मसाले की लाइनें खींचो।",
       "1. दाँतेदार करनी: पूरी जगह, एक दिशा", "s1", "pop"),
    Lx("दो, बड़ी टाइल की पीठ पे भी, पतली परत। इसे बैक बटरिंग कहते हैं।",
       "2. बड़ी टाइल की पीठ पे भी मसाला", "s2", "pop"),
    Lx("तीन, टाइल दबाओ, और थोड़ा आगे पीछे सरकाओ। नीचे कम से कम अस्सी प्रतिशत भरे, बाथरूम में और ज़्यादा।",
       "3. दबाओ, सरकाओ: 80% से ज़्यादा भरे", "s3", "pop"),
    Lx("कुछ दिन बाद, एक सिक्के से, टाइल ठोको। ठक, तो ठीक। ढप, तो मिस्त्री के जाने से पहले, दोबारा लगवाओ।",
       "सिक्का टेस्ट: ठक ठीक, ढप दोबारा", "test", "pop"),
    Lx("मोटे गोले, ज़्यादा मज़बूत? नहीं भाई! गोलों के बीच की हवा ही कमज़ोरी है।",
       "मोटे गोले = बीच में हवा, कमज़ोर", "myth", "hit"),
    Lx("ये उसे भेजो, जिसकी टाइल ढप ढप बजती है।",
       "उसे भेजो जिसकी टाइल ढप-ढप बजती है", "cta", "chime"),
    Lx("वरना हर क़दम पे, फिर से ढप ढप…", "वरना हर क़दम पे ढप-ढप…", "loop", None, .05),
]

PANEL = (90, 500, 990, 890)            # hero panel (y < 900, so the right rail stays clear)
TILE = (240, 226, 200); TILE_S = (222, 204, 172); CONC = (150, 150, 156); CONC2 = (126, 126, 134)
MORT = (190, 186, 176); MORT_D = (160, 156, 146); STEEL = (170, 180, 196); WOOD = (176, 112, 64)
AIR = (226, 244, 255); COIN = (230, 190, 70)

# ---------------- original props ----------------
def floor_grid(d, box, n=(5, 3), gap=8, bad=None, shake=0.0, tile=TILE):
    """Top view of floor tiles; `bad` = (col,row) of the hollow tile, which can jitter by `shake` px."""
    x0, y0, x1, y1 = box; cols, rows = n
    d.rectangle(box, fill=(200, 192, 176))
    tw = (x1 - x0 - gap * (cols + 1)) / cols; th = (y1 - y0 - gap * (rows + 1)) / rows
    for i in range(cols):
        for j in range(rows):
            tx = x0 + gap + i * (tw + gap); ty = y0 + gap + j * (th + gap)
            if bad == (i, j): tx += math.sin(shake * 40) * shake * 8; ty -= abs(math.sin(shake * 40)) * shake * 6
            d.rounded_rectangle((tx, ty, tx + tw, ty + th), 6, fill=tile, outline=INK, width=3)
            d.line((tx + 14, ty + 14, tx + 50, ty + 14), fill=WHITE, width=5)
    d.rectangle(box, outline=INK, width=6)
    return tw, th

def tile_rect(box, n, gap, ij):
    x0, y0, x1, y1 = box; cols, rows = n
    tw = (x1 - x0 - gap * (cols + 1)) / cols; th = (y1 - y0 - gap * (rows + 1)) / rows
    tx = x0 + gap + ij[0] * (tw + gap); ty = y0 + gap + ij[1] * (th + gap)
    return (tx, ty, tx + tw, ty + th)

def sound_rings(d, x, y, t, col=RED, n=3, r0=26):
    for i in range(n):
        ph = (t * 2.2 + i / n) % 1
        r = r0 + ph * 70
        d.arc((x - r, y - r, x + r, y + r), -60, 60, fill=col, width=7)
        d.arc((x - r, y - r, x + r, y + r), 120, 240, fill=col, width=7)

def concrete(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=CONC, outline=INK, width=5)
    import random as _r
    rr = _r.Random(7)
    for _ in range(70):
        px = rr.uniform(x0 + 8, x1 - 8); py = rr.uniform(y0 + 8, y1 - 8); s = rr.uniform(3, 7)
        d.ellipse((px - s, py - s, px + s, py + s), fill=CONC2)

def cutaway(fr, x0, x1, ybed, k_dabs=1.0, tile_y=0.0, dab_w=70, dab_xs=None, full=0.0, tilt=0.0, crack=0.0):
    """Side cut: concrete slab | mortar (dabs or full bed) | tile. tile_y lifts the tile (px), full 0..1 merges into a bed."""
    d = fr.d
    concrete(d, (x0, ybed, x1, ybed + 90))
    gap_top = ybed - 46
    if full > 0:   # full bed: ridges collapse into one layer
        d.rectangle((x0 + 4, gap_top, x0 + 4 + (x1 - x0 - 8) * full, ybed), fill=MORT)
    else:
        d.rectangle((x0 + 4, gap_top, x1 - 4, ybed), fill=AIR)
    xs = dab_xs or [x0 + (x1 - x0) * f for f in (.1, .3, .5, .7, .9)]
    for i, cx in enumerate(xs):
        kk = max(0, min(1, k_dabs * len(xs) - i))
        if kk <= 0 or full >= 1: continue
        hh = 46 * kk
        d.chord((cx - dab_w / 2, ybed - hh * 2, cx + dab_w / 2, ybed + hh * .2), 180, 360, fill=MORT, outline=INK, width=4)
    # tile on top
    ty = gap_top - 30 - tile_y
    d.rectangle((x0, ty, x1, ty + 30), fill=TILE, outline=INK, width=5)
    d.line((x0 + 10, ty + 6, x1 - 10, ty + 6), fill=WHITE, width=4)
    if crack > 0:
        cx = xs[1] + (xs[2] - xs[1]) / 2
        pts = [(cx - 10, ty), (cx + 8, ty + 10), (cx - 6, ty + 20), (cx + 6, ty + 30)]
        n = max(2, int(len(pts) * crack + .99))
        d.line(pts[:n], fill=INK, width=6)
    return ty

def notched_trowel(d, x, y, s=1.0, ang=0):
    """Steel trowel with square teeth along its bottom edge + wooden handle."""
    c, sn = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def rot(px, py): return (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s)
    pts = [rot(-110, -60), rot(110, -60)]
    for i in range(10, -1, -1):
        xx = -110 + i * 22
        pts += [rot(xx, 0), rot(xx - 11, 0), rot(xx - 11, -14), rot(xx - 22, -14)] if i > 0 else [rot(-110, 0)]
    d.polygon(pts, fill=STEEL, outline=INK, width=4)
    d.polygon([rot(-16, -60), rot(16, -60), rot(14, -100), rot(-14, -100)], fill=INK)
    d.rounded_rectangle([min(rot(-60, -140)[0], rot(60, -100)[0]), min(rot(-60, -140)[1], rot(60, -100)[1]),
                         max(rot(-60, -140)[0], rot(60, -100)[0]), max(rot(-60, -140)[1], rot(60, -100)[1])], 18, fill=WOOD, outline=INK, width=5)

def ridges(d, box, k, horiz=True, col=MORT, n=9):
    """Combed adhesive ridges (top view), drawn up to fraction k."""
    x0, y0, x1, y1 = box
    if k <= 0: return
    xe = x0 + (x1 - x0) * k
    if xe < x0 + 12: return
    d.rectangle((x0, y0, xe, y1), fill=MORT_D)
    step = (y1 - y0) / n
    for i in range(n):
        yy = y0 + i * step + step * .2
        d.rounded_rectangle((x0 + 4, yy, xe, yy + step * .6), int(step * .3), fill=col, outline=INK, width=2)

def coin(d, x, y, r=34):
    d.ellipse((x - r, y - r, x + r, y + r), fill=COIN, outline=INK, width=5)
    d.ellipse((x - r * .6, y - r * .6, x + r * .6, y + r * .6), outline=(200, 150, 40), width=4)

def almirah(d, x, y, s=1.0):
    """Heavy steel cupboard (just its lower part + legs) standing on the tile."""
    d.rectangle((x, y - 260 * s, x + 200 * s, y - 24 * s), fill=(120, 140, 170), outline=INK, width=6)
    d.line((x + 100 * s, y - 260 * s, x + 100 * s, y - 24 * s), fill=INK, width=4)
    for lx in (x + 14 * s, x + 160 * s):
        d.rectangle((lx, y - 24 * s, lx + 26 * s, y), fill=(70, 80, 96), outline=INK, width=4)

# ---------------- scenes ----------------
FG = (130, 520, 950, 870)
def hook_scene(fr, t, k=1.0):
    d = fr.d
    panel(fr, PANEL, (232, 240, 255))
    sh = max(0, math.sin(t * 7)) if k > 0 else 0
    floor_grid(d, FG, (5, 3), 10, bad=(3, 1), shake=sh * .6)
    bx = tile_rect(FG, (5, 3), 10, (3, 1))
    cx, cy = (bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2
    # foot (slipper) stepping on the hollow tile
    fy = cy - 30 - sh * 26
    d.rounded_rectangle((cx - 50, fy - 80, cx + 50, fy + 60), 46, fill=(90, 70, 180), outline=INK, width=6)
    d.rounded_rectangle((cx - 34, fy - 50, cx + 34, fy - 26), 10, fill=(230, 180, 120), outline=INK, width=4)
    if t > .3:
        sound_rings(d, cx, cy, t, RED)
        label(fr, (bx[0] - 130, bx[1] - 70), "ढप ढप", 44, RED, WHITE)

def intro_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, CREAM)
    items = [("टाइल", 230), ("करनी", 450), ("मसाला", 660), ("सिक्का", 860)]
    for i, (name, x) in enumerate(items):
        ts = t0 + .3 + i * .35
        if t < ts: continue
        k = eback(min(1, (t - ts) / .3)); y = 700 + (1 - k) * 120
        if i == 0:
            d.rounded_rectangle((x - 75, y - 70, x + 75, y + 80), 10, fill=TILE, outline=INK, width=6)
            d.line((x - 55, y - 50, x - 15, y - 50), fill=WHITE, width=6)
        elif i == 1: notched_trowel(d, x, y + 50, .7, 0)
        elif i == 2:
            d.polygon([(x - 80, y - 40), (x + 80, y - 40), (x + 64, y + 90), (x - 64, y + 90)], fill=(90, 150, 210), outline=INK, width=6)
            d.ellipse((x - 84, y - 60, x + 84, y - 20), fill=MORT, outline=INK, width=6)
        else: coin(d, x, y + 10, 46)
        fr.text((x, 580), name, HB(42), INK, anchor="mm")

def how_scene(fr, t, t0, dur):
    """Tile lifts up: underneath only 5 blobs of mortar, the rest is air."""
    d = fr.d
    panel(fr, PANEL, (230, 240, 255))
    a = t - t0
    lift = 110 * eout(min(1, a / .6)) if a < dur - .5 else 110 * (1 - eout(min(1, (a - dur + .5) / .4)))
    kd = min(1, max(0, (a - .5) / 1.4))
    cutaway(fr, 330, 950, 790, k_dabs=kd, tile_y=lift)
    fr.text((340, 540), "टाइल के नीचे", HB(44), INK)
    if a > 2.0:
        for f in (.2, .4, .6, .8):
            x = 330 + 620 * f
            fr.text((x, 765), "हवा", HB(30), (40, 110, 200), anchor="mm")
    if a > 1.0: label(fr, (650, 545), "बस 5 गोले", 40, RED, WHITE)

def how2_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (255, 240, 226))
    a = t - t0
    ck = min(1, max(0, (a - dur * .38) / .5))
    ty = cutaway(fr, 330, 950, 800, crack=ck)
    xs = [330 + 620 * f for f in (.1, .3, .5, .7, .9)]
    gx = (xs[1] + xs[2]) / 2
    if a < dur * .38:   # knuckle tap -> hollow echo
        coin(d, gx, ty - 40 - abs(math.sin(a * 9)) * 30, 30)
        sound_rings(d, gx, 780, t, RED)
        label(fr, (560, 540), "ढोल जैसी गूँज", 40, RED, WHITE)
    else:
        almirah(d, gx - 26, ty, .9)
        if ck >= 1: label(fr, (600, 540), "दरार", 40, RED, WHITE)
        if a > dur * .7:   # water collecting in the void
            gx2 = (xs[3] + xs[4]) / 2
            drop(d, gx2, 780 - 6 * math.sin(t * 5), 16)
            d.ellipse((gx2 - 46, 790, gx2 + 46, 802), fill=WATER)
            label(fr, (760, 620), "पानी", 36, (40, 110, 200), WHITE)

def s1_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (232, 246, 236))
    box = (330, 560, 950, 860)
    concrete(d, box)
    k = min(1, max(0, (t - t0 - .3) / (dur * .6)))
    ridges(d, (box[0] + 6, box[1] + 6, box[2] - 6, box[3] - 6), k)
    x = box[0] + 40 + (box[2] - box[0] - 80) * k
    notched_trowel(d, x, 720, .9, -8)
    if k >= 1: label(fr, (340, 520), "एक ही दिशा", 38, GREEN, WHITE)

def s2_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (255, 236, 236))
    # tile flipped over: its back (ribbed, unglazed) gets a thin coat
    bx = (360, 570, 930, 850)
    d.rounded_rectangle(bx, 10, fill=(214, 190, 160), outline=INK, width=6)
    for i in range(6):
        yy = bx[1] + 30 + i * 42
        d.line((bx[0] + 30, yy, bx[2] - 30, yy), fill=(190, 166, 136), width=6)
    k = min(1, max(0, (t - t0 - .4) / (dur * .5)))
    if k > 0:
        d.rounded_rectangle((bx[0] + 10, bx[1] + 10, bx[0] + 10 + (bx[2] - bx[0] - 20) * k, bx[3] - 10), 8, fill=MORT)
        notched_trowel(d, bx[0] + 60 + (bx[2] - bx[0] - 120) * k, 760, .7, 180)
    fr.text((370, 520), "टाइल की पीठ", HB(42), INK)
    if t > t0 + dur * .6: label(fr, (650, 516), "बैक बटरिंग", 38, NAVY, WHITE)

def s3_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (232, 246, 236))
    a = t - t0
    press = min(1, a / (dur * .35)); merge = min(1, max(0, (a - dur * .3) / (dur * .3)))
    slide = math.sin(a * 8) * 14 * (1 - merge) if press > .3 else 0
    xs = [330 + 620 * f for f in (.07, .21, .35, .5, .64, .78, .93)]
    fr.d.rectangle((0, 0, 0, 0))
    cutaway(fr, 330 + slide, 950 + slide, 800, dab_xs=[x + slide for x in xs], dab_w=80, tile_y=60 * (1 - press),
            full=merge if merge >= 1 else 0)
    if 0 < merge < 1:   # ridges spreading sideways into one layer
        for x in xs:
            w = 40 + 50 * merge
            d.rectangle((x + slide - w, 760, x + slide + w, 800), fill=MORT)
    if a > dur * .6:
        fx.count_up(fr, t, t0 + dur * .6, 80, (420, 530), size=110, col=GREEN, font=HB, fmt="{}%")
        label(fr, (640, 560), "बाथरूम: और ज़्यादा", 36, NAVY, WHITE)

def test_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (232, 240, 255))
    box = (330, 560, 950, 870)
    floor_grid(d, box, (4, 2), 10, bad=(2, 1))
    a = t - t0
    good = tile_rect(box, (4, 2), 10, (1, 0)); bad = tile_rect(box, (4, 2), 10, (2, 1))
    phase = 0 if a < dur * .45 else 1
    r = good if phase == 0 else bad
    cx, cy = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2
    coin(d, cx, cy - 10 - abs(math.sin(a * 9)) * 24, 30)
    if phase == 0:
        d.rounded_rectangle(good, 6, outline=GREEN, width=9)
        label(fr, (good[0], 516), "ठक = ठीक", 38, GREEN, WHITE)
    else:
        d.rounded_rectangle(good, 6, outline=GREEN, width=9)
        d.rounded_rectangle(bad, 6, outline=RED, width=9)
        sound_rings(d, cx, cy, t, RED, r0=40)
        label(fr, (640, 516), "ढप = दोबारा", 38, RED, WHITE)

def myth_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (255, 236, 236))
    fr.text((130, 536), "मोटे गोले", HB(50), INK)
    if t > t0 + .9: fx.strike(d, t, t0 + .9, (122, 572), (360, 566), col=RED, width=14)
    xs = [330 + 620 * f for f in (.15, .5, .85)]
    cutaway(fr, 330, 950, 800, dab_xs=xs, dab_w=150)
    if t > t0 + dur * .45:
        for x in ((xs[0] + xs[1]) / 2, (xs[1] + xs[2]) / 2):
            fr.text((x, 772), "हवा", HB(32), (40, 110, 200), anchor="mm")
    if t > t0 + dur * .6:
        fx.verdict_pill(fr, t, t0 + dur * .6, "बीच में हवा", (480, 600), size=44, bg=RED, fg=WHITE, font=HB)

def scene(fr, t, R):
    fr.img = BG.copy(); fr.d = ImageDraw.Draw(fr.img)
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0; dur = (L.t1 - L.t0) if L else 2
    header(fr, ep="एपिसोड 7")
    heads = {"hook": "टाइल ढप-ढप? क्यों?", "intro": "खोखली टाइल का राज़", "how": "नीचे झाँको",
             "how2": "हवा = कमज़ोरी", "save": "हवा = कमज़ोरी", "s1": "1: दाँतेदार करनी",
             "s2": "2: पीठ पे भी मसाला", "s3": "3: दबाओ, सरकाओ", "test": "सिक्का टेस्ट",
             "myth": "मोटे गोले = मज़बूत?", "cta": "टाइल ढप-ढप? क्यों?", "loop": "टाइल ढप-ढप? क्यों?"}
    hl_t0 = 0 if tag == "hook" else (R.T("how2") if tag == "save" else t0)
    headline(fr, t, hl_t0, heads[tag], hi=("ढप-ढप", "खोखली", "हवा", "मज़बूत", "क्यों", "सिक्का"))
    if tag in ("hook", "cta", "loop"):
        hook_scene(fr, t, min(1, t / .5) if tag == "hook" else 1.0)
        if tag == "hook" and t > .4: label(fr, (140, 540), "क्यों?", 44, RED, WHITE)
    elif tag == "intro": intro_scene(fr, t, t0, dur)
    elif tag == "how": how_scene(fr, t, t0, dur)
    elif tag in ("how2", "save"): how2_scene(fr, t, R.T("how2"), R.line("how2").t1 - R.T("how2"))
    elif tag == "s1": s1_scene(fr, t, t0, dur)
    elif tag == "s2": s2_scene(fr, t, t0, dur)
    elif tag == "s3": s3_scene(fr, t, t0, dur)
    elif tag == "test": test_scene(fr, t, t0, dur)
    elif tag == "myth": myth_scene(fr, t, t0, dur)
    if tag not in ("save",) and L and tag != "hook":
        roller_wipe(fr, t, t0, PANEL, SCENE_BG[LINES.index(L) % len(SCENE_BG)])
    mood = "shock" if tag in ("hook", "how2", "myth") else "happy"
    arm = "thumb" if tag in ("save", "s3", "test", "cta") else "roller"
    draw_pintu(fr, t, R, (58, 748), .8, mood, arm)
    if tag == "save": chip(fr, t, t0, "सेव कर लो: सही तरीका", "save", y=900, dur=max(1.6, dur + .25), slide=20)

R = make_reel(BASE_NAME, LINES, seed=2027)
R.music_style = "xray"
R.nat_speed = float(os.environ.get("PINTU_NAT_SPEED", "1.18"))   # gentle pace-up for the Parler voice
BG = Image.new("RGB", (W, H), (255, 214, 150))
_d = ImageDraw.Draw(BG)
for i in range(0, W, 60): _d.line((i, 0, i - 400, H), fill=(248, 202, 136), width=22)   # soft diagonal roller texture

def setup(R):
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .05, icon="send", head="इसे भेजो",
                 body="जिसकी टाइल\nढप-ढप बजती है!", acc=(215, 45, 45), fontfile=FB)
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
