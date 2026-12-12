"""Ravi Uncle Tries the Trend - Ep 3: AI Sticker Pack (Nano Banana 3 transparent stickers, Gemini app, Dec 2026).
Run: python3 ep03.py <out_dir>
"""
import sys, math
from kit import *

NAME = "RaviTriesTrend_Ep3_AI_Sticker_Pack"
RV, RY = "am_fenrir", "af_heart"
RU, RI = "Ravi Uncle", "Riya"

LINES = [
    Line(RV, "Ravi Uncle ka sticker pack ready! Ye trend sab kar rahe hain?", tag="hook", who=RU, speed=1.18, sfx="pop", gap=.2),
    Line(RV, "Gemini ka naya Nano Banana three. Ek photo daalo, ban gaya sticker!",
         "Gemini ka naya Nano Banana 3. Ek photo daalo, ban gaya sticker!", tag="what", who=RU, speed=1.18, sfx="whoosh", gap=.25),
    Line(RY, "Prompt: Turn my photo into a die-cut sticker, white border, transparent background.",
         tag="prompt", who=RI, speed=1.15, sfx="whoosh", gap=.2),
    Line(RY, "Free account pe bhi chalta hai, bas daily limit.", tag="free", who=RI, speed=1.18, gap=.2),
    Line(RV, "Maine pachaas bana diye! Good morning, chai, aur seen karke reply nahi kiya wala!",
         "Maine 50 bana diye! Good morning, chai, aur 'seen karke reply nahi kiya' wala!", tag="twist", who=RU, speed=1.2, sfx="pop", gap=.2),
    Line(RV, "Ab family group mein roz subah, pachaas stickers!", "Ab family group mein roz subah, 50 stickers!", tag="spam", who=RU, speed=1.18, sfx="beep", gap=.25),
    Line(RY, "Uncle, ruko! Pehle Riya ke teen rules.", "Uncle, ruko! Pehle Riya ke 3 rules.", tag="stop", who=RI, speed=1.15, sfx="hit", gap=.25),
    Line(RY, "Ek. Sirf apni photo. Bachchon ya doosron ki, bina pooche nahi.", "1. Sirf apni photo. Bachchon ya doosron ki, bina pooche nahi.",
         tag="r1", who=RI, speed=1.15, sfx="chime", gap=.25),
    Line(RY, "Do. Sirf official app. Free sticker A-P-K ya paid link, scam ho sakta hai.",
         "2. Sirf official app. Free sticker APK ya paid link, scam ho sakta hai.", tag="r2", who=RI, speed=1.15, sfx="chime", gap=.25),
    Line(RY, "Teen. Post karo, toh likho, Made with AI.", "3. Post karo toh likho: Made with AI.", tag="r3", who=RI, speed=1.12, sfx="chime", gap=.25),
    Line(RV, "Us uncle ya dost ko bhejo, jo har trend sabse pehle karta hai. Aur follow karo!", tag="cta", who=RU, speed=1.18, sfx="whoosh", gap=.2),
    Line(RV, "Kyunki agla sticker pack bhi... mera!", tag="loop", who=RU, speed=1.15, gap=.1),
]

LABELS = ["GOOD MORNING", "CHAI PE CHALO", "SEEN?", "JAI HO", "OYE!", "GOOD NIGHT"]
LBG = [(255, 214, 0), (255, 150, 90), (140, 220, 255), (170, 240, 140), (255, 140, 190), (200, 170, 255)]

def big_sticker(m): return die_cut(("ravi", m, "proud", True), .78, 18)
def small_sticker(i, sc=.36):
    mood = ["proud", "proud", "shock", "proud", "shock", "proud"][i]
    return die_cut(("ravi", 0 if i % 2 else 1, mood, False), sc, 12, LABELS[i], LBG[i])

