"""पिंटू पेंटर · Ep 13 · "लकड़ी की फ़िनिश" (polish vs PU vs enamel on doors and furniture)
Structure: normal B4 (comparison topic; Ep12 was normal too, the upgrade format is kept for a repair topic).
Facts (checked 1 Jan 2027):
- Clear finishes (polish, PU) let the wood grain show; wood paint/enamel adds colour and hides the grain
  (asianpaints.com "complete guide to wood finishes"; nobroker.in melamine vs PU).
- Melamine polish: smooth, economical, for indoor furniture; only moderately water-resistant, may yellow in sun over years
  (asianpaints.com; nobroker.in; studiomatrx.org "door polishing refinishing india"). Shellac/French polish gets white rings
  from heat and chemicals (hgtv.com polyurethane vs varnish vs shellac).
- PU: tougher, scratch and water resistant, interior and exterior grades, recommended for main/exterior doors, costs more
  (asianpaints.com; nobroker.in; studiomatrx.org).
- Prep: sand smooth, apply sanding sealer (studiomatrx.org). Between coats: thin coats, light sanding with fine paper
  (320-400 grit) and dust off; the first coat leaves raised grain (finewoodworking.com "sand between coats";
  studiomatrx.org; asianpaints.com recommends light sanding between clear coats).
- Myth: shine = strength? PU comes in matt, satin and gloss (nobroker.in; hgtv.com "satin to glossy"), so sheen is a look
  choice, durability comes from the type of finish.
Usage: python3 ep13.py OUT_DIR   (AUDIO_ONLY=1 for timing only, STILLS=t1,t2 for stills)
"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(__file__))
from kit import *

V = os.environ.get("PINTU_VOICE", "hm_psi"); SP = float(os.environ.get("PINTU_SPEED", "1.28"))
BASE_NAME = "Painter_Ep13_LakdiPolishPU_HI"

def Lx(say, cap, tag, sfx=None, gap=.2, pre=0): return Line(V, say, cap, speed=SP, lang="hi", tag=tag, sfx=sfx, gap=gap, pre=pre)
LINES = [
    Lx("नया दरवाज़ा, और साल भर में दाग़? क्यों?", "नए दरवाज़े पे दाग़? क्यों?", "hook", "hit", .1),
    Lx("मैं हूँ, पिंटू पेंटर। आज, पॉलिश, पी यू, और इनेमल का फ़र्क।", "मैं हूँ पिंटू पेंटर। पॉलिश, PU, इनेमल", "intro", "whoosh"),
    Lx("फ़िनिश, लकड़ी के ऊपर एक परत है। पॉलिश, पतली और पारदर्शी परत, रेशे दिखते हैं, पर पानी और गर्मी से जल्दी दाग़।",
       "पॉलिश: पतली परत, पानी से दाग़", "how", "pop"),
    Lx("पी यू भी पारदर्शी, पर सख़्त परत, पानी और खरोंच झेलती है। और इनेमल, रंग की परत, रेशे छुप जाते हैं।",
       "PU: सख़्त परत। इनेमल: रंग", "how2", "pop"),
    Lx("सेव कर लो। अब, तीन स्टेप।", "सेव कर लो: 3 स्टेप", "save", "tick"),
    Lx("एक, जगह देखो। अंदर का फ़र्नीचर, पॉलिश चलेगी। मेन दरवाज़ा, या पानी और धूप वाली जगह, तो पी यू पॉलिश। और बाहर के दरवाज़े पे, बाहर वाला पी यू।",
       "1. अंदर पॉलिश, मेन दरवाज़ा PU", "s1", "pop"),
    Lx("दो, पहले रेगमाल से लकड़ी चिकनी करो, फिर सीलर लगाओ, ताकि लकड़ी के छोटे छेद भर जाएँ।",
       "2. रेगमाल से चिकना, फिर सीलर", "s2", "pop"),
    Lx("तीन, पतले कोट। हर कोट सूखने के बाद, बारीक रेगमाल से हल्का घिसो, और धूल पोंछो। तब आती है, शीशे जैसी फ़िनिश।",
       "3. पतले कोट, बीच में हल्का घिसो", "s3", "pop"),
    Lx("जितनी ज़्यादा चमक, उतनी मज़बूत? नहीं! पी यू, मैट में भी आता है। मज़बूती परत की किस्म से है, चमक से नहीं।",
       "ज़्यादा चमक = ज़्यादा मज़बूत? नहीं!", "myth", "hit"),
    Lx("ये उसे भेजो, जो नए दरवाज़े बनवा रहा है।", "नए दरवाज़े बन रहे? उन्हें भेजो", "cta", "chime"),
    Lx("वरना, साल भर में फिर, नए दरवाज़े पे…", "वरना साल भर में फिर…", "loop", None, .05),
]

PANEL = (90, 500, 990, 890)            # hero panel (y < 900, so the right rail stays clear)
WOOD = (196, 132, 74); WOOD_D = (150, 92, 48); WOOD_L = (224, 170, 110)
POL = (230, 176, 96); PU_C = (250, 220, 150); ENAM = (40, 96, 170); ENAM_L = (110, 160, 230)
RING = (246, 240, 228); SAND = (222, 190, 120)

# ---------------- original props ----------------
def grain(d, box, seed=1, col=WOOD_D, n=9, amp=10):
    x0, y0, x1, y1 = box; rnd = random.Random(seed)
    for i in range(n):
        yy = y0 + (y1 - y0) * (i + .5) / n; ph = rnd.uniform(0, 6)
        pts = [(x, yy + amp * math.sin(x / 55 + ph) + 3 * math.sin(x / 13 + ph)) for x in range(int(x0) + 6, int(x1) - 5, 12)]
        if len(pts) > 1: d.line(pts, fill=col, width=3)
    for i in range(2):                                              # a knot or two
        cx = rnd.uniform(x0 + 30, x1 - 30); cy = rnd.uniform(y0 + 20, y1 - 20)
        d.ellipse((cx - 16, cy - 9, cx + 16, cy + 9), outline=col, width=3); d.ellipse((cx - 6, cy - 3, cx + 6, cy + 3), fill=col)

def door(fr, box, finish="polish", ring=0.0, shine=0.0, sweep=1.0, prev="raw"):
    """Original panelled door. finish: raw / polish / pu / enamel; ring = white water stain 0..1; sweep = new finish L->R."""
    d = fr.d; x0, y0, x1, y1 = box
    d.rectangle((x0 - 24, y0 - 20, x1 + 24, y1), fill=(120, 78, 44), outline=INK, width=6)   # frame
    def paint(st, a, b):
        base = {"raw": WOOD_L, "polish": WOOD, "pu": (206, 140, 78), "enamel": ENAM}[st]
        d.rectangle((a, y0, b, y1), fill=base)
        if st != "enamel": grain(d, (a, y0, b, y1), 3, WOOD_D if st != "raw" else (190, 140, 90), 12, 8)
    cut = x0 + (x1 - x0) * sweep
    paint(prev, x0, x1)
    if sweep > 0: paint(finish, x0, cut)
    for (px0, py0, px1, py1) in [(x0 + 24, y0 + 24, x1 - 24, y0 + (y1 - y0) * .45), (x0 + 24, y0 + (y1 - y0) * .52, x1 - 24, y1 - 24)]:
        d.rectangle((px0, py0, px1, py1), outline=INK, width=5)
        d.rectangle((px0 + 8, py0 + 8, px1 - 8, py1 - 8), outline=(0, 0, 0) if False else INK, width=2)
    d.rectangle((x0, y0, x1, y1), outline=INK, width=7)
    hx = x1 - 34; hy = (y0 + y1) / 2
    d.rounded_rectangle((hx - 10, hy - 34, hx + 10, hy + 34), 8, fill=SUN, outline=INK, width=4)
    if shine > 0:
        for k in range(2):
            sx = x0 + 40 + k * 46
            d.line((sx, y0 + 40, sx + 60 * shine, y0 + 40 + 120 * shine), fill=WHITE, width=8)
    if ring > 0:
        cx, cy = x0 + (x1 - x0) * .45, y0 + (y1 - y0) * .7
        r = 34 * ring
        d.ellipse((cx - r, cy - r * .7, cx + r, cy + r * .7), outline=RING, width=10)
        d.ellipse((cx + 30 - r * .6, cy - 60 - r * .4, cx + 30 + r * .6, cy - 60 + r * .4), outline=RING, width=7)

def table_top(d, box, finish="polish"):
    x0, y0, x1, y1 = box
    d.polygon([(x0 + 40, y0), (x1 - 40, y0), (x1, y1 - 30), (x0, y1 - 30)], fill=WOOD if finish == "polish" else ENAM, outline=INK, width=5)
    d.rectangle((x0, y1 - 30, x1, y1), fill=WOOD_D, outline=INK, width=5)
    for lx in (x0 + 20, x1 - 40): d.rectangle((lx, y1, lx + 20, y1 + 80), fill=WOOD_D, outline=INK, width=4)

def wood_section(fr, box, kind, t, a, dur):
    """Magnified cut: wood block with grain and tiny pores; a finish film on top; a water drop lands on it.
    polish: thin clear film, the drop soaks in and leaves a pale ring; pu: thick clear film, the drop beads and slides off;
    enamel: opaque blue film, the grain is hidden."""
    d = fr.d; x0, y0, x1, y1 = box
    top = y1 - 150
    d.rectangle((x0, top, x1, y1), fill=WOOD, outline=INK, width=6)
    grain(d, (x0, top + 10, x1, y1 - 10), 7, WOOD_D, 5, 9)
    fr.text((x0 + 22, y1 - 50), "लकड़ी", HB(36), WHITE, anchor="lm")
    th = {"polish": 14, "pu": 40, "enamel": 34}[kind]
    g = min(1, a / .5)
    fh = th * g
    col = {"polish": (240, 214, 160), "pu": PU_C, "enamel": ENAM}[kind]
    if fh > 1:
        d.rectangle((x0 + 6, top - fh, x1 - 6, top), fill=col, outline=INK, width=4)
        if kind != "enamel":
            for xx in range(int(x0) + 40, int(x1) - 40, 120): d.line((xx, top - fh + 4, xx + 30, top - fh + 4), fill=WHITE, width=3)
        else:
            d.line((x0 + 30, top - fh + 8, x0 + 180, top - fh + 8), fill=ENAM_L, width=5)
    # water drop
    p = min(1, max(0, (a - .6) / .8))
    cx = (x0 + x1) / 2
    surf = top - fh
    if kind == "polish":
        if p < 1: drop(d, cx, y0 + 30 + p * (surf - y0 - 44), 20)
        else:
            k = min(1, (a - 1.4) / .8)
            r = 60 * k
            d.ellipse((cx - 40 - r, surf - 10, cx + 40 + r, surf + 10), fill=(220, 230, 240))
            for j in range(4):                                        # water seeping down through the thin film
                yy = surf + 20 + ((t * 80 + j * 30) % 90)
                drop(d, cx - 60 + j * 40, yy, 8)
            if k > .8: label(fr, (x1 - 240, y0 + 20), "दाग़!", 40, RED, WHITE)
    elif kind == "pu":
        if p < 1: drop(d, cx, y0 + 30 + p * (surf - y0 - 44), 20)
        else:
            k = min(1, (a - 1.4) / 1.2)
            bx = cx + k * (x1 - cx - 30)
            d.ellipse((bx - 30, surf - 36, bx + 30, surf + 2), fill=WATER, outline=INK, width=3)
            d.ellipse((bx - 14, surf - 28, bx - 2, surf - 18), fill=(200, 230, 255))
            if k > .5: label(fr, (x0 + 30, y0 + 20), "पानी फिसला", 38, GREEN, WHITE)
    else:
        if a > .8: label(fr, (x0 + 30, y0 + 20), "रेशे छुपे", 38, ENAM, WHITE)

def sandpaper(d, x, y, s=1.0, ang=0):
    d.rounded_rectangle((x, y, x + 110 * s, y + 70 * s), 10, fill=SAND, outline=INK, width=4)
    rnd = random.Random(2)
    for i in range(26):
        px = x + rnd.uniform(8, 100) * s; py = y + rnd.uniform(8, 62) * s
        d.ellipse((px - 2, py - 2, px + 2, py + 2), fill=(150, 120, 70))

def brush(d, x, y, col, ang=-30, s=1.0):
    c, sn = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def rot(px, py): return (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s)
    d.polygon([rot(-22, 0), rot(22, 0), rot(26, 40), rot(-26, 40)], fill=col, outline=INK, width=4)
    d.polygon([rot(-24, -16), rot(24, -16), rot(22, 0), rot(-22, 0)], fill=(200, 205, 215), outline=INK, width=4)
    d.polygon([rot(-10, -16), rot(10, -16), rot(8, -110), rot(-8, -110)], fill=(190, 120, 60), outline=INK, width=4)

def sun_rain(d, x, y, t):
    d.ellipse((x - 34, y - 34, x + 34, y + 34), fill=SUN, outline=INK, width=4)
    for k in range(8):
        an = k * math.pi / 4 + t
        d.line((x + 44 * math.cos(an), y + 44 * math.sin(an), x + 60 * math.cos(an), y + 60 * math.sin(an)), fill=INK, width=4)
    for j in range(4):
        yy = y + 70 + ((t * 120 + j * 25) % 80)
        drop(d, x - 60 + j * 38, yy, 9)

# ---------------- scenes ----------------
DB = (420, 540, 640, 870)      # door box inside the panel

def hook_scene(fr, t, full=1.0):
    panel(fr, PANEL, (246, 238, 226))
    door(fr, DB, "polish", ring=full)
    if t > .3: label(fr, (680, 600), "पानी का दाग़", 40, RED, WHITE)
    if t > .6: label(fr, (680, 690), "रंग उड़ा", 40, INK, WHITE)

def intro_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, CREAM)
    a = t - t0
    for i, (kind, name, c) in enumerate([("polish", "पॉलिश", WOOD), ("pu", "PU", (206, 140, 78)), ("enamel", "इनेमल", ENAM)]):
        if a > .25 + i * .45:
            x = 330 + i * 215
            k = eback(min(1, (a - .25 - i * .45) / .3))
            y = 560 + (1 - k) * 60
            d.rounded_rectangle((x, y, x + 180, y + 200), 18, fill=c, outline=INK, width=6)
            if kind != "enamel": grain(d, (x, y, x + 180, y + 200), 11 + i, WOOD_D, 6, 6)
            fr.text((x + 90, y + 250), name, HB(48), INK, anchor="mm")

def how_scene(fr, t, t0, dur):
    panel(fr, PANEL, (232, 244, 255))
    wood_section(fr, (330, 530, 950, 870), "polish", t, t - t0, dur)
    if t - t0 > .5: label(fr, (350, 548), "पतली परत", 36, POL, INK)

def how2_scene(fr, t, t0, dur):
    panel(fr, PANEL, (255, 240, 226))
    a = t - t0
    half = dur * .55
    if a < half:
        wood_section(fr, (330, 530, 950, 870), "pu", t, a, half)
        if a > .5: label(fr, (660, 548), "सख़्त परत", 36, PU_C, INK)
    else:
        wood_section(fr, (330, 530, 950, 870), "enamel", t, a - half, dur - half)
        if a - half > .3: label(fr, (660, 548), "रंग की परत", 36, ENAM_L, INK)

def s1_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (232, 246, 236))
    a = t - t0
    # left: indoor cupboard/table = polish ; right: main door under sun and rain = PU
    table_top(d, (340, 640, 560, 730), "polish")
    if a > .5: label(fr, (340, 560), "अंदर: पॉलिश", 40, WOOD_D, WHITE)
    if a > dur * .4:
        door(fr, (680, 640, 830, 870), "pu", shine=.6)
        sun_rain(d, 915, 690, t)
        label(fr, (590, 548), "मेन दरवाज़ा: PU", 38, GREEN, WHITE)
    if a > dur * .7:
        d.rounded_rectangle((330, 826, 660, 880), 18, fill=SUN, outline=INK, width=5)
        fr.text((495, 853), "बाहर: बाहर वाला PU", HB(34), INK, anchor="mm")

def s2_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (255, 240, 230))
    a = t - t0
    x0, y0, x1, y1 = 330, 710, 950, 870
    d.rectangle((x0, y0, x1, y1), fill=WOOD_L, outline=INK, width=6)
    grain(d, (x0, y0, x1, y1), 21, (180, 130, 80), 6, 8)
    k1 = min(1, a / (dur * .45)); k2 = min(1, max(0, (a - dur * .5) / (dur * .4)))
    rnd = random.Random(4)
    for i in range(22):                                               # open pores; the sealer closes them L->R
        px = rnd.uniform(x0 + 20, x1 - 20); py = rnd.uniform(y0 + 20, y1 - 20)
        if px > x0 + (x1 - x0) * k2: d.ellipse((px - 6, py - 4, px + 6, py + 4), fill=INK)
    if k2 > 0:
        cut = x0 + (x1 - x0) * k2
        if cut > x0 + 8: d.rectangle((x0 + 6, y0 + 6, cut, y0 + 22), fill=(250, 236, 200))
        brush(d, cut, y0 - 4 + 14 * math.sin(t * 9), (250, 236, 200), -30, .75)
    elif k1 < 1:
        sx = x0 + (x1 - x0 - 120) * (.5 + .5 * math.sin(t * 7)); sandpaper(d, sx, y0 - 40)
        for j in range(5): d.ellipse((sx + j * 24, y0 - 56 - (t * 60 + j * 9) % 30, sx + j * 24 + 6, y0 - 50 - (t * 60 + j * 9) % 30), fill=SAND)
    if a > .5: label(fr, (350, 548), "रेगमाल", 38, SAND, INK)
    if a > dur * .5: label(fr, (560, 548), "सीलर: छेद बंद", 38, GREEN, WHITE)

def s3_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (232, 244, 240))
    a = t - t0
    x0, y0, x1, y1 = 330, 700, 950, 860
    d.rectangle((x0, y0, x1, y1), fill=WOOD, outline=INK, width=6)
    grain(d, (x0, y0, x1, y1), 31, WOOD_D, 4, 8)
    ph = [(0, .3), (.3, .55), (.55, .85)]                              # coat 1, sand, coat 2
    k1 = min(1, a / (dur * .3)); ks = min(1, max(0, (a - dur * .3) / (dur * .25))); k2 = min(1, max(0, (a - dur * .55) / (dur * .3)))
    th1 = 14 * k1
    if th1 > 1:
        d.rectangle((x0 + 6, y0 - th1, x1 - 6, y0), fill=(244, 214, 150), outline=INK, width=3)
        rnd = random.Random(9)
        for i in range(12):                                          # raised grain / dust nibs on coat 1, removed by sanding
            nx = rnd.uniform(x0 + 20, x1 - 20)
            if nx > x0 + (x1 - x0) * ks: d.polygon([(nx - 8, y0 - th1), (nx, y0 - th1 - 14), (nx + 8, y0 - th1)], fill=(230, 190, 120), outline=INK)
    if 0 < ks < 1:
        sandpaper(d, x0 + (x1 - x0 - 110) * ks, y0 - 90)
    if k2 > 0:
        cut = x0 + (x1 - x0) * k2
        if cut > x0 + 8: d.rectangle((x0 + 6, y0 - 14 - 14, cut, y0 - 14), fill=(252, 228, 170), outline=INK, width=3)
        if cut > x0 + 32: d.line((x0 + 30, y0 - 22, min(cut, x0 + 300), y0 - 22), fill=WHITE, width=4)
        if k2 < 1: brush(d, cut, y0 - 60 + 20 * math.sin(t * 9), (252, 228, 170), -30, .9)
    if a > .4: label(fr, (350, 548), "कोट 1" if a < dur * .3 else ("हल्का घिसो" if a < dur * .55 else "कोट 2"), 40, ENAM if a < dur * .3 else (SAND if a < dur * .55 else GREEN), WHITE if a < dur * .3 or a >= dur * .55 else INK)
    if a > dur * .86:
        d.rounded_rectangle((580, 560, 930, 640), 20, fill=SUN, outline=INK, width=5)
        fr.text((755, 600), "शीशे जैसी", HB(42), INK, anchor="mm")

def myth_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (255, 236, 236))
    a = t - t0
    fr.text((130, 530), "ज़्यादा चमक = मज़बूत?", HB(48), INK)
    if a > 1.0: fx.strike(d, t, t0 + 1.0, (122, 568), (600, 562), col=RED, width=14)
    if a > 1.3: fx.verdict_pill(fr, t, t0 + 1.3, "नहीं!", (790, 560), size=54, bg=RED, fg=WHITE, font=HB)
    if a > dur * .35:
        for i, (nm, sh) in enumerate([("मैट PU", 0), ("ग्लॉस PU", 1)]):
            x = 360 + i * 300
            d.rounded_rectangle((x, 630, x + 230, 760), 18, fill=(206, 140, 78), outline=INK, width=6)
            grain(d, (x, 630, x + 230, 760), 40 + i, WOOD_D, 5, 6)
            if sh:
                d.line((x + 30, 645, x + 90, 745), fill=WHITE, width=10); d.line((x + 70, 645, x + 120, 730), fill=WHITE, width=6)
            fr.text((x + 115, 790), nm, HB(40), INK, anchor="mm")
    if a > dur * .65:
        d.rounded_rectangle((340, 820, 940, 884), 20, fill=SUN, outline=INK, width=5)
        fr.text((640, 852), "दोनों उतने ही मज़बूत", HB(40), INK, anchor="mm")

def scene(fr, t, R):
    fr.img = BG.copy(); fr.d = ImageDraw.Draw(fr.img)
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0; dur = (L.t1 - L.t0) if L else 2
    header(fr, ep="एपिसोड 13")
    heads = {"hook": "नए दरवाज़े पे दाग़ क्यों?", "intro": "लकड़ी की 3 फ़िनिश", "how": "पॉलिश: पतली परत",
             "how2": "PU सख़्त, इनेमल रंगीन", "save": "PU सख़्त, इनेमल रंगीन", "s1": "1: जगह देखो",
             "s2": "2: चिकना करो, सीलर", "s3": "3: पतले कोट, हल्का घिसो", "myth": "चमक = मज़बूती?",
             "cta": "नए दरवाज़े पे दाग़ क्यों?", "loop": "नए दरवाज़े पे दाग़ क्यों?"}
    hl_t0 = 0 if tag == "hook" else (R.T("how2") if tag == "save" else t0)
    headline(fr, t, hl_t0, heads[tag], hi=("दाग़", "क्यों?", "सख़्त", "सीलर", "घिसो", "मज़बूती?", "पतली"))
    if tag in ("hook", "cta", "loop"):
        hook_scene(fr, t, min(1, t / .5) if tag == "hook" else 1.0)
        if tag == "hook" and t > .4: label(fr, (140, 540), "क्यों?", 44, RED, WHITE)
    elif tag == "intro": intro_scene(fr, t, t0, dur)
    elif tag == "how": how_scene(fr, t, t0, dur)
    elif tag in ("how2", "save"): how2_scene(fr, t, R.T("how2"), R.line("how2").t1 - R.T("how2"))
    elif tag == "s1": s1_scene(fr, t, t0, dur)
    elif tag == "s2": s2_scene(fr, t, t0, dur)
    elif tag == "s3": s3_scene(fr, t, t0, dur)
    elif tag == "myth": myth_scene(fr, t, t0, dur)
    if tag not in ("save",) and L and tag != "hook":
        roller_wipe(fr, t, t0, PANEL, SCENE_BG[LINES.index(L) % len(SCENE_BG)])
    mood = "shock" if tag in ("hook", "how", "myth") else "happy"
    arm = "thumb" if tag in ("save", "s3", "cta") else "roller"
    draw_pintu(fr, t, R, (58, 748), .8, mood, arm)
    if tag == "save": chip(fr, t, t0, "सेव कर लो: 3 स्टेप", "save", y=900, dur=max(1.6, dur + .25), slide=20)

R = make_reel(BASE_NAME, LINES, seed=2032)
R.music_style = "xray"
R.nat_speed = float(os.environ.get("PINTU_NAT_SPEED", "1.3"))   # gentle pace-up for the Parler voice
BG = Image.new("RGB", (W, H), (234, 226, 214))
_d = ImageDraw.Draw(BG)
for i in range(0, W + 400, 60): _d.line((i, 0, i - 400, H), fill=(222, 212, 196), width=22)   # soft diagonal roller texture

def setup(R):
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .05, icon="send", head="इसे भेजो",
                 body="जो नए दरवाज़े\nबनवा रहा है!", acc=(215, 45, 45), fontfile=FB)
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
