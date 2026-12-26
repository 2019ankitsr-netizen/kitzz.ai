"""Ravi Uncle Tries the Trend - reusable kit (Hinglish series, @kitzz.ai).

Original illustrated characters drawn in skia (cached as PIL sprites):
  * Ravi Uncle - round face, thick moustache, aviators, maroon paisley shawl, gold watch.
  * Riya (niece) - ponytail, teal kurti, gold jhumkas.
Helpers: die-cut sticker look, generic phone / app mock-up (no real logos or UI copies),
before/after "trend result" card, speech bubbles, rule cards, chat bubbles, headline text,
backgrounds, music style, LUFS check. Built on engine/reel.py (captions, nudge, CTA, safe-zone check,
contact sheet, mux) and engine/audio.py (Kokoro voices, music, sfx, -14 LUFS).
"""
import os, sys, math, functools
import numpy as np, skia
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, ENGINE)
import audio as A                                   # noqa: E402
from reel import Reel, Line, ease, eout, eback, icon   # noqa: E402,F401
from style_frames import Frame, F, W, H, SAFE       # noqa: E402,F401

FONTS = os.environ.get("KITZZ_FONTS", "/home/claude/fonts/fonts/ofl")
def BANG(s): return ImageFont.truetype(f"{FONTS}/bangers/Bangers-Regular.ttf", s)

# original synthesized bed for the series: bouncy, major, light drums
A.STYLES["ravi_trend"] = dict(bpm=112, prog=[60, 57, 65, 67], q=[0, 4, 7, 12], lead="mallet", drums="pulse")

# ---------------------------------------------------------------- palette
SKIN_R = (201, 141, 94); SKIN_R_D = (170, 110, 72)
SKIN_Y = (214, 160, 122); SKIN_Y_D = (184, 128, 94)
INK = (28, 22, 20); MAROON = (139, 30, 63); GOLD = (222, 168, 32); CREAM = (250, 240, 220)
TEAL = (22, 140, 140); HAIR_Y = (52, 32, 24)

def C(rgb, a=255): return skia.Color(rgb[0], rgb[1], rgb[2], a)
def P(rgb, a=255, stroke=0, aa=True):
    p = skia.Paint(AntiAlias=aa, Color=C(rgb, a))
    if stroke: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    return p

def _to_pil(surface):
    arr = surface.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    return Image.fromarray(arr, "RGBA")

