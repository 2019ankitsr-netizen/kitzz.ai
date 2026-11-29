"""Sharma Ghar AI Wala · Ep 6 · "Nakli Awaaz Call" — STYLE: Video-Call Split (flat, thick outlines), copied from sharma_ep5.
Mummy (Kanpur) gets a call in Bunty's AI-cloned voice; she asks the family code word, the fake answers confidently, wrong.
Real Bunty (Bengaluru) calls: tips (hang up + call the saved number; family code word; 1930). Twist: real Bunty never remembers it."""
import os, sys, math, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from kit import *                      # noqa: F401,F403
import lines49 as LN
from sharma_ep5 import (BGI, bunty, papa_room, bunty_room, blinking, mouth,
                        ORANGE, MAROON, TEAL, NAVY, SKIN, SKIN2, CREAMS, PURPLE, PBOX, BBOX, FULL)

NAME = "SharmaGhar_Ep6_NakliAwaazCall"
PINK = (226, 62, 118); GOLD = (244, 190, 52); HAIR = (34, 26, 28); RED = (225, 40, 48); SCAM_BG = (58, 22, 30)
GROUP = {"hook": "scam", "awaaz": "scam", "secret": "scam", "code": "mummy", "fakeans": "scam", "galat": "scam",
         "real": "call", "tip1": "call", "tip2": "call", "help": "call", "how": "call",
         "twist": "mummy2", "haan": "bunty", "cta": "cta", "loop": "scam"}

# ---------------------------------------------------------------- Mummy
def mummy(d, cx, cy, s=1.0, talk=0.0, blink=False, mood="calm", t=0):
    r = 90 * s
    # saree body + pallu with gold border
    d.rounded_rectangle((cx - 150 * s, cy + 70 * s, cx + 150 * s, cy + 400 * s), int(70 * s), fill=PINK, outline=OUT, width=6)
    d.polygon([(cx - 140 * s, cy + 110 * s), (cx - 80 * s, cy + 80 * s), (cx + 150 * s, cy + 330 * s), (cx + 150 * s, cy + 400 * s), (cx + 90 * s, cy + 400 * s)],
              fill=(180, 30, 80), outline=OUT)
    d.line([(cx - 80 * s, cy + 80 * s), (cx + 150 * s, cy + 330 * s)], fill=GOLD, width=int(14 * s))
    d.rectangle((cx - 26 * s, cy + 60 * s, cx + 26 * s, cy + 105 * s), fill=SKIN2, outline=OUT, width=5)      # neck
    d.arc((cx - 46 * s, cy + 70 * s, cx + 46 * s, cy + 130 * s), 20, 160, fill=GOLD, width=int(8 * s))        # mangalsutra-style chain
    # hair back + bun
    circ(d, cx, cy - r * 1.02, 40 * s, HAIR)
    d.ellipse((cx - r * 1.1, cy - r * 1.12, cx + r * 1.1, cy + r * .75), fill=HAIR, outline=OUT, width=6)
    for sx in (-1, 1): circ(d, cx + sx * r * .97, cy + 8 * s, 20 * s, SKIN)
    d.ellipse((cx - r, cy - r * 1.02, cx + r, cy + r), fill=SKIN, outline=OUT, width=6)
    d.chord((cx - r * 1.02, cy - r * 1.06, cx + r * 1.02, cy + r * .02), 180, 360, fill=HAIR, outline=OUT, width=5)
    d.line((cx, cy - r * 1.02, cx, cy - r * .5), fill=RED, width=int(7 * s))                                   # sindoor parting
    circ(d, cx, cy - 34 * s, 9 * s, RED, w=3)                                                                   # bindi
    for sx in (-1, 1): circ(d, cx + sx * r * .97, cy + 36 * s, 11 * s, GOLD, w=3)                               # earrings
    # brows
    for sx in (-1, 1):
        lift = 14 * s if (mood == "doubt" and sx > 0) or mood == "shock" else 0
        by = cy - 26 * s - lift
        d.line((cx + sx * 20 * s, by, cx + sx * 58 * s, by - (8 * s if mood == "stern" and sx < 0 else 4 * s)), fill=HAIR, width=int(8 * s))
    # eyes
    for sx in (-1, 1):
        ex, ey = cx + sx * 38 * s, cy + 4 * s
        if mood == "smug": d.arc((ex - 12 * s, ey - 6 * s, ex + 12 * s, ey + 12 * s), 200, 340, fill=OUT, width=int(5 * s))
        elif blink: d.line((ex - 11 * s, ey, ex + 11 * s, ey), fill=OUT, width=int(5 * s))
        elif mood == "shock":
            d.ellipse((ex - 13 * s, ey - 14 * s, ex + 13 * s, ey + 14 * s), fill=(255, 255, 255), outline=OUT, width=int(4 * s))
            d.ellipse((ex - 6 * s, ey - 6 * s, ex + 6 * s, ey + 6 * s), fill=OUT)
        else: d.ellipse((ex - 8 * s, ey - 9 * s, ex + 8 * s, ey + 9 * s), fill=OUT)
        d.line((ex + sx * 8 * s, ey - 9 * s, ex + sx * 16 * s, ey - 15 * s), fill=OUT, width=int(4 * s))          # lash flick
    d.arc((cx - 12 * s, cy + 6 * s, cx + 12 * s, cy + 36 * s), 300, 120, fill=OUT, width=int(5 * s))
    if talk > .05:
        mo = 6 * s + 24 * s * talk; d.ellipse((cx - 22 * s, cy + 50 * s, cx + 22 * s, cy + 50 * s + mo), fill=(150, 36, 60), outline=OUT, width=int(4 * s))
    elif mood == "stern": d.line((cx - 22 * s, cy + 58 * s, cx + 22 * s, cy + 58 * s), fill=(150, 36, 60), width=int(7 * s))
    else: d.arc((cx - 26 * s, cy + 36 * s, cx + 26 * s, cy + 68 * s), 20, 160, fill=(150, 36, 60), width=int(7 * s))

