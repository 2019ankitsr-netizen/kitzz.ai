"""पिंटू पेंटर · Ep 06 · "दीवार में दरार" (why plaster cracks come back after painting, and the 4-step repair)
Structure: UPGRADE format (engine/STYLE_KEYWORD_UPGRADE.md, part A): one cracked wall repaired step by step.
Facts (checked 25 Dec 2026):
- Thin/hairline plaster cracks come from plaster shrinking as it dries (poor curing, too much water, fast drying)
  and from small movement with temperature (asianpaints.com "how to repair shrinkage cracks in plaster";
  asianpaints.com "movement cracks vs structural cracks").
- Wide, diagonal / stair-step, horizontal, or growing / returning cracks may be structural: get a structural engineer
  (asianpaints.com movement vs structural; bobvila.com "cracks in walls": wider than 1/4 in, jagged or diagonal,
  expanding or reappearing -> engineer). Track a crack with dated marks / photos (asianpaints.com).
- Repair: open the crack slightly with a knife/scraper and brush out dust and loose plaster; fill with crack filler,
  in layers if deep; mesh tape over long or recurring cracks with filler over it; sand when dry; prime, then paint
  (asianpaints.com shrinkage cracks; homebuilding.co.uk "repair cracks in plaster").
- Myth "putty bhar do bas": painting or filling over a crack without repairing it is only a temporary fix; movement
  cracks reopen (asianpaints.com movement vs structural).
Usage: python3 ep06.py OUT_DIR   (AUDIO_ONLY=1 for timing only, STILLS=t1,t2 for stills)
"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(__file__))
from kit import *

V = os.environ.get("PINTU_VOICE", "hm_psi"); SP = float(os.environ.get("PINTU_SPEED", "1.28"))
BASE_NAME = "Painter_Ep06_DeewarMeinDarar_HI"

def Lx(say, cap, tag, sfx=None, gap=.2, pre=0): return Line(V, say, cap, speed=SP, lang="hi", tag=tag, sfx=sfx, gap=gap, pre=pre)
LINES = [
    Lx("पेंट के बाद भी दरार? क्यों?", "पेंट के बाद भी दरार? क्यों?", "hook", "hit", .1),
    Lx("और ये भी, वही दीवार है!", "और ये भी वही दीवार है!", "reveal", "whoosh", .1),
    Lx("फ़र्क सिर्फ़ चार स्टेप का। मैं हूँ पिंटू पेंटर।", "फ़र्क सिर्फ़ 4 स्टेप का", "n", "pop"),
    Lx("पहली गलती? दरार पहचानी ही नहीं।", "गलती: दरार पहचानी ही नहीं", "w1", "hit"),
    Lx("स्टेप एक, पहचानो। बाल जैसी पतली दरार, बस प्लास्टर में है, ये पेंटर ठीक कर देगा।",
       "1/4 पहचानो: बाल जैसी दरार = प्लास्टर", "s1", "pop"),
    Lx("पर चौड़ी, तिरछी, या बढ़ती दरार? तो इंजीनियर बुलाओ। सिरों पे निशान लगा दो।",
       "चौड़ी, तिरछी, बढ़ती? इंजीनियर बुलाओ", "s1b", "hit"),
    Lx("सेव कर लो, ये चार स्टेप।", "सेव कर लो: ये 4 स्टेप", "save", "tick"),
    Lx("अंदर प्लास्टर सूखते हुए सिकुड़ता है, मौसम में हिलता है। पेंट तो बस खाल है।",
       "प्लास्टर सिकुड़ता-हिलता है, पेंट बस खाल", "how", "pop"),
    Lx("इसलिए ऊपर से पुट्टी भर दी, तो दरार फिर खुलेगी।",
       "सिर्फ़ ऊपर से पुट्टी = दरार फिर खुलेगी", "myth", "hit"),
    Lx("स्टेप दो, खोलो। दरार थोड़ी चौड़ी करो, धूल ब्रश से साफ़।",
       "2/4 खोलो: थोड़ा चौड़ा, धूल साफ़", "s2", "pop"),
    Lx("पर अब भी हिलेगी।", "पर अब भी हिलेगी", "w3", "hit"),
    Lx("स्टेप तीन, भरो। क्रैक फ़िलर दबा के भरो, ऊपर जाली वाला टेप, और फिर से फ़िलर।",
       "3/4 फ़िलर भरो, ऊपर जाली वाला टेप", "s3", "pop"),
    Lx("अब ये पैच, अलग दिखेगा।", "अब पैच अलग दिखेगा", "w4", "hit"),
    Lx("स्टेप चार, सूखे तो घिसो, प्राइमर, फिर दो कोट पेंट।",
       "4/4 घिसो, प्राइमर, फिर पेंट", "s4", "whoosh", .25, 0),
    Lx("पहचानो, खोलो, भरो, फिर पेंट।", "पहचानो, खोलो, भरो, पेंट", "recap", "chime", .25, 1.5),
    Lx("ये उसे भेजो, जो कहता है, पुट्टी भर दो बस!",
       "उसे भेजो जो कहता है: पुट्टी भर दो बस", "cta", "chime"),
    Lx("वरना पेंट के बाद भी, दरार वापस…", "वरना पेंट के बाद भी दरार वापस…", "loop", None, .05),
]

PANEL = (90, 470, 990, 890)            # the one wall (y < 900 keeps the right rail clear)
OLDW = (222, 200, 164); OLDW2 = (206, 182, 146); NEWW = (150, 212, 200); NEWW2 = (132, 198, 186)
PLAS = PLASTER; GROOVE = (140, 136, 130); FILL = PUTTY; MESH = (250, 250, 240)
SKIRT = (120, 86, 60); FRAME = (180, 110, 60)

# crack path (fixed so both sides of every wipe match exactly)
_r = random.Random(6)
CRACK = []
y = 486; x = 600
while y < 878:
    CRACK.append((x, y)); y += _r.randint(22, 36); x += _r.randint(-26, 22)
CRACK.append((x, 878))
BRANCH = [CRACK[6], (CRACK[6][0] + 60, CRACK[6][1] + 30), (CRACK[6][0] + 96, CRACK[6][1] + 70), (CRACK[6][0] + 150, CRACK[6][1] + 86)]
FLAKES = [(CRACK[i][0] + dx, CRACK[i][1] + dy) for i, (dx, dy) in [(2, (18, 0)), (5, (-30, 6)), (9, (22, -4)), (11, (-26, 0))] if i < len(CRACK)]

# ---------------- the wall, in its 5 states ----------------
def wall_base(fr, col, col2, shake=0):
    d = fr.d; x0, y0, x1, y1 = PANEL
    panel(fr, PANEL, col)
    for i in range(3):                                           # soft roller bands
        d.rectangle((x0 + 30 + i * 300, y0 + 8, x0 + 170 + i * 300, y1 - 40), fill=col2)
    d.rectangle((x0 + 7, y1 - 40, x1 - 7, y1 - 7), fill=SKIRT)   # skirting
    d.line((x0 + 7, y1 - 40, x1 - 7, y1 - 40), fill=INK, width=5)
    # switchboard: same in every state
    d.rounded_rectangle((180, 640, 290, 730), 12, fill=WHITE, outline=INK, width=5)
    for k in range(2): d.rounded_rectangle((198 + k * 48, 662, 228 + k * 48, 708), 6, fill=(230, 230, 230), outline=INK, width=3)

def crack_line(d, w, col, sh=0):
    pts = [(x + sh, y) for x, y in CRACK]
    d.line(pts, fill=col, width=w, joint="curve")
    d.line([(x + sh, y) for x, y in BRANCH], fill=col, width=max(3, w - 3), joint="curve")

def state0(fr, t=0, shake=0):
    """BAD: tired wall, hairline crack that came back, flakes, old patch marks."""
    d = fr.d
    wall_base(fr, OLDW, OLDW2)
    d.line([(x - 40, y) for x, y in CRACK[2:8]], fill=(236, 220, 190), width=26, joint="curve")   # old putty line that failed
    for (fx_, fy) in FLAKES:
        d.polygon([(fx_ - 20, fy - 12), (fx_ + 16, fy - 18), (fx_ + 22, fy + 10), (fx_ - 12, fy + 18)], fill=PLAS, outline=INK, width=3)
    for (sx, sy, r) in ((760, 560, 40), (850, 760, 30), (420, 800, 26)):
        d.ellipse((sx - r, sy - r * .7, sx + r, sy + r * .7), fill=(196, 172, 132))                 # stains
    crack_line(d, 7, INK, shake)

def state1(fr, t=0):
    """IDENTIFIED: same crack, pencil marks across both ends with the date, so growth shows."""
    state0(fr)
    d = fr.d
    for (x, y), lab in ((CRACK[0], None), (CRACK[-1], None), (BRANCH[-1], None)):
        d.line((x - 30, y - 8 if y > 600 else y + 18, x + 30, y - 8 if y > 600 else y + 18), fill=NAVY, width=6)
    fr.text((CRACK[0][0] + 44, CRACK[0][1] + 2), "25/12", HB(34), NAVY)
    fr.text((BRANCH[-1][0] - 20, BRANCH[-1][1] + 14), "25/12", HB(34), NAVY)

def state2(fr, t=0, shake=0):
    """OPENED: loose flakes gone, crack opened into a clean groove, dust brushed out."""
    d = fr.d
    wall_base(fr, OLDW, OLDW2)
    for (sx, sy, r) in ((760, 560, 40), (850, 760, 30), (420, 800, 26)):
        d.ellipse((sx - r, sy - r * .7, sx + r, sy + r * .7), fill=(196, 172, 132))
    pts = [(x + shake, y) for x, y in CRACK]; bp = [(x + shake, y) for x, y in BRANCH]
    d.line(pts, fill=PLAS, width=48, joint="curve"); d.line(bp, fill=PLAS, width=38, joint="curve")   # scraped back
    d.line(pts, fill=GROOVE, width=22, joint="curve"); d.line(bp, fill=GROOVE, width=18, joint="curve")
    d.line(pts, fill=INK, width=5, joint="curve"); d.line(bp, fill=INK, width=4, joint="curve")

def state3(fr, t=0):
    """FILLED + TAPED: white crack filler pressed in, mesh tape over the long run, filler skim over it."""
    d = fr.d
    wall_base(fr, OLDW, OLDW2)
    for (sx, sy, r) in ((760, 560, 40), (850, 760, 30), (420, 800, 26)):
        d.ellipse((sx - r, sy - r * .7, sx + r, sy + r * .7), fill=(196, 172, 132))
    d.line(CRACK, fill=FILL, width=84, joint="curve"); d.line(BRANCH, fill=FILL, width=64, joint="curve")
    # mesh tape: grid inside the tape band
    tape = Image.new("L", (W, H), 0); td = ImageDraw.Draw(tape)
    td.line(CRACK, fill=255, width=70, joint="curve")
    grid = Image.new("RGB", (W, H), MESH); gd = ImageDraw.Draw(grid)
    for gx in range(0, W, 16): gd.line((gx, 0, gx, H), fill=(214, 208, 180), width=3)
    for gy in range(0, H, 16): gd.line((0, gy, W, gy), fill=(214, 208, 180), width=3)
    fr.img.paste(grid, (0, 0), tape); fr.d = ImageDraw.Draw(fr.img)
    fr.d.line([(x - 35, y) for x, y in CRACK], fill=(200, 196, 170), width=3, joint="curve")
    fr.d.line([(x + 35, y) for x, y in CRACK], fill=(200, 196, 170), width=3, joint="curve")

def state4(fr, t=0):
    """FINISHED: sanded, primed, two coats in a fresh colour; the crack is gone."""
    d = fr.d
    wall_base(fr, NEWW, NEWW2)
    # frame + plant + warm lamp glow (biggest visual jump)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
    for r in range(220, 20, -40): gd.ellipse((800 - r, 560 - r, 800 + r, 560 + r), fill=(255, 240, 180, 26))
    fr.img.paste(Image.alpha_composite(fr.img.convert("RGBA"), glow).convert(fr.img.mode)); fr.d = d = ImageDraw.Draw(fr.img)
    d.rounded_rectangle((470, 520, 690, 690), 10, fill=FRAME, outline=INK, width=6)
    d.rectangle((492, 542, 668, 668), fill=(255, 226, 160), outline=INK, width=4)
    d.polygon([(500, 660), (560, 590), (610, 640), (640, 610), (662, 660)], fill=GREEN, outline=INK)
    d.ellipse((610, 556, 640, 586), fill=SUN, outline=INK, width=3)
    d.line((800, 470, 800, 520), fill=INK, width=5)                                  # lamp
    d.polygon([(760, 520), (840, 520), (860, 580), (740, 580)], fill=SUN, outline=INK, width=5)
    d.rounded_rectangle((860, 760, 950, 846), 12, fill=ORANGE, outline=INK, width=5)  # pot
    for a in (-40, -10, 20, 50):
        x = 905 + math.sin(math.radians(a)) * 80; y = 760 - math.cos(math.radians(a)) * 90
        d.ellipse((x - 22, y - 34, x + 22, y + 34), fill=GREEN, outline=INK, width=4)
    for (sx, sy) in ((380, 560), (720, 760), (560, 800)):                             # fresh-paint shine
        tw = (math.sin(t * 6 + sx) + 1) / 2
        d.line((sx - 16 * tw, sy, sx + 16 * tw, sy), fill=WHITE, width=5); d.line((sx, sy - 16 * tw, sx, sy + 16 * tw), fill=WHITE, width=5)

def cutaway(fr, t, t0, dur, myth=False):
    """How it works: the wall cut open. Brick, plaster, thin paint skin; the crack lives in the plaster."""
    d = fr.d
    panel(fr, PANEL, CREAM)
    x0, y0, x1, y1 = 130, 520, 950, 860
    bricks(d, (x0, y0, x1, y0 + 120))
    d.rectangle((x0, y0 + 120, x1, y0 + 270), fill=PLAS, outline=INK, width=5)      # plaster
    d.rectangle((x0, y0 + 270, x1, y0 + 300), fill=(240, 170, 120), outline=INK, width=4)   # paint skin
    label(fr, (x0 + 10, y0 + 140), "प्लास्टर", 36, INK, WHITE)
    label(fr, (330, y0 + 306), "पेंट = बस खाल", 34, RED, WHITE)
    a = t - t0
    gap = 6 + 10 * (0.5 + 0.5 * math.sin(a * 5))                                   # plaster breathing: shrink + move
    cx = 640
    d.polygon([(cx - gap, y0 + 120), (cx + gap, y0 + 120), (cx + 3, y0 + 300), (cx - 3, y0 + 300)], fill=INK)
    for s in (-1, 1):
        ax = cx + s * (gap + 90)
        d.line((ax, y0 + 196, ax + s * 60, y0 + 196), fill=RED, width=10)
        d.polygon([(ax + s * 84, y0 + 196), (ax + s * 56, y0 + 178), (ax + s * 56, y0 + 214)], fill=RED)
    if myth:
        d.rectangle((cx - 60, y0 + 272, cx + 60, y0 + 300), fill=FILL, outline=INK, width=3)   # putty only on top
        if a > dur * .45:
            d.line((cx, y0 + 272, cx - 8, y0 + 300), fill=INK, width=6)                   # ...and it cracks again
            fx.verdict_pill(fr, t, t0 + dur * .45, "फिर खुलेगी", (680, 572), size=44, bg=RED, fg=WHITE, font=HB)
        fr.text((640, 790 - 6), "", HB(10), INK)

def warn_card(fr, t, t0):
    """Safety card over the wall: wide / diagonal / growing -> call a structural engineer."""
    a = t - t0
    if a < .2: return
    k = eback(min(1, (a - .2) / .3))
    x0, y0 = 380 + (1 - k) * 400, 500
    fr.d.rounded_rectangle((x0, y0, x0 + 590, y0 + 360), 30, fill=WHITE, outline=RED, width=8)
    rows = ["चौड़ी", "तिरछी", "बढ़ती"]
    for i, r in enumerate(rows):
        if a > .5 + i * .35:
            fr.d.ellipse((x0 + 30, y0 + 40 + i * 74, x0 + 70, y0 + 80 + i * 74), fill=RED)
            fr.text((x0 + 90, y0 + 30 + i * 74), r, HB(46), INK)
    if a > 1.7:
        fr.d.rounded_rectangle((x0 + 24, y0 + 262, x0 + 566, y0 + 338), 38, fill=RED)
        fr.text((x0 + 295, y0 + 298), "इंजीनियर बुलाओ", HB(44), WHITE, anchor="mm")

def recap_card(fr, t, t0):
    a = t - t0
    if a < 0: return
    k = eback(min(1, a / .3))
    x0, y0 = 150, 500 + (1 - k) * 60
    fr.d.rounded_rectangle((x0, y0, x0 + 560, y0 + 370), 30, fill=WHITE, outline=INK, width=7)
    for i, r in enumerate(["पहचानो", "खोलो", "भरो + टेप", "घिसो, प्राइमर, पेंट"]):
        if a > .15 + i * .3:
            yy = y0 + 34 + i * 82
            fr.d.ellipse((x0 + 26, yy, x0 + 82, yy + 56), fill=GREEN, outline=INK, width=4)
            fr.d.line((x0 + 40, yy + 30, x0 + 52, yy + 42, x0 + 70, yy + 16), fill=WHITE, width=7)
            fr.text((x0 + 104, yy - 2), r, HB(44), INK)

def ring(fr, t, xy, r=90, col=RED):
    p = 1 + .06 * math.sin(t * 10)
    x, y = xy
    fr.d.ellipse((x - r * p, y - r * p, x + r * p, y + r * p), outline=col, width=9)

STEP_OF = {"hook": 0, "reveal": 0, "n": 0, "w1": 0, "s1": 1, "s1b": 1, "how": 1, "myth": 1, "save": 1,
           "s2": 2, "w3": 2, "s3": 3, "w4": 3, "s4": 4, "recap": 4, "cta": 4, "loop": 0}
STATES = [state0, state1, state2, state3, state4]
TITLES = {"s1": (1, "पहचानो"), "s2": (2, "खोलो"), "s3": (3, "भरो, टेप लगाओ"), "s4": (4, "घिसो, प्राइमर, पेंट")}

def scene(fr, t, R):
    fr.img = BG.copy(); fr.d = ImageDraw.Draw(fr.img)
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0; dur = (L.t1 - L.t0) if L else 2
    if tag == "recap" and t < R.T("recap"): pass
    header(fr, ep="एपिसोड 6")
    heads = {"hook": "पेंट के बाद भी दरार? क्यों?", "reveal": "और ये भी वही दीवार!", "n": "फ़र्क सिर्फ़ 4 स्टेप का",
             "w1": "दरार पहचानी नहीं", "s1": "1: पहचानो", "s1b": "1: पहचानो", "how": "अंदर क्या होता है?",
             "myth": "पुट्टी भर दो बस?", "save": "1: पहचानो", "s2": "2: खोलो", "w3": "अब भी हिलेगी",
             "s3": "3: भरो, टेप लगाओ", "w4": "पैच दिखेगा", "s4": "4: घिसो, प्राइमर, पेंट",
             "recap": "बस यही 4 स्टेप", "cta": "बस यही 4 स्टेप", "loop": "पेंट के बाद भी दरार? क्यों?"}
    hl_t0 = {"s1b": R.T("s1"), "save": R.T("s1"), "cta": R.T("recap")}.get(tag, 0 if tag == "hook" else t0)
    if not (tag == "s4" and t > t0 + 1.0) and not (tag == "recap" and t < t0):      # hold the final wall with no title
        headline(fr, t, hl_t0, heads[tag], hi=("दरार?", "क्यों?", "4", "पुट्टी", "हिलेगी", "पैच", "दरार"))
    # ---- the wall ----
    if tag == "hook":
        state0(fr, t)
        if t > .35: label(fr, (CRACK[3][0] + 50, CRACK[3][1] - 10), "क्यों?", 44, RED, WHITE)
    elif tag == "reveal":
        wipe_states(fr, t, t0, PANEL, state0, lambda f: state4(f, t), .5)
    elif tag == "n":
        wipe_states(fr, t, t0 + dur - .55, PANEL, lambda f: state4(f, t), state0, .5)
        a = t - t0
        if 0 < a < dur - .55:
            k = eback(min(1, a / .3)); f = YO(int(220 * k) + 1)
            fr.d.ellipse((440, 540, 640, 740), fill=RED, outline=INK, width=8)
            fr.text((540, 650), "4", f, WHITE, anchor="mm")
    elif tag == "w1":
        state0(fr, t); ring(fr, t, CRACK[6], 110)
        if t > t0 + .4: label(fr, (CRACK[6][0] + 130, CRACK[6][1] - 40), "कैसी है?", 40, RED, WHITE)
    elif tag in ("s1", "s2", "s3", "s4"):
        n = STEP_OF[tag]
        wipe_states(fr, t, t0 + 1.05, PANEL, lambda f: STATES[n - 1](f), lambda f: STATES[n](f, t), .55)
        if tag == "s2" and t > t0 + 1.6:
            k = min(1, (t - t0 - 1.6) / 1.2); i = int(k * (len(CRACK) - 2))
            scraper(fr.d, CRACK[i][0] + 70, CRACK[i][1] - 40, -30, .7)
        if tag == "s3" and t > t0 + 1.6:
            k = min(1, (t - t0 - 1.6) / 1.5); i = int(k * (len(CRACK) - 2))
            scraper(fr.d, CRACK[i][0] + 80, CRACK[i][1] - 30, 20, .7)
        if tag == "s1" and t > t0 + 1.7:
            ring(fr, t, CRACK[0], 60, NAVY); ring(fr, t, CRACK[-1], 60, NAVY)
        nn, title = TITLES[tag]
        step_title(fr, t, t0, nn, 4, title, dur=1.35)
    elif tag == "s1b":
        state1(fr, t); warn_card(fr, t, t0)
    elif tag == "how":
        wipe_states(fr, t, t0, PANEL, state1, lambda f: cutaway(f, t, t0, dur), .45)
    elif tag == "save":
        state1(fr, t)
    elif tag == "myth":
        cutaway(fr, t, t0, dur, myth=True)
        if t > t0 + .5:
            fx.strike(fr.d, t, t0 + .5, (88, 440), (88 + fr.d.textlength(heads["myth"], font=YO(72)) + 10, 430), col=RED, width=12)
    elif tag == "w3":
        sh = int(5 * math.sin(t * 40)); state2(fr, t, sh)
        if t > t0 + .3: label(fr, (CRACK[4][0] + 70, CRACK[4][1]), "हिलेगी", 40, RED, WHITE)
    elif tag == "w4":
        state3(fr, t); ring(fr, t, CRACK[6], 130, RED)
        if t > t0 + .3: label(fr, (140, 500), "पैच अलग दिखेगा", 40, RED, WHITE)
    elif tag == "recap":
        state4(fr, t)
        recap_card(fr, t, t0)
    elif tag == "cta":
        state4(fr, t)
    elif tag == "loop":
        wipe_states(fr, t, t0, PANEL, lambda f: state4(f, t), state0, .4)
    # gap before recap (silent hold on the finished wall): R.active returns the previous line (s4) there
    if tag not in ("hook", "reveal", "n", "loop", "cta"):
        step_dots(fr, STEP_OF[tag], 4)
    mood = "shock" if tag in ("hook", "w1", "myth", "w3", "w4") else "happy"
    arm = "thumb" if tag in ("reveal", "save", "recap", "cta", "s4") else "roller"
    draw_pintu(fr, t, R, (58, 748), .8, mood, arm)
    if tag == "save": chip(fr, t, t0, "सेव कर लो: ये 4 स्टेप", "save", y=900, dur=max(1.6, dur + .25), slide=20)

R = make_reel(BASE_NAME, LINES, seed=2026)
R.music_style = "xray"
R.nat_speed = float(os.environ.get("PINTU_NAT_SPEED", "1.25"))
BG = Image.new("RGB", (W, H), (255, 214, 150))
_d = ImageDraw.Draw(BG)
for i in range(0, W, 60): _d.line((i, 0, i - 400, H), fill=(248, 202, 136), width=22)

def setup(R):
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .05, icon="send", head="इसे भेजो",
                 body="जो कहता है:\nपुट्टी भर दो बस!", acc=(215, 45, 45), fontfile=FB)
    return R.T("save")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    R.build_audio(f"{out}/cache"); s = setup(R)
    print("duration", round(R.dur, 2), "save at", round(s, 2), f"({s / R.dur:.0%})", "reveal at", round(R.T("reveal"), 2))
    for L in LINES: print(f"{L.tag:7s} {L.t0:6.2f} {L.t1:6.2f}")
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
