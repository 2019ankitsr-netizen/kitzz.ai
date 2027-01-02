"""Ravi Uncle Tries the Trend - Ep 6: "2026 vs 2027" handshake-with-your-future-self AI photo trend (late Dec 2026).
One photo -> split image: tired 2026 self on a rainy evening shakes hands with a smiling 2027 self at sunrise.
Twist: Ravi asks for a "more handsome" 2027 self -> AI removes his moustache and gives the handshake six fingers.
Run: python3 ep06.py <out_dir>
"""
import sys, math, functools
from kit import *
from ep05 import digits_img, GOLD_F, GOLD_S, SILV_F, SILV_S

NAME = "RaviTriesTrend_Ep6_2026_vs_2027_Handshake"
RV, RY = "am_fenrir", "af_heart"
RU, RI = "Ravi Uncle", "Riya"

LINES = [
    Line(RV, "Ravi Uncle ne future self se haath milaya! Ye trend sab kar rahe hain?",
         tag="hook", who=RU, speed=1.32, sfx="pop", gap=.15),
    Line(RV, "Left mein thaka twenty twenty-six wala main, right mein chamakta twenty twenty-seven wala!",
         "Left mein thaka 2026 wala main, right mein chamakta 2027 wala!", tag="what", who=RU, speed=1.34, sfx="whoosh", gap=.2),
    Line(RY, "Gemini ya ChatGPT mein apni saaf photo, aur ye prompt.", tag="how", who=RI, speed=1.32, sfx="whoosh", gap=.15),
    Line(RY, "Split image. Tired me in twenty twenty-six, rain. Smiling me in twenty twenty-seven, sunrise. We shake hands. Same face.",
         "Prompt: Split image. Tired 2026 me, rain. Smiling 2027 me, sunrise. We shake hands. Same face.",
         tag="prompt", who=RI, speed=1.36, gap=.15),
    Line(RY, "Photo free hai, limit ke saath. Paid template? Zaroori nahi.",
         tag="free", who=RI, speed=1.34, sfx="pop", gap=.2),
    Line(RV, "Maine likha, twenty twenty-seven wala Ravi aur handsome banao!",
         "Maine likha: 2027 wala Ravi aur handsome banao!", tag="twist", who=RU, speed=1.32, sfx="pop", gap=.15),
    Line(RV, "Arre! Meri moonchh kahan gayi? Aur haath mein chhe ungliyan!",
         "Arre! Meri moonchh kahan gayi? Aur haath mein 6 ungliyan!", tag="asli", who=RU, speed=1.28, sfx="beep", gap=.2),
    Line(RY, "Uncle, chehra aur ungli check karo! Ab Riya ke teen rules.",
         "Uncle, chehra aur ungli check karo! Ab Riya ke 3 rules.", tag="stop", who=RI, speed=1.32, sfx="hit", gap=.2),
    Line(RY, "Ek. Sirf apni photo. Dost ya bachchon ki? Pehle poocho.",
         "1. Sirf apni photo. Dost ya bachchon ki? Pehle poocho.", tag="r1", who=RI, speed=1.3, sfx="chime", gap=.2),
    Line(RY, "Do. Video template ke paise, ya ajeeb link? Skip karo.",
         "2. Video template ke paise ya ajeeb link? Skip karo.", tag="r2", who=RI, speed=1.3, sfx="chime", gap=.2),
    Line(RY, "Teen. Post karo, toh likho, Made with AI.", "3. Post karo toh likho: Made with AI.", tag="r3", who=RI, speed=1.22, sfx="chime", gap=.2),
    Line(RV, "Us uncle ko bhejo jo har trend sabse pehle karta hai. Follow karo!", tag="cta", who=RU, speed=1.36, sfx="whoosh", gap=.15),
    Line(RV, "Ek baar phir... Ravi Uncle ne haath milaya...", tag="loop", who=RU, speed=1.24, gap=.1),
]

