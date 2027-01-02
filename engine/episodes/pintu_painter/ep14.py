"""पिंटू पेंटर · Ep 14 · "बाहर की दीवार और मौसम" (exterior painting: weather, prep, exterior vs interior paint)
Structure: UPGRADE format (engine/STYLE_KEYWORD_UPGRADE.md, part A): one outside wall of a house fixed step by step, same camera.
Ep12 and Ep13 were normal-structure episodes; Ep11 was the last upgrade episode.
Facts (checked 2 Jan 2027):
- Don't paint in rain or on a damp wall: paint on damp plaster/masonry blisters later as trapped moisture escapes; paint only
  when the surface is fully dry, not just dry to the touch; wait ~24-48 h after rain with airflow, shaded/damp areas longer
  (bergerpaints.com "can you paint home exteriors in rainy season"; sherwin-williams.com exterior how-to: let it dry 24-48 h
  after washing; nerolac.com "protect exterior walls from rain": never paint over damp walls, paint in a dry spell).
- Best season in India: winter (low humidity, mild, dry); avoid the monsoon (bergerpaints.com "why winter is the best time
  to paint your exterior walls"; asianpaints.com "best time to paint your house"). Check the forecast for rain.
- Prep: wash off dirt, mildew/algae and loose paint, then let it dry (sherwin-williams.com; nerolac.com: clean the walls first).
- Cracks: fill with a crack filler, then a waterproof / elastomeric base coat (nerolac.com; bergerpaints.com: crack fillers
  and elastomeric base coats bridge minor movement; waterproof first if there are damp patches or cracks).
  Wide or growing cracks can be structural: call an engineer (kept from Ep06).
- Exterior primer before the top coats (sherwin-williams.com on bare masonry; nerolac.com waterproof primer), then two coats
  (sherwin-williams.com: apply two coats).
- Myth "interior paint will do outside": exterior paints have different pigments/binders with UV, water and mildew
  resistance; interior paint outdoors fades and soon peels and chips (bobvila.com "can you use exterior paint inside";
  asianpaints.com "difference between interior and exterior paint").
Usage: python3 ep14.py OUT_DIR   (AUDIO_ONLY=1 for timing only, STILLS=t1,t2 for stills)
"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(__file__))
from kit import *

V = os.environ.get("PINTU_VOICE", "hm_psi"); SP = float(os.environ.get("PINTU_SPEED", "1.28"))
BASE_NAME = "Painter_Ep14_BaahriDeewarMausam_HI"

def Lx(say, cap, tag, sfx=None, gap=.2, pre=0): return Line(V, say, cap, speed=SP, lang="hi", tag=tag, sfx=sfx, gap=gap, pre=pre)
LINES = [
    Lx("बाहर का पेंट, जल्दी ख़राब? क्यों?", "बाहर का पेंट, जल्दी ख़राब? क्यों?", "hook", "hit", .1),
    Lx("और ये भी, वही दीवार है!", "और ये भी वही दीवार है!", "reveal", "whoosh", .1),
    Lx("फ़र्क है, बस पाँच स्टेप का। मैं हूँ, पिंटू पेंटर।", "फ़र्क सिर्फ़ 5 स्टेप का", "n", "pop"),
    Lx("बाहर की दीवार पर, रोज़ हमला। धूप, बारिश, और काई।", "रोज़ 3 हमले: धूप, बारिश, काई", "how", "pop"),
    Lx("गलती एक, गीली दीवार पर पेंट। पेंट फूलेगा।", "गीली दीवार पर पेंट? पेंट फूलेगा", "w1", "hit"),
    Lx("स्टेप एक। बारिश के बाद, दीवार पूरी सूखने दो। सर्दी, सबसे अच्छा मौसम।",
       "1/5 दीवार पूरी सूखी, मौसम सूखा", "s1", "pop"),
    Lx("अब भी काई, और झड़ता पेंट।", "काई और झड़ता पेंट अब भी", "w2", "hit"),
    Lx("स्टेप दो। धोकर काई, धूल, और ढीला पेंट हटाओ।",
       "2/5 धोओ: काई, धूल, ढीला पेंट हटाओ", "s2", "pop"),
    Lx("सेव कर लो।", "सेव कर लो: ये 5 स्टेप", "save", "tick"),
    Lx("दरारें, पानी अंदर ले जाती हैं।", "दरारें पानी अंदर ले जाएँ", "w3", "hit"),
    Lx("स्टेप तीन। दरार भरो, फिर वॉटरप्रूफ़ बेस कोट।", "3/5 दरार भरो, वॉटरप्रूफ़ कोट", "s3", "pop"),
    Lx("चौड़ी, या बढ़ती दरार? इंजीनियर बुलाओ।", "चौड़ी, बढ़ती दरार? इंजीनियर बुलाओ", "s3b", "hit"),
    Lx("सीधा पेंट? पकड़ कमज़ोर।", "सीधा पेंट? पकड़ कमज़ोर", "w4", "hit"),
    Lx("स्टेप चार। बाहर वाला प्राइमर।", "4/5 बाहर वाला प्राइमर", "s4", "pop"),
    Lx("अंदर वाला पेंट, बाहर? नहीं! धूप में जल्दी फीका, और झड़ता है।", "अंदर वाला पेंट बाहर? जल्दी फीका, झड़े", "myth", "hit"),
    Lx("स्टेप पाँच। बाहर वाला पेंट, दो कोट।", "5/5 बाहर वाला पेंट, 2 कोट", "s5", "pop"),
    Lx("अब धूप हो, या बारिश, सब झेलेगी।", "अब धूप हो या बारिश, सब झेले", "s5b", "whoosh", .25),
    Lx("सूखी, साफ़, वॉटरप्रूफ़, प्राइमर, पेंट।", "सूखी, साफ़, वॉटरप्रूफ़, प्राइमर, पेंट", "recap", "chime", .25, .6),
    Lx("ये उस पड़ोसी को भेजो, जो बाहर पेंट करवा रहा है!", "उस पड़ोसी को भेजो जो बाहर पेंट करवा रहा", "cta", "chime"),
    Lx("वरना, बाहर का पेंट, जल्दी…", "वरना बाहर का पेंट, जल्दी…", "loop", None, .05),
]

PANEL = (90, 470, 990, 890)            # the one outside wall (y < 900 keeps the right rail clear)
X0, Y0, X1, Y1 = 97, 477, 983, 883     # inside the panel border
WALL = (140, 556, 940, 862)
PARA = (126, 530, 954, 562)            # parapet band on top
WINS = [(196, 616, 336, 732), (744, 616, 884, 732)]
DOOR = (470, 690, 610, 862)

def sh(c, k): return tuple(max(0, min(255, int(v * k))) for v in c)
def lerp(a, b, k): return a + (b - a) * k

FADED = (222, 212, 176); BASECOAT = (184, 198, 212); PRIMER_W = (250, 250, 246); FINAL = (236, 124, 76)
TRIM_OLD = (206, 200, 186); TRIM_NEW = (255, 244, 214); ALGAE = (66, 96, 58); ALGAE2 = (40, 56, 40)
PLASTER_C = (176, 170, 160); GROUND = (128, 160, 96); RAIN_SKY = (140, 150, 168); SUN_SKY = (120, 200, 255)
WOOD = (150, 96, 60)

CRACKS = [[(336, 732), (352, 760), (344, 784), (366, 810), (360, 840)],
          [(744, 616), (722, 596), (730, 580), (710, 562)],
          [(640, 700), (662, 724), (654, 748), (680, 776)]]
FLAKES = [(420, 600, 60, 34), (880, 790, 46, 30), (250, 800, 52, 30), (640, 820, 44, 26)]
STREAKS = [(170, 562, 30, 120), (300, 562, 22, 70), (560, 562, 28, 100), (900, 562, 24, 130),  # from the parapet
           (210, 732, 20, 70), (312, 732, 18, 90), (760, 732, 20, 80), (860, 732, 18, 60)]       # under the windows
DAMP = [(150, 790, 330, 862), (620, 800, 820, 862), (420, 640, 560, 720)]

def sky(fr, weather, t):
    d = fr.d
    if weather == "rain":
        d.rectangle((X0, Y0, X1, WALL[1]), fill=RAIN_SKY)
        for cx in (260, 560, 820):
            for dx, dy, r in ((-40, 6, 30), (0, -6, 38), (40, 6, 30)):
                d.ellipse((cx + dx - r, 500 + dy - r * .6, cx + dx + r, 500 + dy + r * .6), fill=(210, 214, 222), outline=INK, width=3)
    else:
        d.rectangle((X0, Y0, X1, WALL[1]), fill=SUN_SKY)
        for cx in (300, 700):
            d.ellipse((cx - 44, 494, cx + 44, 522), fill=WHITE)

def rain(fr, t):
    d = fr.d; rnd = random.Random(5)
    for i in range(46):
        x = rnd.uniform(X0 + 10, X1 - 10); y0 = (rnd.uniform(0, 420) + t * 900) % 406 + Y0
        d.line((x, y0, x - 8, y0 + 26), fill=(230, 240, 255), width=4)

def facade(fr, t, wall, trim, weather="sun", damp=False, algae=False, flakes=False, cracks="open",
           patches=False, sparkle=False):
    d = fr.d
    panel(fr, PANEL, SUN_SKY)
    sky(fr, weather, t)
    if weather == "sun":
        cx, cy = 900, 512
        for k in range(8):
            a = k * math.pi / 4 + t * .6
            d.line((cx + math.cos(a) * 34, cy + math.sin(a) * 34, cx + math.cos(a) * 48, cy + math.sin(a) * 48), fill=SUN, width=6)
        d.ellipse((cx - 26, cy - 26, cx + 26, cy + 26), fill=SUN, outline=INK, width=4)
    d.rectangle((X0 + 3, 858, X1 - 3, Y1 - 3), fill=GROUND)
    d.rectangle(WALL, fill=wall, outline=INK, width=6)
    if damp:
        for b in DAMP: d.ellipse(b, fill=sh(wall, .74))
    if patches:                                                            # scraped spots: bare plaster, clean edges
        for (x, y, w, h) in FLAKES: d.rounded_rectangle((x - w, y - h, x + w, y + h), 14, fill=PLASTER_C)
    if flakes:
        for (x, y, w, h) in FLAKES:
            d.polygon([(x - w, y - h * .3), (x - w * .4, y - h), (x + w * .6, y - h * .7), (x + w, y + h * .2),
                       (x + w * .2, y + h), (x - w * .7, y + h * .8)], fill=PLASTER_C, outline=INK)
            d.polygon([(x + w * .6, y - h * .7), (x + w * 1.05, y - h * 1.2), (x + w, y + h * .2)], fill=sh(wall, 1.05), outline=INK)
    if algae:
        for (x, y, w, h) in STREAKS:
            d.polygon([(x - w / 2, y), (x + w / 2, y), (x + w * .3, y + h * .7), (x + w * .1, y + h), (x - w * .2, y + h * .8)], fill=ALGAE)
            d.line((x, y + 4, x, y + h * .7), fill=ALGAE2, width=4)
    if cracks == "open":
        for c in CRACKS: d.line(c, fill=INK, width=6, joint="curve")
    elif cracks == "filled":
        for c in CRACKS: d.line(c, fill=sh(wall, .9), width=10, joint="curve")
    # parapet, windows with sunshades, door
    d.rectangle(PARA, fill=trim, outline=INK, width=6)
    for (a, b, c, e) in WINS:
        d.rectangle((a - 14, b - 20, c + 14, b - 4), fill=trim, outline=INK, width=5)      # sunshade
        d.rectangle((a, b, c, e), fill=(150, 210, 255), outline=INK, width=6)
        d.line(((a + c) / 2, b, (a + c) / 2, e), fill=trim, width=8); d.line((a, (b + e) / 2, c, (b + e) / 2), fill=trim, width=8)
        d.rectangle((a, b, c, e), outline=trim, width=10); d.rectangle((a - 5, b - 5, c + 5, e + 5), outline=INK, width=3)
    d.rectangle(DOOR, fill=WOOD, outline=INK, width=6)
    d.rectangle((DOOR[0] + 16, DOOR[1] + 16, DOOR[2] - 16, DOOR[1] + 80), outline=sh(WOOD, .8), width=5)
    d.rectangle((DOOR[0] + 16, DOOR[1] + 96, DOOR[2] - 16, DOOR[3] - 14), outline=sh(WOOD, .8), width=5)
    d.ellipse((DOOR[2] - 34, 776, DOOR[2] - 20, 790), fill=SUN, outline=INK, width=2)
    d.rectangle((DOOR[0] - 14, DOOR[1] - 14, DOOR[2] + 14, DOOR[1]), fill=trim, outline=INK, width=4)
    if weather == "rain": rain(fr, t)
    if sparkle:
        for (sx, sy) in ((250, 600), (640, 620), (860, 780), (400, 820)):
            tw = (math.sin(t * 6 + sx) + 1) / 2
            d.line((sx - 16 * tw, sy, sx + 16 * tw, sy), fill=WHITE, width=5); d.line((sx, sy - 16 * tw, sx, sy + 16 * tw), fill=WHITE, width=5)

def state0(fr, t=0):  # BAD: rain, damp wall, algae streaks, flaking faded paint, open cracks
    facade(fr, t, FADED, TRIM_OLD, "rain", damp=True, algae=True, flakes=True)
def state1(fr, t=0):  # dry weather, dry wall
    facade(fr, t, FADED, TRIM_OLD, "sun", algae=True, flakes=True)
def state2(fr, t=0):  # washed: algae, dust and loose paint gone
    facade(fr, t, sh(FADED, 1.04), TRIM_OLD, "sun", patches=True)
def state3(fr, t=0):  # cracks filled + waterproof base coat
    facade(fr, t, BASECOAT, TRIM_OLD, "sun", cracks="filled")
def state4(fr, t=0):  # exterior primer
    facade(fr, t, PRIMER_W, PRIMER_W, "sun", cracks="none")
def state5(fr, t=0, sparkle=True):  # FINISHED: exterior paint, two coats, fresh trim
    facade(fr, t, FINAL, TRIM_NEW, "sun", cracks="none", sparkle=sparkle)

def arrow(d, p0, p1, col, w=8):
    d.line((p0, p1), fill=col, width=w)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); s = 22
    d.polygon([p1, (p1[0] - s * math.cos(ang - .5), p1[1] - s * math.sin(ang - .5)),
               (p1[0] - s * math.cos(ang + .5), p1[1] - s * math.sin(ang + .5))], fill=col)

def ring(fr, t, xy, r=90, col=RED):
    p = 1 + .06 * math.sin(t * 10); x, y = xy
    fr.d.ellipse((x - r * p, y - r * p, x + r * p, y + r * p), outline=col, width=9)

def how_scene(fr, t, t0, dur):
    """Cutaway of the outside wall (brick | plaster | paint) and three attacks: sun, rain, algae."""
    state1(fr, t)
    d = fr.d; a = t - t0
    d.rounded_rectangle((130, 490, 950, 880), 30, fill=CREAM, outline=INK, width=6)
    bricks(d, (170, 520, 390, 850))
    d.rectangle((390, 520, 440, 850), fill=PLASTER_C, outline=INK, width=4)
    d.rectangle((440, 520, 470, 850), fill=FINAL, outline=INK, width=4)
    label(fr, (170, 800), "दीवार", 34, INK, WHITE)
    rows = [("धूप", 580), ("बारिश", 690), ("काई", 800)]
    for i, (lab, y) in enumerate(rows):
        ph = min(1, max(0, (a - .3 - i * .6) / .5))
        if ph <= 0: continue
        x = lerp(880, 500, ph)
        if i == 0:
            for k in range(8):
                an = k * math.pi / 4
                d.line((x + math.cos(an) * 30, y + math.sin(an) * 30, x + math.cos(an) * 42, y + math.sin(an) * 42), fill=SUN, width=6)
            d.ellipse((x - 24, y - 24, x + 24, y + 24), fill=SUN, outline=INK, width=4)
        elif i == 1:
            for dx, dy in ((0, 0), (36, -20), (30, 24)): drop(d, x + dx, y + dy, 16)
        else:
            for dx, dy, r in ((0, 0, 22), (26, -14, 14), (22, 18, 16)):
                d.ellipse((x + dx - r, y + dy - r, x + dx + r, y + dy + r), fill=ALGAE, outline=INK, width=3)
        if ph >= 1:
            arrow(d, (x + 60, y), (x + 20, y), RED, 6)
            label(fr, (600, y - 28), lab, 40, RED, WHITE)

def myth_scene(fr, t, t0, dur):
    """Two swatches of outside wall a year later: interior paint faded and flaking vs exterior paint still bright."""
    state4(fr, t)
    d = fr.d; a = t - t0
    d.rounded_rectangle((130, 490, 950, 880), 30, fill=CREAM, outline=INK, width=6)
    cx, cy = 220, 580
    for k in range(8):
        an = k * math.pi / 4 + t * .6
        d.line((cx + math.cos(an) * 36, cy + math.sin(an) * 36, cx + math.cos(an) * 50, cy + math.sin(an) * 50), fill=SUN, width=6)
    d.ellipse((cx - 28, cy - 28, cx + 28, cy + 28), fill=SUN, outline=INK, width=4)
    # left: interior paint outside (faded, chalky, flaking)
    d.rectangle((320, 630, 600, 850), fill=(240, 208, 188), outline=INK, width=6)
    for (x, y) in ((380, 690), (540, 750), (430, 800)):
        d.polygon([(x - 30, y - 10), (x, y - 22), (x + 34, y - 6), (x + 18, y + 18), (x - 24, y + 14)], fill=PLASTER_C, outline=INK)
    for k in range(14):
        rx = 334 + (k * 53) % 250; ry = 646 + (k * 37) % 190
        d.ellipse((rx, ry, rx + 6, ry + 6), fill=WHITE)                    # chalky powder
    # right: exterior paint
    d.rectangle((640, 630, 920, 850), fill=FINAL, outline=INK, width=6)
    if a > .3: label(fr, (320, 568), "अंदर वाला", 38, INK, WHITE)
    if a > .6: label(fr, (640, 568), "बाहर वाला", 38, GREEN, WHITE)
    if a > dur * .55:
        fx.verdict_pill(fr, t, t0 + dur * .55, "बाहर: बाहर वाला ही", (500, 740), size=46, bg=GREEN, fg=WHITE, font=HB)

def recap_card(fr, t, t0):
    a = t - t0
    if a < 0: return
    k = eback(min(1, a / .3))
    x0, y0 = 300, 486 + (1 - k) * 60
    fr.d.rounded_rectangle((x0, y0, x0 + 620, y0 + 396), 30, fill=WHITE, outline=INK, width=7)
    for i, r in enumerate(["दीवार पूरी सूखी", "धोकर सफ़ाई", "दरार भरो, वॉटरप्रूफ़", "बाहर वाला प्राइमर", "बाहर वाला पेंट, 2 कोट"]):
        if a > .15 + i * .25:
            yy = y0 + 22 + i * 74
            fr.d.ellipse((x0 + 24, yy, x0 + 76, yy + 52), fill=GREEN, outline=INK, width=4)
            fr.d.line((x0 + 37, yy + 28, x0 + 48, yy + 39, x0 + 65, yy + 14), fill=WHITE, width=7)
            fr.text((x0 + 96, yy - 4), r, HB(40), INK)

STEP_OF = {"hook": 0, "reveal": 0, "n": 0, "how": 0, "w1": 0, "s1": 1, "w2": 1, "s2": 2, "save": 2, "w3": 2,
           "s3": 3, "s3b": 3, "w4": 3, "s4": 4, "myth": 4, "s5": 5, "s5b": 5, "recap": 5, "cta": 5, "loop": 0}
STATES = [state0, state1, state2, state3, state4, lambda f, t=0: state5(f, t, False)]
TITLES = {"s1": (1, "सूखी दीवार, सूखा मौसम"), "s2": (2, "धोकर सफ़ाई"), "s3": (3, "दरार भरो, वॉटरप्रूफ़"),
          "s4": (4, "बाहर वाला प्राइमर"), "s5": (5, "बाहर वाला पेंट, 2 कोट")}

def scene(fr, t, R):
    fr.img = BG.copy(); fr.d = ImageDraw.Draw(fr.img)
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0; dur = (L.t1 - L.t0) if L else 2
    header(fr, ep="एपिसोड 14")
    heads = {"hook": "बाहर का पेंट ख़राब? क्यों?", "reveal": "और ये भी वही दीवार!", "n": "फ़र्क सिर्फ़ 5 स्टेप का",
             "how": "रोज़ 3 हमले", "w1": "गीली दीवार पर पेंट", "s1": "1: सूखी दीवार, सूखा मौसम",
             "w2": "काई, झड़ता पेंट", "s2": "2: धोकर सफ़ाई", "save": "2: धोकर सफ़ाई",
             "w3": "दरारें पानी पिएँ", "s3": "3: दरार भरो, वॉटरप्रूफ़", "s3b": "चौड़ी दरार? इंजीनियर",
             "w4": "सीधा पेंट? पकड़ कमज़ोर", "s4": "4: बाहर वाला प्राइमर", "myth": "अंदर वाला पेंट बाहर?",
             "s5": "5: बाहर वाला पेंट, 2 कोट", "s5b": "5: बाहर वाला पेंट, 2 कोट",
             "recap": "बस यही 5 स्टेप", "cta": "बस यही 5 स्टेप", "loop": "बाहर का पेंट ख़राब? क्यों?"}
    hl_t0 = {"save": R.T("s2"), "cta": R.T("recap"), "s5b": R.T("s5")}.get(tag, 0 if tag == "hook" else t0)
    if not (tag == "s5b" and t > t0 + .6):                                       # hold the finished wall with no title
        headline(fr, t, hl_t0, heads[tag], hi=("ख़राब?", "क्यों?", "5", "3", "गीली", "काई,", "दरारें", "इंजीनियर", "कमज़ोर", "अंदर"))
    if tag == "hook":
        state0(fr, t)
        if t > .35: label(fr, (660, 580), "क्यों?", 44, RED, WHITE)
    elif tag == "reveal":
        wipe_states(fr, t, t0, PANEL, lambda f: state0(f, t), lambda f: state5(f, t), .5)
    elif tag == "n":
        wipe_states(fr, t, t0 + dur - .55, PANEL, lambda f: state5(f, t), lambda f: state0(f, t), .5)
        a = t - t0
        if 0 < a < dur - .55:
            k = eback(min(1, a / .3)); f = YO(int(220 * k) + 1)
            fr.d.ellipse((440, 580, 640, 780), fill=RED, outline=INK, width=8)
            fr.text((540, 690), "5", f, WHITE, anchor="mm")
    elif tag == "how":
        how_scene(fr, t, t0, dur)
    elif tag == "w1":
        state0(fr, t); ring(fr, t, (240, 826), 84); ring(fr, t, (720, 830), 84)
        if t > t0 + .8: label(fr, (390, 600), "नमी = पेंट फूले", 40, RED, WHITE)
    elif tag in ("s1", "s2", "s3", "s4", "s5"):
        n = STEP_OF[tag]
        wipe_states(fr, t, t0 + 1.05, PANEL, lambda f: STATES[n - 1](f, t), lambda f: STATES[n](f, t), .55)
        nn, title = TITLES[tag]
        step_title(fr, t, t0, nn, 5, title, dur=1.35)
        a = t - t0
        if tag == "s1" and a > 1.9:
            label(fr, (380, 600), "बारिश के बाद 1-2 दिन रुको", 38, INK, WHITE)
            if a > 3.2: label(fr, (380, 666), "सबसे अच्छा: सर्दी", 38, GREEN, WHITE)
    elif tag == "w2":
        state1(fr, t); ring(fr, t, (420, 600), 74); ring(fr, t, (560, 630), 70)
    elif tag == "save":
        state2(fr, t)
    elif tag == "w3":
        state2(fr, t)
        for c in CRACKS:
            x, y = c[-1]; drop(fr.d, x + 14, y + 10 + 10 * math.sin(t * 6), 12)
        ring(fr, t, (352, 786), 70); ring(fr, t, (660, 738), 66)
    elif tag == "s3b":
        state3(fr, t)
        if t > t0 + .3: label(fr, (300, 600), "चौड़ी या बढ़ती दरार?", 42, RED, WHITE)
        if t > t0 + 1.2: label(fr, (300, 670), "इंजीनियर को बुलाओ", 42, INK, WHITE)
    elif tag == "w4":
        state3(fr, t)
        if t > t0 + .3: label(fr, (370, 600), "पकड़ कमज़ोर", 44, RED, WHITE)
    elif tag == "myth":
        myth_scene(fr, t, t0, dur)
        if t > t0 + .5:
            fx.strike(fr.d, t, t0 + .5, (88, 440), (88 + fr.d.textlength(heads["myth"], font=YO(72)) + 10, 430), col=RED, width=12)
    elif tag == "s5b":
        state5(fr, t)
        a = t - t0
        for i, dx in enumerate((300, 560, 800)):                           # rain drops bead and roll off the new paint
            yy = 590 + ((a * 260 + i * 70) % 220)
            drop(fr.d, dx, yy, 12)
    elif tag == "recap":
        state5(fr, t); recap_card(fr, t, t0)
    elif tag == "cta":
        state5(fr, t)
    elif tag == "loop":
        wipe_states(fr, t, t0, PANEL, lambda f: state5(f, t), lambda f: state0(f, t), .4)
    if tag not in ("hook", "reveal", "n", "how", "myth", "loop", "cta"):
        step_dots(fr, STEP_OF[tag], 5)
    mood = "shock" if tag in ("hook", "w1", "myth", "w2", "w3", "w4", "s3b") else "happy"
    arm = "thumb" if tag in ("reveal", "save", "recap", "cta", "s5b") else "roller"
    draw_pintu(fr, t, R, (58, 748), .8, mood, arm)
    if tag == "save": chip(fr, t, t0, "सेव कर लो: ये 5 स्टेप", "save", y=900, dur=max(1.6, dur + .25), slide=20)

R = make_reel(BASE_NAME, LINES, seed=2033)
R.music_style = "xray"
R.nat_speed = float(os.environ.get("PINTU_NAT_SPEED", "1.39"))
BG = Image.new("RGB", (W, H), (214, 236, 255))
_d = ImageDraw.Draw(BG)
for i in range(0, W + 400, 60): _d.line((i, 0, i - 400, H), fill=(196, 224, 250), width=22)

def setup(R):
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .05, icon="send", head="इसे भेजो",
                 body="उस पड़ोसी को जो\nबाहर पेंट करवा रहा है", acc=(215, 45, 45), fontfile=FB)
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