# ---------------------------------------------------------------- rooms + panels
MROOM = papa_room(950, 340); BROOM = bunty_room(950, 328)

def scam_room(w, h):
    im = Image.new("RGB", (w, h), SCAM_BG); d = ImageDraw.Draw(im)
    for y in range(0, h, 10): d.line((0, y, w, y), fill=(70, 28, 38), width=3)         # CRT scanlines
    return im
SROOM = scam_room(950, 328)

def glitch(im, t, amt=1.0):
    a = np.array(im); rng = random.Random(int(t * 12))
    for _ in range(int(7 * amt)):
        y = rng.randint(0, a.shape[0] - 20); hh = rng.randint(6, 22); dx = rng.randint(-26, 26)
        a[y:y + hh] = np.roll(a[y:y + hh], dx, axis=1)
    return Image.fromarray(a)

def place(fr, box, im):
    x0, y0, x1, y1 = box; w, h = int(x1 - x0), int(y1 - y0)
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 36, fill=255)
    fr.img.paste(im, (int(x0), int(y0)), m); fr.d = ImageDraw.Draw(fr.img)
    fr.d.rounded_rectangle(box, 36, outline=OUT, width=7)

def label(fr, box, txt, fill=(255, 255, 255), col=OUT):
    x0, y0, x1, y1 = box; f = F("black", 34); tw = fr.d.textlength(txt, font=f)
    fr.d.rounded_rectangle((x0 + 22, y0 + 20, x0 + 22 + tw + 40, y0 + 72), 26, fill=fill, outline=OUT, width=4)
    fr.text((x0 + 42, y0 + 26), txt, f, col)

