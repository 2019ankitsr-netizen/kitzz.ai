"""Ravi Uncle Tries the Trend - Ep 5: "Goodbye 2026, Welcome 2027" AI photo/video trend (Dec 2026).
Walk away from giant burning 2026 digits while a golden 2027 rises with fireworks. Twist: the AI writes 2072.
Run: python3 ep05.py <out_dir>
"""
import sys, math, functools
from kit import *

NAME = "RaviTriesTrend_Ep5_Goodbye_2026_Welcome_2027"
RV, RY = "am_fenrir", "af_heart"
RU, RI = "Ravi Uncle", "Riya"

LINES = [
    Line(RV, "Ravi Uncle ki twenty twenty-seven entry! Ye trend sab kar rahe hain?",
         "Ravi Uncle ki 2027 entry! Ye trend sab kar rahe hain?", tag="hook", who=RU, speed=1.32, sfx="pop", gap=.15),
    Line(RV, "Peeche twenty twenty-six jalta hai, aage twenty twenty-seven chamakta hai!",
         "Peeche 2026 jalta hai, aage 2027 chamakta hai!", tag="what", who=RU, speed=1.32, sfx="whoosh", gap=.2),
    Line(RY, "Gemini ya ChatGPT mein apni photo, aur ye prompt.", tag="how", who=RI, speed=1.32, sfx="whoosh", gap=.15),
    Line(RY, "Same face. I walk away from burning twenty twenty-six. Golden twenty twenty-seven rises behind me, fireworks.",
         "Prompt: Same face. I walk away from burning 2026. Golden 2027 rises behind me, fireworks.",
         tag="prompt", who=RI, speed=1.34, gap=.15),
    Line(RY, "Photo free mein, daily limit ke saath. Video ke liye photo-to-video tool.",
         tag="free", who=RI, speed=1.34, sfx="pop", gap=.2),
    Line(RV, "AI mein main full hero! Seedha twenty twenty-seven mein!",
         "AI mein main full hero! Seedha 2027 mein!", tag="twist", who=RU, speed=1.32, sfx="pop", gap=.15),
    Line(RV, "Par AI ne likh diya twenty seventy-two! Uncle se seedha Dadaji!",
         "Par AI ne likh diya 2072! Uncle se seedha Dadaji!", tag="asli", who=RU, speed=1.28, sfx="beep", gap=.2),
    Line(RY, "Uncle, digits zoom karke check karo! Ab Riya ke teen rules.",
         "Uncle, digits zoom karke check karo! Ab Riya ke 3 rules.", tag="stop", who=RI, speed=1.32, sfx="hit", gap=.2),
    Line(RY, "Ek. Sirf apni photo. Bachchon ki? Pehle poocho.",
         "1. Sirf apni photo. Bachchon ki? Pehle poocho.", tag="r1", who=RI, speed=1.3, sfx="chime", gap=.2),
    Line(RY, "Do. Template ke paise, ya A P K link? Skip karo.",
         "2. Template ke paise ya APK link? Skip karo.", tag="r2", who=RI, speed=1.3, sfx="chime", gap=.2),
    Line(RY, "Teen. Post karo, toh likho, Made with AI.", "3. Post karo toh likho: Made with AI.", tag="r3", who=RI, speed=1.22, sfx="chime", gap=.2),
    Line(RV, "Us uncle ko bhejo jo har trend sabse pehle karta hai. Follow karo!", tag="cta", who=RU, speed=1.3, sfx="whoosh", gap=.15),
    Line(RV, "Main chala twenty twenty-seven mein! Tab tak dekho meri...", "Main chala 2027 mein! Tab tak dekho meri...", tag="loop", who=RU, speed=1.24, gap=.1),
]

SKY1, SKY2 = (16, 14, 44), (78, 40, 92)
GOLD_F, GOLD_S = (255, 210, 70), (170, 110, 20)
SILV_F, SILV_S = (225, 215, 205), (120, 70, 50)