RAIN1, RAIN2 = (38, 46, 66), (78, 88, 110)
SUN1, SUN2 = (255, 150, 80), (255, 226, 150)

# ---------------------------------------------------------------- sprite variants
def _tint(im, col, amt):
    ov = Image.new("RGBA", im.size, col + (0,)); ov.putalpha(im.getchannel("A").point(lambda v: int(v * amt)))
    out = im.copy(); out.alpha_composite(ov); return out

@functools.lru_cache(maxsize=16)
def ravi_v(mouth=0, era="2027", shaved=False):
    """Ravi bust variants: 2026 = tired (grey-blue tint, droopy brows hidden by tint), 2027 = proud; shaved = no moustache."""
    r = ravi(mouth, "proud", False).copy()
    if shaved:
        d = ImageDraw.Draw(r); ox = 20
        d.ellipse((ox + 168, 420, ox + 434, 494), fill=SKIN_R + (255,))
        d.arc((ox + 262, 440, ox + 338, 486), 20, 160, fill=(110, 40, 40), width=8)
        for sx in (-1, 1): d.ellipse((ox + 300 + sx * 95 - 26, 404, ox + 300 + sx * 95 + 26, 456), fill=(236, 150, 120, 255))
    if era == "2026":
        r = _tint(r, (40, 60, 100), .32)
        d = ImageDraw.Draw(r); ox = 20
        for sx in (-1, 1):                       # tired under-eye bags below the aviators
            d.arc((ox + 300 + sx * 62 - 40, 392, ox + 300 + sx * 62 + 40, 424), 20, 160, fill=(90, 70, 80, 255), width=5)
    return r.crop(r.getbbox())

def hands(d, cx, cy, sc, six=False):
    """Two sleeves meeting in a clasped handshake at (cx, cy)."""
    d.line((cx - 330 * sc, cy + 150 * sc, cx - 70 * sc, cy + 10 * sc), fill=MAROON, width=int(64 * sc))
    d.line((cx + 330 * sc, cy + 150 * sc, cx + 70 * sc, cy + 10 * sc), fill=(160, 40, 75), width=int(64 * sc))
    d.rounded_rectangle((cx - 95 * sc, cy - 40 * sc, cx + 95 * sc, cy + 45 * sc), int(34 * sc), fill=SKIN_R, outline=SKIN_R_D, width=max(2, int(5 * sc)))
    n = 6 if six else 4
    fw = 150 * sc / n
    for i in range(n):                           # knuckles / fingers wrapped over the top
        x = cx - 75 * sc + i * fw
        d.rounded_rectangle((x, cy - 62 * sc, x + fw - 4 * sc, cy - 10 * sc), int(12 * sc), fill=SKIN_R, outline=SKIN_R_D, width=max(2, int(4 * sc)))
    d.rounded_rectangle((cx + 60 * sc, cy - 10 * sc, cx + 110 * sc, cy + 30 * sc), int(14 * sc), fill=SKIN_R, outline=SKIN_R_D, width=max(2, int(4 * sc)))   # thumb
    d.rounded_rectangle((cx - 122 * sc, cy - 4 * sc, cx - 92 * sc, cy + 40 * sc), int(6 * sc), fill=GOLD)   # gold watch on 2026 wrist

