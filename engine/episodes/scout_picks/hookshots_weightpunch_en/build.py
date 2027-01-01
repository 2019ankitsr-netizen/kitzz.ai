"""Scout picks · S4 Hook Shots · 07 · A fluffy cloud weighs ~500,000 kg (Swiss Kinetic Type).
Kit copied from engine/episodes/s4_hook04_goldfish_myth.py + s4_kit_build.py (newest non-Blender s4_hook; Blender not installed).

NEW techniques (scout_20261219 Top pick 3 + S4 idea 2):
- line-rise: every hook line rises out of a mask strip, words staggered 55 ms, ease cubic-bezier(0.16,1,0.3,1),
  420 ms per word, whole line in place <= 0.8 s.
- variable-weight punch: the key word animates Inter's WEIGHT axis 100 -> 900 (Pillow set_variation_by_axes),
  left-anchored so width changes never shift the grid. One punch per hook ("weighs").
- weight-as-data: during the count-up, the number's weight tracks its value (0 thin -> 500,000 black); 0.5 g is drawn thin.

Facts (checked 1 Jan 2027, 2+ sources each):
- 1 km^3 cumulus, ~0.5 g water per m^3, 1 billion m^3 -> ~500,000 kg (1.1 million lb): USGS Water Science School
  "How much does a cloud weigh?"; Library of Congress Everyday Mysteries; LiveScience (NCAR's Peggy LeMone, ~550 tons).
- "about 100 elephants": LiveScience (LeMone); EarthDate (UT Austin) "Puffy clouds weigh in".
- floats: droplets tiny, warm updrafts overcome gravity, cloud less dense than the dry air below: EarthDate, USGS, LiveScience.
- falls as rain when droplets clump: Library of Congress; LiveScience.
Usage: python3 build.py OUT_DIR
"""
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); ENG = os.path.join(HERE, "..", "..", "..")
sys.path.insert(0, ENG); sys.path.insert(0, os.path.join(ENG, "pilots"))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H
from s4_199 import INK, RED, CREAM, GREY, BASE

V = "am_michael"
NAME = "HookShots_WeightPunch_EN"
VF = os.environ.get("INTER_VF", "/home/claude/fonts/gf/ofl/inter/Inter[opsz,wght].ttf")
BLUE, SKY = (40, 90, 200), (214, 228, 246)

LINES = [
    Line(V, "This fluffy cloud weighs | half a million kilos.", "This fluffy cloud weighs 500,000 kg.", speed=1.08, tag="hook", sfx="hit", gap=.2),
    Line(V, "That's about a hundred elephants, | floating over your head.", "That's about 100 elephants, floating over your head.", tag="ele", sfx="whoosh"),
    Line(V, "Take a normal puffy cloud, | about one kilometre on each side.", "Take a normal puffy cloud, about 1 km on each side.", tag="size", sfx="tick"),
    Line(V, "Each cubic metre holds just half a gram of water.", "Each cubic metre holds just 0.5 g of water.", tag="gram", sfx="tick"),
    Line(V, "But the cloud has a billion cubic metres.", "But the cloud has a billion cubic metres.", tag="billion", sfx="whoosh"),
    Line(V, "Half a gram, times a billion. | Five hundred thousand kilos.", "0.5 g × 1 billion = 500,000 kg.", tag="math", sfx="tick"),
    Line(V, "That's the U S Geological Survey's own estimate.", "That's the US Geological Survey's own estimate.", tag="src", sfx="tick"),
    Line(V, "So why doesn't it fall?", pre=.25, pitch=1, tag="why", drop=True),
    Line(V, "The drops are tiny, and spread out. | Rising warm air keeps them up.", tag="tiny", sfx="whoosh"),
    Line(V, "When they clump into bigger drops, | they fall. | That's rain.", tag="rain", sfx="tick"),
    Line(V, "Save this, | and send it to the friend who thinks clouds weigh nothing.", tag="cta", sfx="pop", gap=.2),
    Line(V, "Now look up at that fluffy cloud.", tag="loop", gap=.05),
]