# ---------------------------------------------------------------- props (original drawings)
@functools.lru_cache(maxsize=32)
def digits_img(text, size, face, side):
    """Chunky 3D digits (extruded) as an RGBA sprite."""
    f = F("black", size)          # Inter Black: Bangers draws 7 like a 1
    tw = int(ImageDraw.Draw(Image.new("RGBA", (4, 4))).textlength(text, font=f))
    im = Image.new("RGBA", (tw + size // 2, int(size * 1.35)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    ex = max(4, size // 14)
    for i in range(ex, 0, -1):
        d.text((size // 6 + i, size // 8 + i), text, font=f, fill=side + (255,), stroke_width=max(2, size // 40), stroke_fill=INK + (255,))
    d.text((size // 6, size // 8), text, font=f, fill=face + (255,), stroke_width=max(2, size // 40), stroke_fill=INK + (255,))
    return im.crop(im.getbbox())

def flames(d, box, t, n=7, s=1.0):
    """Flickering flame tongues along the top of a box."""
    x0, y0, x1, y1 = box
    for i in range(n):
        cx = x0 + (i + .5) * (x1 - x0) / n
        hh = (60 + 30 * math.sin(t * 9 + i * 1.7)) * s; ww = (x1 - x0) / n * .55
        for col, k in (((230, 70, 30), 1.0), ((255, 160, 40), .7), ((255, 235, 120), .42)):
            top = y0 + (y1 - y0) * .35 - hh * k
            sway = math.sin(t * 7 + i) * 8 * s * k
            d.polygon([(cx - ww * k, y0 + (y1 - y0) * .45), (cx - ww * k * .5, y0 + (y1 - y0) * .2), (cx + sway, top),
                       (cx + ww * k * .5, y0 + (y1 - y0) * .2), (cx + ww * k, y0 + (y1 - y0) * .45)], fill=col + (235,))

def firework(d, cx, cy, t, period=1.6, phase=0.0, r=110, col=(255, 210, 70)):
    a = ((t + phase) % period) / period
    if a < .05: return
    rr = r * eout(min(1, a * 1.4)); fade = 1 - a
    for j in range(14):
        ang = j / 14 * math.tau
        x1, y1 = cx + math.cos(ang) * rr, cy + math.sin(ang) * rr
        x0, y0 = cx + math.cos(ang) * rr * .55, cy + math.sin(ang) * rr * .55
        d.line((x0, y0, x1, y1), fill=col + (int(255 * fade),), width=max(2, int(r / 22)))
        d.ellipse((x1 - 4, y1 - 4, x1 + 4, y1 + 4), fill=(255, 255, 255, int(255 * fade)))

@functools.lru_cache(maxsize=4)
def ravi_hero(mouth=0):
    r = ravi(mouth, "proud", True); return r.crop(r.getbbox())

def entry_card(fr, box, t, mouth=0, k=1.0, tag="AI VIDEO", new="2027", progress=True, ravi_on=True):
    """Video-player card: night road, burning 2026 behind, golden <new> rising with fireworks, Ravi Uncle walking in."""
    if k <= .02: return
    x0, y0, x1, y1 = box; s = eout(k); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    x0, x1 = cx - (cx - x0) * s, cx + (x1 - cx) * s; y0, y1 = cy - (cy - y0) * s, cy + (y1 - cy) * s
    w, h = int(x1 - x0), int(y1 - y0)
    if w < 40 or h < 40: return
    im = Image.new("RGBA", (w, h), (0, 0, 0, 255)); d = ImageDraw.Draw(im, "RGBA")
    hz = int(h * .6)
    for y in range(hz):
        q = y / hz; d.line((0, y, w, y), fill=tuple(int(SKY1[i] * (1 - q) + SKY2[i] * q) for i in range(3)) + (255,))
    for i in range(26):
        sx = (i * 137) % w; sy = (i * 71) % max(1, int(hz * .7))
        tw_ = 2 + (math.sin(t * 3 + i) > .4) * 2; d.ellipse((sx - tw_, sy - tw_, sx + tw_, sy + tw_), fill=(255, 255, 230, 200))
    d.rectangle((0, hz, w, h), fill=(40, 38, 52, 255))
    d.polygon([(w * .44, hz), (w * .56, hz), (w * .98, h), (w * .02, h)], fill=(68, 66, 80, 255))
    for j in range(6):                                        # dashes moving towards camera
        q = ((j / 6) + t * .35) % 1; yy = hz + (h - hz) * q * q; ww = 3 + 10 * q
        d.rectangle((w / 2 - ww, yy, w / 2 + ww, yy + 6 + 26 * q), fill=(250, 210, 60, 255))
    sc = h / 600
    # burning 2026 behind (left)
    old = digits_img("2026", int(112 * sc), SILV_F, SILV_S)
    ox, oy = int(w * .035), int(hz - old.size[1] - 6 * sc)
    flames(d, (ox, oy - old.size[1] * .1, ox + old.size[0], oy + old.size[1] * .5), t, n=8, s=sc)
    im.alpha_composite(old, (ox, oy))
    # golden new year rising (right, top)
    nw = digits_img(new, int(170 * sc), GOLD_F if new == "2027" else (255, 120, 110), GOLD_S if new == "2027" else (150, 30, 30))
    rise = math.sin(t * 2.2) * 6 * sc
    nx, ny = int(w * .95 - nw.size[0]), int(h * .1 + rise)
    fx = Image.new("RGBA", (w, h), (0, 0, 0, 0)); fd = ImageDraw.Draw(fx)
    firework(fd, nx + nw.size[0] * .2, ny - 4, t, 1.7, 0, 90 * sc)
    firework(fd, nx + nw.size[0] * .85, ny + 10, t, 1.9, .8, 110 * sc, (255, 120, 180))
    firework(fd, w * .3, h * .12, t, 2.1, 1.3, 70 * sc, (140, 220, 255))
    im.alpha_composite(fx)
    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((nx - 30, ny - 30, nx + nw.size[0] + 30, ny + nw.size[1] + 30), fill=(255, 200, 80, 90))
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(30)))
    im.alpha_composite(nw, (nx, ny))
    # Ravi Uncle walking towards camera
    if ravi_on:
        r = ravi_hero(mouth); rs = min(.75, h * .62 / r.size[1]) * (1 + .03 * math.sin(t * 1.5))
        rr = r.resize((int(r.size[0] * rs), int(r.size[1] * rs)), Image.BILINEAR)
        rr = rr.rotate(math.sin(t * 6) * 2.5, resample=Image.BICUBIC, expand=True)
        bob = int(abs(math.sin(t * 6)) * 10 * sc)
        im.alpha_composite(rr, (int(w * .6 - rr.size[0] / 2), h - rr.size[1] + 4 - bob))
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 34, fill=255)
    fr.img.paste(im.convert("RGB"), (int(x0), int(y0)), m); fr.d = ImageDraw.Draw(fr.img)
    fr.d.rounded_rectangle((x0, y0, x1, y1), 34, outline=INK, width=6)
    if s > .8:
        tf = F("black", 30); tw = fr.d.textlength(tag, font=tf)
        fr.d.rounded_rectangle((x0 + 22, y1 - 78, x0 + 22 + tw + 40, y1 - 28), 25, fill=(225, 50, 60))
        fr.text((x0 + 42, y1 - 53), tag, tf, (255, 255, 255), anchor="lm")
        if progress:
            p = (t % 6) / 6
            fr.d.rounded_rectangle((x0 + 30, y1 - 18, x1 - 30, y1 - 10), 4, fill=(255, 255, 255))
            fr.d.rounded_rectangle((x0 + 30, y1 - 18, x0 + 30 + (x1 - x0 - 60) * p, y1 - 10), 4, fill=(225, 50, 60))
    fr.box((x0, y0, x1, y1), "video card")
    return (x0, y0, x1, y1, nx, ny, nw.size)

def story_panel(fr, box, idx, t, k):
    """Storyboard panel: 1 2026 JALAO / 2 AAGE CHALO / 3 2027 + PATAKHE."""
    if k <= .02: return
    x0, y0, x1, y1 = box; s = eback(k); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    x0, x1 = cx - (cx - x0) * s, cx + (x1 - cx) * s; y0, y1 = cy - (cy - y0) * s, cy + (y1 - cy) * s
    d = fr.d
    d.rounded_rectangle((x0 + 8, y0 + 10, x1 + 8, y1 + 10), 28, fill=(0, 0, 0, 60))
    d.rounded_rectangle((x0, y0, x1, y1), 28, fill=(34, 28, 70), outline=INK, width=5)
    lab = ["2026 JALAO", "AAGE CHALO", "2027 + PATAKHE"][idx]
    if s > .7:
        iw = x1 - x0 - 40
        if idx == 0:
            im = digits_img("2026", 120, SILV_F, SILV_S); sc = iw / im.size[0]
            dd = ImageDraw.Draw(fr.img, "RGBA")
            flames(dd, (cx - iw / 2, cy - 70 - 60, cx + iw / 2, cy - 70 + 30), t, n=5, s=.9)
            fr.d = ImageDraw.Draw(fr.img)
            place(fr, im, cx, cy - 40, scale=sc, check=False)
        elif idx == 1:
            r = ravi_hero(0); sc = min((y1 - y0 - 130) / r.size[1], iw / r.size[0])
            place(fr, r, cx, cy - 30 - abs(math.sin(t * 6)) * 10, scale=sc, rot=math.sin(t * 6) * 3, check=False)
        else:
            im = digits_img("2027", 120, GOLD_F, GOLD_S); sc = iw / im.size[0]
            dd = ImageDraw.Draw(fr.img, "RGBA")
            firework(dd, cx - 50, cy - 120, t, 1.5, 0, 70); firework(dd, cx + 60, cy - 100, t, 1.7, .7, 60, (255, 120, 180))
            fr.d = ImageDraw.Draw(fr.img)
            place(fr, im, cx, cy - 10 + math.sin(t * 3) * 6, scale=sc, check=False)
        fr.text((cx, y1 - 46), lab, F("black", 30), (255, 255, 255), anchor="mm")
        r = 26; d.ellipse((x0 + 14, y0 + 14, x0 + 14 + 2 * r, y0 + 14 + 2 * r), fill=(225, 50, 60))
        fr.text((x0 + 14 + r, y0 + 14 + r + 2), str(idx + 1), BANG(40), (255, 255, 255), anchor="mm")
    fr.box((x0, y0, x1, y1), "story panel")

def magnifier(fr, cx, cy, r, k, text="2072"):
    """Zoom lens over the wrong digits."""
    if k <= .02: return
    rr = r * eback(k); d = fr.d
    d.line((cx + rr * .7, cy + rr * .7, cx + rr * 1.25, cy + rr * 1.25), fill=INK, width=22)
    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(255, 255, 255), outline=INK, width=10)
    if k > .6:
        im = digits_img(text, 110, (255, 120, 110), (150, 30, 30)); place(fr, im, cx, cy, scale=min(1, rr * 1.5 / im.size[0]), check=False)
        d.line((cx - rr * .7, cy + rr * .55, cx + rr * .7, cy + rr * .55), fill=(220, 40, 40), width=8)
    fr.box((cx - rr, cy - rr, cx + rr * 1.25, cy + rr * 1.25), "magnifier")

_headline = headline
def headline(fr, text, cx, y, size=96, **kw):
    if any(ch.isdigit() for ch in text): return _headline(fr, text, cx, y + 6, int(size * .8), font=lambda z: F("black", z), sw=7, **kw)
    return _headline(fr, text, cx, y, size, **kw)

def hook_scene(fr, t, R, t0, head):
    a = t - t0
    entry_card(fr, (110, 395, 915, 985), t, talk(R, t, RV), k=min(1, .55 + a / .35))
    headline(fr, head, 540, 288, 92, k=min(1, .6 + a / .25))

def scene(fr, t, R):
    T = R.T
    if T("stop") <= t < T("cta"): base = bg("dots", (180, 225, 230), (235, 248, 250))
    elif T("twist") <= t < T("stop"): base = bg("dots", (255, 205, 150), (255, 240, 220))
    else: base = bg("dots", (190, 180, 235), (238, 234, 252))
    fr.img.paste(base); fr.d = ImageDraw.Draw(fr.img)

    if t < T("what"):
        hook_scene(fr, t, R, 0, "YE TREND SAB KAR RAHE HAIN?")
    elif t < T("how"):
        a = t - T("what")
        headline(fr, "GOODBYE 2026, WELCOME 2027", 540, 288, 88, k=min(1, a / .3))
        for i in range(3):
            story_panel(fr, (95 + i * 300, 420, 95 + i * 300 + 285, 860), i, t, k=min(1, max(0, (a - .2 - i * .8) / .35)))
    elif t < T("twist"):
        a = t - T("how")
        headline(fr, "AISE BANAO", 540, 284, 96, k=min(1, a / .3))
        sx0, sy0, sx1, sy1 = phone(fr, (190, 390, 890, 1000), "AI app", k=min(1, .5 + a / .3))
        if t < T("prompt"):
            steps = ["1  Apni 1 photo", "2  Gemini / ChatGPT", "3  Ye prompt likho"]
            for i, st in enumerate(steps):
                ti = T("how") + .4 + i * .7
                if t < ti: continue
                kk = min(1, (t - ti) / .3)
                yy = sy0 + 40 + i * 120 + (1 - eout(kk)) * 30
                fr.d.rounded_rectangle((sx0 + 30, yy, sx1 - 30, yy + 96), 24, fill=(235, 238, 255), outline=(90, 110, 240), width=4)
                fr.text((sx0 + 56, yy + 48), st, F("b", 38), (30, 32, 40), anchor="lm")
        else:
            txt = "Use my photo, same face. I walk away from giant burning 2026 numbers. Golden 2027 rises behind me, fireworks."
            Lp = R.line("prompt"); p = min(1, max(0, (t - Lp.t0 - .6) / max(.5, Lp.t1 - Lp.t0 - .9)))
            shown = txt[:int(len(txt) * p)]
            f = F("sb", 34); rows = R.wrap(shown, f, maxw=470, maxchars=99) if shown else []
            bh = 40 + 44 * max(1, len(rows))
            if t < Lp.t1 - .2:
                fr.d.rounded_rectangle((sx1 - 540, sy0 + 20, sx1 - 20, sy0 + 20 + bh), 26, fill=(90, 110, 240))
                fr.d.rounded_rectangle((sx1 - 540, sy0 + 20, sx1 - 440, sy0 + 60), 12, fill=(150, 165, 250))
                fr.text((sx1 - 490, sy0 + 40), "photo", F("b", 22), (255, 255, 255), anchor="mm")
                for i, r in enumerate(rows): fr.text((sx1 - 516, sy0 + 66 + i * 44), r, f, (255, 255, 255))
            else:
                k2 = min(1, (t - Lp.t1 + .2) / .35)
                entry_card(fr, (sx0 + 24, sy0 + 20, sx1 - 24, sy1 - 175), t, 0, k=k2, tag="AI", progress=False)
            if t >= T("free"):
                k3 = min(1, (t - T("free")) / .3)
                bubble(fr, (sx0 + 20, sy1 - 160, sx1 - 20, sy1 - 82), "FREE*  daily limit", F("black", 40), bg_=(255, 214, 0), k=k3)
                if t > T("free") + 2.4:
                    bubble(fr, (sx0 + 20, sy1 - 72, sx1 - 20, sy1 - 8), "Video: photo-to-video tool", F("b", 34), bg_=(255, 255, 255), k=min(1, (t - T("free") - 2.4) / .3))
    elif t < T("asli"):
        a = t - T("twist")
        headline(fr, "AI MEIN: FULL HERO!", 540, 284, 96, k=min(1, a / .3))
        entry_card(fr, (110, 395, 915, 985), t, talk(R, t, RV), k=min(1, a / .35))
    elif t < T("stop"):
        a = t - T("asli")
        headline(fr, "2072?! SEEDHA DADAJI", 540, 284, 92, fill=(255, 220, 60), k=min(1, a / .3))
        info = entry_card(fr, (110, 395, 915, 985), t, talk(R, t, RV), k=1, tag="AI VIDEO", new="2072")
        if a > .5 and info:
            x0, y0, _, _, nx, ny, (nw, nh) = info
            magnifier(fr, 290, 815, 100, min(1, (a - .5) / .35))
    elif t < T("r1"):
        a = t - T("stop")
        headline(fr, "ZOOM KARKE CHECK!", 540, 286, 100, fill=(255, 220, 60), k=min(1, a / .25))
        m = talk(R, t, RY)
        place(fr, die_cut(("riya", m, True), .62, 16), 400, 650, scale=eback(min(1, .4 + a / .3)), label="riya sticker")
        place(fr, die_cut(("ravi", 2, "shock", False), .36, 12), 770, 760, scale=eback(min(1, max(0, a - .3) / .3)), rot=6, label="ravi shock")
    elif t < T("cta"):
        headline(fr, "RIYA KE 3 RULES", 540, 284, 96, fill=(255, 220, 60))
        rows = [("r1", "Sirf apni photo", "Bachche? Pehle poocho"),
                ("r2", "Paid template? Skip", "APK / ajeeb link = scam"),
                ("r3", "Label lagao", "Likho: Made with AI")]
        for i, (tg, ti, su) in enumerate(rows):
            if t >= T(tg) - .1: rule_card(fr, (90, 395 + i * 200, 900, 580 + i * 200), i + 1, ti, su, k=min(1, (t - T(tg) + .1) / .35),
                                           acc=[(225, 60, 50), (240, 140, 20), (40, 150, 90)][i])
    elif t < T("loop"):
        place(fr, die_cut(("ravi", talk(R, t, RV), "proud", True), .32, 12), 540 + math.sin(t * 6) * 40, 410 + abs(math.sin(t * 6)) * -14,
              rot=math.sin(t * 6) * 8, label="ravi dance")
    else:
        a = t - T("loop")
        if a < 1.4:
            headline(fr, "CHALA 2027 MEIN!", 540, 288, 96, k=min(1, a / .25))
            entry_card(fr, (110, 395, 915, 985), t, talk(R, t, RV), k=min(1, .55 + a / .35))
        else:
            hook_scene(fr, t, R, T("loop") + 1.4, "TAB TAK DEKHO...")

def build(out):
    R = Reel(NAME, "ravi_trend", LINES, tone="warm", seed=5)
    R.build_audio(f"{out}/cache")
    for i in range(3): R.events.append((R.T("what") + .2 + i * .8, "pop"))
    R.events.append((R.T("asli") + .5, "beep"))
    at = min(max(.4 * R.dur, R.T("twist")), R.T("stop") - 2.1)
    R.nudge = dict(text="2027 wale dost ko bhejo", icon="send", at=at, dur=2.0, xy=(90, 1060 - 150), bg=(255, 255, 255), fg=(20, 20, 20))
    R.cta = dict(at=R.T("cta"), until=R.T("loop"), icon="send", head="BHEJO!", body="Trend-king uncle ko\nbhejo + Follow karo", acc=(225, 60, 50))
    print(f"dur {R.dur:.1f}s nudge at {at:.1f}s ({at / R.dur:.0%})")
    for L in R.lines: print(f"  {L.tag:7s} {L.t0:5.1f}-{L.t1:5.1f}")
    stills = [0.3, 1.4] + [R.T(k) + .9 for k in ("what", "how", "prompt", "free", "twist", "asli", "stop", "r1", "r3", "cta", "loop")] + \
             [R.T("what") + 2.6, R.T("free") + 3.0, at + 1.0, R.T("loop") + 1.8, R.line("prompt").t1 + .2]
    mp4 = R.render(scene, out, stills=sorted(stills))
    print("violations:", len(R.violations))
    seen = set()
    for v in R.violations:
        if (v[1], v[3]) not in seen: seen.add((v[1], v[3])); print("  ", v)
    import subprocess, os, shutil
    tmp = mp4 + ".wav"; tmp2 = mp4 + ".norm.wav"; fin = mp4 + ".tmp.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-vn", "-ac", "2", "-ar", "48000", tmp], check=True)
    A.loudnorm(tmp, tmp2)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-i", tmp2, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", fin], check=True)
    shutil.move(fin, mp4); os.remove(tmp); os.remove(tmp2)
    print("LUFS", round(lufs_of(mp4), 2))
    return mp4

if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else "out")