def split_card(fr, box, t, mL=0, mR=0, k=1.0, bad=False, tag="AI PHOTO", labels=True):
    """Trend result: left rainy 2026 Ravi, right sunrise 2027 Ravi, handshake in the middle."""
    if k <= .02: return
    x0, y0, x1, y1 = box; s = eout(k); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    x0, x1 = cx - (cx - x0) * s, cx + (x1 - cx) * s; y0, y1 = cy - (cy - y0) * s, cy + (y1 - cy) * s
    w, h = int(x1 - x0), int(y1 - y0)
    if w < 40 or h < 40: return
    im = Image.new("RGBA", (w, h), (0, 0, 0, 255)); d = ImageDraw.Draw(im, "RGBA")
    half = w // 2
    for y in range(h):
        q = y / h
        d.line((0, y, half, y), fill=tuple(int(RAIN1[i] * (1 - q) + RAIN2[i] * q) for i in range(3)) + (255,))
        d.line((half, y, w, y), fill=tuple(int(SUN1[i] * (1 - q) + SUN2[i] * q) for i in range(3)) + (255,))
    sc = h / 860
    # left: clouds + rain
    for j, (ax, ay) in enumerate(((.08, .09), (.26, .06), (.4, .12))):
        d.ellipse((w * ax - 70 * sc, h * ay, w * ax + 90 * sc, h * ay + 70 * sc), fill=(95, 100, 118, 255))
    for i in range(34):
        rx = (i * 53 + t * 40) % half; ry = ((i * 97) + t * 900) % h
        d.line((rx, ry, rx - 8 * sc, ry + 34 * sc), fill=(190, 205, 230, 170), width=max(2, int(3 * sc)))
    # right: rising sun + rays
    sx, sy = w * .78, h * .2 + math.sin(t * 2) * 4
    for j in range(12):
        a = j / 12 * math.tau + t * .4
        d.line((sx, sy, sx + math.cos(a) * 190 * sc, sy + math.sin(a) * 190 * sc), fill=(255, 245, 190, 150), width=int(14 * sc))
    d.ellipse((sx - 80 * sc, sy - 80 * sc, sx + 80 * sc, sy + 80 * sc), fill=(255, 236, 120, 255))
    # year digits
    y26 = digits_img("2026", int(96 * sc), SILV_F, SILV_S); im.alpha_composite(y26, (int(w * .08), int(h * .36)))
    y27 = digits_img("2027", int(96 * sc), GOLD_F, GOLD_S); im.alpha_composite(y27, (int(w * .56), int(h * .36)))
    # the two Ravis
    L = ravi_v(mL, "2026"); R = ravi_v(mR, "2027", bad)
    rs = h * .56 / L.size[1]
    Ls = L.resize((int(L.size[0] * rs), int(L.size[1] * rs)), Image.BILINEAR).rotate(3, resample=Image.BICUBIC, expand=True)
    Rs = R.resize((int(R.size[0] * rs), int(R.size[1] * rs)), Image.BILINEAR)
    bob = math.sin(t * 5) * 5 * sc
    Rs = Rs.rotate(math.sin(t * 3) * 2.5, resample=Image.BICUBIC, expand=True)
    im.alpha_composite(Ls, (int(w * .25 - Ls.size[0] / 2), h - Ls.size[1] + int(18 * sc)))
    im.alpha_composite(Rs, (int(w * .75 - Rs.size[0] / 2), int(h - Rs.size[1] + 10 * sc + bob)))
    shake = math.sin(t * 10) * 8 * sc
    hands(d, w / 2, h * .8 + shake, sc * 1.7, six=bad)
    d.line((half, 0, half, h), fill=(255, 255, 255, 200), width=max(2, int(5 * sc)))
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 34, fill=255)
    fr.img.paste(im.convert("RGB"), (int(x0), int(y0)), m); fr.d = ImageDraw.Draw(fr.img)
    fr.d.rounded_rectangle((x0, y0, x1, y1), 34, outline=INK, width=6)
    if s > .8 and tag:
        tf = F("black", 30); tw = fr.d.textlength(tag, font=tf)
        fr.d.rounded_rectangle((x0 + 22, y0 + 22, x0 + 22 + tw + 40, y0 + 72), 25, fill=(225, 50, 60))
        fr.text((x0 + 42, y0 + 47), tag, tf, (255, 255, 255), anchor="lm")
    fr.box((x0, y0, x1, y1), "split card")
    return (x0, y0, x1, y1)

_headline = headline
def headline(fr, text, cx, y, size=96, **kw):
    if any(ch.isdigit() for ch in text): return _headline(fr, text, cx, y + 6, int(size * .8), font=lambda z: F("black", z), sw=7, **kw)
    return _headline(fr, text, cx, y, size, **kw)