# ---------- timing spec: cubic-bezier(0.16, 1, 0.3, 1) ----------
def bez(x, p1=(0.16, 1.0), p2=(0.3, 1.0)):
    x = min(1.0, max(0.0, x))
    if x in (0.0, 1.0): return x
    bx = lambda u: 3 * (1 - u) ** 2 * u * p1[0] + 3 * (1 - u) * u * u * p2[0] + u ** 3
    by = lambda u: 3 * (1 - u) ** 2 * u * p1[1] + 3 * (1 - u) * u * u * p2[1] + u ** 3
    lo, hi = 0.0, 1.0
    for _ in range(28):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if bx(m) < x else (lo, m)
    return by((lo + hi) / 2)
WORD_DUR, STAGGER = .42, .055

_VC = {}
def VFont(size, wght):
    key = (int(size), int(round(wght / 10) * 10))
    if key not in _VC:
        f = ImageFont.truetype(VF, key[0]); f.set_variation_by_axes([32, max(100, min(900, key[1]))]); _VC[key] = f
    return _VC[key]

def rise(fr, t, t0, text, xy, size, col=INK, wght=850, punch=None, punch_at=.55, punch_dur=.38):
    """Line-rise: words rise out of a mask strip (staggered). punch = index of the word whose weight animates 100->900.
    Word slots are laid out at their FINAL weight, so the grid never moves; the punch word is left-anchored."""
    if t < t0: return
    f = VFont(size, wght); words = text.split(" "); lh = int(size * 1.22)
    strip = Image.new("RGBA", (W - xy[0], lh), (0, 0, 0, 0)); sd = ImageDraw.Draw(strip); x = 0
    for j, w in enumerate(words):
        k = bez((t - t0 - j * STAGGER) / WORD_DUR)
        fw = f
        if punch == j:
            kp = bez((t - t0 - punch_at) / punch_dur); fw = VFont(size, 100 + 800 * kp)
        if k > 0: sd.text((x, (1 - k) * lh + size * .02), w, font=fw, fill=col + (255,), anchor="la")
        x += sd.textlength(w + " ", font=VFont(size, 900 if punch == j else wght))
    fr.img.paste(strip, (xy[0], xy[1]), strip); fr.d = ImageDraw.Draw(fr.img)
    wfull = ImageDraw.Draw(Image.new("RGB", (4, 4))).textlength(" ".join(words), font=VFont(size, 900 if punch is not None else wght))
    fr.box((xy[0], xy[1], xy[0] + wfull, xy[1] + lh), text[:40])

def heavy_count(fr, t, t0, value, xy, size, dur=.9, fmt="{:,}", col=INK, wmin=100, wmax=900):
    """Approved count-up, but the weight tracks the value (number literally gets heavier)."""
    if t < t0: return 0
    k = eout((t - t0) / dur); n = int(round(k * value))
    s = fmt.format(n); f = VFont(size, wmin + (wmax - wmin) * (n / value))
    fr.text(xy, s, f, col); return k

def pill(fr, t, t0, text, xy, size=84, bg=RED, fg=(255, 255, 255)):
    if t < t0: return
    f = VFont(size, 850); w = fr.d.textlength(text, font=f) + 60; h = size * 1.3
    k = bez((t - t0) / .45); x, y = xy
    fr.d.rounded_rectangle((x, y, x + max(h, w * k), y + h), int(h / 2), fill=bg)
    if k > .85: fr.text((x + 30, y + h / 2), text, f, fg, anchor="lm")

# ---------- flat, thick-outline drawings (original) ----------
def cloud(d, cx, cy, s, fill=(255, 255, 255), out=INK, lw=10):
    blobs = [(-1.0, .25, .62), (-.45, -.2, .78), (.25, -.35, .9), (.9, .05, .7), (.35, .35, .6), (-.35, .38, .6)]
    for ox, oy, r in blobs:
        R_ = r * s; d.ellipse((cx + ox * s - R_ - lw, cy + oy * s - R_ - lw, cx + ox * s + R_ + lw, cy + oy * s + R_ + lw), fill=out)
    d.rounded_rectangle((cx - 1.55 * s - lw, cy + .05 * s - lw, cx + 1.5 * s + lw, cy + .95 * s + lw), int(.45 * s), fill=out)
    for ox, oy, r in blobs:
        R_ = r * s; d.ellipse((cx + ox * s - R_, cy + oy * s - R_, cx + ox * s + R_, cy + oy * s + R_), fill=fill)
    d.rounded_rectangle((cx - 1.55 * s, cy + .05 * s, cx + 1.5 * s, cy + .95 * s), int(.45 * s), fill=fill)