def timer(fr, box, t):
    x0, y0, x1, y1 = box; sec = int(t) + 7; tm = f"{sec // 60:02d}:{sec % 60:02d}"
    fr.d.ellipse((x0 + 22, y1 - 58, x0 + 42, y1 - 38), fill=(235, 40, 40))
    fr.text((x0 + 50, y1 - 66), tm, F("xb", 32), (255, 255, 255), stroke=3, stroke_fill=OUT)

def person_panel(fr, box, room, who, txt, t, R, s=1.0, mood="calm", head=(230, 175)):
    w, h = int(box[2] - box[0]), int(box[3] - box[1])
    im = room.resize((w, h)) if room.size != (w, h) else room.copy(); d = ImageDraw.Draw(im)
    spk = {"mummy": LN.MUMMY, "bunty": LN.BUNTY}[who]; talk = mouth(t, R, spk)
    fn = mummy if who == "mummy" else bunty
    fn(d, head[0], head[1] + math.sin(t * 9) * 4 * talk, s, talk, blinking(t, 0 if who == "mummy" else 1.3), mood, t)
    place(fr, box, im); label(fr, box, txt); timer(fr, box, t)

def scam_panel(fr, box, t, R, ended=False, k_end=0.0):
    w, h = int(box[2] - box[0]), int(box[3] - box[1])
    im = SROOM.resize((w, h)) if SROOM.size != (w, h) else SROOM.copy(); d = ImageDraw.Draw(im)
    talk = mouth(t, R, LN.FAKE)
    bunty(d, 230, 175 + math.sin(t * 9) * 4 * talk, 1.0, talk, False, "calm", t)
    # tint into a red-black "deepfake" silhouette + glitch slices
    g = np.array(im.convert("L"), np.float32) / 255
    tint = np.stack([60 + 150 * g, 18 + 40 * g, 30 + 50 * g], -1).clip(0, 255).astype(np.uint8)
    im = Image.fromarray(tint)
    if not ended: im = glitch(im, t, .6 + 1.4 * talk)
    d = ImageDraw.Draw(im)
    # voice waveform bars
    for i in range(18):
        a = (.25 + .75 * abs(math.sin(t * 13 + i * .9))) * (talk if not ended else 0)
        hh = 6 + 70 * a; x = 420 + i * 26
        d.rounded_rectangle((x, 250 - hh, x + 14, 250 + hh * .3), 6, fill=(255, 90, 100))
    if ended:
        ov = Image.new("RGB", im.size, (30, 30, 34)); im = Image.blend(im, ov, .55 * k_end)
    place(fr, box, im)
    label(fr, box, "UNKNOWN NUMBER", fill=(255, 210, 210), col=(150, 20, 30))
    if not ended: timer(fr, box, t)
    else:
        x0, y0, x1, y1 = box; k = eback(k_end)
        if k > .05:
            cx, cy = 760, (y0 + y1) / 2 + 20; r_ = 58 * k
            circ(fr.d, cx, cy, r_, RED, w=6)
            fr.d.line((cx - 30 * k, cy + 6 * k, cx + 30 * k, cy + 6 * k), fill=(255, 255, 255), width=max(1, int(16 * k)))
            fr.d.rounded_rectangle((x0 + 330, y1 - 92, x0 + 620, y1 - 34), 29, fill=OUT)
            fr.text((x0 + 356, y1 - 88), "CALL ENDED", F("black", 40), (255, 255, 255))

def header(fr, t):
    fr.d.rounded_rectangle((65, 286, 545, 340), 27, fill=ORANGE, outline=OUT, width=4)
    fr.text((88, 291), "SHARMA GHAR · AI WALA", F("black", 36), (255, 255, 255))
    fr.d.rounded_rectangle((560, 286, 690, 340), 27, fill=OUT)
    fr.text((582, 291), "EP 6", F("black", 36), (255, 214, 80))