CARD = (100, 390, 925, 1030)

def hook_scene(fr, t, R, t0, head):
    a = t - t0
    split_card(fr, CARD, t, 0, talk(R, t, RV), k=min(1, .55 + a / .35))
    headline(fr, head, 540, 284, 92, k=min(1, .6 + a / .25))

def scene(fr, t, R):
    T = R.T
    if T("stop") <= t < T("cta"): base = bg("dots", (180, 225, 230), (235, 248, 250))
    elif T("twist") <= t < T("stop"): base = bg("dots", (255, 205, 150), (255, 240, 220))
    else: base = bg("dots", (200, 190, 240), (240, 236, 252))
    fr.img.paste(base); fr.d = ImageDraw.Draw(fr.img)

    if t < T("what"):
        hook_scene(fr, t, R, 0, "YE TREND SAB KAR RAHE HAIN?")
    elif t < T("how"):
        a = t - T("what")
        headline(fr, "2026 vs 2027", 540, 280, 110, k=min(1, a / .3))
        split_card(fr, CARD, t, talk(R, t, RV), talk(R, t, RV), k=1)
        if a > .5: bubble(fr, (130, 482, 470, 567), "thaka hua", F("black", 44), bg_=(210, 220, 240), k=min(1, (a - .5) / .3))
        if a > 2.3: bubble(fr, (560, 482, 895, 567), "chamakta!", F("black", 44), bg_=(255, 214, 0), k=min(1, (a - 2.3) / .3))
    elif t < T("twist"):
        a = t - T("how")
        headline(fr, "AISE BANAO", 540, 284, 96, k=min(1, a / .3))
        sx0, sy0, sx1, sy1 = phone(fr, (190, 390, 890, 1030), "AI app", k=min(1, .5 + a / .3))
        if t < T("prompt"):
            steps = ["1  Apni 1 saaf photo", "2  Gemini / ChatGPT", "3  Ye prompt likho"]
            for i, st in enumerate(steps):
                ti = T("how") + .4 + i * .7
                if t < ti: continue
                kk = min(1, (t - ti) / .3)
                yy = sy0 + 40 + i * 120 + (1 - eout(kk)) * 30
                fr.d.rounded_rectangle((sx0 + 30, yy, sx1 - 30, yy + 96), 24, fill=(235, 238, 255), outline=(90, 110, 240), width=4)
                fr.text((sx0 + 56, yy + 48), st, F("b", 38), (30, 32, 40), anchor="lm")
        else:
            txt = "Split 9:16 image. Left: tired 2026 me, rainy evening. Right: smiling 2027 me, sunrise. We shake hands. Same face, 5 fingers."
            Lp = R.line("prompt"); p = min(1, max(0, (t - Lp.t0 - .6) / max(.5, Lp.t1 - Lp.t0 - 1.0)))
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
                split_card(fr, (sx0 + 24, sy0 + 20, sx1 - 24, sy1 - 175), t, 0, 0, k=k2, tag="AI")
            if t >= T("free"):
                k3 = min(1, (t - T("free")) / .3)
                bubble(fr, (sx0 + 20, sy1 - 160, sx1 - 20, sy1 - 82), "FREE*  limit ke saath", F("black", 40), bg_=(255, 214, 0), k=k3)
                if t > T("free") + 2.4:
                    bubble(fr, (sx0 + 20, sy1 - 72, sx1 - 20, sy1 - 8), "Paid video template? No", F("b", 34), bg_=(255, 255, 255), k=min(1, (t - T("free") - 2.4) / .3))
    elif t < T("asli"):
        a = t - T("twist")
        headline(fr, "AUR HANDSOME BANAO!", 540, 284, 92, k=min(1, a / .3))
        split_card(fr, CARD, t, 0, talk(R, t, RV), k=1)
        bubble(fr, (560, 482, 895, 567), "+ handsome", F("black", 44), bg_=(255, 214, 0), k=min(1, a / .3))
    elif t < T("stop"):
        a = t - T("asli")
        headline(fr, "MOONCHH KAHAN GAYI?!", 540, 284, 90, fill=(255, 220, 60), k=min(1, a / .3))
        split_card(fr, CARD, t, 0, talk(R, t, RV), k=1, bad=True)
        if a > .3: bubble(fr, (575, 482, 900, 567), "moonchh?", F("black", 44), bg_=(255, 255, 255), k=min(1, (a - .3) / .3))
        if a > 1.6: bubble(fr, (125, 482, 515, 567), "6 UNGLIYAN!", F("black", 46), fg=(255, 255, 255), bg_=(220, 45, 45), k=min(1, (a - 1.6) / .3))
    elif t < T("r1"):
        a = t - T("stop")
        headline(fr, "CHEHRA + UNGLI CHECK!", 540, 286, 92, fill=(255, 220, 60), k=min(1, a / .25))
        m = talk(R, t, RY)
        place(fr, die_cut(("riya", m, True), .62, 16), 400, 650, scale=eback(min(1, .4 + a / .3)), label="riya sticker")
        place(fr, die_cut(("ravi", 2, "shock", False), .36, 12), 770, 760, scale=eback(min(1, max(0, a - .3) / .3)), rot=6, label="ravi shock")
    elif t < T("cta"):
        headline(fr, "RIYA KE 3 RULES", 540, 284, 96, fill=(255, 220, 60))
        rows = [("r1", "Sirf apni photo", "Dost/bachche? Poocho"),
                ("r2", "Paid template? Skip", "Ajeeb link = scam"),
                ("r3", "Label lagao", "Likho: Made with AI")]
        for i, (tg, ti, su) in enumerate(rows):
            if t >= T(tg) - .1: rule_card(fr, (90, 395 + i * 200, 900, 580 + i * 200), i + 1, ti, su, k=min(1, (t - T(tg) + .1) / .35),
                                           acc=[(225, 60, 50), (240, 140, 20), (40, 150, 90)][i])
    elif t < T("loop"):
        place(fr, die_cut(("ravi", talk(R, t, RV), "proud", True), .32, 12), 540 + math.sin(t * 6) * 40, 410 + abs(math.sin(t * 6)) * -14,
              rot=math.sin(t * 6) * 8, label="ravi dance")
    else:
        a = t - T("loop")
        hook_scene(fr, t, R, T("loop"), "EK BAAR PHIR...")

