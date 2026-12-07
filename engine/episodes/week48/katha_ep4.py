"""Dev Katha · Ep 4 · "Sita swayamvar ka dhanush, Ram se pehle kisne uthaya?" (Vivah Panchami) — STYLE: Kalamkari Ink (approved 9 Nov 2026).
Copies the Ep 1-3 look: everything draws itself stroke by stroke in dark-brown ink on cream paper, flat folk fills,
quill nib on headlines, ink-bleed transitions, scalloped borders outside the safe zone. Original folk figures only.
New motifs: the great bow Pinaka (gold bands, recurved tips), folk devi/Sita figure, little Sita, row of kings, varmala of marigolds.
Vivah Panchami: Monday 14 Dec 2026 (checked 7 Dec 2026)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from kit import *                      # noqa: F401,F403
from drawon import Sketch, ellipse_pts, bez, leaf
import lines_katha4 as LN
import audio as A
from katha_ep1 import (BGI, INK, RED, SAF, GOLD, GOLDL, IND, DIND, GRN, SKIN, CREAM, BLUE,
                       eye, head, figure, nib, write, glow)
from katha_ep3 import sage

NAME = "DevKatha_Ep04_VivahPanchami"
HAIR = (38, 24, 18); PINK = (214, 96, 120); MARI = (240, 150, 30); MARI2 = (230, 100, 30); WOOD = (120, 70, 36)

# ---------------------------------------------------------------- new folk motifs
def devi_head(sk, cx, cy, s, skin=SKIN):
    """Female folk head: dark hair framing the face, small gold tiara + maang-tikka, big eyes, bindi, nose ring."""
    sk.shape(ellipse_pts(cx, cy + 6 * s, 70 * s, 80 * s), fill=HAIR, col=INK, w=max(2, int(4 * s)))
    sk.shape(ellipse_pts(cx, cy, 52 * s, 62 * s), fill=skin, col=INK, w=max(2, int(5 * s)))
    sk.shape(bez((cx - 54 * s, cy - 20 * s), (cx - 40 * s, cy - 76 * s), (cx + 40 * s, cy - 76 * s), (cx + 54 * s, cy - 20 * s), 12)
             + [(cx + 30 * s, cy - 40 * s), (cx - 30 * s, cy - 40 * s)], fill=HAIR, col=INK, w=3, cost=10)
    cr = [(cx - 40 * s, cy - 58 * s), (cx + 40 * s, cy - 58 * s), (cx + 22 * s, cy - 104 * s), (cx, cy - 122 * s), (cx - 22 * s, cy - 104 * s)]
    sk.shape(cr, fill=GOLD, col=INK, w=max(2, int(4 * s)))
    sk.line([(cx, cy - 58 * s), (cx, cy - 40 * s)], GOLD, max(2, int(4 * s))); sk.dot(cx, cy - 36 * s, 7 * s, RED)
    eye(sk, cx - 21 * s, cy - 2 * s, s * .95); eye(sk, cx + 21 * s, cy - 2 * s, s * .95)
    sk.dot(cx, cy - 22 * s, 5 * s, RED)
    sk.line(ellipse_pts(cx + 14 * s, cy + 22 * s, 9 * s, 9 * s, n=16), GOLD, max(2, int(3 * s)))
    sk.line(bez((cx - 12 * s, cy + 36 * s), (cx - 4 * s, cy + 42 * s), (cx + 4 * s, cy + 42 * s), (cx + 12 * s, cy + 36 * s), 6), RED, max(2, int(5 * s)))

def devi(cx, cy, s, seed=31, robe=RED, halo=GOLDL, garland=False, arms_up=False):
    """Folk Sita: halo, red lehenga with gold border, saffron dupatta, braid, bangles; optional varmala in hands."""
    sk = Sketch(wobble=1.2, seed=seed)
    if halo: sk.shape(ellipse_pts(cx, cy - 10 * s, 112 * s, 112 * s), fill=halo, col=INK, w=4)
    body = [(cx - 62 * s, cy + 80 * s), (cx + 62 * s, cy + 80 * s), (cx + 140 * s, cy + 360 * s), (cx - 140 * s, cy + 360 * s)]
    sk.shape(body, fill=robe, col=INK, w=5)
    sk.shape([(cx - 134 * s, cy + 320 * s), (cx + 134 * s, cy + 320 * s), (cx + 140 * s, cy + 360 * s), (cx - 140 * s, cy + 360 * s)], fill=GOLD, col=INK, w=3, cost=10)
    for k in range(7): sk.dot(cx - 108 * s + k * 36 * s, cy + 340 * s, 6 * s, RED, cost=3)
    sk.shape([(cx - 62 * s, cy + 80 * s), (cx - 20 * s, cy + 80 * s), (cx + 116 * s, cy + 300 * s), (cx + 76 * s, cy + 320 * s)], fill=SAF, col=INK, w=4)
    sk.line(bez((cx + 40 * s, cy + 10 * s), (cx + 70 * s, cy + 120 * s), (cx + 50 * s, cy + 200 * s), (cx + 66 * s, cy + 260 * s), 14), HAIR, max(3, int(16 * s)))   # braid
    for sx in (-1, 1):
        if arms_up:
            arm = bez((cx + sx * 60 * s, cy + 95 * s), (cx + sx * 120 * s, cy + 80 * s), (cx + sx * 150 * s, cy + 20 * s), (cx + sx * 150 * s, cy - 40 * s), 16)
        else:
            arm = bez((cx + sx * 60 * s, cy + 95 * s), (cx + sx * 130 * s, cy + 150 * s), (cx + sx * 125 * s, cy + 215 * s), (cx + sx * 70 * s, cy + 240 * s), 16)
        sk.line(arm, INK, int(30 * s)); sk.line(arm, SKIN, int(20 * s))
        bx, by = arm[-4]
        sk.line([(bx - 14 * s, by), (bx + 14 * s, by)], GOLD, max(2, int(6 * s)))
    devi_head(sk, cx, cy, s)
    if garland:
        pts = bez((cx - 75 * s, cy + 235 * s), (cx - 60 * s, cy + 330 * s), (cx + 60 * s, cy + 330 * s), (cx + 75 * s, cy + 235 * s), 12)
        for i, (x, y) in enumerate(pts): sk.dot(x, y, 15 * s, MARI if i % 2 else MARI2, cost=3)
    return sk

def king(cx, cy, s, robe, seed):
    """A small swayamvar king: crowned folk figure, moustache, sweat drops drawn in scene."""
    sk = figure(cx, cy, s, SKIN, robe, halo=None, seed=seed)
    sk.line(bez((cx - 26 * s, cy + 26 * s), (cx - 10 * s, cy + 18 * s), (cx + 10 * s, cy + 18 * s), (cx + 26 * s, cy + 26 * s), 8), INK, max(2, int(7 * s)))
    return sk

def bow_pts(cx, cy, L, ang, bend=0.0, n=40):
    """Arc of the bow (belly up), rotated by ang degrees about (cx, cy). bend > 0 = drawn further (string pulled)."""
    h = L * (.16 + bend); a = math.radians(ang); ca, sa = math.cos(a), math.sin(a); out = []
    for i in range(n + 1):
        u = -1 + 2 * i / n; x = u * L / 2; y = -h * (1 - u * u) + L * .03 * (abs(u) ** 6)   # small recurve at tips
        out.append((cx + x * ca - y * sa, cy + x * sa + y * ca))
    return out

def draw_bow(d, cx, cy, L, ang=0, k=1.0, bend=0.0, string=True, pull=None, w=1.0):
    """Pinaka: thick ink outline, gold core, red bands, lotus tips; k<1 draws only the first part (stroke reveal)."""
    pts = bow_pts(cx, cy, L, ang, bend); m = max(2, int(len(pts) * k))
    seg = pts[:m]
    if len(seg) > 1:
        d.line(seg, fill=INK, width=int(34 * w), joint="curve"); d.line(seg, fill=GOLD, width=int(20 * w), joint="curve")
        for j in range(4, m - 2, 6):
            (x0, y0), (x1, y1) = pts[j - 1], pts[j + 1]; dx, dy = x1 - x0, y1 - y0; nn = math.hypot(dx, dy) or 1
            px, py = -dy / nn * 16 * w, dx / nn * 16 * w; x, y = pts[j]
            d.line([(x - px, y - py), (x + px, y + py)], fill=RED, width=int(9 * w))
    if k >= 1:
        for x, y in (pts[0], pts[-1]):
            d.ellipse((x - 18 * w, y - 18 * w, x + 18 * w, y + 18 * w), fill=RED, outline=INK, width=4)
        mx, my = pts[len(pts) // 2]
        d.rounded_rectangle((mx - 24 * w, my - 24 * w, mx + 24 * w, my + 24 * w), 8, fill=RED, outline=INK, width=4)   # grip
        if string:
            if pull: d.line([pts[0], pull, pts[-1]], fill=INK, width=4)
            else: d.line([pts[0], pts[-1]], fill=INK, width=4)
    return pts

def draw_half_bows(d, cx, cy, L, k, ang=0):
    """Bow snapping: two halves rotate away from the centre with ink splatter."""
    pts = bow_pts(cx, cy, L, ang); mid = len(pts) // 2
    for half, sgn in ((pts[:mid + 1], -1), (pts[mid:], 1)):
        a = math.radians(sgn * 28 * k); ox, oy = pts[mid]
        moved = [(ox + (x - ox) * math.cos(a) - (y - oy) * math.sin(a) + sgn * 70 * k, oy + (x - ox) * math.sin(a) + (y - oy) * math.cos(a) - 40 * k) for x, y in half]
        d.line(moved, fill=INK, width=34, joint="curve"); d.line(moved, fill=GOLD, width=20, joint="curve")
        x, y = moved[-1] if sgn < 0 else moved[0]
        d.polygon([(x - 18, y - 6), (x + 18, y - 12), (x + 6, y + 16), (x - 10, y + 14)], fill=GOLD, outline=INK)

def marigold(d, x, y, r=18):
    for i in range(8):
        a = i / 8 * 2 * math.pi; d.ellipse((x + r * .6 * math.cos(a) - r * .5, y + r * .6 * math.sin(a) - r * .5, x + r * .6 * math.cos(a) + r * .5, y + r * .6 * math.sin(a) + r * .5), fill=MARI, outline=INK)
    d.ellipse((x - r * .45, y - r * .45, x + r * .45, y + r * .45), fill=MARI2, outline=INK)

SK = {}
def sk(key):
    if key in SK: return SK[key]
    v = {"girl_hook": lambda: devi(800, 740, .6, seed=32, halo=GOLDL, arms_up=True),
         "girl_mid": lambda: devi(790, 720, .5, seed=33, arms_up=True),
         "janak_l": lambda: figure(300, 640, .72, SKIN, IND, beard=True, seed=41),
         "janak_c": lambda: figure(540, 640, .9, SKIN, IND, beard=True, seed=42),
         "king1": lambda: king(230, 560, .42, GRN, 51), "king2": lambda: king(540, 540, .42, IND, 52), "king3": lambda: king(850, 560, .42, SAF, 53),
         "vishwa_l": lambda: sage(290, 640, .7, seed=61),
         "ram_r": lambda: figure(790, 640, .72, BLUE, SAF, seed=62),
         "ram_c": lambda: figure(540, 560, .62, BLUE, SAF, seed=63),
         "ram_v": lambda: figure(330, 620, .7, BLUE, SAF, seed=64),
         "sita_v": lambda: devi(760, 620, .7, seed=65, garland=False, arms_up=False),
         "sita_date": lambda: devi(270, 700, .55, seed=66),
         }[key]()
    SK[key] = v; return v

def drawsk(fr, key, t, t0, dur, tipnib=False):
    tip = sk(key).draw(fr.d, prog(t, t0, dur))
    if tipnib and prog(t, t0, dur) < 1: nib(fr.d, tip, t)

def card(fr, t, t0, box, lines_, col=RED, size=58):
    k = eback(prog(t, t0, .3))
    if k <= 0: return
    x0, y0, x1, y1 = box; cx = (x0 + x1) / 2; cy = (y0 + y1) / 2; hw = (x1 - x0) / 2 * k; hh = (y1 - y0) / 2 * k
    fr.d.rounded_rectangle((cx - hw, cy - hh, cx + hw, cy + hh), 30, fill=CREAM, outline=INK, width=6)
    if k > .85:
        n = len(lines_)
        for i, s_ in enumerate(lines_):
            fr.text((cx, cy + (i - (n - 1) / 2) * size * 1.25), s_, HF(size, "b"), col, anchor="mm")

def scene(fr, t, R):
    compose(fr, t, R, draw, trans="ink", TR=.42, same=lambda a, b: {"cta": "hook", "loop": "hook"}.get(a, a) == {"cta": "hook", "loop": "hook"}.get(b, b))

def hook_frame(fr, t, h0, fast):
    write(fr, t, h0, "राम से पहले किसने?", (540, 392), HF(92, "y"), RED, dur=.6)
    k = prog(t, h0, .5 if fast else .01)
    tilt = -14 * eout(prog(t, h0 + .5, .6)) if fast else -14
    draw_bow(fr.d, 420, 720, 640, ang=tilt, k=k)
    drawsk(fr, "girl_hook", t, h0 + (0 if fast else -1), .6)
    if t > h0 + 1.0:                                                          # pulsing ring on the little girl
        q = ((t - h0) * 1.2) % 1; r = 100 + 60 * q
        fr.d.ellipse((800 - r, 720 - r, 800 + r, 720 + r), outline=RED, width=max(2, int(10 * (1 - q))))

def draw(fr, tag, t, L, R):
    fr.img = BGI.copy(); fr.d = ImageDraw.Draw(fr.img); t0 = L.t0; D = min(2.2, (L.t1 - t0) * .75)
    p = (t - t0) / max(.1, L.t1 - t0)
    if tag == "hook":
        hook_frame(fr, t, R.T("hook"), True)
    elif tag in ("cta", "loop"):
        hook_frame(fr, t, t0 - 2, False)
    elif tag == "pinaka":
        k = prog(t, t0 + .1, .5)
        glow(fr, 540, 640, 380 * k, (240, 170, 60), 120)
        draw_bow(fr.d, 540, 700, 860, k=prog(t, t0, 1.4))
        for i in range(3):                                                    # three thunder-zigzags = Shiva's power
            if t > t0 + 1.0 + i * .2:
                x = 300 + i * 240
                fr.d.line([(x, 470), (x + 24, 520), (x - 10, 540), (x + 20, 600)], fill=SAF, width=10); fr.d.line([(x, 470), (x + 24, 520), (x - 10, 540), (x + 20, 600)], fill=INK, width=3)
        write(fr, t, t0 + .4, "शिव धनुष: पिनाक", (540, 392), HF(86, "y"), RED, dur=.7)
        if p > .45:
            write(fr, t, t0 + (L.t1 - t0) * .45, "जनक के महल में", (540, 1000), HF(70, "y"), INK, dur=.6, stroke=6)
    elif tag == "sita":
        lift = eout(prog(t, t0 + D * .6, 1.0))
        draw_bow(fr.d, 430, 860 - 130 * lift, 640, ang=-18 * lift, k=1, string=True, w=.9)
        drawsk(fr, "girl_mid", t, t0, D * .6, True)
        write(fr, t, t0 + .2, "नन्ही सीता", (540, 330), HF(92, "y"), RED, dur=.6)
        if p > .55: card(fr, t, t0 + (L.t1 - t0) * .55, (600, 420, 960, 580), ["खेल-खेल", "में!"], RED, 62)
    elif tag == "pran":
        drawsk(fr, "janak_l", t, t0, D * .7, True)
        card(fr, t, t0 + D * .5, (600, 420, 970, 720), ["प्रण", "प्रत्यंचा", "चढ़ाओ!"], RED, 62)
        write(fr, t, t0 + D * .2, "राजा जनक", (540, 330), HF(72, "y"), INK, dur=.6)
        if p > .5: write(fr, t, t0 + (L.t1 - t0) * .5, "= सीता से विवाह", (540, 1000), HF(72, "y"), RED, dur=.7, stroke=6)
    elif tag == "kings":
        draw_bow(fr.d, 540, 960, 760, k=1, w=.9)
        for i, key in enumerate(("king1", "king2", "king3")): drawsk(fr, key, t, t0 + i * .25, .8)
        if t > t0 + 1.2:                                                     # sweat drops
            for i, x in enumerate((230, 540, 850)):
                q = ((t - t0) * 1.4 + i * .3) % 1
                y = 470 + 40 * q
                fr.d.polygon([(x + 70, y), (x + 60, y + 24), (x + 80, y + 24)], fill=BLUE, outline=INK)
        write(fr, t, t0 + .2, "हिला तक न सका!", (540, 330), HF(84, "y"), RED, dur=.7)
    elif tag == "nirash":
        drawsk(fr, "janak_c", t, t0, .6)
        write(fr, t, t0 + .3, "धरती वीरों से", (540, 330), HF(78, "y"), INK, dur=.6)
        write(fr, t, t0 + .8, "खाली?", (540, 1010), HF(110, "y"), RED, dur=.5, stroke=6)
    elif tag == "ram":
        drawsk(fr, "vishwa_l", t, t0, D * .6); drawsk(fr, "ram_r", t, t0 + D * .4, D * .7, True)
        if p > .5:
            k = prog(t, t0 + (L.t1 - t0) * .5, .5); glow(fr, 790, 640, 260 * k, (250, 210, 110), 140)
            sk("ram_r").draw(fr.d, 1)
        write(fr, t, t0 + .2, "गुरु का इशारा", (540, 330), HF(78, "y"), INK, dur=.6)
        if p > .5: write(fr, t, t0 + (L.t1 - t0) * .5, "श्री राम उठे", (540, 1010), HF(88, "y"), RED, dur=.6, stroke=6)
    elif tag == "break":
        sk("ram_c").draw(fr.d, 1)
        tb = t0 + (L.t1 - t0) * .52
        if t < tb:
            q = prog(t, t0 + .2, 1.2)
            pts = bow_pts(540, 640, 820, -90 * 0, bend=.06 * q)
            draw_bow(fr.d, 540, 900, 820, k=1, bend=.06 * q, pull=(540, 900 + 30 * q))
            write(fr, t, t0 + .3, "प्रत्यंचा खींची…", (540, 330), HF(78, "y"), INK, dur=.6)
        else:
            k = eout(prog(t, tb, .4))
            draw_half_bows(fr.d, 540, 900, 820, k)
            for i in range(16):
                a = i / 16 * 2 * math.pi + .3; r = 50 + 200 * k * (1 + .3 * (i % 3)); rr_ = 10 + 8 * (i % 3)
                x, y = 540 + r * math.cos(a), 820 + r * math.sin(a) * .7
                if 290 < y < 1040: fr.d.ellipse((x - rr_, y - rr_, x + rr_, y + rr_), fill=INK)
            write(fr, t, tb + .1, "धनुष टूटा!", (540, 330), HF(100, "y"), RED, dur=.5, stroke=6)
    elif tag == "varmala":
        drawsk(fr, "ram_v", t, t0, .7); drawsk(fr, "sita_v", t, t0 + .2, .7)
        k = eout(prog(t, t0 + .9, 1.0))                                       # varmala travels from Sita to Ram
        cx = 760 + (330 - 760) * k; cy = 690 - 60 * math.sin(k * math.pi)
        for i in range(13):
            a = math.pi * (.05 + .9 * i / 12); marigold(fr.d, cx + 70 * math.cos(a), cy + 70 * math.sin(a) * 1.1, 16)
        if t > t0 + 1.9:
            for i in range(10):                                               # falling petals
                q = ((t - t0) * .5 + i * .13) % 1; x = 140 + i * 85; y = 300 + 600 * q
                fr.d.ellipse((x - 8, y - 5, x + 8, y + 5), fill=MARI if i % 2 else RED, outline=INK)
        if p > .45: write(fr, t, t0 + (L.t1 - t0) * .45, "विवाह पंचमी", (540, 1010), HF(100, "y"), RED, dur=.6, stroke=6)
    elif tag == "date":
        sk("sita_date").draw(fr.d, 1)
        k = eback(prog(t, t0 + .2, .35))
        fr.d.rounded_rectangle((500, 410, 960, 410 + 520 * k), 26, fill=CREAM, outline=INK, width=6)
        fr.d.rectangle((500, 410, 960, 480), fill=RED, outline=INK, width=6)
        if k > .9:
            fr.text((730, 446), "विवाह पंचमी", HF(52, "b"), CREAM, anchor="mm")
            if p > .3:
                fr.text((730, 580), "सोमवार", HF(76, "y"), INK, anchor="mm")
                fr.text((730, 700), "14 दिसंबर", HF(84, "y"), RED, anchor="mm")
                fr.text((730, 820), "2026", HF(56, "b"), INK, anchor="mm")

PREVIEW_STYLE = dict(fg=CREAM, hi=GOLDL, bg=(43, 27, 18, 230), fontfile=HFP("b"), size=56, lh=70, maxchars=26)

def build(out):
    A.STYLES["katha"] = dict(bpm=72, prog=[50, 50, 53, 48], q=[0, 7, 12, 14], lead="pluck", drums="soft")
    R = Reel(NAME, "katha", LN.KATHA4, tone="warm", seed=7)
    R.cap_style.update(PREVIEW_STYLE); R.nat_speed = 1.15
    dur = R.build_audio(f"{out}/cache")
    R.nudge = dict(text="शादी वाले दोस्त को भेजो", icon="send", at=round(dur * .38, 2), bg=RED, fg=CREAM, fontfile=HFP("b"))
    R.cta = dict(at=R.T("cta"), icon="send", head="ये कहानी भेजो", body="जिसकी इस सीज़न\nशादी है…\nऔर पूछो: धनुष किसने?", bg=CREAM, acc=RED, fg=INK,
                 fontfile=HFP("b"), until=R.T("loop") - .05)
    tags = ["pinaka", "sita", "pran", "kings", "nirash", "ram", "break", "varmala", "date", "cta", "loop"]
    stills = sorted([.4, 1.2] + [R.T(x) + .9 for x in tags] + [R.line(x).t1 - .2 for x in ("sita", "pran", "ram", "break", "varmala", "date")]
                    + [R.nudge["at"] + 1.0, dur - .2])
    return R, R.render(scene, out, stills=stills)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out48"
    R, path = build(out)
    print(path, round(R.dur, 1), "s", "violations:", len(R.violations), R.violations[:15])