def flag_chip(fr, x, y, txt, t, t0):
    if t < t0: return
    k = eback(prog(t, t0, .3)); f = F("black", 38); tw = fr.d.textlength(txt, font=f)
    w = (tw + 96) * k; h = 62
    fr.d.rounded_rectangle((x, y, x + w, y + h), 31, fill=(255, 255, 255), outline=RED, width=5)
    if k > .8:
        fr.d.line((x + 30, y + 12, x + 30, y + 50), fill=OUT, width=5)
        fr.d.polygon([(x + 32, y + 12), (x + 60, y + 21), (x + 32, y + 32)], fill=RED)
        fr.text((x + 72, y + 8), txt, f, RED)

def phone_icon(d, cx, cy, s, col):
    d.rounded_rectangle((cx - 28 * s, cy - 46 * s, cx + 28 * s, cy + 46 * s), int(10 * s), fill=col, outline=OUT, width=5)
    d.rounded_rectangle((cx - 20 * s, cy - 34 * s, cx + 20 * s, cy + 26 * s), int(4 * s), fill=(255, 255, 255))
    circ(d, cx, cy + 36 * s, 5 * s, (255, 255, 255), w=0)

def say_bubble(fr, t, t0, box, txt, font, tail, fill=(255, 255, 255), col=OUT):
    """Ep5 bubble, plus auto-shrink so text always fits inside the bubble."""
    if t < t0: return
    x0, y0, x1, y1 = box; maxw = x1 - x0 - 64; sz = font.size
    fn = lambda z: F("black", z)
    while sz > 30 and (max(fr.d.textlength(r, font=fn(sz)) for r in txt.split("\n")) > maxw
                       or (sz + 8) * (txt.count("\n") + 1) > y1 - y0 - 40): sz -= 2
    k = eback(prog(t, t0, .28)); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    b = (cx - (cx - x0) * k, cy - (cy - y0) * k, cx + (x1 - cx) * k, cy + (y1 - cy) * k)
    bubble(fr, b, fill, tail if k > .8 else None)
    if k > .7: fr.text((x0 + 32, y0 + 20), txt, fn(sz), col, spacing=6)

# ---------------------------------------------------------------- scenes
def scene(fr, t, R):
    compose(fr, t, R, draw, trans={"code": "zoom", "twist": "zoom", "haan": "whip", "cta": "iris", "real": "whip", "*": "whip"},
            same=lambda a, b: GROUP[a] == GROUP[b])