def hook_scene(fr, t, R, t0, head):
    a = t - t0
    m = talk(R, t, RV)
    k = eback(min(1, .55 + a / .35))
    place(fr, big_sticker(m), 540, 690, scale=k, rot=math.sin(t * 2.4) * 3, label="ravi sticker")
    spots = [(255, 485, -12), (830, 520, 10), (250, 925, 8)]
    for i, (x, y, r) in enumerate(spots):
        kk = eback(min(1, max(0, (a - .25 - i * .3) / .3)))
        if kk > 0: place(fr, small_sticker(i, .3), x, y + math.sin(t * 3 + i) * 8, scale=kk, rot=r, label="mini sticker")
    headline(fr, head, 540, 288, 92, k=min(1, .6 + a / .25))

def scene(fr, t, R):
    T = R.T
    if T("stop") <= t < T("cta"): base = bg("dots", (180, 225, 230), (235, 248, 250))
    elif T("twist") <= t < T("stop"): base = bg("dots", (215, 235, 200), (245, 250, 238))
    else: base = bg("dots", (255, 196, 160), (255, 238, 218))
    fr.img.paste(base); fr.d = ImageDraw.Draw(fr.img)

    if t < T("what"):
        hook_scene(fr, t, R, 0, "YE TREND SAB KAR RAHE HAIN?")
    elif t < T("prompt"):
        a = t - T("what")
        headline(fr, "PHOTO SE STICKER!", 540, 288, 96, k=min(1, a / .3))
        m = talk(R, t, RV)
        before_after(fr, (115, 410, 965, 890), ravi(m, "proud", False).crop(ravi(m, "proud", False).getbbox()),
                     die_cut(("ravi", m, "proud", False), .5, 14), k=min(1, a / .45), t=t)
        if a > .8: fr.text((540, 912), "Gemini app  +  Nano Banana 3", F("b", 40), INK, anchor="ma")
    elif t < T("twist"):
        a = t - T("prompt")
        headline(fr, "PROMPT COPY KARO", 540, 284, 88, k=min(1, a / .3))
        sx0, sy0, sx1, sy1 = phone(fr, (190, 390, 890, 1035), "AI app", k=min(1, a / .4))
        if a > .4:
            txt = "Turn my photo into a die-cut sticker, white border, transparent background."
            Lp = R.line("prompt"); p = min(1, max(0, (t - Lp.t0 - .9) / max(.5, Lp.t1 - Lp.t0 - 1.2)))
            shown = txt[:int(len(txt) * p)]
            f = F("sb", 38); rows = R.wrap(shown, f, maxw=480, maxchars=99) if shown else []
            bh = 40 + 48 * max(1, len(rows))
            fr.d.rounded_rectangle((sx1 - 540, sy0 + 20, sx1 - 20, sy0 + 20 + bh), 26, fill=(90, 110, 240))
            fr.d.rounded_rectangle((sx1 - 540, sy0 + 20, sx1 - 440, sy0 + 20 + 40), 12, fill=(150, 165, 250))
            fr.text((sx1 - 490, sy0 + 40), "photo", F("b", 22), (255, 255, 255), anchor="mm")
            for i, r in enumerate(rows): fr.text((sx1 - 516, sy0 + 66 + i * 48), r, f, (255, 255, 255))
            if t > Lp.t1 - .2:
                k2 = min(1, (t - Lp.t1 + .2) / .35)
                checker(fr, (sx0 + 30, sy0 + 290, sx0 + 330, sy1 - 30))
                place(fr, die_cut(("ravi", 0, "proud", True), .32, 12), sx0 + 180, (sy0 + 290 + sy1 - 30) / 2, scale=eback(k2), check=False)
        if t >= T("free"):
            k3 = min(1, (t - T("free")) / .3)
            bubble(fr, (560, sy1 - 230 if a > .4 else 800, 860, sy1 - 60 if a > .4 else 960), "FREE*\ndaily limit", F("black", 46), bg_=(255, 214, 0), k=k3)
    elif t < T("stop"):
        a = t - T("twist")
        headline(fr, "50 STICKERS!" if t < T("spam") else "FAMILY GROUP: 50+", 540, 284, 92, k=min(1, a / .3))
        sx0, sy0, sx1, sy1 = phone(fr, (170, 380, 880, 840), "Family Group", k=min(1, a / .35))
        cw = (sx1 - sx0) / 3
        for i in range(6):
            ti = T("twist") + .3 + i * .45
            if t < ti: continue
            kk = min(1, (t - ti) / .25)
            col, row = i % 3, i // 3
            place(fr, small_sticker(i, .2), sx0 + cw * (col + .5), sy0 + 66 + row * 135, scale=eback(kk), rot=(-6, 4, -3, 6, -5, 3)[i], check=False)
        if t >= T("spam"):
            b = t - T("spam")
            n = min(50, 6 + int(b * 22))
            r = 62; cx, cy = sx1 - 10, sy0 - 120
            fr.d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(225, 40, 40), outline=(255, 255, 255), width=6)
            fr.text((cx, cy + 2), f"{n}+", BANG(60), (255, 255, 255), anchor="mm")
            if b > .9: bubble(fr, (180, 680, 610, 770), "Mummy: Bas karo!!", F("b", 36), k=min(1, (b - .9) / .3))
            if b > 1.6: bubble(fr, (400, 750, 870, 840), "Papa: Ye kaun hai?!", F("b", 36), bg_=(210, 245, 215), k=min(1, (b - 1.6) / .3))
    elif t < T("r1"):
        a = t - T("stop")
        headline(fr, "RUKO UNCLE!", 540, 286, 110, fill=(255, 220, 60), k=min(1, a / .25))
        m = talk(R, t, RY)
        place(fr, die_cut(("riya", m, True), .62, 16), 430, 640, scale=eback(min(1, .4 + a / .3)), label="riya sticker")
        place(fr, die_cut(("ravi", 2, "shock", False), .34, 12), 790, 700, scale=eback(min(1, max(0, a - .3) / .3)), rot=8, label="ravi shock")
    elif t < T("cta"):
        headline(fr, "RIYA KE 3 RULES", 540, 284, 96, fill=(255, 220, 60))
        rows = [("r1", "Sirf apni photo", "Doosron ki? Pehle poocho"),
                ("r2", "Sirf official app", "Fake APK, paid link = scam"),
                ("r3", "Label lagao", "Likho: Made with AI")]
        for i, (tg, ti, su) in enumerate(rows):
            if t >= T(tg) - .1: rule_card(fr, (90, 395 + i * 200, 900, 580 + i * 200), i + 1, ti, su, k=min(1, (t - T(tg) + .1) / .35),
                                           acc=[(225, 60, 50), (240, 140, 20), (40, 150, 90)][i])
    elif t < T("loop"):
        a = t - T("cta")
        place(fr, die_cut(("ravi", talk(R, t, RV), "proud", True), .32, 12), 540 + math.sin(t * 6) * 40, 410 + abs(math.sin(t * 6)) * -14,
              rot=math.sin(t * 6) * 8, label="ravi dance")
    else:
        hook_scene(fr, t, R, T("loop"), "AGLA PACK BHI MERA!")

