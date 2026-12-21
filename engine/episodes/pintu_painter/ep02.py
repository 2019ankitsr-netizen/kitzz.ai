"""पिंटू पेंटर · Ep 02 · "डिस्टेंपर, इमल्शन या इनेमल?" (what each paint is, washable or not, where to use it)
Facts (checked 21 Dec 2026):
- Every paint = pigment/filler powder + a binder that holds it to the wall.
- Distemper: water-based chalk/lime + small amount of binder (glue/acrylic); cheapest, matt, not washable,
  marks and chalks easily; suits ceilings, dry low-traffic rooms, rentals (bergerpaints.com distemper vs emulsion;
  housing.com; aapkapainter.com). Low-quality high-pigment finishes chalk (asianpaints chalking guide).
- Emulsion: water-based with acrylic/vinyl polymer binder; washable, wipeable; living rooms, kids' rooms,
  kitchens/bathrooms (bergerpaints.com; housing.com; aapkapainter.com).
  Brief said "enamel for kitchen" -> corrected: kitchen WALLS get washable emulsion; enamel is for wood/metal.
- Enamel: usually oil-based (water-based exists), hard glossy, very cleanable; doors, frames, grills, gates,
  furniture; not recommended for walls (angi.com enamel guide; aapkapainter.com).
- Typical life: distemper ~3-4 yrs, emulsion ~5-6 yrs (housing.com; aapkapainter.com 2-4 vs 4-7).
Usage: python3 ep01.py OUT_DIR   (AUDIO_ONLY=1 for timing only)
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from kit import *

V = os.environ.get("PINTU_VOICE", "hm_psi"); SP = float(os.environ.get("PINTU_SPEED", "1.28"))
BASE_NAME = "Painter_Ep02_DistemperEmulsionEnamel_HI"

def Lx(say, cap, tag, sfx=None, gap=.25, pre=0): return Line(V, say, cap, speed=SP, lang="hi", tag=tag, sfx=sfx, gap=gap, pre=pre)
LINES = [
    Lx("दीवार को हाथ लगाया, और रंग हाथ पे आ गया? क्यों, भाई?", "हाथ लगाया, रंग हाथ पे आ गया? क्यों?", "hook", "hit", .15),
    Lx("मैं हूँ, पिंटू पेंटर। आज तीन डिब्बे खोलेंगे: डिस्टेंपर, इमल्शन, इनेमल।",
       "मैं हूँ पिंटू पेंटर। डिस्टेंपर, इमल्शन, इनेमल", "intro", "whoosh"),
    Lx("देखो, हर पेंट में दो चीज़ें हैं: रंग का पाउडर, और चिपकाने वाला गोंद।",
       "हर पेंट = रंग का पाउडर + गोंद (बाइंडर)", "how", "pop"),
    Lx("सस्ते डिस्टेंपर में चॉक ज़्यादा, गोंद कम। इसलिए रंग हाथ पे आता है, और धुलता नहीं।",
       "डिस्टेंपर: चॉक ज़्यादा, गोंद कम। धुलता नहीं", "dist", "pop"),
    Lx("सेव कर लो, अब बताता हूँ कहाँ क्या लगाना है।", "सेव कर लो: कहाँ क्या लगाना है", "save", "tick"),
    Lx("एक, डिस्टेंपर। सबसे सस्ता। छत, स्टोर रूम, किराए का कमरा।",
       "1. डिस्टेंपर: छत, स्टोर रूम, किराए का कमरा", "s1", "pop"),
    Lx("दो, इमल्शन। इसमें ऐक्रेलिक गोंद है, तो धुल जाता है। कमरे और किचन की दीवार।",
       "2. इमल्शन: धुल जाता है। कमरे, किचन की दीवार", "s2", "pop"),
    Lx("तीन, इनेमल। अक्सर तेल वाला, सख़्त और चमकदार। दीवार नहीं, ग्रिल, गेट और दरवाज़े।",
       "3. इनेमल: सख़्त, चमकदार। ग्रिल, गेट, दरवाज़े", "s3", "pop"),
    Lx("सस्ता लगाओ, पैसा बचेगा? डिस्टेंपर तीन चार साल, इमल्शन पाँच छह साल चलता है।",
       "डिस्टेंपर 3-4 साल, इमल्शन 5-6 साल। सही जगह, सही पेंट!", "myth", "hit"),
    Lx("ये उन अंकल को भेजो, जो बोलते हैं, सस्ता वाला लगा दो।",
       "उन अंकल को भेजो जो बोलते हैं: सस्ता वाला लगा दो", "cta", "chime"),
    Lx("क्योंकि अगर रंग हाथ पे आ गया, तो…", "क्योंकि अगर रंग हाथ पे आ गया, तो…", "loop", None, .05),
]


PANEL = (90, 500, 990, 890)            # hero panel (y < 900, so the right rail stays clear)
PEACH = (255, 190, 150); CHALK = (245, 242, 232); GLUE = (250, 200, 60); SKIN = (228, 166, 122)
STEEL = (90, 100, 120); WOOD = (176, 112, 64); WOOD2 = (150, 90, 50)

def hand(d, x, y, s=1.0, powder=0.0):
    """Original flat open hand (palm up-ish), optional chalk powder on the fingertips."""
    def R(b, r): d.rounded_rectangle([x + b[0] * s, y + b[1] * s, x + b[2] * s, y + b[3] * s], r * s, fill=SKIN, outline=INK, width=6)
    for i, (fx_, fh) in enumerate([(0, 120), (34, 140), (68, 132), (102, 112)]):
        R((fx_, -fh, fx_ + 32, 20), 16)
        if powder > 0:
            d.rounded_rectangle([x + fx_ * s + 5, y - fh * s + 5, x + (fx_ + 27) * s, y + (-fh + 28 + 30 * powder) * s], 12 * s, fill=CHALK)
    R((-6, 0, 140, 120), 40)
    d.rounded_rectangle([x - 48 * s, y + 18 * s, x + 4 * s, y + 52 * s], 16 * s, fill=SKIN, outline=INK, width=6)   # thumb
    d.rectangle([x + 2 * s, y + 10 * s, x + 132 * s, y + 30 * s], fill=SKIN)

def powder_wall(fr, t, swipe=1.0, pw=1.0):
    """Peach distemper wall; a hand swipes it and comes away powdery, chalk falls."""
    d = fr.d; x0, y0, x1, y1 = PANEL
    panel(fr, PANEL, PEACH)
    import random as _r
    rr = _r.Random(5)
    for j in range(60):                                   # chalky texture specks
        px, py = rr.uniform(120, 960), rr.uniform(530, 870); d.ellipse((px - 3, py - 3, px + 3, py + 3), fill=(255, 214, 186))
    k = eout(min(1, swipe))
    sx = 420 + 330 * k
    d.rounded_rectangle((420, 600, max(440, sx + 40), 690), 40, fill=(250, 226, 206))   # rubbed streak
    hand(d, sx, 690, 1.0, powder=k * pw)
    for j in range(int(14 * k * pw)):                     # falling chalk
        ph = (t * 1.2 + j * .13) % 1
        cx = sx + 10 + (j * 37) % 130; cy = 720 + ph * 150
        d.ellipse((cx - 6, cy - 6, cx + 6, cy + 6), fill=CHALK, outline=(200, 196, 186))

def cans_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, CREAM)
    items = [("डिस्टेंपर", PEACH, 330), ("इमल्शन", SKY, 560), ("इनेमल", RED, 790)]
    for i, (name, col, x) in enumerate(items):
        ts = t0 + .3 + i * .45
        if t < ts: continue
        k = eback(min(1, (t - ts) / .3))
        y = 640 + (1 - k) * 120
        paint_can(d, x - 70, y, col, .95)
        fr.text((x + 5, 560), name, HB(40), INK, anchor="mm")

def micro(fr, t, t0, dur, chalk_heavy=False):
    """Magnified paint film: colour particles held together by glue (binder) strands."""
    d = fr.d; x0, y0, x1, y1 = PANEL
    panel(fr, PANEL, (230, 240, 255))
    d.ellipse((330, 525, 830, 875), fill=WHITE, outline=INK, width=8)        # lens
    import random as _r
    rr = _r.Random(11 if chalk_heavy else 7)
    pts = []
    n = 26 if chalk_heavy else 18
    for i in range(n):
        a = rr.uniform(0, 6.283); r = rr.uniform(0, 1) ** .5 * 190
        pts.append((580 + math.cos(a) * r * 1.2, 700 + math.sin(a) * r * .78, i))
    k = min(1, max(0, (t - t0 - .3) / (dur * .5)))
    nglue = 3 if chalk_heavy else 22
    for j in range(int(nglue * k)):
        a_, b_ = pts[(j * 5) % n], pts[(j * 7 + 3) % n]
        if math.hypot(a_[0] - b_[0], a_[1] - b_[1]) < 170:
            d.line((a_[0], a_[1], b_[0], b_[1]), fill=GLUE, width=12)
    for (px, py, i) in pts:
        col = CHALK if (chalk_heavy and i % 4) else [SKY, PINK, MINT, SUN][i % 4]
        fall = 0
        if chalk_heavy and i % 3 == 0: fall = max(0, (t - t0 - dur * .45)) * 140 * (1 + i % 2)
        if py + fall > 860: continue
        d.ellipse((px - 20, py - 20 + fall, px + 20, py + 20 + fall), fill=col, outline=INK, width=4)
    if not chalk_heavy:
        label(fr, (120, 530), "रंग का पाउडर", 36, INK, WHITE)
        if t > t0 + dur * .4: label(fr, (700, 815), "गोंद (बाइंडर)", 36, GLUE, INK)
    else:
        label(fr, (120, 530), "चॉक ज़्यादा", 36, INK, WHITE)
        if t > t0 + dur * .3: label(fr, (720, 530), "गोंद कम", 36, RED, WHITE)
        if t > t0 + dur * .6: label(fr, (700, 815), "धुलता नहीं", 36, RED, WHITE)

def ceiling_scene(fr, t, t0, dur):
    d = fr.d; x0, y0, x1, y1 = PANEL
    panel(fr, PANEL, CREAM)
    # room box in perspective
    d.polygon([(300, 540), (960, 540), (860, 620), (400, 620)], fill=PEACH, outline=INK, width=6)   # ceiling
    d.rectangle((400, 620, 860, 860), fill=(255, 236, 214), outline=INK, width=6)                     # back wall
    d.polygon([(300, 540), (400, 620), (400, 860), (300, 870)], fill=(240, 220, 196), outline=INK, width=6)
    d.polygon([(960, 540), (860, 620), (860, 860), (960, 870)], fill=(240, 220, 196), outline=INK, width=6)
    # fan
    d.line((630, 580, 630, 640), fill=INK, width=6)
    a = t * 9
    for j in range(3):
        aa = a + j * 2.09
        d.line((630, 645, 630 + math.cos(aa) * 110, 645 + math.sin(aa) * 18), fill=WOOD, width=14)
    d.ellipse((614, 632, 646, 658), fill=STEEL, outline=INK, width=4)
    k = min(1, max(0, (t - t0 - .3) / (dur * .5)))
    roller_y = 545 + 0 * k
    if k < 1:
        d.rounded_rectangle((300 + 600 * k - 50, 520, 300 + 600 * k + 50, 556), 16, fill=SUN, outline=INK, width=5)
    labs = [("छत", (430, 680)), ("स्टोर रूम", (600, 760)), ("किराए का कमरा", (430, 800))]
    for i, (s_, xy) in enumerate(labs):
        if t > t0 + .8 + i * .7: label(fr, xy, s_, 34, INK, WHITE)
    label(fr, (650, 680), "सबसे सस्ता", 34, GREEN, WHITE) if t > t0 + .4 else None

def wipe_scene(fr, t, t0, dur):
    d = fr.d; x0, y0, x1, y1 = PANEL
    panel(fr, PANEL, SKY)
    # kitchen tiles strip at the bottom
    for gx in range(300, 900, 70):
        d.rectangle((gx, 800, gx + 66, 866), fill=WHITE, outline=(150, 170, 190), width=3)
    # stain gets wiped away by a sponge
    k = min(1, max(0, (t - t0 - .5) / (dur * .5)))
    sx = 380 + 400 * k
    for j, (cx, cy, r) in enumerate([(520, 640, 50), (600, 680, 36), (680, 630, 44), (750, 700, 30)]):
        if cx > sx + 40: d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(150, 110, 60))
    d.rectangle((380, 600, min(sx, 820), 740), fill=(140, 205, 255))
    d.rounded_rectangle((sx - 60, 600, sx + 60, 740), 22, fill=SUN, outline=INK, width=6)
    d.rectangle((sx - 60, 600, sx + 60, 630), fill=GREEN, outline=INK, width=5)
    for j in range(6):
        ph = (t * 1.5 + j * .17) % 1
        drop(d, sx - 40 + j * 16, 745 + ph * 50, 9)
    if t > t0 + dur * .45: label(fr, (130, 530), "धुल जाता है", 38, GREEN, WHITE)
    if t > t0 + dur * .7: label(fr, (600, 530), "कमरे, किचन", 38, INK, WHITE)

def grill_scene(fr, t, t0, dur):
    d = fr.d; x0, y0, x1, y1 = PANEL
    panel(fr, PANEL, (255, 236, 236))
    # wooden door (right)
    d.rounded_rectangle((720, 530, 950, 870), 10, fill=WOOD, outline=INK, width=7)
    for yy in range(560, 860, 26): d.line((736, yy, 934, yy + 6 * math.sin(yy)), fill=WOOD2, width=4)
    d.ellipse((900, 690, 924, 714), fill=SUN, outline=INK, width=4)
    # iron grill (left), glossy enamel red
    d.rectangle((440, 560, 700, 860), outline=INK, width=8)
    for gx in range(465, 700, 48):
        d.rectangle((gx - 9, 560, gx + 9, 860), fill=RED, outline=INK, width=4)
        d.line((gx - 3, 570, gx - 3, 850), fill=(255, 170, 170), width=4)
    d.rectangle((440, 700, 700, 718), fill=RED, outline=INK, width=4)
    # shine sweep
    s = ((t - t0) * .9) % 1.4
    if s < 1:
        sx = 440 + 300 * s
        d.polygon([(sx, 560), (sx + 30, 560), (sx - 40, 860), (sx - 70, 860)], fill=(255, 235, 235))
    # water beads rolling off
    for j in range(4):
        ph = (t * .9 + j * .25) % 1
        drop(d, 490 + j * 60, 600 + ph * 240, 9)
    if t > t0 + dur * .3: label(fr, (130, 530), "सख़्त, चमकदार", 36, RED, WHITE)
    if t > t0 + dur * .55: label(fr, (130, 600), "ग्रिल, गेट", 34, INK, WHITE)
    if t > t0 + dur * .7: label(fr, (720, 800), "दरवाज़े", 34, INK, WHITE)
    if t > t0 + dur * .85: label(fr, (130, 670), "दीवार पे नहीं", 34, (120, 40, 40), WHITE)

def myth_scene(fr, t, t0, dur):
    d = fr.d; x0, y0, x1, y1 = PANEL
    panel(fr, PANEL, (255, 236, 236))
    fr.text((130, 528), "सस्ता वाला लगा दो", HB(50), INK)
    if t > t0 + .8: fx.strike(d, t, t0 + .8, (122, 566), (580, 560), col=RED, width=14)
    # lifespan bars
    rows = [("डिस्टेंपर", "3-4 साल", PEACH, 4), ("इमल्शन", "5-6 साल", SKY, 6)]
    for i, (nm, yrs, col, n) in enumerate(rows):
        ts = t0 + 1.3 + i * .6
        if t < ts: continue
        k = eout(min(1, (t - ts) / .6))
        y = 612 + i * 76
        fr.text((130, y), nm, HB(40), INK)
        d.rounded_rectangle((370, y + 6, 370 + 70 * n * k, y + 62), 20, fill=col, outline=INK, width=5)
        if k > .9: fr.text((380 + 70 * n, y + 8), yrs, HB(38), INK)
    if t > t0 + dur * .6:
        fx.verdict_pill(fr, t, t0 + dur * .6, "सही जगह, सही पेंट", (390, 775), size=44, bg=GREEN, fg=WHITE, font=HB)

def scene(fr, t, R):
    fr.img = BG.copy(); fr.d = ImageDraw.Draw(fr.img)
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0; dur = (L.t1 - L.t0) if L else 2
    header(fr, ep="एपिसोड 2")
    heads = {"hook": "रंग हाथ पे क्यों आया?", "intro": "तीन डिब्बे, तीन काम", "how": "पेंट के अंदर क्या है?",
             "dist": "डिस्टेंपर क्यों झड़ता है?", "save": "डिस्टेंपर क्यों झड़ता है?", "s1": "1: डिस्टेंपर कहाँ?",
             "s2": "2: इमल्शन कहाँ?", "s3": "3: इनेमल कहाँ?", "myth": "सस्ता मतलब बचत?",
             "cta": "रंग हाथ पे क्यों आया?", "loop": "रंग हाथ पे क्यों आया?"}
    hl_t0 = 0 if tag == "hook" else (R.T("dist") if tag == "save" else t0)
    headline(fr, t, hl_t0, heads[tag], hi=("हाथ", "झड़ता", "सस्ता", "अंदर", "डिस्टेंपर", "इमल्शन", "इनेमल"))
    if tag in ("hook", "cta", "loop"):
        powder_wall(fr, t, min(1, t / .6) if tag == "hook" else 1.0)
        if tag == "hook" and t > .5: label(fr, (130, 520), "क्यों?", 44, RED, WHITE)
    elif tag == "intro": cans_scene(fr, t, t0, dur)
    elif tag == "how": micro(fr, t, t0, dur)
    elif tag in ("dist", "save"): micro(fr, t, R.T("dist"), R.line("dist").t1 - R.T("dist"), chalk_heavy=True)
    elif tag == "s1": ceiling_scene(fr, t, t0, dur)
    elif tag == "s2": wipe_scene(fr, t, t0, dur)
    elif tag == "s3": grill_scene(fr, t, t0, dur)
    elif tag == "myth": myth_scene(fr, t, t0, dur)
    if tag not in ("save",) and L and tag != "hook":
        roller_wipe(fr, t, t0, PANEL, SCENE_BG[LINES.index(L) % len(SCENE_BG)])
    mood = "shock" if tag in ("hook", "dist", "myth") else "happy"
    arm = "thumb" if tag in ("save", "s2", "cta") else "roller"
    draw_pintu(fr, t, R, (58, 748), .8, mood, arm)
    if tag == "save": chip(fr, t, t0, "सेव कर लो: कहाँ क्या लगाएँ", "save", y=900, dur=max(1.6, dur + .25))

R = make_reel(BASE_NAME, LINES, seed=2022)
R.music_style = "xray"
R.nat_speed = float(os.environ.get("PINTU_NAT_SPEED", "1.1"))   # gentle pace-up for the Parler voice
BG = Image.new("RGB", (W, H), (150, 200, 255))
_d = ImageDraw.Draw(BG)
for i in range(0, W, 60): _d.line((i, 0, i - 400, H), fill=(138, 190, 250), width=22)   # soft diagonal roller texture

def setup(R):
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .05, icon="send", head="अंकल को भेजो",
                 body="जो बोलते हैं:\nसस्ता वाला लगा दो!", acc=(215, 45, 45), fontfile=FB)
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
