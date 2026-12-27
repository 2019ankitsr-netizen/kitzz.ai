"""पिंटू पेंटर · Ep 08 · "मैट या ग्लॉस?" (paint sheen: matt vs eggshell/satin vs semi-gloss/gloss)
Structure: normal B4 (comparison topic, not the upgrade format; Ep06 was the last upgrade episode).
Facts (checked 27 Dec 2026):
- Sheen ladder, least to most reflective: flat/matt, eggshell, satin, semi-gloss, gloss
  (sherwin-williams.com "choose a paint sheen"; acehardware.com "paint finishes explained"; diy.com "choosing a paint finish").
- Higher sheen reflects more light, so it draws the eye to dents, patches and roller marks; matt reflects little
  light and hides flaws (sherwin-williams.com; acehardware.com; diy.com: gloss only on smooth or sanded surfaces).
- Durability / washability rises with sheen: matt = gentle cleaning only (can burnish when scrubbed), eggshell = light
  wiping, satin = easy to wipe, semi-gloss = scrubbable, gloss = easiest to clean (acehardware.com; sherwin-williams.com; diy.com).
- Where: matt = ceilings, low-traffic rooms, walls with imperfections; eggshell/satin = bedrooms, living rooms, halls;
  semi-gloss/gloss = kitchens, bathrooms, doors, trim, cabinets, grills/woodwork (acehardware.com; diy.com; sherwin-williams.com).
- Myth "shiny paint makes the wall look smoother": the opposite, so smooth the wall first (diy.com; acehardware.com).
Usage: python3 ep08.py OUT_DIR   (AUDIO_ONLY=1 for timing only)
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from kit import *

V = os.environ.get("PINTU_VOICE", "hm_psi"); SP = float(os.environ.get("PINTU_SPEED", "1.28"))
BASE_NAME = "Painter_Ep08_MattVsGloss_HI"

def Lx(say, cap, tag, sfx=None, gap=.22, pre=0): return Line(V, say, cap, speed=SP, lang="hi", tag=tag, sfx=sfx, gap=gap, pre=pre)
LINES = [
    Lx("चमकदार पेंट लगाया, और दीवार का हर गड्ढा दिखने लगा? क्यों?", "चमकदार पेंट, हर गड्ढा दिखा? क्यों?", "hook", "hit", .15),
    Lx("मैं हूँ, पिंटू पेंटर। आज, मैट और ग्लॉस का फ़र्क।",
       "मैं हूँ पिंटू पेंटर। मैट या ग्लॉस?", "intro", "whoosh"),
    Lx("ग्लॉस की सतह, शीशे जैसी चिकनी। रोशनी एक ही दिशा में लौटती है, तो हर उभार और गड्ढा चमक जाता है।",
       "ग्लॉस: शीशे जैसी, हर गड्ढा चमके", "how", "pop"),
    Lx("मैट की सतह पे, बारीक खुरदुरापन। रोशनी चारों तरफ़ बिखर जाती है, तो कमियाँ छुप जाती हैं।",
       "मैट: रोशनी बिखरे, कमी छुपे", "how2", "pop"),
    Lx("सेव कर लो। अब, कहाँ, कौन सा पेंट।", "सेव कर लो: कहाँ कौन सा", "save", "tick"),
    Lx("एक, छत और ऊबड़ खाबड़ दीवार पे, मैट। कमियाँ छुपाता है। बस, इसे ज़ोर से मत रगड़ो।",
       "1. छत, ऊबड़ दीवार: मैट", "s1", "pop"),
    Lx("दो, बेडरूम और ड्रॉइंग रूम में, एग शेल, या सैटिन। थोड़ी सी चमक, और गीले कपड़े से पोंछ सकते हो।",
       "2. बेडरूम, हॉल: एगशेल या सैटिन", "s2", "pop"),
    Lx("तीन, किचन, बाथरूम, दरवाज़े और ग्रिल पे, सेमी ग्लॉस या ग्लॉस। सबसे मज़बूत, और आसानी से धुलता है।",
       "3. किचन, बाथरूम, दरवाज़ा: ग्लॉस", "s3", "pop"),
    Lx("चमकदार पेंट से दीवार चिकनी दिखेगी? उल्टा! चमक हर गड्ढा दिखाती है। ग्लॉस से पहले, पुट्टी से दीवार एकदम चिकनी करो।",
       "चमक = चिकनी दीवार? उल्टा!", "myth", "hit"),
    Lx("ये उसे भेजो, जो अभी पेंट की फ़िनिश चुन रहा है।",
       "उसे भेजो जो फ़िनिश चुन रहा है", "cta", "chime"),
    Lx("वरना, चमकदार पेंट, और फिर हर गड्ढा…", "वरना चमकदार पेंट, फिर हर गड्ढा…", "loop", None, .05),
]

PANEL = (90, 500, 990, 890)            # hero panel (y < 900, so the right rail stays clear)
WALL = (120, 190, 200); WALL_HI = (210, 246, 250); WALL_SH = (84, 142, 152)
MATT = (226, 132, 120); LAMP = (255, 220, 90); RAY = (255, 236, 120)
SHEENS = [("मैट", 0.0), ("एगशेल", .25), ("सैटिन", .5), ("सेमी ग्लॉस", .75), ("ग्लॉस", 1.0)]

# ---------------- original props ----------------
def lamp(d, x, y, s=1.0, on=True):
    """Hanging bulb with a cone shade."""
    d.line((x, y - 120 * s, x, y - 40 * s), fill=INK, width=6)
    d.polygon([(x - 50 * s, y), (x + 50 * s, y), (x + 22 * s, y - 44 * s), (x - 22 * s, y - 44 * s)], fill=(60, 70, 110), outline=INK, width=5)
    d.ellipse((x - 24 * s, y - 14 * s, x + 24 * s, y + 30 * s), fill=LAMP if on else (200, 200, 200), outline=INK, width=4)

def dented_wall(d, box, sheen=1.0, t=0.0, dents=((.25, .35), (.6, .62), (.8, .3), (.4, .78))):
    """Front view of a wall with shallow dents. With high sheen each dent gets a bright glint + dark crescent;
    with matt they almost vanish."""
    x0, y0, x1, y1 = box
    base = tuple(int(WALL[i] * (1 - .15 * sheen) + MATT[i] * 0) for i in range(3))
    d.rectangle(box, fill=base, outline=INK, width=6)
    if sheen > .05:   # broad glare streak (gloss reflects like a mirror)
        gx = x0 + (x1 - x0) * (.55 + .05 * math.sin(t * 2))
        a = sheen
        col = tuple(int(base[i] + (WALL_HI[i] - base[i]) * a * .8) for i in range(3))
        d.polygon([(gx - 60, y0 + 6), (gx + 10, y0 + 6), (gx - 90, y1 - 6), (gx - 160, y1 - 6)], fill=col)
    for (fx_, fy_) in dents:
        cx = x0 + (x1 - x0) * fx_; cy = y0 + (y1 - y0) * fy_; r = 34
        if sheen > .05:
            sh = tuple(int(base[i] + (WALL_SH[i] - base[i]) * sheen) for i in range(3))
            hi = tuple(int(base[i] + (255 - base[i]) * sheen) for i in range(3))
            d.chord((cx - r, cy - r * .8, cx + r, cy + r * .8), 200, 340, fill=sh)
            d.chord((cx - r * .8, cy - r * .6, cx + r * .8, cy + r * .7), 20, 160, fill=hi)
        else:
            d.ellipse((cx - r, cy - r * .8, cx + r, cy + r * .8), outline=tuple(int(c * .96) for c in base), width=2)

def surface_profile(d, x0, x1, y, rough=0.0, col=WALL):
    """Magnified side cut of a paint film: perfectly flat (gloss) or with tiny bumps (matt)."""
    pts = [(x0, y + 60)]
    n = 40
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        bump = rough * (10 * math.sin(i * 2.1) + 7 * math.sin(i * 5.3 + 1))
        pts.append((x, y - bump))
    pts.append((x1, y + 60))
    d.polygon(pts, fill=col, outline=INK, width=5)
    d.rectangle((x0, y + 60, x1, y + 110), fill=PLASTER, outline=INK, width=5)

def ray(d, p0, p1, k=1.0, col=RAY, width=9):
    x = p0[0] + (p1[0] - p0[0]) * k; y = p0[1] + (p1[1] - p0[1]) * k
    d.line((p0[0], p0[1], x, y), fill=INK, width=width + 6)
    d.line((p0[0], p0[1], x, y), fill=col, width=width)
    if k >= 1:  # arrow head drawn as a triangle (no glyphs)
        ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
        a1 = (x - 26 * math.cos(ang - .45), y - 26 * math.sin(ang - .45)); a2 = (x - 26 * math.cos(ang + .45), y - 26 * math.sin(ang + .45))
        d.polygon([(x, y), a1, a2], fill=col, outline=INK, width=3)

def swatch(fr, x, y, w, h, sheen, name, size=34):
    d = fr.d
    d.rounded_rectangle((x, y, x + w, y + h), 14, fill=MATT, outline=INK, width=5)
    if sheen > 0:
        hi = tuple(int(MATT[i] + (255 - MATT[i]) * sheen * .85) for i in range(3))
        d.polygon([(x + w * .55, y + 6), (x + w * .8, y + 6), (x + w * .45, y + h - 6), (x + w * .2, y + h - 6)], fill=hi)
    fr.text((x + w / 2, y + h + 30), name, HB(size), INK, anchor="mm")

def cloth(d, x, y, s=1.0, col=(120, 200, 255)):
    d.rounded_rectangle((x - 60 * s, y - 40 * s, x + 60 * s, y + 40 * s), 18, fill=col, outline=INK, width=5)
    for k in (-20, 0, 20): d.line((x - 44 * s, y + k * s, x + 44 * s, y + k * s), fill=(90, 170, 230), width=4)

def room_icon(d, kind, x, y, s=1.0):
    if kind == "ceiling":
        d.rectangle((x - 110 * s, y - 70 * s, x + 110 * s, y - 40 * s), fill=(250, 250, 244), outline=INK, width=5)
        lamp(d, x, y + 40 * s, .7 * s)
    elif kind == "bed":
        d.rounded_rectangle((x - 110 * s, y, x + 110 * s, y + 60 * s), 10, fill=(150, 110, 200), outline=INK, width=5)
        d.rounded_rectangle((x - 110 * s, y - 70 * s, x - 80 * s, y + 80 * s), 8, fill=(140, 90, 60), outline=INK, width=5)
        d.rounded_rectangle((x - 70 * s, y - 26 * s, x - 10 * s, y + 4 * s), 10, fill=WHITE, outline=INK, width=4)
    elif kind == "sofa":
        d.rounded_rectangle((x - 110 * s, y - 40 * s, x + 110 * s, y + 50 * s), 18, fill=(240, 150, 60), outline=INK, width=5)
        d.rounded_rectangle((x - 90 * s, y - 70 * s, x + 90 * s, y), 16, fill=(250, 180, 90), outline=INK, width=5)
    elif kind == "tap":
        d.rectangle((x - 110 * s, y + 20 * s, x + 110 * s, y + 70 * s), fill=(200, 220, 230), outline=INK, width=5)
        d.line((x, y + 20 * s, x, y - 50 * s), fill=STEELC, width=14); d.line((x, y - 50 * s, x + 50 * s, y - 50 * s), fill=STEELC, width=14)
        drop(d, x + 50 * s, y - 10 * s, 12)
    elif kind == "door":
        d.rounded_rectangle((x - 60 * s, y - 100 * s, x + 60 * s, y + 80 * s), 6, fill=(170, 100, 54), outline=INK, width=5)
        d.rectangle((x - 40 * s, y - 80 * s, x + 40 * s, y - 20 * s), outline=INK, width=4)
        d.ellipse((x + 30 * s, y - 6 * s, x + 46 * s, y + 10 * s), fill=SUN, outline=INK, width=3)
        d.polygon([(x - 20 * s, y - 96 * s), (x, y - 96 * s), (x - 40 * s, y + 76 * s), (x - 56 * s, y + 76 * s)], fill=(214, 150, 100))
    elif kind == "grill":
        d.rectangle((x - 90 * s, y - 90 * s, x + 90 * s, y + 80 * s), outline=INK, width=8)
        for k in range(-60, 70, 30): d.line((x + k * s, y - 90 * s, x + k * s, y + 80 * s), fill=(40, 60, 70), width=8)
STEELC = (170, 180, 196)

# ---------------- scenes ----------------
WB = (330, 540, 950, 870)
def hook_scene(fr, t, k=1.0):
    d = fr.d
    panel(fr, PANEL, (232, 240, 255))
    dented_wall(d, WB, sheen=1.0, t=t)
    lamp(d, 860, 620, .9)
    if t > .3:
        for (fx_, fy_) in ((.25, .35), (.6, .62), (.4, .78)):
            cx = WB[0] + (WB[2] - WB[0]) * fx_; cy = WB[1] + (WB[3] - WB[1]) * fy_
            rr = 48 + 6 * math.sin(t * 8)
            d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=RED, width=7)
        label(fr, (350, 548), "हर गड्ढा दिखे", 40, RED, WHITE)

def intro_scene(fr, t, t0, dur):
    panel(fr, PANEL, CREAM)
    w = 116; gap = 12; x = 334
    for i, (name, sh) in enumerate(SHEENS):
        ts = t0 + .3 + i * .3
        if t < ts: continue
        k = eback(min(1, (t - ts) / .3)); y = 640 + (1 - k) * 120
        swatch(fr, x + i * (w + gap), y, w, 140, sh, name, 26 if len(name) > 5 else 30)
    if t > t0 + 1.6:
        fr.text((340, 580), "कम चमक", HB(36), NAVY, anchor="lm")
        fr.text((960, 580), "ज़्यादा चमक", HB(36), RED, anchor="rm")
        fr.d.line((500, 584, 740, 584), fill=NAVY, width=6)
        fr.d.polygon([(740, 570), (740, 598), (764, 584)], fill=NAVY)

def how_scene(fr, t, t0, dur, rough=0.0):
    """Light hits the film: gloss = one mirror ray back, matt = scattered short rays."""
    d = fr.d
    panel(fr, PANEL, (230, 240, 255) if rough == 0 else (255, 240, 226))
    a = t - t0
    surface_profile(d, 330, 950, 760, rough=rough, col=WALL if rough == 0 else MATT)
    lamp(d, 420, 620, .9)
    hit = (640, 760 - (0 if rough == 0 else 6))
    k_in = min(1, a / .7)
    ray(d, (450, 650), hit, k_in)
    if k_in >= 1:
        k_out = min(1, (a - .7) / .6)
        if rough == 0:
            ray(d, hit, (850, 610), k_out, col=WHITE)
            if a > 1.5: label(fr, (680, 548), "एक दिशा", 40, NAVY, WHITE)
            if a > dur * .55:   # dent: the same mirror ray jumps -> visible glint
                d.chord((560, 730, 720, 790), 0, 180, fill=(200, 236, 246))
                label(fr, (360, 548), "उभार चमके", 38, RED, WHITE)
        else:
            for ang in (-150, -120, -90, -60, -30):
                ex = hit[0] + 120 * math.cos(math.radians(ang)); ey = hit[1] + 120 * math.sin(math.radians(ang))
                ray(d, hit, (ex, ey), k_out, col=WHITE, width=6)
            if a > 1.5: label(fr, (680, 548), "चारों तरफ़", 40, NAVY, WHITE)
            if a > dur * .55: label(fr, (360, 548), "कमी छुपे", 38, GREEN, WHITE)
    fr.text((340, 850), "ग्लॉस की सतह" if rough == 0 else "मैट की सतह", HB(34), INK, anchor="lm")

def s1_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (232, 246, 236))
    a = t - t0
    sh = max(0, 1 - a / (dur * .4))      # wall goes from shiny to matt: the dents fade
    dented_wall(d, (330, 560, 950, 760), sheen=sh, t=t)
    room_icon(d, "ceiling", 470, 830, .8)
    if a > dur * .45: label(fr, (620, 790), "मैट", 44, GREEN, WHITE)
    if a > dur * .7:   # don't scrub hard
        cloth(d, 820, 700 + math.sin(t * 10) * 20, .8)
        fx.strike(d, t, t0 + dur * .7, (760, 650), (880, 760), col=RED, width=12)

def s2_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (240, 232, 255))
    a = t - t0
    room_icon(d, "bed", 470, 640, .9); room_icon(d, "sofa", 790, 650, .8)
    swatch(fr, 360, 730, 150, 90, .25, "एगशेल", 30)
    swatch(fr, 560, 730, 150, 90, .5, "सैटिन", 30)
    if a > dur * .5:
        cx = 635 + math.sin(t * 6) * 50
        cloth(d, cx, 775, .7)
        label(fr, (740, 760), "पोंछ लो", 38, GREEN, WHITE)

def s3_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (255, 236, 220))
    a = t - t0
    items = [("tap", 420, "किचन"), ("door", 640, "दरवाज़ा"), ("grill", 850, "ग्रिल")]
    for i, (kind, x, name) in enumerate(items):
        ts = t0 + .2 + i * .45
        if t < ts: continue
        k = eback(min(1, (t - ts) / .3))
        room_icon(d, kind, x, 700 + (1 - k) * 80, .85)
        fr.text((x, 820), name, HB(36), INK, anchor="mm")
    if a > dur * .55:
        label(fr, (360, 530), "धुलता है", 40, GREEN, WHITE)
        label(fr, (620, 530), "सबसे मज़बूत", 40, NAVY, WHITE)

def myth_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (255, 236, 236))
    a = t - t0
    fr.text((130, 530), "चमक = चिकनी?", HB(48), INK)
    if a > .9: fx.strike(d, t, t0 + .9, (122, 566), (440, 560), col=RED, width=14)
    if a < dur * .55:
        dented_wall(d, (470, 600, 950, 870), sheen=1.0, t=t)
        if a > 1.4: fx.verdict_pill(fr, t, t0 + 1.4, "उल्टा!", (600, 640), size=54, bg=RED, fg=WHITE, font=HB)
    else:   # putty smooths the wall first
        b = (470, 600, 950, 870)
        k = min(1, (a - dur * .55) / (dur * .3))
        dented_wall(d, b, sheen=1.0, t=t, dents=((.25, .35), (.6, .62), (.8, .3), (.4, .78)) if k < 1 else ())
        d.rectangle((b[0] + 4, b[1] + 4, b[0] + 4 + (b[2] - b[0] - 8) * k, b[3] - 4), fill=PUTTY)
        scraper(d, b[0] + 30 + (b[2] - b[0] - 60) * k, 720, -20, .9)
        label(fr, (480, 640), "पहले पुट्टी", 40, GREEN, WHITE)

def scene(fr, t, R):
    fr.img = BG.copy(); fr.d = ImageDraw.Draw(fr.img)
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0; dur = (L.t1 - L.t0) if L else 2
    header(fr, ep="एपिसोड 8")
    heads = {"hook": "हर गड्ढा क्यों दिखा?", "intro": "मैट या ग्लॉस?", "how": "ग्लॉस: शीशे जैसा",
             "how2": "मैट: रोशनी बिखरे", "save": "मैट: रोशनी बिखरे", "s1": "1: छत पे मैट",
             "s2": "2: कमरे में सैटिन", "s3": "3: किचन में ग्लॉस", "myth": "चमक = चिकनी?",
             "cta": "हर गड्ढा क्यों दिखा?", "loop": "हर गड्ढा क्यों दिखा?"}
    hl_t0 = 0 if tag == "hook" else (R.T("how2") if tag == "save" else t0)
    headline(fr, t, hl_t0, heads[tag], hi=("गड्ढा", "मैट", "ग्लॉस", "सैटिन", "चमक", "क्यों"))
    if tag in ("hook", "cta", "loop"):
        hook_scene(fr, t, min(1, t / .5) if tag == "hook" else 1.0)
        if tag == "hook" and t > .4: label(fr, (140, 540), "क्यों?", 44, RED, WHITE)
    elif tag == "intro": intro_scene(fr, t, t0, dur)
    elif tag == "how": how_scene(fr, t, t0, dur, 0.0)
    elif tag in ("how2", "save"): how_scene(fr, t, R.T("how2"), R.line("how2").t1 - R.T("how2"), 1.0)
    elif tag == "s1": s1_scene(fr, t, t0, dur)
    elif tag == "s2": s2_scene(fr, t, t0, dur)
    elif tag == "s3": s3_scene(fr, t, t0, dur)
    elif tag == "myth": myth_scene(fr, t, t0, dur)
    if tag not in ("save",) and L and tag != "hook":
        roller_wipe(fr, t, t0, PANEL, SCENE_BG[LINES.index(L) % len(SCENE_BG)])
    mood = "shock" if tag in ("hook", "how", "myth") else "happy"
    arm = "thumb" if tag in ("save", "s3", "cta") else "roller"
    draw_pintu(fr, t, R, (58, 748), .8, mood, arm)
    if tag == "save": chip(fr, t, t0, "सेव कर लो: कहाँ कौन सा", "save", y=900, dur=max(1.6, dur + .25), slide=20)

R = make_reel(BASE_NAME, LINES, seed=2028)
R.music_style = "xray"
R.nat_speed = float(os.environ.get("PINTU_NAT_SPEED", "1.18"))   # gentle pace-up for the Parler voice
BG = Image.new("RGB", (W, H), (190, 226, 250))
_d = ImageDraw.Draw(BG)
for i in range(0, W + 400, 60): _d.line((i, 0, i - 400, H), fill=(176, 214, 242), width=22)   # soft diagonal roller texture

def setup(R):
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .05, icon="send", head="इसे भेजो",
                 body="जो फ़िनिश\nचुन रहा है!", acc=(215, 45, 45), fontfile=FB)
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