def build(out):
    R = Reel(NAME, "ravi_trend", LINES, tone="warm", seed=3)
    R.build_audio(f"{out}/cache")
    for i in range(6): R.events.append((R.T("twist") + .3 + i * .45, "pop"))
    R.events.append((R.T("spam") + .9, "beep")); R.events.append((R.T("spam") + 1.6, "beep"))
    at = min(max(.4 * R.dur, R.T("spam")), R.T("r1") - 2.1)
    R.nudge = dict(text="Sticker wale uncle ko bhejo", icon="send", at=at, dur=2.0, xy=(90, 868), bg=(255, 255, 255), fg=(20, 20, 20))
    R.cta = dict(at=R.T("cta"), until=R.T("loop"), icon="send", head="BHEJO!", body="Trend-king uncle ko\nbhejo + Follow karo", acc=(225, 60, 50))
    print(f"dur {R.dur:.1f}s nudge at {at:.1f}s ({at / R.dur:.0%})")
    for L in R.lines: print(f"  {L.tag:7s} {L.t0:5.1f}-{L.t1:5.1f}")
    stills = [0.3, 1.4] + [R.T(k) + .9 for k in ("what", "prompt", "free", "twist", "spam", "stop", "r1", "r3", "cta", "loop")] + [at + 1.0, R.line("prompt").t1 + .3]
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
