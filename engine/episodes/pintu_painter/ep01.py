"""पिंटू पेंटर · Ep 01 · "दीवार का पेंट फूल क्यों जाता है?" (seelan / damp, efflorescence, the right fix order)
Facts (checked 20 Dec 2026):
- Moisture breaks the bond between paint and wall -> bubbles and flakes (asianpaints.com exterior seepage blog;
  bobvila / angi: air or moisture trapped between paint and wall).
- White powder = efflorescence: salts in brick/cement/mortar dissolve in moisture, move to the surface and stay
  when the water dries (thisoldhouse.com; diydoctor).
- Fix order: find and fix the moisture source first (leak, bathroom above, roof, outside wall); scrape loose paint
  and damaged putty; let it dry fully; waterproof coat, waterproof putty, primer, paint (asianpaints.com damp-wall
  and waterproofing-before-painting blogs; bergerpaints.com waterproofing FAQ). Paint alone cannot stop active
  seepage (asianpaints.com interior waterproofing). Don't just pop bubbles: scrape them (angi.com).
Usage: python3 ep01.py OUT_DIR   (AUDIO_ONLY=1 for timing only)
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from kit import *

V = os.environ.get("PINTU_VOICE", "hm_psi"); SP = float(os.environ.get("PINTU_SPEED", "1.28"))
BASE_NAME = "Painter_Ep01_SeelanPaintPhoolna_HI"

def Lx(say, cap, tag, sfx=None, gap=.25, pre=0): return Line(V, say, cap, speed=SP, lang="hi", tag=tag, sfx=sfx, gap=gap, pre=pre)
LINES = [
    Lx("दीवार का पेंट, फूलकर गिर रहा है? गलती पेंट की नहीं है, भाई!", "दीवार का पेंट फूल रहा है? गलती पेंट की नहीं!", "hook", "hit", .15),
    Lx("मैं हूँ पिंटू पेंटर। चलो, दीवार को अंदर से देखते हैं।", "मैं हूँ पिंटू पेंटर। दीवार को अंदर से देखो", "intro", "whoosh"),
    Lx("पीछे से नमी आती है। पानी, पेंट की पकड़ ढीली कर देता है, और पेंट गुब्बारे जैसा फूल जाता है।",
       "पीछे से नमी: पेंट की पकड़ ढीली, गुब्बारे जैसा फूला", "why", "pop"),
    Lx("और ये सफ़ेद पाउडर? ये दीवार का नमक है। पानी इसे बाहर लाता है, पानी सूखता है, नमक रह जाता है।",
       "सफ़ेद पाउडर = दीवार का नमक। पानी सूखा, नमक रह गया", "salt", "pop"),
    Lx("सेव कर लो, अब इलाज बताता हूँ।", "सेव कर लो, अब इलाज बताता हूँ", "save", "tick"),
    Lx("स्टेप एक। पानी कहाँ से आ रहा है? ऊपर का बाथरूम, पाइप, छत, या बाहर की दीवार। पहले वो ठीक करो।",
       "1. पानी का रास्ता ढूँढो: बाथरूम, पाइप, छत, बाहर की दीवार", "s1", "pop"),
    Lx("स्टेप दो। ढीला पेंट और खराब पुट्टी खुरचो। फिर दीवार, पूरी सूखने दो।",
       "2. ढीला पेंट-पुट्टी खुरचो, दीवार पूरी सूखने दो", "s2", "pop"),
    Lx("स्टेप तीन। पहले वॉटरप्रूफ़ कोट, फिर वॉटरप्रूफ़ पुट्टी, फिर प्राइमर, और आख़िर में पेंट।",
       "3. वॉटरप्रूफ़ कोट, वॉटरप्रूफ़ पुट्टी, प्राइमर, फिर पेंट", "s3", "pop"),
    Lx("याद रखो, सिर्फ़ नया पेंट, सीलन नहीं रोकता। पहले जड़ ठीक करो, फिर रंग करो।",
       "सिर्फ़ नया पेंट सीलन नहीं रोकता। पहले जड़ ठीक करो!", "myth", "hit"),
    Lx("ये उस दोस्त को भेजो, जिसकी दीवार हर बारिश में फूल जाती है।",
       "उस दोस्त को भेजो जिसकी दीवार हर बारिश में फूलती है", "cta", "chime"),
    Lx("क्योंकि अगर दीवार का पेंट फूल रहा है, तो…", "क्योंकि अगर दीवार का पेंट फूल रहा है, तो…", "loop", None, .05),
]

PANEL = (90, 500, 990, 890)            # hero panel (y < 900, so the right rail stays clear)
PAINT = MINT

def bubble_wall(fr, t, k_bub=1.0, flakes=True, salt=0.0):
    """Mint painted wall with growing paint bubbles, a peeling flake and optional salt bloom."""
    d = fr.d; x0, y0, x1, y1 = PANEL
    panel(fr, PANEL, PAINT)
    for i, (bx, by, br) in enumerate([(330, 660, 70), (560, 600, 52), (720, 720, 84), (470, 800, 40), (850, 610, 36)]):
        r = br * k_bub * (1 + .04 * math.sin(t * 3 + i))
        if r < 4: continue
        d.ellipse((bx - r - 6, by - r * .8 + 10, bx + r + 6, by + r * .8 + 14), fill=(90, 170, 145))
        d.ellipse((bx - r, by - r * .8, bx + r, by + r * .8), fill=(160, 232, 208), outline=INK, width=5)
        d.arc((bx - r * .6, by - r * .6, bx + r * .1, by), 200, 280, fill=WHITE, width=6)
    if flakes:
        sw = math.sin(t * 4) * 6
        d.polygon([(170, 540), (300, 540 + sw), (260, 610 + sw), (190, 580)], fill=(170, 236, 214), outline=INK)
        d.line([(170, 540), (300, 540 + sw), (260, 610 + sw), (190, 580), (170, 540)], fill=INK, width=5)
        d.polygon([(172, 544), (296, 544), (190, 578)], fill=PLASTER)
    if salt > 0:
        import random as _r
        rr = _r.Random(3)
        for j in range(int(140 * salt)):
            x = rr.uniform(140, 940); y = rr.uniform(760, 880); s = rr.uniform(4, 11)
            d.ellipse((x - s, y - s, x + s, y + s), fill=WHITE, outline=(200, 200, 200))

def cutaway(fr, t, t0, dur):
    """Wall sliced open: brick -> plaster -> putty -> paint; drops travel from the back; the paint film lifts into a bubble."""
    d = fr.d; x0, y0, x1, y1 = PANEL
    panel(fr, PANEL, CREAM)
    lay = [("ईंट", BRICK, 160, 420), ("प्लास्टर", PLASTER, 420, 560), ("पुट्टी", PUTTY, 560, 640)]
    for name, col, a, b in lay:
        if col == BRICK: bricks(d, (a, y0 + 70, b, y1 - 30))
        else: d.rectangle((a, y0 + 70, b, y1 - 30), fill=col, outline=INK, width=4)
    k = min(1, max(0, (t - t0 - .4) / (dur * .55)))
    # paint film, bulging away from the putty
    bulge = 110 * eout(min(1, max(0, (t - t0 - dur * .35) / (dur * .4))))
    pts = []
    for i in range(40):
        y = y0 + 70 + (y1 - 30 - y0 - 70) * i / 39
        c = math.exp(-((y - 700) / 70) ** 2)
        pts.append((640 + 18 + bulge * c, y))
    d.line([(640, y0 + 70)] + pts + [(640, y1 - 30)], fill=MINT, width=22, joint="curve")
    d.line([(640 + 7, y0 + 70)] + [(x - 11, y) for x, y in pts] + [(640 + 7, y1 - 30)], fill=INK, width=3)
    if bulge > 20:
        d.polygon([(645, 640)] + [(x - 11, y) for x, y in pts if 620 < y < 780] + [(645, 780)], fill=(210, 240, 255))
        drop(d, 670 + bulge * .35, 705, 12)
    # drops travelling from the back (left) to the putty
    for j in range(5):
        ph = (k * 1.6 - j * .22)
        if 0 < ph < 1:
            drop(d, 120 + 520 * eout(ph), 600 + j * 52, 14)
    # labels (above the slice)
    for name, col, a, b in lay:
        fr.text(((a + b) / 2, y0 + 36), name, HB(36), INK, anchor="mm")
    fr.text((780, y0 + 36), "पेंट", HB(36), INK, anchor="mm")
    fr.text((140, y0 + 36), "पानी", HB(36), WATER, anchor="mm")
    if t > t0 + dur * .7: label(fr, (700, 800), "पकड़ ढीली!", 38, RED, WHITE)

def salt_scene(fr, t, t0, dur):
    d = fr.d; x0, y0, x1, y1 = PANEL
    k = min(1, max(0, (t - t0 - .3) / (dur * .7)))
    bubble_wall(fr, t, .55, flakes=False, salt=k)
    # evaporation wiggles rising
    for i in range(6):
        x = 180 + i * 130; ph = (t * .8 + i * .17) % 1
        yy = 860 - ph * 200
        pts = [(x + 12 * math.sin((yy + s) / 18), yy - s) for s in range(0, 70, 7)]
        d.line(pts, fill=(255, 255, 255), width=6)
    # magnifier on a crystal
    cx, cy = 760, 640
    d.ellipse((cx - 110, cy - 110, cx + 110, cy + 110), fill=WHITE, outline=INK, width=8)
    for j in range(7):
        a = j * .9; r = 30 + (j % 3) * 18
        px, py = cx + math.cos(a) * r * .9, cy + math.sin(a) * r * .9
        d.polygon([(px, py - 18), (px + 14, py), (px, py + 18), (px - 14, py)], fill=(236, 242, 250), outline=INK)
    d.line((cx + 78, cy + 78, cx + 150, cy + 150), fill=INK, width=20)
    label(fr, (130, 540), "नमक (Efflorescence)", 40, INK, WHITE)

def sources_scene(fr, t, t0, dur):
    """Simple house section: 4 water sources ping in turn."""
    d = fr.d; x0, y0, x1, y1 = PANEL
    panel(fr, PANEL, (220, 240, 255))
    # house
    d.polygon([(260, 640), (520, 520), (780, 640)], fill=(255, 150, 120), outline=INK, width=7)
    d.rectangle((300, 640, 740, 860), fill=CREAM, outline=INK, width=7)
    d.line((300, 750, 740, 750), fill=INK, width=6)                     # floor between storeys
    d.rectangle((560, 670, 700, 740), fill=(190, 230, 255), outline=INK, width=5)   # bathroom tiles upstairs
    for gx in range(580, 700, 30): d.line((gx, 670, gx, 740), fill=INK, width=2)
    d.line((620, 750, 620, 860), fill=(120, 120, 130), width=12)          # pipe in wall
    d.rectangle((330, 780, 520, 860), fill=MINT, outline=INK, width=5)    # damp wall downstairs
    srcs = [("ऊपर बाथरूम", (630, 742)), ("पाइप", (620, 820)), ("छत", (520, 560)), ("बाहर की दीवार", (300, 810))]
    n = len(srcs)
    for i, (name, (sx, sy)) in enumerate(srcs):
        ts = t0 + .9 + i * (dur - 1.4) / n
        if t < ts: continue
        a = t - ts; r = 18 + 30 * ((a * 1.5) % 1)
        d.ellipse((sx - r, sy - r, sx + r, sy + r), outline=WATER, width=5)
        drop(d, sx, sy, 13)
        lx = 790 if i % 2 == 0 else 110
        ly = 530 + i * 82
        if i == 3: lx, ly = 110, 560
        if i == 1: lx, ly = 790, 800
        label(fr, (lx, ly), name, 34, WATER, WHITE)

def scrape_scene(fr, t, t0, dur):
    d = fr.d; x0, y0, x1, y1 = PANEL
    panel(fr, PANEL, PLASTER)
    k = min(1, max(0, (t - t0 - .3) / (dur * .5)))
    sx = 180 + 560 * k
    d.rectangle((sx, y0 + 60, x1 - 40, y0 + 250), fill=MINT, outline=INK, width=4)   # paint still on, right of scraper
    for i in range(int(k * 9)):
        fx_ = 190 + i * 62; fy = 760 + (i % 3) * 24 + 30 * math.sin(i)
        d.polygon([(fx_, fy), (fx_ + 40, fy + 8), (fx_ + 28, fy + 30), (fx_ - 4, fy + 20)], fill=MINT, outline=INK)
    scraper(d, sx, y0 + 150, -15, 1.0)
    # drying meter
    m = min(1, max(0, (t - t0 - dur * .55) / (dur * .4)))
    d.rounded_rectangle((420, 640, 900, 700), 30, fill=WHITE, outline=INK, width=6)
    d.rounded_rectangle((424, 644, 424 + 472 * m, 696), 28, fill=SUN)
    d.ellipse((330, 610, 410, 690), fill=SUN, outline=INK, width=6)
    for j in range(8):
        a = j * math.pi / 4; d.line((370 + math.cos(a) * 52, 650 + math.sin(a) * 52, 370 + math.cos(a) * 66, 650 + math.sin(a) * 66), fill=INK, width=6)
    fr.text((660, 670), "पूरा सूखने दो", HB(36), INK, anchor="mm")

def stack_scene(fr, t, t0, dur):
    d = fr.d; x0, y0, x1, y1 = PANEL
    panel(fr, PANEL, CREAM)
    layers = [("वॉटरप्रूफ़ कोट", (90, 160, 230)), ("वॉटरप्रूफ़ पुट्टी", PUTTY), ("प्राइमर", PRIMER), ("पेंट", MINT)]
    n = len(layers)
    for i, (name, col) in enumerate(layers):
        ts = t0 + .5 + i * (dur - 1.0) / n
        if t < ts: continue
        k = eback(min(1, (t - ts) / .3))
        y = 820 - i * 78
        yo = -(1 - k) * 90
        d.rounded_rectangle((300, y - 60 + yo, 900, y + 6 + yo), 14, fill=col, outline=INK, width=6)
        fr.text((600, y - 28 + yo), f"{i + 1}. {name}", HB(40), INK if col != (90, 160, 230) else WHITE, anchor="mm")
    bricks(d, (300, 826, 900, 870), row=22, bw=70)

def myth_scene(fr, t, t0, dur):
    d = fr.d; x0, y0, x1, y1 = PANEL
    panel(fr, PANEL, (255, 236, 236))
    paint_can(d, 200, 600, MINT, 1.1)
    fr.text((430, 590), "सिर्फ़ नया पेंट", HB(58), INK)
    if t > t0 + .9: fx.strike(d, t, t0 + .9, (420, 640), (880, 625), col=RED, width=14)
    if t > t0 + dur * .5:
        fx.verdict_pill(fr, t, t0 + dur * .5, "पहले जड़ ठीक करो", (430, 720), size=54, bg=GREEN, fg=WHITE, font=HB)

def scene(fr, t, R):
    fr.img = BG.copy(); fr.d = ImageDraw.Draw(fr.img)
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0; dur = (L.t1 - L.t0) if L else 2
    header(fr)
    heads = {"hook": "पेंट फूल क्यों रहा है?", "intro": "दीवार के अंदर झाँको", "why": "नमी पीछे से आती है",
             "salt": "ये सफ़ेद पाउडर क्या है?", "save": "ये सफ़ेद पाउडर क्या है?", "s1": "स्टेप 1: पानी का रास्ता",
             "s2": "स्टेप 2: खुरचो और सुखाओ", "s3": "स्टेप 3: सही लेयर", "myth": "सबसे बड़ी गलती",
             "cta": "पेंट फूल क्यों रहा है?", "loop": "पेंट फूल क्यों रहा है?"}
    hl_t0 = 0 if tag == "hook" else (R.T("salt") if tag == "save" else t0)
    headline(fr, t, hl_t0, heads[tag], hi=("फूल", "सफ़ेद", "गलती", "सही"))
    if tag in ("hook", "cta", "loop"):
        bubble_wall(fr, t, eout(min(1, t / .5)) if tag == "hook" else 1.0)
        if tag == "hook" and t > .5: label(fr, (130, 520), "सीलन!", 44, RED, WHITE)
    elif tag == "intro":
        bubble_wall(fr, t, 1.0)
        if t > t0 + dur * .5:
            # knife-cut line showing we're about to slice
            d = fr.d; k = eout((t - t0 - dur * .5) / (dur * .4))
            d.line((540, 510, 540, 510 + 370 * k), fill=INK, width=10)
    elif tag == "why": cutaway(fr, t, t0, dur)
    elif tag in ("salt", "save"): salt_scene(fr, t, R.T("salt"), R.line("salt").t1 - R.T("salt"))
    elif tag == "s1": sources_scene(fr, t, t0, dur)
    elif tag == "s2": scrape_scene(fr, t, t0, dur)
    elif tag == "s3": stack_scene(fr, t, t0, dur)
    elif tag == "myth": myth_scene(fr, t, t0, dur)
    if tag not in ("save",) and L and tag != "hook":
        roller_wipe(fr, t, t0, PANEL, SCENE_BG[LINES.index(L) % len(SCENE_BG)])
    # Pintu: bottom-left, overlapping the panel edge; mood by beat
    mood = "shock" if tag in ("hook", "salt", "myth") else "happy"
    arm = "thumb" if tag in ("save", "s3", "cta") else "roller"
    draw_pintu(fr, t, R, (58, 748), .8, mood, arm)
    if tag == "save": chip(fr, t, t0, "सेव कर लो: इलाज आ रहा है", "save", y=900, dur=max(1.6, dur + .25))

R = make_reel(BASE_NAME, LINES, seed=2012)
R.music_style = "xray"
R.nat_speed = float(os.environ.get("PINTU_NAT_SPEED", "1.08"))   # gentle pace-up for the Parler voice
BG = Image.new("RGB", (W, H), (255, 214, 102))
_d = ImageDraw.Draw(BG)
for i in range(0, W, 60): _d.line((i, 0, i - 400, H), fill=(255, 205, 88), width=22)   # soft diagonal roller texture

def setup(R):
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .05, icon="send", head="दोस्त को भेजो",
                 body="जिसकी दीवार हर\nबारिश में फूलती है!", acc=(215, 45, 45), fontfile=FB)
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