def elephant(d, x, y, s, col):
    d.ellipse((x, y + 10 * s, x + 46 * s, y + 38 * s), fill=col)                  # body
    d.ellipse((x + 34 * s, y + 2 * s, x + 60 * s, y + 28 * s), fill=col)          # head
    d.rectangle((x + 52 * s, y + 18 * s, x + 60 * s, y + 44 * s), fill=col)       # trunk
    for lx in (6, 16, 28, 38): d.rectangle((x + lx * s, y + 30 * s, x + (lx + 7) * s, y + 46 * s), fill=col)

def cube(d, x, y, a, col=INK, lw=8, fill=None):
    o = a * .42
    front = [(x, y + o), (x + a, y + o), (x + a, y + o + a), (x, y + o + a)]
    top = [(x, y + o), (x + o, y), (x + a + o, y), (x + a, y + o)]
    side = [(x + a, y + o), (x + a + o, y), (x + a + o, y + a), (x + a, y + o + a)]
    if fill:
        d.polygon(top, fill=tuple(min(255, c + 25) for c in fill)); d.polygon(side, fill=tuple(max(0, c - 25) for c in fill)); d.polygon(front, fill=fill)
    for poly in (front, top, side): d.line(poly + [poly[0]], fill=col, width=lw, joint="curve")

