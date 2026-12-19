"""Ravi Uncle Tries the Trend - Ep 4: Seet Lehar winter AI video (razai flip -> shawl -> chai on a foggy balcony, Dec 2026).
Run: python3 ep04.py <out_dir>
"""
import sys, math, functools
from kit import *

NAME = "RaviTriesTrend_Ep4_Seet_Lehar_Razai"
RV, RY = "am_fenrir", "af_heart"
RU, RI = "Ravi Uncle", "Riya"

LINES = [
    Line(RV, "Ravi Uncle ka winter AI video! Ye trend sab kar rahe hain?", tag="hook", who=RU, speed=1.3, sfx="pop", gap=.2),
    Line(RV, "Seet Lehar trend! Razai phenko, shawl lapeto, kohre mein chai!", tag="what", who=RU, speed=1.28, sfx="whoosh", gap=.25),
    Line(RY, "Ek photo se do frame banao, phir AI video tool mein chalao.", tag="how", who=RI, speed=1.28, sfx="whoosh", gap=.2),
    Line(RY, "Prompt: Use my photo. Foggy winter morning, I throw off my razai and sip chai. Keep my face same.",
         tag="prompt", who=RI, speed=1.28, gap=.2),
    Line(RY, "Roz kuch free credits milte hain, limit ke saath. Gaana Instagram se lagao.", tag="free", who=RI, speed=1.3, sfx="pop", gap=.25),
    Line(RV, "AI mein main chhe baje uth gaya! Full hero!",
         "AI mein main 6 baje uth gaya! Full hero!", tag="twist", who=RU, speed=1.3, sfx="pop", gap=.2),
    Line(RV, "Asli mein? Gyarah baje bhi razai mein hoon!", "Asli mein? 11 baje bhi razai mein hoon!", tag="asli", who=RU, speed=1.21, sfx="beep", gap=.25),
    Line(RY, "Uncle, ruko! Pehle Riya ke teen rules.", "Uncle, ruko! Pehle Riya ke 3 rules.", tag="stop", who=RI, speed=1.28, sfx="hit", gap=.25),
    Line(RY, "Ek. Sirf apni photo. Kisi aur ki reel mein chehra? Pehle permission.",
         "1. Sirf apni photo. Kisi aur ki reel mein chehra? Pehle permission.", tag="r1", who=RI, speed=1.26, sfx="chime", gap=.25),
    Line(RY, "Do. Prompt ke liye paise ya ajeeb link? Skip karo.",
         "2. Prompt ke liye paise ya ajeeb link? Skip karo.", tag="r2", who=RI, speed=1.26, sfx="chime", gap=.25),
    Line(RY, "Teen. Post karo, toh likho, Made with AI.", "3. Post karo toh likho: Made with AI.", tag="r3", who=RI, speed=1.18, sfx="chime", gap=.25),
    Line(RV, "Us uncle ko bhejo jo har trend sabse pehle karta hai. Follow karo!", tag="cta", who=RU, speed=1.28, sfx="whoosh", gap=.2),
    Line(RV, "Main chala razai mein! Tab tak dekho mera...", tag="loop", who=RU, speed=1.21, gap=.1),
]

FOG1, FOG2 = (150, 170, 190), (215, 225, 235)

# ---------------------------------------------------------------- props (original drawings)
def kulhad(d, cx, cy, s=1.0, t=0.0):
    """Clay chai cup with rising steam."""
    w, h = 70 * s, 84 * s
    d.polygon([(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2), (cx + w * .36, cy + h / 2), (cx - w * .36, cy + h / 2)], fill=(176, 92, 52), outline=INK, width=max(2, int(4 * s)))
    d.ellipse((cx - w / 2, cy - h / 2 - 9 * s, cx + w / 2, cy - h / 2 + 9 * s), fill=(150, 96, 60), outline=INK, width=max(2, int(3 * s)))
    d.line((cx - w * .42, cy - h * .15, cx + w * .42, cy - h * .15), fill=(140, 70, 40), width=max(2, int(4 * s)))
    for k in range(3):
        x = cx + (k - 1) * 18 * s; pts = []
        for j in range(12):
            yy = cy - h / 2 - 14 * s - j * 8 * s
            pts.append((x + math.sin(t * 4 + j * .6 + k) * 8 * s, yy))
        d.line(pts, fill=(255, 255, 255), width=max(2, int(6 * s)), joint="curve")