def draw(fr, tag, t, L, R):
    fr.img = BGI.copy(); fr.d = ImageDraw.Draw(fr.img); header(fr, t)
    t0 = L.t0; g = GROUP[tag]
    if g == "scam":
        k = eout(prog(t, .0, .3)) if tag == "hook" else 1
        mm = {"hook": "shock", "awaaz": "doubt", "secret": "doubt", "fakeans": "stern", "galat": "stern"}.get(tag, "shock")
        person_panel(fr, (PBOX[0] - (1 - k) * 1000, PBOX[1], PBOX[2] - (1 - k) * 1000, PBOX[3]), MROOM, "mummy", "MUMMY · KANPUR", t, R, mood=mm)
        ended = tag == "galat"
        scam_panel(fr, (BBOX[0] + (1 - k) * 1000, BBOX[1], BBOX[2] + (1 - k) * 1000, BBOX[3]), t, R, ended=ended, k_end=prog(t, t0 + .1, .35))
        if tag in ("hook", "loop"):
            say_bubble(fr, t, max(.06, t0 + .02), (480, 795, 905, 1030), "₹50,000\njaldi bhejo!!", F("black", 70), [(500, 840), (420, 820), (500, 890)], fill=(255, 225, 225), col=(150, 20, 30))
        elif tag == "awaaz":
            say_bubble(fr, t, t0 + .05, (470, 400, 960, 600), "Teri awaaz\naisi kyun hai?", F("black", 62), [(500, 560), (430, 600), (540, 590)])
        elif tag == "secret":
            say_bubble(fr, t, t0 + .05, (470, 805, 905, 1025), "Phone mat kaatna!\nKisi ko mat batana!", F("black", 50), [(500, 840), (420, 820), (500, 890)], fill=(255, 225, 225), col=(150, 20, 30))
            flag_chip(fr, 470, 440, "JALDI-JALDI", t, t0 + .5)
            flag_chip(fr, 470, 530, "SECRET RAKHO", t, t0 + 1.1)
        elif tag == "fakeans":
            say_bubble(fr, t, t0 + .05, (470, 805, 905, 1025), "Code word hai…\n“Bunty123”!", F("black", 56), [(500, 840), (420, 820), (500, 890)], fill=(255, 225, 225), col=(150, 20, 30))
        elif tag == "galat":
            say_bubble(fr, t, t0 + .02, (540, 400, 960, 600), "Galat jawaab.\nPhone rakho!", F("black", 56), [(580, 520), (510, 560), (630, 545)])
    elif g in ("mummy", "mummy2"):
        z = 1 + .04 * prog(t, t0, 3)
        mood = "stern" if g == "mummy" else "smug"
        person_panel(fr, FULL, MROOM.resize((950, 688)), "mummy", "MUMMY · KANPUR", t, R, s=1.55 * z, mood=mood, head=(290, 250))
        if g == "mummy":
            say_bubble(fr, t, t0 + .1, (500, 420, 985, 640), "Pehle bata…\ncode word\nkya hai?", F("black", 60), [(520, 590), (450, 640), (570, 620)])
        else:
            kk = eout(prog(t, t0 + .2, .5)); y = 780 + (1 - kk) * 50
            shadowed(fr, (110, y, 900, y + 250), 30, (255, 250, 236), outline=OUT, w=6)
            fr.text((150, y + 24), "Asli Bunty poochta:", F("xb", 50), OUT)
            fr.text((150, y + 92), type_on("“Kaunsa code word?”", prog(t, t0 + (L.t1 - t0) * .3, .7)), HF(64, "baloo"), MAROON)
            fr.text((150, y + 168), type_on("Use toh yaad hi nahi rehta.", prog(t, t0 + (L.t1 - t0) * .62, .6)), HF(50, "baloo"), MAROON)
    elif g in ("call", "cta"):
        mm = "smug" if tag in ("how", "cta") else "calm"
        person_panel(fr, PBOX, MROOM, "mummy", "MUMMY · KANPUR", t, R, mood=mm)
        bm = "wow" if tag == "real" else "calm"
        person_panel(fr, BBOX, BROOM, "bunty", "BUNTY · BENGALURU", t, R, mood=bm)
        if tag == "real":
            say_bubble(fr, t, t0 + .05, (470, 780, 905, 960), "Woh main\nnahi tha!", F("black", 58), [(500, 860), (430, 890), (540, 880)])
            if t > t0 + (L.t1 - t0) * .45:
                kk = eback(prog(t, t0 + (L.t1 - t0) * .45, .3))
                fr.d.rounded_rectangle((470, 430, 470 + 470 * kk, 600), 30, fill=PURPLE, outline=OUT, width=5)
                if kk > .8:
                    fr.text((500, 446), "AI se kisi ki bhi", F("xb", 44), (255, 255, 255))
                    fr.text((500, 512), "awaaz copy!", F("black", 58), (255, 230, 120))
        elif tag in ("tip1", "tip2"):
            st1 = t0 + .05 if tag == "tip1" else R.T("tip1") + .05
            sticky(fr, t, st1, (95, 380, 720, 690), "1. Phone kaato", "Saved number pe\nkhud call karo.", (255, 226, 90), -3,
                   fonts=(F("black", 54), F("xb", 50)))
            if tag == "tip1" and t > st1 + .35: phone_icon(fr.d, 640, 590, 1.0, TEAL)
            if tag == "tip2":
                sticky(fr, t, t0 + .05, (280, 720, 905, 1030), "2. Ghar ka code word", "Sirf family ko\npata ho.", (170, 230, 255), 3,
                       fonts=(F("black", 48), F("xb", 50)))
        elif tag == "help":
            kk = eback(prog(t, t0 + .1, .35)); cx, cy = 540, 700
            bx = (cx - 380 * kk, cy - 190 * kk, cx + 380 * kk, cy + 190 * kk)
            if kk > .05: shadowed(fr, bx, 40, (255, 255, 255), outline=OUT, w=7)
            if kk > .8:
                phone_icon(fr.d, 250, 700, 1.4, RED)
                fr.text((350, 560), "Paise chale gaye?", F("xb", 46), OUT)
                fr.text((350, 610), "1930", F("black", 150), RED)
                fr.text((350, 790), "Cyber fraud helpline", F("xb", 40), OUT)
        elif tag == "how":
            say_bubble(fr, t, t0 + .05, (470, 760, 905, 950), "Aapko pata\nkaise chala?", F("black", 56), [(500, 910), (430, 950), (540, 935)])
    elif g == "bunty":
        person_panel(fr, FULL, BROOM.resize((950, 688)), "bunty", "BUNTY · BENGALURU", t, R, s=1.6, mood="sheepish", head=(300, 300))
        say_bubble(fr, t, t0 + .1, (520, 420, 960, 620), "…Waise,\nkya tha\ncode word?", F("black", 54), [(540, 590), (470, 630), (590, 610)])
    if tag == "cta":
        Confetti(40, 2).draw(fr.d, t, t0)