# ---------------------------------------------------------------- characters
@functools.lru_cache(maxsize=64)
def ravi(mouth=0, mood="proud", arm=False):
    """Ravi Uncle bust, 640x800 RGBA. mouth 0 closed / 1 half / 2 open. mood proud | shock | wink. arm: raised hand with gold watch."""
    s = skia.Surface(640, 800); c = s.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    ox = 20
    # shawl body
    body = skia.Path(); body.moveTo(ox + 40, 800); body.cubicTo(ox + 50, 640, ox + 120, 575, ox + 300, 565)
    body.cubicTo(ox + 480, 575, ox + 550, 640, ox + 560, 800); body.close()
    c.drawPath(body, P(MAROON))
    c.save(); c.clipPath(body, doAntiAlias=True)
    for yy in range(590, 800, 46):                 # paisley-ish pattern
        for xx in range(ox + 50, ox + 560, 58):
            k = (xx // 58 + yy // 46) % 2
            c.drawCircle(xx + 29 * k, yy, 9, P(GOLD)); c.drawCircle(xx + 29 * k + 7, yy - 9, 4, P(GOLD))
    c.restore()
    # gold border stripes along the shawl edges
    edge = skia.Path(); edge.moveTo(ox + 215, 800); edge.cubicTo(ox + 230, 700, ox + 250, 620, ox + 262, 575)
    c.drawPath(edge, P(GOLD, stroke=16))
    edge2 = skia.Path(); edge2.moveTo(ox + 385, 800); edge2.cubicTo(ox + 370, 700, ox + 350, 620, ox + 338, 575)
    c.drawPath(edge2, P(GOLD, stroke=16))
    # kurta V
    v = skia.Path(); v.moveTo(ox + 262, 572); v.lineTo(ox + 338, 572); v.lineTo(ox + 300, 690); v.close(); c.drawPath(v, P(CREAM))
    # neck
    c.drawRect(skia.Rect(ox + 255, 470, ox + 345, 585), P(SKIN_R_D))
    # ears
    for ex in (ox + 152, ox + 448): c.drawCircle(ex, 385, 30, P(SKIN_R_D))
    # head
    c.drawCircle(ox + 300, 365, 152, P(SKIN_R))
    # bald shine + side hair (salt & pepper)
    c.drawOval(skia.Rect(ox + 225, 230, ox + 300, 262), P((255, 255, 255), 55))
    for sx in (-1, 1):
        hp = skia.Path(); x0 = ox + 300 + sx * 150
        hp.moveTo(x0, 300); hp.cubicTo(x0 + sx * 18, 330, x0 + sx * 14, 380, x0 - sx * 6, 410)
        hp.cubicTo(x0 - sx * 22, 370, x0 - sx * 24, 320, x0, 300)
        c.drawPath(hp, P((60, 56, 56)))
    # eyebrows
    by = 290 if mood == "shock" else 300
    for sx in (-1, 1):
        e = skia.Path(); e.moveTo(ox + 300 + sx * 20, by + 8); e.quadTo(ox + 300 + sx * 60, by - 14, ox + 300 + sx * 105, by + 4)
        c.drawPath(e, P(INK, stroke=16))
    # aviators
    for sx in (-1, 1):
        cx = ox + 300 + sx * 62
        lens = skia.Path(); lens.moveTo(cx - 50, 322); lens.lineTo(cx + 50, 322)
        lens.cubicTo(cx + 56, 360, cx + 36, 398, cx, 398); lens.cubicTo(cx - 36, 398, cx - 56, 360, cx - 50, 322); lens.close()
        g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeLinear([skia.Point(cx, 322), skia.Point(cx, 398)], [C((40, 70, 110)), C((12, 18, 30))]))
        c.drawPath(lens, g); c.drawPath(lens, P(GOLD, stroke=7))
        c.drawLine(cx - 18, 334, cx - 36, 366, P((255, 255, 255), 140, stroke=7))
    c.drawLine(ox + 288, 326, ox + 312, 326, P(GOLD, stroke=7))
    c.drawLine(ox + 188, 330, ox + 152, 340, P(GOLD, stroke=6)); c.drawLine(ox + 412, 330, ox + 448, 340, P(GOLD, stroke=6))
    # nose
    n = skia.Path(); n.moveTo(ox + 300, 380); n.quadTo(ox + 326, 420, ox + 300, 428); c.drawPath(n, P(SKIN_R_D, stroke=8))
    # cheeks
    for sx in (-1, 1): c.drawCircle(ox + 300 + sx * 95, 430, 26, P((230, 110, 100), 70))
    # mouth (under moustache)
    my = 468
    if mouth == 0:
        m = skia.Path(); m.moveTo(ox + 262, my); m.quadTo(ox + 300, my + 24, ox + 338, my); c.drawPath(m, P((110, 40, 40), stroke=8))
    else:
        h = 26 if mouth == 1 else (46 if mood != "shock" else 56)
        c.drawOval(skia.Rect(ox + 262, my - 10, ox + 338, my + h), P((90, 20, 30)))
        c.drawOval(skia.Rect(ox + 278, my + h * .35, ox + 322, my + h - 2), P((220, 100, 110)))
    # thick moustache (handlebar)
    mu = skia.Path(); mu.moveTo(ox + 300, 438)
    mu.cubicTo(ox + 340, 425, ox + 400, 430, ox + 420, 462); mu.cubicTo(ox + 432, 478, ox + 428, 488, ox + 418, 476)
    mu.cubicTo(ox + 395, 462, ox + 350, 470, ox + 300, 466)
    mu.cubicTo(ox + 250, 470, ox + 205, 462, ox + 182, 476); mu.cubicTo(ox + 172, 488, ox + 168, 478, ox + 180, 462)
    mu.cubicTo(ox + 200, 430, ox + 260, 425, ox + 300, 438); mu.close()
    c.drawPath(mu, P(INK))
    if arm:   # raised thumbs-up hand with gold watch
        a = skia.Path(); a.moveTo(ox + 470, 800); a.cubicTo(ox + 520, 700, ox + 560, 640, ox + 575, 560)
        c.drawPath(a, P(MAROON, stroke=70))
        c.drawRoundRect(skia.Rect(ox + 545, 520, ox + 605, 556), 10, 10, P(GOLD))
        c.drawCircle(ox + 575, 538, 13, P((250, 245, 230)))
        c.drawRoundRect(skia.Rect(ox + 538, 440, ox + 612, 522), 26, 26, P(SKIN_R))
        c.drawRoundRect(skia.Rect(ox + 560, 388, ox + 590, 452), 14, 14, P(SKIN_R))   # thumb
        for k in range(3): c.drawLine(ox + 548, 466 + k * 18, ox + 580, 466 + k * 18, P(SKIN_R_D, stroke=4))
    return _to_pil(s)

