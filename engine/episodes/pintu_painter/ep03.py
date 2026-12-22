"""पिंटू पेंटर · Ep 03 · "पुट्टी और प्राइमर क्यों?" (putty fills, primer seals + grips; skipping primer = patchy, more coats)
Facts (checked 22 Dec 2026):
- Putty fills minor cracks, dents and pores and levels the wall; typically 2 coats, sand after drying
  (asianpaints.com "importance of primers and putty"; birlawhite.com "which comes first putty or primer").
- Primer is the bonding layer: seals porous surfaces so paint isn't absorbed unevenly, improves adhesion,
  gives a uniform surface and reduces topcoats (asianpaints.com; angi.com "what does paint primer do").
- Recommended Indian sequence: clean/sand -> 1 coat primer -> 2 coats putty, dry, sand -> primer again -> paint
  (birlawhite.com; asianpaints.com gives putty > primer > paint). Skipping primer = uneven absorption, patchy colour,
  reduced durability (birlawhite.com; angi.com).
- Myth "putty hi primer hai": putty is a filler, primer is the primary adhesion/sealing layer, they are separate (asianpaints.com).
Usage: python3 ep03.py OUT_DIR   (AUDIO_ONLY=1 for timing only)
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from kit import *

V = os.environ.get("PINTU_VOICE", "hm_psi"); SP = float(os.environ.get("PINTU_SPEED", "1.28"))
BASE_NAME = "Painter_Ep03_PuttyPrimerKyun_HI"

def Lx(say, cap, tag, sfx=None, gap=.25, pre=0): return Line(V, say, cap, speed=SP, lang="hi", tag=tag, sfx=sfx, gap=gap, pre=pre)
LINES = [
    Lx("नई दीवार पे पेंट, कहीं गहरा, कहीं फीका? क्यों, भाई?", "पेंट कहीं गहरा, कहीं फीका? क्यों?", "hook", "hit", .15),
    Lx("मैं हूँ, पिंटू पेंटर। आज समझो, पुट्टी और प्राइमर का खेल।",
       "मैं हूँ पिंटू पेंटर। पुट्टी और प्राइमर का खेल", "intro", "whoosh"),
    Lx("प्लास्टर में छोटे छोटे छेद और गड्ढे होते हैं। पुट्टी इन्हें भरकर, दीवार चिकनी करती है।",
       "पुट्टी: छेद और गड्ढे भरकर दीवार चिकनी", "how", "pop"),
    Lx("पर दीवार स्पंज जैसी पेंट पीती है। प्राइमर उसे सील करता है, और पेंट को पकड़ देता है।",
       "प्राइमर: दीवार सील, पेंट की पकड़ मज़बूत", "prim", "pop"),
    Lx("सेव कर लो, अब सही तरीका।", "सेव कर लो: सही तरीका", "save", "tick"),
    Lx("एक, धूल साफ़ करो, हल्का घिसो, और प्राइमर का एक कोट।",
       "1. सफ़ाई, घिसाई, फिर एक कोट प्राइमर", "s1", "pop"),
    Lx("दो, पुट्टी के दो पतले कोट। सूखने दो, फिर घिसकर चिकना करो।",
       "2. पुट्टी के 2 पतले कोट, सूखने पे घिसाई", "s2", "pop"),
    Lx("तीन, फिर से प्राइमर, और उसके ऊपर पेंट के दो कोट।",
       "3. फिर प्राइमर, ऊपर पेंट के 2 कोट", "s3", "pop"),
    Lx("पुट्टी ही प्राइमर है? नहीं भाई! पुट्टी भरती है, प्राइमर सील करता है। प्राइमर नहीं, तो धब्बे, और ज़्यादा कोट।",
       "पुट्टी भरती है, प्राइमर सील करता है। दोनों ज़रूरी!", "myth", "hit"),
    Lx("ये उस दोस्त को भेजो, जिसका नया फ़्लैट पेंट हो रहा है।",
       "उस दोस्त को भेजो जिसका नया फ़्लैट पेंट हो रहा है", "cta", "chime"),
    Lx("वरना दीवार पे पेंट, कहीं गहरा, कहीं फीका…", "वरना पेंट कहीं गहरा, कहीं फीका…", "loop", None, .05),
]

PANEL = (90, 500, 990, 890)            # hero panel (y < 900, so the right rail stays clear)
TEAL = (40, 150, 150); TEAL_D = (22, 112, 116); TEAL_L = (110, 200, 196)
STEEL = (170, 180, 196); WOOD = (176, 112, 64); SAND = (214, 170, 96)

# ---------------- original props ----------------
def putty_knife(d, x, y, ang=0, s=1.0, wet=False):
    """Wide flat putty knife (blade bottom edge at x,y), optional putty load on the blade."""
    c, sn = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def rot(px, py): return (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s)
    d.polygon([rot(-80, 0), rot(80, 0), rot(50, -70), rot(-50, -70)], fill=STEEL, outline=INK, width=5)
    if wet: d.polygon([rot(-78, -2), rot(78, -2), rot(70, -18), rot(-70, -18)], fill=PUTTY, outline=INK, width=3)
    d.polygon([rot(-14, -70), rot(14, -70), rot(12, -170), rot(-12, -170)], fill=WOOD, outline=INK, width=5)

def sand_block(d, x, y, s=1.0):
    d.rounded_rectangle((x - 70 * s, y - 34 * s, x + 70 * s, y + 20 * s), 14, fill=ORANGE, outline=INK, width=5)
    d.rectangle((x - 74 * s, y + 10 * s, x + 74 * s, y + 30 * s), fill=SAND, outline=INK, width=4)
    for i in range(-60, 61, 16): d.point((x + i * s, y + 20 * s), fill=INK)

def putty_tub(d, x, y, s=1.0):
    d.polygon([(x, y), (x + 170 * s, y), (x + 150 * s, y + 160 * s), (x + 20 * s, y + 160 * s)], fill=WHITE, outline=INK, width=6)
    d.ellipse((x - 6, y - 22 * s, x + 176 * s, y + 22 * s), fill=PUTTY, outline=INK, width=6)
    d.ellipse((x + 40 * s, y - 10 * s, x + 130 * s, y + 8 * s), fill=(232, 230, 220))

def patchy_wall(fr, t, k=1.0):
    """Freshly painted wall with uneven absorption: dark and pale blotches."""
    d = fr.d
    panel(fr, PANEL, TEAL)
    import random as _r
    rr = _r.Random(3)
    for j in range(16):
        cx, cy = rr.uniform(170, 920), rr.uniform(560, 850); r = rr.uniform(40, 90)
        col = TEAL_D if j % 2 else TEAL_L
        rk = r * min(1, max(0, k * 1.6 - j * .05))
        if rk > 2: d.ellipse((cx - rk * 1.3, cy - rk, cx + rk * 1.3, cy + rk), fill=col)
    # roller still rolling at the right edge
    ry = 560 + (math.sin(t * 3) * .5 + .5) * 220
    d.rounded_rectangle((880, ry, 960, ry + 120), 18, fill=TEAL, outline=INK, width=6)
    d.line((920, ry + 120, 920, ry + 200), fill=INK, width=9)

def cans_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, CREAM)
    items = [("पुट्टी", 330), ("प्राइमर", 560), ("पेंट", 790)]
    for i, (name, x) in enumerate(items):
        ts = t0 + .3 + i * .45
        if t < ts: continue
        k = eback(min(1, (t - ts) / .3))
        y = 660 + (1 - k) * 120
        if i == 0:
            putty_tub(d, x - 85, y + 10, .95); putty_knife(d, x + 40, y - 10, 25, .55)
        else:
            paint_can(d, x - 70, y, PRIMER if i == 1 else TEAL, .95)
        fr.text((x + 5, 570), name, HB(44), INK, anchor="mm")

def cutaway(fr, t, t0, dur, stage):
    """Wall cut open: brick | plaster with pits | putty fills the pits | primer film | paint drops."""
    d = fr.d
    panel(fr, PANEL, (230, 240, 255))
    bricks(d, (110, 520, 330, 870))
    d.rectangle((330, 520, 520, 870), fill=PLASTER, outline=INK, width=5)                  # plaster slab
    pit_y = [560, 625, 690, 755, 820]
    k = min(1, max(0, (t - t0 - .4) / (dur * .5)))
    # pits along the plaster face (x = 520)
    for i, py in enumerate(pit_y):
        r = 22 + (i % 2) * 10
        d.pieslice((520 - r, py - r, 520 + r, py + r), 90, 270, fill=(230, 240, 255), outline=INK, width=4)
    if stage >= 1:                                                                          # putty fills
        kk = k if stage == 1 else 1
        for i, py in enumerate(pit_y):
            r = (22 + (i % 2) * 10) * min(1, kk * 1.4 - i * .08)
            if r > 1: d.pieslice((520 - r, py - r, 520 + r, py + r), 90, 270, fill=PUTTY)
        w = 46 * kk
        d.rectangle((520, 520, 520 + w, 870), fill=PUTTY, outline=INK, width=4)
        if stage == 1:
            putty_knife(d, 545 + w, 540 + 300 * kk, -90, .7, wet=True)
    if stage >= 2:                                                                          # primer film
        kk = k
        h = 350 * kk
        d.rectangle((566, 520, 590, 520 + h), fill=PRIMER, outline=INK, width=4)
        for j in range(5):                                                                  # paint drops grip the primer
            ph = (t * 1.1 + j * .2) % 1
            cx = 760 - ph * 160; cy = 560 + j * 65
            if cx > 600: drop(d, cx, cy, 14, TEAL)
            else: d.ellipse((592, cy - 14, 612, cy + 14), fill=TEAL, outline=INK, width=3)
    if stage == 0:
        for j in range(4):                                                                  # paint soaks into pits
            ph = (t * 1.1 + j * .25) % 1
            drop(d, 720 - ph * 190, pit_y[j + 1], 14, TEAL)
    if stage == 1:
        label(fr, (640, 540), "छेद, गड्ढे", 38, INK, WHITE)
        if t > t0 + dur * .5: label(fr, (640, 610), "पुट्टी भरती है", 38, GREEN, WHITE)
        if t > t0 + dur * .75: label(fr, (640, 680), "दीवार चिकनी", 38, INK, WHITE)
    if stage == 2:
        label(fr, (640, 540), "प्राइमर = सील", 38, NAVY, WHITE)
        if t > t0 + dur * .5: label(fr, (640, 790), "पेंट की पकड़", 38, GREEN, WHITE)
    label(fr, (120, 812), "ईंट", 32, BRICK2, WHITE); label(fr, (345, 812), "प्लास्टर", 32, INK, WHITE)

def sponge_scene(fr, t, t0, dur):
    """Magnified plaster = sponge: paint drops vanish into pores unevenly; then primer film covers and drops sit evenly."""
    d = fr.d
    panel(fr, PANEL, (255, 240, 220))
    d.ellipse((300, 525, 860, 875), fill=PLASTER, outline=INK, width=8)
    import random as _r
    rr = _r.Random(9)
    pores = [(rr.uniform(360, 800), rr.uniform(580, 830), rr.uniform(10, 26)) for _ in range(26)]
    sealed = t > t0 + dur * .5
    for (px, py, r) in pores:
        d.ellipse((px - r, py - r * .7, px + r, py + r * .7), fill=(120, 116, 110))
    if sealed:
        kk = eout(min(1, (t - t0 - dur * .5) / .5))
        d.ellipse((300 + 8, 525 + 8, 300 + 8 + (552) * kk, 875 - 8), fill=PRIMER)
        d.ellipse((300, 525, 860, 875), outline=INK, width=8)
    for j in range(5):
        ph = (t * 1.3 + j * .2) % 1
        cx = 400 + j * 90
        if not sealed:
            if ph < .6: drop(d, cx, 520 + ph * 260, 16, TEAL)
            else: d.ellipse((cx - 10 * (1 - ph) * 2.5, 680, cx + 10 * (1 - ph) * 2.5, 690), fill=TEAL_D)
        else:
            drop(d, cx, 520 + min(ph, .6) * 260, 16, TEAL)
    label(fr, (120, 530), "स्पंज जैसी दीवार", 36, INK, WHITE)
    if not sealed and t > t0 + dur * .25: label(fr, (620, 820), "पेंट पी गई", 36, RED, WHITE)
    if sealed: label(fr, (620, 820), "प्राइमर ने सील किया", 36, GREEN, WHITE)

def sand_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (255, 236, 214))
    d.rectangle((140, 540, 940, 860), fill=PLASTER, outline=INK, width=6)
    k = min(1, max(0, (t - t0 - .3) / (dur * .45)))
    sx = 260 + 560 * k + math.sin(t * 22) * 18
    d.rectangle((140, 540, max(140, sx - 70), 700), fill=(196, 194, 188))
    sand_block(d, sx, 620, 1.0)
    for j in range(10):                                                                     # dust puffs
        ph = (t * 1.6 + j * .1) % 1
        d.ellipse((sx - 60 + j * 12, 660 + ph * 120, sx - 50 + j * 12, 670 + ph * 120), fill=(225, 222, 214))
    k2 = min(1, max(0, (t - t0 - dur * .55) / (dur * .4)))
    if k2 > 0:
        d.rectangle((140, 710, 140 + 800 * k2, 860), fill=PRIMER, outline=INK, width=4)
        d.rounded_rectangle((120 + 800 * k2, 700, 180 + 800 * k2, 870), 18, fill=PRIMER, outline=INK, width=6)
    label(fr, (160, 552), "धूल साफ़, हल्की घिसाई", 34, INK, WHITE) if t > t0 + .4 else None
    if k2 > .3: label(fr, (560, 800), "प्राइमर: 1 कोट", 34, NAVY, WHITE)

def putty_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (232, 246, 236))
    d.rectangle((140, 540, 940, 860), fill=PRIMER, outline=INK, width=6)
    for (cx, cy) in [(260, 620), (430, 760), (620, 640), (800, 780)]:                     # dents
        d.ellipse((cx - 26, cy - 16, cx + 26, cy + 16), fill=(186, 190, 196), outline=INK, width=3)
    for coat in range(2):
        ts = t0 + .3 + coat * dur * .38
        k = min(1, max(0, (t - ts) / (dur * .34)))
        if k <= 0: continue
        y0 = 560 + coat * 150
        d.rectangle((150, y0, 150 + 780 * k, y0 + 140), fill=(236, 230, 214) if coat == 0 else WHITE, outline=(150, 150, 150), width=3)
        if k < 1: putty_knife(d, 170 + 780 * k, y0 + 140, -12, .8, wet=True)
        if k >= 1: label(fr, (170, y0 + 44), f"कोट {coat + 1}", 34, INK, WHITE)
    if t > t0 + dur * .82:
        sand_block(d, 760 + math.sin(t * 22) * 20, 640, .9)
        label(fr, (520, 800), "सूखने पे घिसाई", 34, GREEN, WHITE)

def layers_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, CREAM)
    rows = [("प्लास्टर", PLASTER, INK), ("प्राइमर", PRIMER, INK), ("पुट्टी 2 कोट", PUTTY, INK),
            ("प्राइमर", PRIMER, INK), ("पेंट कोट 1", TEAL_L, INK), ("पेंट कोट 2", TEAL, WHITE)]
    for i, (nm, col, fg) in enumerate(rows):
        ts = t0 + .2 + i * .32 if i >= 3 else t0 - 1
        k = eout(min(1, max(0, (t - ts) / .35)))
        if k <= 0: continue
        y = 840 - i * 52
        d.rounded_rectangle((300, y, 300 + 560 * k, y + 46), 12, fill=col, outline=INK, width=4)
        if k > .8: fr.text((320, y + 2), nm, HB(34), fg)
    if t > t0 + dur * .7: label(fr, (130, 530), "बराबर रंग", 38, GREEN, WHITE)

def myth_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (255, 236, 236))
    fr.text((130, 528), "पुट्टी ही प्राइमर है", HB(50), INK)
    if t > t0 + .8: fx.strike(d, t, t0 + .8, (122, 566), (560, 560), col=RED, width=14)
    cols = [("पुट्टी", "भरती है", PUTTY, 320), ("प्राइमर", "सील करता है", PRIMER, 660)]
    for i, (nm, what, col, x) in enumerate(cols):
        ts = t0 + 1.3 + i * .6
        if t < ts: continue
        k = eback(min(1, (t - ts) / .35))
        y = 620 + (1 - k) * 60
        d.rounded_rectangle((x, y, x + 310, y + 150), 24, fill=col, outline=INK, width=6)
        fr.text((x + 155, y + 46), nm, HB(46), INK, anchor="mm")
        fr.text((x + 155, y + 108), what, HB(38), NAVY, anchor="mm")
    if t > t0 + dur * .62:
        fx.verdict_pill(fr, t, t0 + dur * .62, "दोनों ज़रूरी", (500, 800), size=44, bg=GREEN, fg=WHITE, font=HB)

def scene(fr, t, R):
    fr.img = BG.copy(); fr.d = ImageDraw.Draw(fr.img)
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0; dur = (L.t1 - L.t0) if L else 2
    header(fr, ep="एपिसोड 3")
    heads = {"hook": "पेंट में धब्बे क्यों?", "intro": "पुट्टी और प्राइमर", "how": "पुट्टी क्या करती है?",
             "prim": "प्राइमर क्या करता है?", "save": "प्राइमर क्या करता है?", "s1": "1: सफ़ाई और प्राइमर",
             "s2": "2: पुट्टी के 2 कोट", "s3": "3: प्राइमर, फिर पेंट", "myth": "पुट्टी ही प्राइमर?",
             "cta": "पेंट में धब्बे क्यों?", "loop": "पेंट में धब्बे क्यों?"}
    hl_t0 = 0 if tag == "hook" else (R.T("prim") if tag == "save" else t0)
    headline(fr, t, hl_t0, heads[tag], hi=("धब्बे", "पुट्टी", "प्राइमर", "प्राइमर?", "पेंट"))
    if tag in ("hook", "cta", "loop"):
        patchy_wall(fr, t, min(1, t / .5) if tag == "hook" else 1.0)
        if tag == "hook" and t > .4: label(fr, (130, 520), "क्यों?", 44, RED, WHITE)
    elif tag == "intro": cans_scene(fr, t, t0, dur)
    elif tag == "how": cutaway(fr, t, t0, dur, 1)
    elif tag in ("prim", "save"): sponge_scene(fr, t, R.T("prim"), R.line("prim").t1 - R.T("prim"))
    elif tag == "s1": sand_scene(fr, t, t0, dur)
    elif tag == "s2": putty_scene(fr, t, t0, dur)
    elif tag == "s3": layers_scene(fr, t, t0, dur)
    elif tag == "myth": myth_scene(fr, t, t0, dur)
    if tag not in ("save",) and L and tag != "hook":
        roller_wipe(fr, t, t0, PANEL, SCENE_BG[LINES.index(L) % len(SCENE_BG)])
    mood = "shock" if tag in ("hook", "prim", "myth") else "happy"
    arm = "thumb" if tag in ("save", "s3", "cta") else "roller"
    draw_pintu(fr, t, R, (58, 748), .8, mood, arm)
    if tag == "save": chip(fr, t, t0, "सेव कर लो: सही तरीका", "save", y=900, dur=max(1.6, dur + .25), slide=20)

R = make_reel(BASE_NAME, LINES, seed=2023)
R.music_style = "xray"
R.nat_speed = float(os.environ.get("PINTU_NAT_SPEED", "1.1"))   # gentle pace-up for the Parler voice
BG = Image.new("RGB", (W, H), (150, 200, 255))
_d = ImageDraw.Draw(BG)
for i in range(0, W, 60): _d.line((i, 0, i - 400, H), fill=(138, 190, 250), width=22)   # soft diagonal roller texture

def setup(R):
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .05, icon="send", head="दोस्त को भेजो",
                 body="जिसका नया फ़्लैट\nपेंट हो रहा है!", acc=(215, 45, 45), fontfile=FB)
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