def build(out):
    R = Reel(NAME, "ravi_trend", LINES, tone="warm", seed=6, tail=0.35)
    R.build_audio(f"{out}/cache")
    R.events.append((R.T("asli") + .4, "beep")); R.events.append((R.T("asli") + 1.6, "pop"))
    at = min(max(.4 * R.dur, R.T("twist")), R.T("stop") - 2.1)
    R.nudge = dict(text="Future-self dost ko bhejo", icon="send", at=at, dur=2.0, xy=(90, 1060 - 150), bg=(255, 255, 255), fg=(20, 20, 20))
    R.cta = dict(at=R.T("cta"), until=R.T("loop"), icon="send", head="BHEJO!", body="Trend-king uncle ko\nbhejo + Follow karo", acc=(225, 60, 50))
    print(f"dur {R.dur:.1f}s nudge at {at:.1f}s ({at / R.dur:.0%})")
    for L in R.lines: print(f"  {L.tag:7s} {L.t0:5.1f}-{L.t1:5.1f}")
    stills = [0.3, 1.4] + [R.T(k) + .9 for k in ("what", "how", "prompt", "free", "twist", "asli", "stop", "r1", "r3", "cta", "loop")] + \
             [R.T("what") + 2.8, R.T("asli") + 2.0, at + 1.0, R.line("prompt").t1 + .2]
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