@functools.lru_cache(maxsize=64)
def riya(mouth=0, hand=False):
    """Riya bust, 640x800 RGBA. hand: raised 'stop / listen' palm."""
    s = skia.Surface(640, 800); c = s.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    ox = 20
    # ponytail behind
    pt = skia.Path(); pt.moveTo(ox + 400, 300); pt.cubicTo(ox + 520, 330, ox + 540, 470, ox + 470, 580)
    pt.cubicTo(ox + 500, 470, ox + 470, 380, ox + 390, 360); pt.close(); c.drawPath(pt, P(HAIR_Y))
    # body
    body = skia.Path(); body.moveTo(ox + 70, 800); body.cubicTo(ox + 80, 660, ox + 150, 600, ox + 300, 592)
    body.cubicTo(ox + 450, 600, ox + 520, 660, ox + 530, 800); body.close(); c.drawPath(body, P(TEAL))
    c.save(); c.clipPath(body, doAntiAlias=True)
    for yy in range(615, 800, 38):
        for xx in range(ox + 70, ox + 540, 42): c.drawCircle(xx + (yy // 38 % 2) * 21, yy, 5, P((255, 255, 255), 200))
    c.restore()
    nk = skia.Path(); nk.moveTo(ox + 250, 596); nk.quadTo(ox + 300, 660, ox + 350, 596); c.drawPath(nk, P(GOLD, stroke=8))
    c.drawRect(skia.Rect(ox + 265, 480, ox + 335, 600), P(SKIN_Y_D))
    for ex in (ox + 178, ox + 422):
        c.drawCircle(ex, 395, 24, P(SKIN_Y_D)); c.drawCircle(ex, 438, 10, P(GOLD)); c.drawCircle(ex, 456, 7, P(GOLD))
    c.drawOval(skia.Rect(ox + 175, 250, ox + 425, 520), P(SKIN_Y))
    # hair cap + bangs
    hc = skia.Path(); hc.moveTo(ox + 170, 400); hc.cubicTo(ox + 150, 250, ox + 260, 200, ox + 320, 210)
    hc.cubicTo(ox + 420, 215, ox + 450, 300, ox + 430, 400); hc.cubicTo(ox + 420, 330, ox + 380, 300, ox + 330, 300)
    hc.cubicTo(ox + 300, 330, ox + 240, 340, ox + 200, 320); hc.cubicTo(ox + 185, 350, ox + 180, 380, ox + 170, 400); hc.close()
    c.drawPath(hc, P(HAIR_Y))
    # eyes
    for sx in (-1, 1):
        cx = ox + 300 + sx * 52
        c.drawOval(skia.Rect(cx - 20, 362, cx + 20, 402), P((255, 255, 255)))
        c.drawCircle(cx, 384, 14, P(INK)); c.drawCircle(cx + 5, 378, 5, P((255, 255, 255)))
        b = skia.Path(); b.moveTo(cx - 26, 346); b.quadTo(cx, 334, cx + 26, 344); c.drawPath(b, P(HAIR_Y, stroke=8))
    c.drawCircle(ox + 300, 340, 6, P((200, 30, 50)))            # bindi
    n = skia.Path(); n.moveTo(ox + 300, 400); n.quadTo(ox + 316, 430, ox + 298, 436); c.drawPath(n, P(SKIN_Y_D, stroke=6))
    for sx in (-1, 1): c.drawCircle(ox + 300 + sx * 78, 440, 20, P((235, 120, 120), 70))
    if mouth == 0:
        m = skia.Path(); m.moveTo(ox + 270, 462); m.quadTo(ox + 300, 486, ox + 330, 462); c.drawPath(m, P((150, 50, 60), stroke=7))
    else:
        h = 18 if mouth == 1 else 32
        c.drawOval(skia.Rect(ox + 274, 456, ox + 326, 462 + h), P((110, 30, 40)))
    if hand:
        a = skia.Path(); a.moveTo(ox + 120, 800); a.cubicTo(ox + 90, 700, ox + 70, 640, ox + 70, 560); c.drawPath(a, P(TEAL, stroke=62))
        c.drawRoundRect(skia.Rect(ox + 30, 450, ox + 110, 560), 30, 30, P(SKIN_Y))
        for k in range(4): c.drawRoundRect(skia.Rect(ox + 32 + k * 20, 396 + abs(k - 1.5) * 10, ox + 50 + k * 20, 470), 9, 9, P(SKIN_Y))
    return _to_pil(s)

# ---------------------------------------------------------------- sticker look
@functools.lru_cache(maxsize=64)
def die_cut(key, scale=0.6, border=16, label=None, label_bg=(255, 214, 0)):
    """Die-cut sticker from a cached sprite: white outline + soft shadow (+ optional ribbon label). key = ('ravi', mouth, mood, arm) or ('riya', mouth, hand)."""
    spr = ravi(*key[1:]) if key[0] == "ravi" else riya(*key[1:])
    spr = spr.crop(spr.getbbox()); w, h = spr.size
    spr = spr.resize((int(w * scale), int(h * scale)), Image.LANCZOS)
    pad = border + 24; lab_h = 0
    if label:
        f = BANG(int(64 * scale / .6)); tw = ImageDraw.Draw(spr).textlength(label, font=f); lab_h = int(70 * scale / .6)
    cw = max(spr.size[0], int(tw + 60) if label else 0) + pad * 2
    canvas = Image.new("RGBA", (cw, spr.size[1] + pad * 2 + (lab_h // 2 if label else 0)), (0, 0, 0, 0))
    canvas.alpha_composite(spr, ((cw - spr.size[0]) // 2, pad))
    if label:
        d = ImageDraw.Draw(canvas); y0 = pad + spr.size[1] - lab_h
        d.rounded_rectangle(((cw - tw) / 2 - 26, y0, (cw + tw) / 2 + 26, y0 + lab_h), 18, fill=label_bg + (255,), outline=INK + (255,), width=5)
        d.text((cw / 2, y0 + lab_h / 2 + 2), label, font=f, fill=INK, anchor="mm")
    al = canvas.getchannel("A").point(lambda v: 255 if v > 40 else 0)
    big = al
    for _ in range(max(1, border // 5)): big = big.filter(ImageFilter.MaxFilter(11))
    big = big.filter(ImageFilter.GaussianBlur(1.2))
    white = Image.new("RGBA", canvas.size, (255, 255, 255, 255)); white.putalpha(big)
    shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0)); sh = Image.new("RGBA", canvas.size, (0, 0, 0, 90)); sh.putalpha(big.point(lambda v: v * 90 // 255))
    shadow.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)), (0, 0))
    out = Image.new("RGBA", (canvas.size[0] + 20, canvas.size[1] + 24), (0, 0, 0, 0))
    out.alpha_composite(shadow, (12, 16)); out.alpha_composite(white, (0, 0)); out.alpha_composite(canvas, (0, 0))
    return out

def place(fr, spr, cx, cy, scale=1.0, rot=0.0, alpha=1.0, label="sprite", check=True):
    """Paste an RGBA sprite centred at (cx, cy), scaled and rotated; registers its box for the safe-zone check."""
    if scale <= 0.01 or alpha <= 0.01: return None
    im = spr
    if abs(scale - 1) > .01: im = im.resize((max(1, int(im.size[0] * scale)), max(1, int(im.size[1] * scale))), Image.BILINEAR)
    if abs(rot) > .2: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < .99:
        a = im.getchannel("A").point(lambda v: int(v * alpha)); im = im.copy(); im.putalpha(a)
    x, y = int(cx - im.size[0] / 2), int(cy - im.size[1] / 2)
    fr.img.paste(im, (x, y), im); fr.d = ImageDraw.Draw(fr.img)
    bb = im.getbbox()
    if bb and check: fr.box((x + bb[0] + 14, y + bb[1] + 14, x + bb[2] - 14, y + bb[3] - 14), label)
    return (x, y, x + im.size[0], y + im.size[1])

# ---------------------------------------------------------------- backgrounds / text
@functools.lru_cache(maxsize=8)
def bg(kind="dots", c1=(255, 200, 170), c2=(255, 236, 214)):
    img = Image.new("RGB", (W, H), c2); d = ImageDraw.Draw(img)
    for y in range(H):
        k = y / H; d.line((0, y, W, y), fill=tuple(int(c1[i] * (1 - k) + c2[i] * k) for i in range(3)))
    if kind == "dots":
        for y in range(0, H, 64):
            for x in range(0, W, 64): d.ellipse((x + (y // 64 % 2) * 32 - 5, y - 5, x + (y // 64 % 2) * 32 + 5, y + 5), fill=tuple(max(0, v - 22) for v in c1))
    elif kind == "check":
        for y in range(0, H, 60):
            for x in range(0, W, 60):
                if (x // 60 + y // 60) % 2: d.rectangle((x, y, x + 60, y + 60), fill=tuple(max(0, v - 14) for v in c2))
    return img

def headline(fr, text, cx, y, size=96, fill=(255, 255, 255), stroke=(28, 22, 20), sw=8, k=1.0, maxw=900, font=None):
    """font: optional size -> ImageFont factory (default Bangers; use Inter Black when the text has digits like 7, which Bangers draws like a 1)."""
    if k <= .02: return
    mk = font or BANG
    f = mk(size)
    while fr.d.textlength(text, font=f) > maxw and size > 40: size -= 4; f = mk(size)
    yy = y + (1 - eback(k)) * 40
    return fr.text((cx, yy), text, f, fill, anchor="ma", stroke=sw, stroke_fill=stroke)

def bubble(fr, box, text, font, fg=INK, bg_=(255, 255, 255), tail=None, k=1.0, outline=INK):
    """Speech bubble with optional tail point (x, y)."""
    if k <= .02: return
    x0, y0, x1, y1 = box; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; s = eback(k)
    x0, x1 = cx - (cx - x0) * s, cx + (x1 - cx) * s; y0, y1 = cy - (cy - y0) * s, cy + (y1 - cy) * s
    d = fr.d
    if tail: d.polygon([(cx - 30, y1 - 4), (cx + 30, y1 - 4), tail], fill=bg_, outline=outline)
    d.rounded_rectangle((x0, y0, x1, y1), 34, fill=bg_, outline=outline, width=5)
    if tail: d.polygon([(cx - 26, y1 - 8), (cx + 26, y1 - 8), (tail[0], tail[1] - 8)], fill=bg_)
    if s > .8: fr.text((cx, cy), text, font, fg, anchor="mm", spacing=8)
    fr.box((x0, y0, x1, y1), "bubble")

def phone(fr, box, title="AI app", k=1.0):
    """Generic phone + app chrome (no real logos). Returns the screen content rect."""
    x0, y0, x1, y1 = box; dy = (1 - eout(k)) * 300; y0 += dy; y1 += dy
    d = fr.d
    d.rounded_rectangle((x0 + 10, y0 + 14, x1 + 10, y1 + 14), 58, fill=(0, 0, 0, 60))
    d.rounded_rectangle((x0, y0, x1, y1), 58, fill=(30, 32, 40))
    sx0, sy0, sx1, sy1 = x0 + 22, y0 + 22, x1 - 22, y1 - 22
    d.rounded_rectangle((sx0, sy0, sx1, sy1), 40, fill=(248, 248, 252))
    d.rounded_rectangle(((x0 + x1) / 2 - 60, y0 + 34, (x0 + x1) / 2 + 60, y0 + 56), 12, fill=(30, 32, 40))
    # app bar: generic four-point sparkle + title
    cy = sy0 + 92; sp = [(sx0 + 56, cy - 26), (sx0 + 64, cy - 8), (sx0 + 82, cy), (sx0 + 64, cy + 8), (sx0 + 56, cy + 26), (sx0 + 48, cy + 8), (sx0 + 30, cy), (sx0 + 48, cy - 8)]
    d.polygon(sp, fill=(90, 110, 240))
    fr.text((sx0 + 104, cy), title, F("b", 40), (30, 32, 40), anchor="lm")
    d.line((sx0, sy0 + 140, sx1, sy0 + 140), fill=(225, 225, 235), width=3)
    fr.box((x0, y0, x1, y1), "phone")
    return (sx0, sy0 + 150, sx1, sy1)

def checker(fr, box, cell=24):
    x0, y0, x1, y1 = map(int, box); d = fr.d
    d.rectangle(box, fill=(255, 255, 255))
    for y in range(y0, y1, cell):
        for x in range(x0, x1, cell):
            if ((x - x0) // cell + (y - y0) // cell) % 2: d.rectangle((x, y, min(x + cell, x1), min(y + cell, y1)), fill=(214, 214, 222))

def before_after(fr, box, before_spr, after_spr, k=1.0, t=0.0, lab=("PHOTO", "STICKER")):
    """Trend-result card: plain photo on the left, die-cut result on a transparency checkerboard on the right."""
    if k <= .02: return
    x0, y0, x1, y1 = box; s = eback(k); cx = (x0 + x1) / 2
    w = (x1 - x0) * s; x0, x1 = cx - w / 2, cx + w / 2
    d = fr.d; d.rounded_rectangle((x0, y0, x1, y1), 36, fill=(255, 255, 255), outline=INK, width=6)
    mid = (x0 + x1) / 2; pw = (x1 - x0) / 2 - 50
    d.rounded_rectangle((x0 + 24, y0 + 24, mid - 26, y1 - 90), 22, fill=(150, 190, 225))
    checker(fr, (mid + 26, y0 + 24, x1 - 24, y1 - 90))
    if s > .7:
        place(fr, before_spr, (x0 + 24 + mid - 26) / 2, (y0 + y1 - 66) / 2, scale=min(1, pw / before_spr.size[0]) * .95, check=False)
        bob = math.sin(t * 5) * 6
        place(fr, after_spr, (mid + 26 + x1 - 24) / 2, (y0 + y1 - 66) / 2 + bob, scale=min(1, pw / after_spr.size[0]) * 1.0, rot=math.sin(t * 3) * 4, check=False)
        f = F("black", 40)
        fr.text(((x0 + mid) / 2, y1 - 48), lab[0], f, INK, anchor="mm"); fr.text(((mid + x1) / 2, y1 - 48), lab[1], f, (220, 60, 40), anchor="mm")
        d.polygon([(mid - 18, (y0 + y1) / 2 - 60), (mid + 22, (y0 + y1) / 2 - 30), (mid - 18, (y0 + y1) / 2)], fill=(220, 60, 40))
    fr.box((x0, y0, x1, y1), "before/after card")

def rule_card(fr, box, num, title, sub, k=1.0, acc=(225, 60, 50)):
    if k <= .02: return
    x0, y0, x1, y1 = box; dx = (1 - eout(k)) * -25
    x0 += dx; x1 += dx; d = fr.d
    d.rounded_rectangle((x0 + 8, y0 + 10, x1 + 8, y1 + 10), 30, fill=(0, 0, 0, 50))
    d.rounded_rectangle((x0, y0, x1, y1), 30, fill=(255, 255, 255), outline=INK, width=5)
    r = 44; cx, cy = x0 + 30 + r, (y0 + y1) / 2
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=acc); fr.text((cx, cy + 2), str(num), BANG(70), (255, 255, 255), anchor="mm")
    fr.text((x0 + 150, y0 + 22), title, F("black", 56), INK)
    fr.text((x0 + 150, y0 + 98), sub, F("b", 48), (70, 70, 80), spacing=6)
    fr.box((x0, y0, x1, y1), "rule card")

def chat_msg(fr, x, y, who, body=None, spr=None, mine=False, k=1.0, maxw=520):
    """Generic group-chat message: name + text, or name + sticker sprite. Returns bottom y."""
    if k <= .02: return y
    d = fr.d; s = eback(k)
    if spr is not None:
        h = spr.size[1] * .5 * s
        fr.text((x + 8, y), who, F("b", 30), (200, 80, 40)); place(fr, spr, x + spr.size[0] * .25 + 10, y + 40 + h / 2, scale=.5 * s, check=False)
        return y + 50 + spr.size[1] * .5
    f = F("sb", 38); tw = d.textlength(body, font=f) + 44
    bx0 = x if not mine else x + maxw - tw
    d.rounded_rectangle((bx0, y, bx0 + tw, y + 104), 24, fill=(255, 255, 255) if not mine else (210, 245, 215))
    fr.text((bx0 + 22, y + 10), who, F("b", 28), (200, 80, 40) if not mine else (40, 130, 70))
    fr.text((bx0 + 22, y + 48), body, f, INK)
    return y + 118

def talk(R, t, spk):
    """Mouth frame 0/1/2 from line timing (simple flap at ~9 Hz while the speaker's line plays)."""
    L = R.speaking(t, spk)
    if not L: return 0
    return (1, 2, 1, 0)[int(t * 9) % 4]

def lufs_of(mp4):
    import subprocess, tempfile
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-vn", "-ac", "2", f"{d}/a.wav"], check=True)
        return A.lufs(f"{d}/a.wav")