def phone_fx(R):
    """Make the fake caller sound like a compressed phone line: band-pass 350-3200 Hz, light crush, glitch dropouts."""
    from scipy.signal import butter, sosfilt
    import audio as A
    sos = butter(4, [350, 3200], btype="band", fs=A.SR, output="sos")
    for L in R.lines:
        if L.spk != LN.FAKE: continue
        a0, a1 = int(L.t0 * A.SR), int(L.t1 * A.SR) + 1; seg = R.voice[a0:a1].copy()
        y = sosfilt(sos, seg).astype(np.float32)
        y = np.round(y * 48) / 48                                    # gentle bit-crush
        y = np.tanh(y * 2.2) / np.tanh(2.2)
        rng = np.random.default_rng(int(L.t0 * 100))
        for _ in range(int(len(y) / A.SR * 1.5)):                    # short dropouts
            p = rng.integers(0, max(1, len(y) - 900)); y[p:p + rng.integers(300, 900)] *= .15
        pk = np.abs(seg).max() + 1e-6; y *= pk / (np.abs(y).max() + 1e-6)
        R.voice[a0:a1] = y

def build(out):
    R = Reel(NAME, "story", LN.SHARMA6, tone="warm", seed=6)
    R.cap_style.update(fg=(255, 255, 255), hi=(255, 196, 60), bg=(30, 20, 22, 230))
    dur = R.build_audio(f"{out}/cache")
    phone_fx(R)
    R.nudge = dict(text="Family group mein bhejo", icon="send", at=round(dur * .38, 2), bg=ORANGE, fg=(255, 255, 255))
    R.cta = dict(at=R.T("cta"), icon="send", head="Family group", body="mein bhejo… aur aaj hi\ncode word tay karo.", sub="Mummy-Papa se pehle.",
                 bg=(255, 255, 255), acc=ORANGE, fg=OUT, until=R.T("loop") - .05)
    stills = sorted([.3, 1.2] + [R.T(x) + .7 for x in ["awaaz", "secret", "code", "fakeans", "galat", "real", "tip1", "tip2", "help", "how", "twist", "haan", "cta", "loop"]]
                    + [R.line("twist").t1 - .2, R.line("real").t1 - .3, R.nudge["at"] + 1.0, dur - .2])
    return R, R.render(scene, out, stills=stills)

PREVIEW_STYLE = dict(fg=(255, 255, 255), hi=(255, 196, 60), bg=(30, 20, 22, 230))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out48"
    R, path = build(out)
    print(path, round(R.dur, 1), "s", "violations:", len(R.violations), R.violations[:15])