RNG = random.Random(7)
DROPS = [(RNG.uniform(140, 820), RNG.uniform(660, 960)) for _ in range(60)]

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else R.lead
    if t < R.lead: tag, t0 = "hook", R.lead - .2
    ph = (t - t0) / max(.01, L.t1 - L.t0) if L else 0
    d.rectangle((65, 288, 470, 334), fill=RED); fr.text((80, 292), "HOOK SHOT 07", F("xb", 32), (255, 255, 255))
    if tag in ("hook", "loop"):
        h0 = t0 - .2 if tag == "hook" else t0
        cloud(d, 850, 600, 60)
        rise(fr, t, h0, "This fluffy cloud", (80, 372), 92)
        rise(fr, t, h0 + .12, "weighs", (80, 490), 170, punch=0, punch_at=.45)
        if tag == "hook": heavy_count(fr, t, h0 + 1.0, 500000, (80, 690), 185, dur=1.0)
        else: fr.text((80, 690), "500,000", VFont(185, 900), INK)
        if tag == "loop" or t > h0 + 1.9: rise(fr, t, h0 + 1.9 if tag == "hook" else h0, "kg", (86, 905), 96, col=RED)
    elif tag == "ele":
        rise(fr, t, t0, "≈ 100 elephants", (80, 372), 104)
        n = int(min(100, max(0, (t - t0 - .3) / 1.4 * 100)))
        for i in range(n):
            cx, cy = 90 + (i % 10) * 80, 540 + (i // 10) * 48
            elephant(d, cx, cy, 1.0, INK if i % 10 else RED)
    elif tag == "size":
        k = bez((t - t0) / .7); a = 360 * k
        if a > 10: cube(d, 140, 520 + (360 - a) * .5, a, fill=SKY)
        if k > .6: cloud(d, 330, 760, 80 * k)
        rise(fr, t, t0, "1 km × 1 km × 1 km", (80, 372), 80)
        if ph > .5: fr.text((660, 980), "1 km", F("black", 64), RED)
    elif tag == "gram":
        cube(d, 110, 380, 170, fill=SKY)
        heavy_count(fr, t, t0 + .1, 5, (100, 640), 250, dur=.6, fmt="0.{} g", wmin=100, wmax=180)
        rise(fr, t, t0 + .2, "of water", (110, 930), 64, col=GREY, wght=800)
        rise(fr, t, t0, "per 1 m³", (420, 440), 84)
    elif tag == "billion":
        rise(fr, t, t0, "× 1 billion", (80, 372), 110, col=RED)
        heavy_count(fr, t, t0 + .3, 1000000000, (80, 560), 124, dur=1.2, wmin=300, wmax=900)
        rise(fr, t, t0 + .5, "cubic metres", (86, 740), 80, col=GREY)
    elif tag == "math":
        rise(fr, t, t0, "0.5 g × 1 billion", (80, 372), 96)
        rise(fr, t, t0 + .2, "=", (80, 520), 110, col=RED)
        heavy_count(fr, t, t0 + .5, 500000, (80, 650), 180, dur=1.1)
        if t > t0 + 1.2: rise(fr, t, t0 + 1.2, "kg", (86, 860), 110, col=RED)
        if ph > .75: pill(fr, t, L.t0 + (L.t1 - L.t0) * .75, "Not light.", (330, 870))
    elif tag == "src":
        fr.text((84, 380), "Source:", F("xb", 64), GREY)
        rise(fr, t, t0, "US Geological", (84, 470), 104)
        rise(fr, t, t0 + .08, "Survey", (84, 600), 104)
        rise(fr, t, t0 + .3, "Water Science School", (88, 760), 56, col=RED, wght=800)
        rise(fr, t, t0 + .5, "Also: NCAR scientist's estimate", (88, 850), 46, col=GREY, wght=700)
    elif tag == "why":
        cloud(d, 520, 760 + math.sin(t * 2) * 6, 110)
        rise(fr, t, t0, "So why doesn't", (80, 372), 104)
        rise(fr, t, t0 + .1, "it fall?", (80, 500), 104, col=RED)
    elif tag in ("tiny", "rain"):
        rise(fr, t, t0, "Tiny drops." if tag == "tiny" else "Clump → fall", (80, 372), 104, col=INK if tag == "tiny" else RED)
        rise(fr, t, t0 + .1, "Warm air rises." if tag == "tiny" else "= rain.", (80, 500), 84, col=RED if tag == "tiny" else INK)
        a = t - t0
        for i, (x, y) in enumerate(DROPS):
            if tag == "tiny":
                yy = y + math.sin(a * 2 + i) * 6 - 6
                d.ellipse((x - 7, yy - 7, x + 7, yy + 7), fill=BLUE)
            else:
                if i % 6: continue
                yy = min(1020, y + max(0, a - .6) ** 2 * 260)
                d.ellipse((x - 16, yy - 22, x + 16, yy + 16), fill=BLUE); d.polygon([(x - 14, yy - 10), (x + 14, yy - 10), (x, yy - 40)], fill=BLUE)
        if tag == "tiny":
            for j in range(4):
                ax = 170 + j * 200; p = ((a * .9 + j * .25) % 1.0); ay = 1030 - p * 340
                d.line((ax, ay + 110, ax, ay), fill=RED, width=10); d.polygon([(ax - 24, ay + 10), (ax + 24, ay + 10), (ax, ay - 26)], fill=RED)
    elif tag == "cta":
        fr.text((70, 372), "500,000 kg", VFont(110, 900), GREY)

R = Reel(NAME, "swiss", LINES, tone="warm", seed=47, tail=.5)
R.cap_style.update(fg=(255, 255, 255), hi=(255, 90, 90), bg=(15, 15, 15, 235))

def setup(R):
    for L in LINES: pass
    R.nudge = dict(text="Save this fact", icon="save", at=round(R.dur * .40, 2), dur=1.5, bg=RED, fg=(255, 255, 255))
    R.cta = dict(at=R.T("cta"), until=R.T("loop") - .05, icon="send", head="Save + send", body="to the friend who thinks\nclouds weigh nothing.",
                 bg=INK, acc=RED, fg=(255, 255, 255))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    for L in LINES: L.speed = round(L.speed * 1.06, 3)
    R.build_audio(f"{out}/cache"); setup(R)
    print("duration", round(R.dur, 2), "nudge", R.nudge["at"], "ask from end", round(R.dur - R.T("cta"), 2))
    if os.environ.get("AUDIO_ONLY"): sys.exit()
    st = [0.3, 0.6, 1.0, 1.5, 2.2, 3.0] + [L.t0 + .5 for L in LINES] + [L.t1 - .15 for L in LINES] + [R.nudge["at"] + .8, R.dur - .2]
    print(R.render(scene, out, stills=sorted(set(round(x, 2) for x in st))))
    print("violations", len(R.violations), R.violations[:20])
