"""पिंटू पेंटर (Pintu Painter) kit — Hindi "how painting / tiling / damp works" reels for @kitzz.ai.

Look: "Wall Cutaway Comic" — flat bold colours, thick ink outlines, walls cut open to show the layers
(brick, plaster, putty, primer, paint), water drops travelling through, and a paint-roller wipe between beats.
Host: Pintu Painter, an ORIGINAL character (folded newspaper cap, thick moustache, paint-splashed blue dungarees, roller).
No brand names, logos or real people on screen.

Usage from an episode: from kit import *  (see ep01.py)
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

FD = os.environ.get("KITZZ_FONTS", "/home/claude/fonts")
FB = f"{FD}/Hind-Bold.ttf"; FSB = f"{FD}/Hind-SemiBold.ttf"; FY = f"{FD}/YatraOne-Regular.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def HS(s): return ImageFont.truetype(FSB, s)
def YO(s): return ImageFont.truetype(FY, s)

INK = (34, 28, 40); CREAM = (255, 246, 228); WHITE = (255, 255, 255)
BRICK = (196, 84, 56); BRICK2 = (170, 66, 44); MORTAR = (226, 206, 180)
PLASTER = (178, 176, 170); PUTTY = (246, 244, 236); PRIMER = (232, 236, 240)
MINT = (126, 214, 186); SKY = (98, 190, 255); WATER = (40, 140, 240); SUN = (255, 196, 40)
RED = (226, 52, 52); GREEN = (40, 170, 90); NAVY = (30, 40, 96); PINK = (255, 120, 150); ORANGE = (255, 140, 40)
SCENE_BG = [(255, 214, 102), (126, 214, 186), (255, 160, 140), (150, 200, 255), (200, 170, 255)]

# ---------------- Pintu Painter (pre-rendered sprites, 2x then downsampled) ----------------
def _pintu(mouth_open=False, mood="happy", arm="roller"):
    S = 2; w, h = 300 * S, 420 * S
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    o = 7 * S
    def E(b, fill): d.ellipse([v * S for v in b], fill=fill, outline=INK, width=o)
    def P(pts, fill): d.polygon([(x * S, y * S) for x, y in pts], fill=fill, outline=INK, width=o)
    def R(b, fill, r=14): d.rounded_rectangle([v * S for v in b], r * S, fill=fill, outline=INK, width=o)
    # body: dungarees
    R((70, 230, 230, 420), (60, 110, 200), 40)
    R((95, 240, 205, 330), (80, 135, 225), 18)                       # bib
    d.line([(100 * S, 245 * S), (85 * S, 215 * S)], fill=INK, width=o); d.line([(200 * S, 245 * S), (215 * S, 215 * S)], fill=INK, width=o)
    for (x, y, c) in [(120, 300, PINK), (180, 360, SUN), (150, 395, MINT), (205, 290, (255, 255, 255)), (95, 370, ORANGE)]:
        d.ellipse([(x - 9) * S, (y - 7) * S, (x + 9) * S, (y + 7) * S], fill=c)   # paint splashes
    # neck + head
    R((128, 196, 172, 236), (214, 150, 110), 10)
    E((70, 70, 230, 230), (228, 166, 122))
    E((58, 132, 84, 172), (228, 166, 122)); E((216, 132, 242, 172), (228, 166, 122))   # ears
    # folded newspaper cap
    P([(64, 100), (150, 18), (236, 100)], (245, 242, 230))
    R((58, 92, 242, 116), (235, 230, 214), 6)
    for yy in (52, 64, 76):                                           # newsprint lines
        d.line([((150 - (yy - 18) * .9) * S + 20, yy * S), ((150 + (yy - 18) * .9) * S - 20, yy * S)], fill=(150, 150, 150), width=3 * S)
    d.ellipse([140 * S, 30 * S, 160 * S, 46 * S], fill=RED, outline=INK, width=3 * S)  # paint dot on cap
    # eyes
    for ex in (118, 182):
        if mood == "shock":
            d.ellipse([(ex - 14) * S, 132 * S, (ex + 14) * S, 162 * S], fill=WHITE, outline=INK, width=4 * S)
            d.ellipse([(ex - 6) * S, 140 * S, (ex + 6) * S, 154 * S], fill=INK)
        else:
            d.ellipse([(ex - 9) * S, 136 * S, (ex + 9) * S, 156 * S], fill=INK)
            d.ellipse([(ex - 3) * S, 139 * S, (ex + 3) * S, 145 * S], fill=WHITE)
        d.line([(ex - 16) * S, (124 if mood != "shock" else 118) * S, (ex + 14) * S, (120 if mood != "shock" else 114) * S], fill=INK, width=6 * S)
    # nose + big moustache
    d.ellipse([140 * S, 150 * S, 162 * S, 176 * S], fill=(214, 140, 100), outline=INK, width=4 * S)
    d.chord([96 * S, 166 * S, 152 * S, 200 * S], 180, 360, fill=INK); d.chord([148 * S, 166 * S, 204 * S, 200 * S], 180, 360, fill=INK)
    # mouth
    if mouth_open:
        d.ellipse([132 * S, 188 * S, 168 * S, 216 * S], fill=(120, 30, 40), outline=INK, width=4 * S)
        d.ellipse([140 * S, 202 * S, 160 * S, 214 * S], fill=(240, 110, 120))
    else:
        d.arc([128 * S, 180 * S, 172 * S, 206 * S], 20, 160, fill=INK, width=5 * S)
    # arm + roller
    if arm == "roller":
        d.line([(225 * S, 270 * S), (270 * S, 230 * S)], fill=(228, 166, 122), width=26 * S)
        d.line([(225 * S, 270 * S), (270 * S, 230 * S)], fill=INK, width=4 * S)
        d.ellipse([256 * S, 214 * S, 286 * S, 246 * S], fill=(228, 166, 122), outline=INK, width=5 * S)
        d.line([(272 * S, 230 * S), (272 * S, 120 * S)], fill=INK, width=9 * S)               # handle
        R((222, 60, 298, 122), SUN, 16)                                                         # roller sleeve
        for k in range(4): d.line([((232 + k * 18) * S, 66 * S), ((232 + k * 18) * S, 116 * S)], fill=(230, 160, 20), width=4 * S)
    else:  # thumbs up
        d.line([(225 * S, 280 * S), (262 * S, 240 * S)], fill=(228, 166, 122), width=26 * S)
        E((240, 210, 284, 254), (228, 166, 122)); R((252, 176, 272, 222), (228, 166, 122), 10)
    im = im.resize((w // S, h // S), Image.LANCZOS)
    return im

_SPR = {}
def pintu(mouth=False, mood="happy", arm="roller"):
    k = (mouth, mood, arm)
    if k not in _SPR: _SPR[k] = _pintu(*k)
    return _SPR[k]

def draw_pintu(fr, t, R, xy=(70, 760), scale=1.0, mood="happy", arm="roller", spk=None):
    talking = R.speaking(t, spk) is not None
    mouth = talking and int(t * 9) % 2 == 0
    spr = pintu(mouth, mood, arm)
    if scale != 1.0: spr = spr.resize((int(spr.width * scale), int(spr.height * scale)), Image.LANCZOS)
    bob = math.sin(t * 5) * 6 if talking else math.sin(t * 2) * 3
    fr.img.paste(spr, (int(xy[0]), int(xy[1] + bob)), spr)
    fr.d = ImageDraw.Draw(fr.img)

# ---------------- common pieces ----------------
def header(fr, title="पिंटू पेंटर", ep="एपिसोड 1"):
    d = fr.d
    d.rounded_rectangle((80, 284, 900, 356), 24, fill=INK)
    d.rounded_rectangle((92, 294, 148, 346), 14, fill=SUN); d.rectangle((112, 300, 128, 340), fill=INK)  # tiny roller icon
    d.rounded_rectangle((100, 298, 140, 318), 8, fill=SUN, outline=INK, width=3)
    fr.text((166, 290), title, YO(44), SUN)
    w = fr.d.textlength(ep, font=HB(32)) + 40
    d.rounded_rectangle((886 - w, 298, 886, 342), 20, fill=SUN); fr.text((886 - w / 2, 320), ep, HB(32), INK, anchor="mm")

def headline(fr, t, t0, text, y=388, size=72, col=INK, hi=None):
    """Headline slides up word by word (fast) — hooks land inside 0.5 s."""
    f = YO(size); x = 90; maxw = 830
    while fr.d.textlength(text, font=f) > maxw and size > 46: size -= 4; f = YO(size)
    words = text.split(" ")
    for i, w_ in enumerate(words):
        a = t - (t0 + i * .06)
        if a <= 0: break
        k = eback(min(1, a / .22))
        c = RED if (hi and w_.strip("?!,।:") in hi) else col
        fr.text((x, y + (1 - k) * 40), w_, f, c, stroke=0)
        x += fr.d.textlength(w_ + " ", font=f)

def panel(fr, box, fill, r=34):
    x0, y0, x1, y1 = box
    fr.d.rounded_rectangle((x0 + 10, y0 + 12, x1 + 10, y1 + 12), r, fill=(0, 0, 0, 60) if fr.img.mode == "RGBA" else (210, 196, 170))
    fr.d.rounded_rectangle(box, r, fill=fill, outline=INK, width=7)

def label(fr, xy, text, size=40, bg=INK, fg=WHITE, anchor="l"):
    f = HB(size); w = fr.d.textlength(text, font=f) + 36; h = size * 1.35
    x, y = xy
    if anchor == "c": x -= w / 2
    fr.d.rounded_rectangle((x, y, x + w, y + h), h / 2, fill=bg, outline=INK, width=4)
    fr.text((x + 18, y + h * .02), text, f, fg)
    return x + w

def roller_wipe(fr, t, t0, box, col, dur=.4):
    """Paint-roller reveal: the panel shows `col` below a roller that sweeps down, revealing the new scene above it."""
    a = t - t0
    if a < 0 or a > dur: return
    x0, y0, x1, y1 = box; k = eout(a / dur); yy = y0 + (y1 - y0) * k
    if yy < y1 - 4: fr.d.rectangle((x0 + 4, yy, x1 - 4, y1 - 4), fill=col)
    fr.d.rounded_rectangle((x0 - 6, yy - 30, x1 + 6, yy + 30), 30, fill=SUN, outline=INK, width=6)
    for i in range(int(x0) + 30, int(x1) - 10, 46): fr.d.line((i, yy - 24, i, yy + 24), fill=(230, 160, 20), width=4)

def drop(d, x, y, r, col=WATER):
    d.polygon([(x, y - r * 1.7), (x - r * .86, y - r * .3), (x + r * .86, y - r * .3)], fill=col)
    d.ellipse((x - r, y - r, x + r, y + r), fill=col)
    d.ellipse((x - r * .45, y - r * .55, x - r * .05, y - r * .15), fill=(200, 230, 255))

def bricks(d, box, row=46, bw=110):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=MORTAR)
    for j, y in enumerate(range(int(y0), int(y1), row)):
        off = 0 if j % 2 == 0 else -bw / 2
        x = x0 + off
        while x < x1:
            d.rectangle((max(x0, x + 4), y + 4, min(x1, x + bw - 4), min(y1, y + row - 4)), fill=BRICK if (j + int(x)) % 3 else BRICK2)
            x += bw

def scraper(d, x, y, ang=-20, s=1.0):
    c, sn = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def rot(px, py): return (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s)
    d.polygon([rot(-60, 0), rot(60, 0), rot(45, 50), rot(-45, 50)], fill=(200, 210, 220), outline=INK, width=5)
    d.polygon([rot(-16, 50), rot(16, 50), rot(12, 160), rot(-12, 160)], fill=ORANGE, outline=INK, width=5)

def paint_can(d, x, y, col, s=1.0):
    d.rounded_rectangle((x, y, x + 150 * s, y + 170 * s), 16, fill=(220, 224, 230), outline=INK, width=6)
    d.rectangle((x, y + 40 * s, x + 150 * s, y + 120 * s), fill=col, outline=INK, width=5)
    d.ellipse((x - 4, y - 20 * s, x + 154 * s, y + 24 * s), fill=(190, 196, 204), outline=INK, width=6)
    d.arc((x + 10, y - 70 * s, x + 140 * s, y + 40 * s), 190, 350, fill=INK, width=6)

def chip(fr, t, t0, text, icon_kind="save", y=1262, bg=SUN, fg=INK, dur=1.6, slide=300):
    """Small blinking save/send chip (soft mid-reel nudge)."""
    a = t - t0
    if not 0 <= a <= dur: return
    blink = int(a / .4) % 2 == 0
    b, f_ = (bg, fg) if blink else (fg, bg)
    f = HB(48); w = fr.d.textlength(text, font=f) + 120; k = eback(min(1, a / .3))
    x0 = 90 - (1 - k) * slide
    fr.d.rounded_rectangle((x0, y, x0 + w, y + 96), 48, fill=b, outline=f_, width=5)
    icon(fr.d, icon_kind, x0 + 52, y + 48, 24, f_)
    fr.text((x0 + 90, y + 14), text, f, f_)
    fr.boxes[-1] = ("nudge text", fr.boxes[-1][1])

def make_reel(name, lines, seed):
    R = Reel(name, "festive", lines, tone="warm", seed=seed, tail=.4)
    R.cap_style = dict(fg=WHITE, hi=SUN, bg=(34, 28, 40, 225), font="xb", who_fg=SUN, fontfile=FB, size=52, lh=62, maxchars=24)
    return R

# ---------------- "upgrade" format helpers (engine/STYLE_KEYWORD_UPGRADE.md, part A) ----------------
def wipe_states(fr, t, t0, box, old_fn, new_fn, dur=.5):
    """Same wall, same camera: a paint roller sweeps down; above it the NEW state, below it the OLD state."""
    a = t - t0
    if a < 0: old_fn(fr); return False
    if a >= dur: new_fn(fr); return True
    x0, y0, x1, y1 = [int(v) for v in box]
    old_fn(fr); keep = fr.img.crop((x0, y0, x1, y1))
    new_fn(fr)
    yy = int(y0 + (y1 - y0) * eout(a / dur))
    if yy < y1:
        fr.img.paste(keep.crop((0, yy - y0, x1 - x0, y1 - y0)), (x0, yy)); fr.d = ImageDraw.Draw(fr.img)
    fr.d.rounded_rectangle((x0 - 6, yy - 30, x1 + 6, yy + 30), 30, fill=SUN, outline=INK, width=6)
    for i in range(x0 + 30, x1 - 10, 46): fr.d.line((i, yy - 24, i, yy + 24), fill=(230, 160, 20), width=4)
    return False

def step_title(fr, t, t0, n, N, title, dur=1.3, y=560):
    """Big step card '2/5 + title' that pops in at the start of a step and leaves before the wipe settles."""
    a = t - t0
    if not 0 <= a <= dur: return
    k = eback(min(1, a / .25)); k_out = 1 - ease((a - (dur - .2)) / .2)
    s = max(.01, min(k, k_out))
    f1 = YO(int(120 * s) + 1); f2 = HB(int(64 * s) + 1)
    w = max(fr.d.textlength(f"{n}/{N}", font=f1), fr.d.textlength(title, font=f2)) + 90
    cx = 540; h = 270 * s
    fr.d.rounded_rectangle((cx - w / 2 + 10, y + 12, cx + w / 2 + 10, y + h + 12), 40, fill=INK)
    fr.d.rounded_rectangle((cx - w / 2, y, cx + w / 2, y + h), 40, fill=SUN, outline=INK, width=7)
    if s > .6:
        fr.text((cx, y + h * .33), f"{n}/{N}", f1, RED, anchor="mm")
        fr.text((cx, y + h * .75), title, f2, INK, anchor="mm")

def step_dots(fr, done, N, xy=(360, 1012), r=13):
    """Row of N progress dots above the burned-in captions (filled = steps done)."""
    x, y = xy
    for i in range(N):
        fr.d.ellipse((x - r, y - r, x + r, y + r), fill=GREEN if i < done else WHITE, outline=INK, width=4)
        x += r * 3.2