def quilt(d, box, seed=0):
    """Patchwork razai: coloured squares + stitches."""
    x0, y0, x1, y1 = box
    cols = [(214, 60, 70), (240, 170, 40), (60, 140, 170), (230, 110, 150), (120, 170, 80), (250, 220, 120)]
    d.rounded_rectangle(box, 40, fill=cols[0], outline=INK, width=6)
    cw = (x1 - x0) / 5; ch = (y1 - y0) / 3
    for r in range(3):
        for c in range(5):
            px0, py0 = x0 + c * cw + 12, y0 + r * ch + 12
            d.rounded_rectangle((px0, py0, px0 + cw - 24, py0 + ch - 24), 16, fill=cols[(r * 2 + c + seed) % len(cols)])
            for k in range(0, int(cw - 24), 22): d.line((px0 + k, py0 + 6, px0 + k + 10, py0 + 6), fill=(255, 255, 255), width=3)

@functools.lru_cache(maxsize=8)
def ravi_razai(mouth=0):
    """Ravi Uncle in bed, razai pulled up to his aviators (only bald head + shades peek out). 760x560 RGBA."""
    im = Image.new("RGBA", (760, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((40, 330, 720, 540), 30, fill=(120, 80, 50), outline=INK, width=6)          # bed
    d.rounded_rectangle((180, 60, 580, 250), 70, fill=(245, 245, 250), outline=INK, width=6)          # pillow
    r = ravi(mouth, "proud", False); r = r.crop(r.getbbox())
    sc = .62; r = r.resize((int(r.size[0] * sc), int(r.size[1] * sc)), Image.LANCZOS)
    im.alpha_composite(r, (380 - r.size[0] // 2, 20))
    cover_y = 20 + int(410 * sc)
    quilt(d, (20, cover_y, 740, 520), seed=1)
    return im

@functools.lru_cache(maxsize=4)
def ravi_hero(mouth=0):
    r = ravi(mouth, "proud", True); return r.crop(r.getbbox())

def fog_card(fr, box, kind, t, mouth=0, k=1.0, tag="AI VIDEO"):
    """Video-player card with an original scene. kind: 'balcony' | 'razai' | 'bed'."""
    if k <= .02: return
    x0, y0, x1, y1 = box; s = eout(k); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    x0, x1 = cx - (cx - x0) * s, cx + (x1 - cx) * s; y0, y1 = cy - (cy - y0) * s, cy + (y1 - cy) * s
    w, h = int(x1 - x0), int(y1 - y0)
    if w < 40 or h < 40: return
    im = Image.new("RGBA", (w, h), (0, 0, 0, 255)); d = ImageDraw.Draw(im)
    if kind == "balcony":
        for y in range(h):
            q = y / h; d.line((0, y, w, y), fill=tuple(int(FOG1[i] * (1 - q) + FOG2[i] * q) for i in range(3)) + (255,))
        d.ellipse((w * .62, h * .08, w * .62 + h * .16, h * .24), fill=(255, 240, 200, 200))           # pale winter sun
        r = ravi_hero(mouth); sc = min(.85, h * .78 / r.size[1]); rr = r.resize((int(r.size[0] * sc), int(r.size[1] * sc)), Image.BILINEAR)
        im.alpha_composite(rr, (int(w * .52 - rr.size[0] / 2), h - rr.size[1]))
        ry = int(h * .74)
        d.rectangle((0, ry, w, ry + 16), fill=(90, 70, 60)); d.rectangle((0, h - 14, w, h), fill=(90, 70, 60))
        for x in range(10, w, 46): d.rectangle((x, ry, x + 12, h), fill=(110, 88, 74))
        kulhad(d, w * .16, ry - 44 * (h / 600), s=h / 600, t=t)
        fog = Image.new("RGBA", (w, h), (0, 0, 0, 0)); fd = ImageDraw.Draw(fog)
        for i in range(7):
            fx = ((t * (18 + i * 6) + i * 170) % (w + 400)) - 200; fy = h * (.15 + .11 * i)
            fd.ellipse((fx - 220, fy - 50, fx + 220, fy + 50), fill=(255, 255, 255, 70))
        im.alpha_composite(fog.filter(ImageFilter.GaussianBlur(18)))
    else:
        d.rectangle((0, 0, w, h), fill=(70, 60, 90, 255))
        d.rectangle((w * .08, h * .1, w * .38, h * .42), fill=(110, 120, 150, 255), outline=(40, 35, 55), width=6)  # window
        rz = ravi_razai(mouth); sc = min(w * .92 / rz.size[0], h * .8 / rz.size[1])
        rr = rz.resize((int(rz.size[0] * sc), int(rz.size[1] * sc)), Image.BILINEAR)
        bob = int(math.sin(t * 2) * 4)
        im.alpha_composite(rr, (int(w / 2 - rr.size[0] / 2), h - rr.size[1] - 6 + bob))
        fz = BANG(int(56 * h / 600))
        for i, zz in enumerate(("Z", "z", "Z")):
            a = (t * .8 + i * .33) % 1
            d.text((w * .7 + i * 34 * h / 600, h * .3 - a * 90 * h / 600), zz, font=fz, fill=(255, 255, 255, int(255 * (1 - a))))
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 34, fill=255)
    fr.img.paste(im.convert("RGB"), (int(x0), int(y0)), m); fr.d = ImageDraw.Draw(fr.img)
    fr.d.rounded_rectangle((x0, y0, x1, y1), 34, outline=INK, width=6)
    if s > .8:
        tf = F("black", 30); tw = fr.d.textlength(tag, font=tf)
        fr.d.rounded_rectangle((x0 + 22, y0 + 22, x0 + 22 + tw + 40, y0 + 72), 25, fill=(225, 50, 60))
        fr.text((x0 + 42, y0 + 47), tag, tf, (255, 255, 255), anchor="lm")
        if kind == "balcony":
            p = (t % 6) / 6
            fr.d.rounded_rectangle((x0 + 30, y1 - 30, x1 - 30, y1 - 20), 5, fill=(255, 255, 255))
            fr.d.rounded_rectangle((x0 + 30, y1 - 30, x0 + 30 + (x1 - x0 - 60) * p, y1 - 20), 5, fill=(225, 50, 60))
    fr.box((x0, y0, x1, y1), "video card")

def story_panel(fr, box, idx, t, k):
    """Storyboard panel: 1 RAZAI / 2 SHAWL / 3 CHAI."""
    if k <= .02: return
    x0, y0, x1, y1 = box; s = eback(k); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    x0, x1 = cx - (cx - x0) * s, cx + (x1 - cx) * s; y0, y1 = cy - (cy - y0) * s, cy + (y1 - cy) * s
    d = fr.d
    d.rounded_rectangle((x0 + 8, y0 + 10, x1 + 8, y1 + 10), 28, fill=(0, 0, 0, 60))
    d.rounded_rectangle((x0, y0, x1, y1), 28, fill=(255, 255, 255), outline=INK, width=5)
    lab = ["RAZAI PHENKO", "SHAWL LAPETO", "KOHRA + CHAI"][idx]
    if s > .7:
        iw = x1 - x0 - 30
        if idx == 0:
            rz = ravi_razai(0); sc = iw / rz.size[0]
            place(fr, rz, cx, cy - 20 - math.sin(t * 6) * 10, scale=sc, rot=math.sin(t * 6) * 4, check=False)
        elif idx == 1:
            r = ravi_hero(0); sc = (y1 - y0 - 110) / r.size[1]
            place(fr, r, cx, cy - 20, scale=min(sc, iw / r.size[0]), check=False)
        else:
            kulhad(fr.d, cx, cy + 40, s=1.3, t=t)
        fr.text((cx, y1 - 46), lab, F("black", 32), INK, anchor="mm")
        r = 26; d.ellipse((x0 + 14, y0 + 14, x0 + 14 + 2 * r, y0 + 14 + 2 * r), fill=(225, 50, 60))
        fr.text((x0 + 14 + r, y0 + 14 + r + 2), str(idx + 1), BANG(40), (255, 255, 255), anchor="mm")
    fr.box((x0, y0, x1, y1), "story panel")

def hook_scene(fr, t, R, t0, head):
    a = t - t0
    m = talk(R, t, RV)
    fog_card(fr, (110, 395, 915, 985), "balcony", t, m, k=min(1, .55 + a / .35))
    headline(fr, head, 540, 288, 92, k=min(1, .6 + a / .25))

def scene(fr, t, R):
    T = R.T
    if T("stop") <= t < T("cta"): base = bg("dots", (180, 225, 230), (235, 248, 250))
    elif T("twist") <= t < T("stop"): base = bg("dots", (200, 190, 235), (240, 236, 252))
    else: base = bg("dots", (170, 200, 230), (232, 240, 250))
    fr.img.paste(base); fr.d = ImageDraw.Draw(fr.img)

    if t < T("what"):
        hook_scene(fr, t, R, 0, "YE TREND SAB KAR RAHE HAIN?")
    elif t < T("how"):
        a = t - T("what")
        headline(fr, "SEET LEHAR TREND", 540, 288, 100, k=min(1, a / .3))
        for i in range(3):
            story_panel(fr, (95 + i * 300, 420, 95 + i * 300 + 285, 860), i, t, k=min(1, max(0, (a - .2 - i * .7) / .35)))
    elif t < T("twist"):
        a = t - T("how")
        headline(fr, "AISE BANAO", 540, 284, 96, k=min(1, a / .3))
        sx0, sy0, sx1, sy1 = phone(fr, (190, 390, 890, 1000), "AI video", k=min(1, .5 + a / .3))
        if t < T("prompt"):
            steps = ["1  Apni 1 photo", "2  2 frames banao", "3  Video tool mein chalao"]
            for i, st in enumerate(steps):
                ti = T("how") + .4 + i * .7
                if t < ti: continue
                kk = min(1, (t - ti) / .3)
                yy = sy0 + 40 + i * 120 + (1 - eout(kk)) * 30
                fr.d.rounded_rectangle((sx0 + 30, yy, sx1 - 30, yy + 96), 24, fill=(235, 238, 255), outline=(90, 110, 240), width=4)
                fr.text((sx0 + 56, yy + 48), st, F("b", 38), (30, 32, 40), anchor="lm")
        else:
            txt = "Use my photo. Foggy winter morning, I throw off my razai and sip chai on the balcony. Keep my face same."
            Lp = R.line("prompt"); p = min(1, max(0, (t - Lp.t0 - .6) / max(.5, Lp.t1 - Lp.t0 - .9)))
            shown = txt[:int(len(txt) * p)]
            f = F("sb", 34); rows = R.wrap(shown, f, maxw=470, maxchars=99) if shown else []
            bh = 40 + 44 * max(1, len(rows))
            fr.d.rounded_rectangle((sx1 - 540, sy0 + 20, sx1 - 20, sy0 + 20 + bh), 26, fill=(90, 110, 240))
            fr.d.rounded_rectangle((sx1 - 540, sy0 + 20, sx1 - 440, sy0 + 60), 12, fill=(150, 165, 250))
            fr.text((sx1 - 490, sy0 + 40), "photo", F("b", 22), (255, 255, 255), anchor="mm")
            for i, r in enumerate(rows): fr.text((sx1 - 516, sy0 + 66 + i * 44), r, f, (255, 255, 255))
            if t > Lp.t1 - .3 and t < T("free") + .2:
                k2 = min(1, (t - Lp.t1 + .3) / .35)
                fog_card(fr, (sx0 + 30, sy0 + bh + 50, sx0 + 330, sy1 - 20), "balcony", t, 0, k=k2, tag="AI")
            if t >= T("free"):
                k3 = min(1, (t - T("free")) / .3)
                bubble(fr, (sx0 + 20, sy1 - 160, sx1 - 20, sy1 - 82), "FREE credits*  daily limit", F("black", 40), bg_=(255, 214, 0), k=k3)
                if t > T("free") + 2.2:
                    bubble(fr, (sx0 + 20, sy1 - 72, sx1 - 20, sy1 - 8), "Gaana: Instagram music se", F("b", 36), bg_=(255, 255, 255), k=min(1, (t - T("free") - 2.2) / .3))
    elif t < T("asli"):
        a = t - T("twist")
        headline(fr, "AI MEIN: 6 BAJE HERO!", 540, 284, 92, k=min(1, a / .3))
        fog_card(fr, (110, 395, 915, 985), "balcony", t, talk(R, t, RV), k=min(1, a / .35), tag="AI VIDEO")
    elif t < T("stop"):
        a = t - T("asli")
        headline(fr, "ASLI MEIN: 11 BAJE...", 540, 284, 92, fill=(255, 220, 60), k=min(1, a / .3))
        fog_card(fr, (95, 420, 455, 760), "balcony", t, 0, k=1, tag="AI")
        fog_card(fr, (480, 420, 915, 985), "bed", t, talk(R, t, RV), k=min(1, a / .35), tag="ASLI")
        if a > .6:
            kk = min(1, (a - .6) / .3); r = 80 * eback(kk); cx, cy = 275, 845
            fr.d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255), outline=INK, width=6)
            if kk > .7:
                fr.d.line((cx, cy, cx, cy - 62), fill=INK, width=8); fr.d.line((cx, cy, cx - 34, cy - 20), fill=INK, width=10)
                fr.text((cx, cy + 112), "11:00 AM", F("black", 40), (200, 40, 50), anchor="mm")
            fr.box((cx - r, cy - r, cx + r, cy + 135), "clock")
    elif t < T("r1"):
        a = t - T("stop")
        headline(fr, "RUKO UNCLE!", 540, 286, 110, fill=(255, 220, 60), k=min(1, a / .25))
        m = talk(R, t, RY)
        place(fr, die_cut(("riya", m, True), .62, 16), 430, 640, scale=eback(min(1, .4 + a / .3)), label="riya sticker")
        place(fr, ravi_razai(0), 760, 800, scale=.34 * eback(min(1, max(0, a - .3) / .3)), rot=6, label="ravi razai")
    elif t < T("cta"):
        headline(fr, "RIYA KE 3 RULES", 540, 284, 96, fill=(255, 220, 60))
        rows = [("r1", "Sirf apni photo", "Kisi ki reel? Pehle poocho"),
                ("r2", "Prompt ke paise? Skip", "Ajeeb link = scam"),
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
            headline(fr, "CHALA RAZAI MEIN!", 540, 288, 92, k=min(1, a / .25))
            fog_card(fr, (110, 395, 915, 985), "bed", t, talk(R, t, RV), k=min(1, .55 + a / .35), tag="ASLI")
        else:
            hook_scene(fr, t, R, T("loop") + 1.4, "TAB TAK DEKHO...")

def build(out):
    R = Reel(NAME, "ravi_trend", LINES, tone="warm", seed=4)
    R.build_audio(f"{out}/cache")
    for i in range(3): R.events.append((R.T("what") + .2 + i * .7, "pop"))
    R.events.append((R.T("asli") + .6, "beep"))
    at = min(max(.4 * R.dur, R.T("twist")), R.T("stop") - 2.1)
    R.nudge = dict(text="Razai wale uncle ko bhejo", icon="send", at=at, dur=2.0, xy=(90, 1060 - 150), bg=(255, 255, 255), fg=(20, 20, 20))
    R.cta = dict(at=R.T("cta"), until=R.T("loop"), icon="send", head="BHEJO!", body="Trend-king uncle ko\nbhejo + Follow karo", acc=(225, 60, 50))
    print(f"dur {R.dur:.1f}s nudge at {at:.1f}s ({at / R.dur:.0%})")
    for L in R.lines: print(f"  {L.tag:7s} {L.t0:5.1f}-{L.t1:5.1f}")
    stills = [0.3, 1.4] + [R.T(k) + .9 for k in ("what", "how", "prompt", "free", "twist", "asli", "stop", "r1", "r3", "cta", "loop")] + \
             [R.T("what") + 2.4, R.T("free") + 2.8, at + 1.0, R.T("loop") + 1.8, R.line("prompt").t1 + .2]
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
