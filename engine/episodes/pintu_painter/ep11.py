"""पिंटू पेंटर · Ep 11 · "छोटा कमरा बड़ा दिखे" (colours that make a small room feel bigger, and how light reflectance works)
Structure: UPGRADE format (engine/STYLE_KEYWORD_UPGRADE.md, part A): one small room repainted step by step, same camera.
Ep10 was a normal-structure episode; Ep09 was the last upgrade episode.
Facts (checked 30 Dec 2026):
- LRV (light reflectance value) measures how much light a colour reflects, on a scale of 0 (black) to 100 (white); lower
  absorbs more light and feels darker (homebuilding.co.uk "what is paint LRV"; livingetc.com "guide to colour LRV").
- Lighter colours (off-whites, light neutrals, pales, pastels) give the illusion of larger, brighter rooms
  (benjaminmoore.com "make small rooms look bigger & brighter"; resene.co.nz "small spaces": light colours make small
  spaces feel larger; littlegreene.com "how to make rooms look larger": palest shades reflect the most light).
- Myth "pure bright white is best": in small rooms with little light, pure white can read grey and gloomy; use a soft light
  neutral / off-white instead (resene.co.nz: "soft, light neutral ... rather than a bright white"; livingetc.com "why not
  to paint small rooms white"; homebuilding.co.uk: north-facing rooms suit mid-to-high LRV with a warm undertone).
- Ceiling: go lighter for the top and the ceiling to make the room feel taller / draw the eye up (resene.co.nz;
  benjaminmoore.com: draw the eye up with a light colour on a low ceiling).
- Trim in the wall colour removes the visual break so the eye travels on and the room feels larger (bobvila.com "painting
  walls and trim same colour"; littlegreene.com: carry the same palette over doors, frames and skirting; resene.co.nz:
  painting walls, ceiling and more in one colour blurs the edges).
- One deeper wall: a darker colour on a wall can make it recede, adding depth (resene.co.nz); one focal/accent wall with
  lighter hues elsewhere (benjaminmoore.com). Kept as ONE wall only, the rest stay light.
Usage: python3 ep11.py OUT_DIR   (AUDIO_ONLY=1 for timing only, STILLS=t1,t2 for stills)
"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(__file__))
from kit import *

V = os.environ.get("PINTU_VOICE", "hm_psi"); SP = float(os.environ.get("PINTU_SPEED", "1.28"))
BASE_NAME = "Painter_Ep11_ChhotaKamraBadaDikhe_HI"

def Lx(say, cap, tag, sfx=None, gap=.2, pre=0): return Line(V, say, cap, speed=SP, lang="hi", tag=tag, sfx=sfx, gap=gap, pre=pre)
LINES = [
    Lx("छोटा कमरा, और छोटा लगता है? क्यों?", "छोटा कमरा, और छोटा लगे? क्यों?", "hook", "hit", .1),
    Lx("और ये भी, वही कमरा है!", "और ये भी वही कमरा है!", "reveal", "whoosh", .1),
    Lx("फ़र्क चार स्टेप का। मैं हूँ पिंटू पेंटर।", "फ़र्क सिर्फ़ 4 स्टेप का", "n", "pop"),
    Lx("राज़ है रोशनी। गहरा रंग रोशनी सोखता है, हल्का रंग लौटाता है। इसे कहते हैं, एल आर वी।",
       "गहरा सोखे, हल्का लौटाए: LRV", "how", "pop"),
    Lx("पहली गलती, गहरी भारी दीवारें।", "गलती: गहरी, भारी दीवारें", "w1", "hit"),
    Lx("स्टेप एक। दीवारें हल्की और नरम। क्रीम, या हल्का नीला, हरा।",
       "1/4 हल्का नरम रंग: क्रीम, हल्का नीला", "s1", "pop"),
    Lx("चटक सफ़ेद? नहीं! कम रोशनी में, वो सलेटी दिखता है।",
       "चटक सफ़ेद? कम रोशनी में सलेटी", "myth", "hit"),
    Lx("सेव कर लो।", "सेव कर लो: ये 4 स्टेप", "save", "tick"),
    Lx("पर छत, अब भी दबती है।", "पर छत अब भी दबती लगे", "w2", "hit"),
    Lx("स्टेप दो, छत, दीवारों से भी हल्की। छत ऊँची लगती है।",
       "2/4 छत दीवार से भी हल्की", "s2", "pop"),
    Lx("ये सफ़ेद फ़्रेम, कमरा काटते हैं।", "सफ़ेद फ़्रेम कमरा काटते हैं", "w3", "hit"),
    Lx("स्टेप तीन। फ़्रेम, और नीचे की पट्टी, दीवार वाले रंग में।",
       "3/4 फ़्रेम, पट्टी दीवार वाले रंग में", "s3", "pop"),
    Lx("पर कमरा, अब भी सपाट।", "पर कमरा अब भी सपाट", "w4", "hit"),
    Lx("स्टेप चार, सामने की एक दीवार, थोड़ी गहरी। वो पीछे हटती लगती है।",
       "4/4 सामने की 1 दीवार थोड़ी गहरी", "s4", "pop"),
    Lx("बाकी सब हल्का।", "1 दीवार गहरी, बाकी सब हल्का", "s4b", "whoosh", .25),
    Lx("दीवार हल्की, छत हल्की, फ़्रेम एक रंग, और एक गहरी दीवार।", "हल्की दीवार, छत, फ़्रेम, 1 गहरी दीवार",
       "recap", "chime", .25, 1.0),
    Lx("ये उस दोस्त को भेजो, जो छोटे फ़्लैट में रहता है!", "उसे भेजो जो छोटे फ़्लैट में रहता है", "cta", "chime"),
    Lx("वरना, छोटा कमरा, और छोटा…", "वरना छोटा कमरा, और छोटा…", "loop", None, .05),
]

PANEL = (90, 470, 990, 890)            # the one room (y < 900 keeps the right rail clear)
X0, Y0, X1, Y1 = 97, 477, 983, 883     # inside the panel border
BW = (330, 560, 750, 790)              # back wall (one-point perspective, same camera in every state)
WIN = (450, 600, 630, 704)             # window on the back wall

def sh(c, k): return tuple(max(0, min(255, int(v * k))) for v in c)
def mix(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
def lerp(a, b, k): return a + (b - a) * k

DARK = (104, 74, 66); DARK_CEIL = (86, 84, 92); STARK = (255, 255, 255); FLOOR_C = (150, 112, 82)
SOFT = (246, 234, 208); CEIL_LIGHT = (255, 253, 246); ACCENT = (92, 150, 154); WOOD = (168, 112, 70)
WHITE_DIM = (196, 198, 204)
SOFA = (236, 168, 56); PLANT = GREEN

# right-wall geometry for the door
def ry_top(x): return BW[1] - (x - BW[2]) * (BW[1] - Y0) / (X1 - BW[2])
def ry_bot(x): return BW[3] + (x - BW[2]) * (Y1 - BW[3]) / (X1 - BW[2])
def ly_top(x): return Y0 + (x - X0) * (BW[1] - Y0) / (BW[0] - X0)
def ly_bot(x): return Y1 - (x - X0) * (Y1 - BW[3]) / (BW[0] - X0)

def room(fr, wall, ceil, trim, back=None, glow=0.0, rays=False, t=0.0, sparkle=False):
    d = fr.d; back = back or wall
    panel(fr, PANEL, wall)
    # ceiling, floor, side walls, back wall
    d.polygon([(X0, Y0), (X1, Y0), (BW[2], BW[1]), (BW[0], BW[1])], fill=ceil, outline=INK)
    d.polygon([(BW[0], BW[3]), (BW[2], BW[3]), (X1, Y1), (X0, Y1)], fill=FLOOR_C, outline=INK)
    for k in range(1, 6):                                                    # floor planks converge to the back
        xb = lerp(BW[0], BW[2], k / 6); xf = lerp(X0, X1, k / 6)
        d.line((xb, BW[3], xf, Y1), fill=sh(FLOOR_C, .86), width=4)
    d.polygon([(X0, Y0), (BW[0], BW[1]), (BW[0], BW[3]), (X0, Y1)], fill=sh(wall, .9), outline=INK)
    d.polygon([(X1, Y0), (BW[2], BW[1]), (BW[2], BW[3]), (X1, Y1)], fill=sh(wall, .84), outline=INK)
    d.rectangle(BW, fill=back, outline=INK, width=5)
    for p in [((X0, Y0), BW[:2]), ((X1, Y0), (BW[2], BW[1])), ((X0, Y1), (BW[0], BW[3])), ((X1, Y1), (BW[2], BW[3]))]:
        d.line(p, fill=INK, width=5)
    # window on the back wall (sky outside), framed in trim
    d.rectangle(WIN, fill=(150, 210, 255))
    d.ellipse((WIN[0] + 18, WIN[1] + 14, WIN[0] + 58, WIN[1] + 54), fill=(255, 236, 140))
    d.line(((WIN[0] + WIN[2]) / 2, WIN[1], (WIN[0] + WIN[2]) / 2, WIN[3]), fill=trim, width=8)
    d.rectangle((WIN[0] - 10, WIN[1] - 10, WIN[2] + 10, WIN[3] + 10), outline=trim, width=14)
    d.rectangle((WIN[0] - 17, WIN[1] - 17, WIN[2] + 17, WIN[3] + 17), outline=INK, width=3)
    # door on the right wall, framed in trim
    xa, xb = 800, 905
    q = [(xa, lerp(ry_top(xa), ry_bot(xa), .24)), (xb, lerp(ry_top(xb), ry_bot(xb), .24)), (xb, ry_bot(xb)), (xa, ry_bot(xa))]
    d.polygon(q, fill=WOOD, outline=INK)
    d.line(q + [q[0]], fill=trim, width=14)
    d.ellipse((xa + 14, (q[0][1] + q[3][1]) / 2 - 7, xa + 28, (q[0][1] + q[3][1]) / 2 + 7), fill=SUN, outline=INK, width=2)
    # skirting (trim) round the floor
    d.rectangle((BW[0], BW[3] - 18, BW[2], BW[3]), fill=trim, outline=INK, width=3)
    d.polygon([(X0, Y1 - 30), (BW[0], BW[3] - 18), (BW[0], BW[3]), (X0, Y1)], fill=trim, outline=INK)
    d.polygon([(X1, Y1 - 30), (BW[2], BW[3] - 18), (BW[2], BW[3]), (X1, Y1)], fill=trim, outline=INK)
    # sunlight (later states): a soft patch on the floor below the window
    if rays or glow > 0:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        if rays:
            od.polygon([(WIN[0], WIN[3]), (WIN[2], WIN[3]), (WIN[2] + 120, Y1 - 10), (WIN[0] - 60, Y1 - 10)], fill=(255, 244, 190, 70))
        if glow > 0:
            for r in range(420, 60, -60): od.ellipse((540 - r, 660 - r * .7, 540 + r, 660 + r * .7), fill=(255, 250, 225, int(14 * glow)))
        base = fr.img.convert("RGBA"); base.alpha_composite(ov); fr.img.paste(base.convert(fr.img.mode)); fr.d = d = ImageDraw.Draw(fr.img)
    # sofa against the back wall + plant
    d.rounded_rectangle((372, 700, 640, 760), 18, fill=SOFA, outline=INK, width=5)
    d.rounded_rectangle((356, 740, 656, 806), 18, fill=sh(SOFA, .9), outline=INK, width=5)
    for xx in (356, 618): d.rounded_rectangle((xx, 724, xx + 38, 810), 14, fill=SOFA, outline=INK, width=5)
    d.rounded_rectangle((678, 752, 726, 806), 8, fill=ORANGE, outline=INK, width=4)
    for a in (-35, 0, 35):
        x = 702 + math.sin(math.radians(a)) * 34; y = 740 - math.cos(math.radians(a)) * 28
        d.ellipse((x - 15, y - 22, x + 15, y + 22), fill=PLANT, outline=INK, width=4)
    if sparkle:
        for (sx, sy) in ((250, 560), (860, 640), (540, 520), (700, 840)):
            tw = (math.sin(t * 6 + sx) + 1) / 2
            d.line((sx - 16 * tw, sy, sx + 16 * tw, sy), fill=WHITE, width=5); d.line((sx, sy - 16 * tw, sx, sy + 16 * tw), fill=WHITE, width=5)

def squeeze(fr, t):
    """Inward arrows on the walls: the room 'closing in'."""
    p = 8 * math.sin(t * 8)
    for (x, y, s) in ((150, 680, 1), (930, 680, -1)):
        xx = x + s * p
        fr.d.polygon([(xx, y - 22), (xx + s * 46, y), (xx, y + 22)], fill=RED, outline=INK)
        fr.d.rectangle((min(xx - s * 30, xx), y - 8, max(xx - s * 30, xx), y + 8), fill=RED)

def state0(fr, t=0):  # BAD: dark heavy walls, dark ceiling, stark white trim cutting the room up, dim
    room(fr, DARK, DARK_CEIL, STARK, t=t)
def state1(fr, t=0):  # light soft walls
    room(fr, SOFT, DARK_CEIL, STARK, glow=.4, t=t)
def state2(fr, t=0):  # ceiling lighter than the walls
    room(fr, SOFT, CEIL_LIGHT, STARK, glow=.6, t=t)
def state3(fr, t=0):  # trim (frames + skirting) in the wall colour
    room(fr, SOFT, CEIL_LIGHT, sh(SOFT, 1.02), glow=.7, t=t)
def state4(fr, t=0, sparkle=True):  # FINISHED: one deeper far wall, the rest light, sunlight in
    room(fr, SOFT, CEIL_LIGHT, sh(SOFT, 1.02), back=ACCENT, glow=1.0, rays=True, t=t, sparkle=sparkle)

def arrow(d, p0, p1, col, w=8):
    d.line((p0, p1), fill=col, width=w)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); s = 22
    d.polygon([p1, (p1[0] - s * math.cos(ang - .5), p1[1] - s * math.sin(ang - .5)),
               (p1[0] - s * math.cos(ang + .5), p1[1] - s * math.sin(ang + .5))], fill=col)

def how_scene(fr, t, t0, dur):
    """How it works: light hits a dark wall and is soaked up; hits a light wall and bounces back. LRV scale 0-100."""
    state0(fr, t)
    d = fr.d; a = t - t0
    d.rounded_rectangle((140, 490, 940, 880), 30, fill=CREAM, outline=INK, width=6)
    for i, (col, lab, bounce) in enumerate(((DARK, "गहरा: सोखे", False), (SOFT, "हल्का: लौटाए", True))):
        x = 190 + i * 380
        d.rectangle((x + 170, 520, x + 220, 720), fill=col, outline=INK, width=5)          # a slice of wall
        ph = min(1, max(0, (a - .2 - i * .9) / .7))
        if ph > 0:
            hit = (x + 170, 620)
            arrow(d, (x, 540), (lerp(x, hit[0], min(1, ph * 1.6)), lerp(540, hit[1], min(1, ph * 1.6))), SUN)
            if bounce and ph > .62:
                k = (ph - .62) / .38
                for dy in (-60, 0, 60):
                    arrow(d, hit, (lerp(hit[0], x + 20, k), lerp(hit[1], 690 + dy * .6, k)), SUN, 6)
            if not bounce and ph > .62:
                d.ellipse((hit[0] - 14, hit[1] - 14, hit[0] + 14, hit[1] + 14), fill=(60, 44, 40))
        if a > .6 + i * .9: label(fr, (x - 10, 730), lab, 38, INK if not bounce else GREEN, WHITE)
    if a > 2.4:                                                                             # LRV scale bar
        for k in range(0, 600, 6):
            c = int(30 + 225 * k / 600); d.rectangle((240 + k, 812, 246 + k, 852), fill=(c, c, c))
        d.rectangle((240, 812, 840, 852), outline=INK, width=4)
        fr.text((240, 808), "0", HB(36), WHITE); fr.text((780, 808), "100", HB(36), INK)
        label(fr, (470, 800), "LRV", 36, RED, WHITE)

def myth_scene(fr, t, t0, dur):
    """Same room in stark white but low light: it reads grey and flat; a soft cream next to it reads warm."""
    room(fr, WHITE_DIM, (186, 188, 194), STARK, t=t)
    a = t - t0
    if a > .4: label(fr, (400, 520), "कम रोशनी: सलेटी", 40, INK, WHITE)
    if a > dur * .5:
        fx.verdict_pill(fr, t, t0 + dur * .5, "नरम क्रीम बेहतर", (600, 800), size=50, bg=GREEN, fg=WHITE, font=HB)

def recap_card(fr, t, t0):
    a = t - t0
    if a < 0: return
    k = eback(min(1, a / .3))
    x0, y0 = 330, 492 + (1 - k) * 60
    fr.d.rounded_rectangle((x0, y0, x0 + 580, y0 + 360), 30, fill=WHITE, outline=INK, width=7)
    for i, r in enumerate(["दीवार: हल्का, नरम", "छत: और भी हल्की", "फ़्रेम: दीवार का रंग", "1 दीवार थोड़ी गहरी"]):
        if a > .15 + i * .3:
            yy = y0 + 30 + i * 80
            fr.d.ellipse((x0 + 26, yy, x0 + 82, yy + 56), fill=GREEN, outline=INK, width=4)
            fr.d.line((x0 + 40, yy + 30, x0 + 52, yy + 42, x0 + 70, yy + 16), fill=WHITE, width=7)
            fr.text((x0 + 104, yy - 2), r, HB(42), INK)

def ring(fr, t, xy, r=90, col=RED):
    p = 1 + .06 * math.sin(t * 10)
    x, y = xy
    fr.d.ellipse((x - r * p, y - r * p, x + r * p, y + r * p), outline=col, width=9)

STEP_OF = {"hook": 0, "reveal": 0, "n": 0, "how": 0, "w1": 0, "s1": 1, "myth": 1, "save": 1, "w2": 1, "s2": 2, "w3": 2,
           "s3": 3, "w4": 3, "s4": 4, "s4b": 4, "recap": 4, "cta": 4, "loop": 0}
STATES = [state0, state1, state2, state3, lambda f, t=0: state4(f, t, False)]
TITLES = {"s1": (1, "हल्का, नरम रंग"), "s2": (2, "छत और हल्की"), "s3": (3, "फ़्रेम दीवार के रंग"), "s4": (4, "1 दीवार गहरी")}

def scene(fr, t, R):
    fr.img = BG.copy(); fr.d = ImageDraw.Draw(fr.img)
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0; dur = (L.t1 - L.t0) if L else 2
    header(fr, ep="एपिसोड 11")
    heads = {"hook": "छोटा कमरा और छोटा? क्यों?", "reveal": "और ये भी वही कमरा!", "n": "फ़र्क सिर्फ़ 4 स्टेप का",
             "how": "राज़ है रोशनी", "w1": "गहरी, भारी दीवारें", "s1": "1: हल्का, नरम रंग",
             "myth": "सबसे चटक सफ़ेद?", "save": "1: हल्का, नरम रंग", "w2": "छत अब भी दबती",
             "s2": "2: छत और हल्की", "w3": "फ़्रेम कमरा काटते", "s3": "3: फ़्रेम दीवार के रंग",
             "w4": "कमरा अब भी सपाट", "s4": "4: 1 दीवार गहरी", "s4b": "4: 1 दीवार गहरी",
             "recap": "बस यही 4 स्टेप", "cta": "बस यही 4 स्टेप", "loop": "छोटा कमरा और छोटा? क्यों?"}
    hl_t0 = {"save": R.T("myth"), "cta": R.T("recap"), "s4b": R.T("s4")}.get(tag, 0 if tag == "hook" else t0)
    if not (tag == "s4b" and t > t0 + .6):                                       # hold the finished room with no title
        headline(fr, t, hl_t0, heads[tag], hi=("छोटा?", "क्यों?", "4", "रोशनी", "भारी", "चटक", "दबती", "काटते", "सपाट"))
    if tag == "hook":
        state0(fr, t); squeeze(fr, t)
        if t > .35: label(fr, (700, 500), "क्यों?", 44, RED, WHITE)
    elif tag == "reveal":
        wipe_states(fr, t, t0, PANEL, lambda f: state0(f, t), lambda f: state4(f, t), .5)
    elif tag == "n":
        wipe_states(fr, t, t0 + dur - .55, PANEL, lambda f: state4(f, t), lambda f: state0(f, t), .5)
        a = t - t0
        if 0 < a < dur - .55:
            k = eback(min(1, a / .3)); f = YO(int(220 * k) + 1)
            fr.d.ellipse((440, 560, 640, 760), fill=RED, outline=INK, width=8)
            fr.text((540, 670), "4", f, WHITE, anchor="mm")
    elif tag == "how":
        how_scene(fr, t, t0, dur)
    elif tag == "w1":
        state0(fr, t); squeeze(fr, t); ring(fr, t, (215, 640), 80); ring(fr, t, (865, 640), 80)
    elif tag in ("s1", "s2", "s3", "s4"):
        n = STEP_OF[tag]
        wipe_states(fr, t, t0 + 1.05, PANEL, lambda f: STATES[n - 1](f, t), lambda f: STATES[n](f, t), .55)
        nn, title = TITLES[tag]
        step_title(fr, t, t0, nn, 4, title, dur=1.35)
        a = t - t0
        if tag == "s2" and a > 1.8:
            arrow(fr.d, (540, 600), (540, 500), RED, 10)
        if tag == "s4" and a > 1.9:
            for (p0, p1) in (((300, 640), (370, 660)), ((780, 640), (710, 660))): arrow(fr.d, p0, p1, RED, 8)
            label(fr, (420, 580), "पीछे हटे", 40, RED, WHITE)
    elif tag == "myth":
        myth_scene(fr, t, t0, dur)
        if t > t0 + .5:
            fx.strike(fr.d, t, t0 + .5, (88, 440), (88 + fr.d.textlength(heads["myth"], font=YO(72)) + 10, 430), col=RED, width=12)
    elif tag == "save":
        state1(fr, t)
    elif tag == "w2":
        state1(fr, t)
        for x in (260, 540, 820): arrow(fr.d, (x, 500), (x, 548 + 6 * math.sin(t * 8)), RED, 8)
    elif tag == "w3":
        state2(fr, t); ring(fr, t, (540, 652), 120); ring(fr, t, (852, 720), 90)
    elif tag == "w4":
        state3(fr, t)
        if t > t0 + .3: label(fr, (420, 580), "सपाट?", 44, RED, WHITE)
    elif tag == "s4b":
        state4(fr, t)
    elif tag == "recap":
        state4(fr, t); recap_card(fr, t, t0)
    elif tag == "cta":
        state4(fr, t)
    elif tag == "loop":
        wipe_states(fr, t, t0, PANEL, lambda f: state4(f, t), lambda f: state0(f, t), .4)
    if tag not in ("hook", "reveal", "n", "how", "myth", "loop", "cta"):
        step_dots(fr, STEP_OF[tag], 4)
    mood = "shock" if tag in ("hook", "w1", "myth", "w2", "w3", "w4") else "happy"
    arm = "thumb" if tag in ("reveal", "save", "recap", "cta", "s4b") else "roller"
    draw_pintu(fr, t, R, (58, 748), .8, mood, arm)
    if tag == "save": chip(fr, t, t0, "सेव कर लो: ये 4 स्टेप", "save", y=900, dur=max(1.6, dur + .25), slide=20)

R = make_reel(BASE_NAME, LINES, seed=2030)
R.music_style = "xray"
R.nat_speed = float(os.environ.get("PINTU_NAT_SPEED", "1.39"))
BG = Image.new("RGB", (W, H), (255, 226, 190))
_d = ImageDraw.Draw(BG)
for i in range(0, W + 400, 60): _d.line((i, 0, i - 400, H), fill=(250, 214, 172), width=22)

def setup(R):
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .05, icon="send", head="इसे भेजो",
                 body="उस दोस्त को जो\nछोटे फ़्लैट में रहता है", acc=(215, 45, 45), fontfile=FB)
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
