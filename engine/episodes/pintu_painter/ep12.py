"""पिंटू पेंटर · Ep 12 · "गेट पे जंग" (why an iron gate/grill rusts again every year, and the 3-step fix)
Structure: normal B4 (Ep11 was an upgrade episode, so this one keeps the normal structure).
Facts (checked 31 Dec 2026):
- Iron/steel rusts with enough exposure to oxygen and moisture (bobvila.com "painting rust"; engineerfix.com
  "does painting over rust stop it").
- Painting over rust fails: rust is flaky/unstable so paint has nothing solid to grip (asianpaints.com "how to prepare rusted
  metal before painting"); porous rust "acts like a sponge", keeping water and air on the metal so corrosion continues under
  the new film, the rust expands and the paint lifts, cracks or blisters (engineerfix.com); loose rust left on makes fresh
  paint blister and peel (bobvila.com).
- Step 1: wire brush / sandpaper / scraper off loose rust and flaking paint down to a stable surface, then degrease/clean and
  let it dry completely (asianpaints.com; bobvila.com; angi.com "how to paint wrought iron railings": wire brush, sand,
  wipe, dry).
- Step 2: rust-inhibiting primer, e.g. red oxide for everyday metal (zinc-based/anti-corrosive for coastal areas), let it
  dry per the label (asianpaints.com; angi.com: rust-inhibitive primer). Prime soon after brushing because bare metal
  rusts again quickly (bobvila.com).
- Step 3: enamel / metal paint as the finish (asianpaints.com), several lighter coats rather than one thick coat, drying in
  between (angi.com; bobvila.com: one or more coats, let each dry).
- Safety/limit: if rust has holed/pitted the metal or it bends by hand, paint won't stop it: repair or replace
  (bobvila.com). On screen: "छेद या लोहा गला? कारीगर बुलाओ".
- Plan brief said "anti-rust primer, then enamel"; all confirmed. No number of enamel coats is stated by the sources, so the
  script says "पतले कोट" without a fixed number.
Usage: python3 ep12.py OUT_DIR   (AUDIO_ONLY=1 for timing only, STILLS=t1,t2 for stills)
"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(__file__))
from kit import *

V = os.environ.get("PINTU_VOICE", "hm_psi"); SP = float(os.environ.get("PINTU_SPEED", "1.28"))
BASE_NAME = "Painter_Ep12_GateGrillJung_HI"

def Lx(say, cap, tag, sfx=None, gap=.2, pre=0): return Line(V, say, cap, speed=SP, lang="hi", tag=tag, sfx=sfx, gap=gap, pre=pre)
LINES = [
    Lx("हर साल गेट पे पेंट, फिर भी जंग? क्यों?", "हर साल पेंट, फिर भी जंग? क्यों?", "hook", "hit", .1),
    Lx("मैं हूँ, पिंटू पेंटर। आज, गेट की जंग का पूरा खेल।", "मैं हूँ पिंटू पेंटर। जंग का खेल", "intro", "whoosh"),
    Lx("लोहा, जब पानी और हवा की ऑक्सीजन से मिलता है, तो बनती है जंग। लाल भूरी, भुरभुरी परत।",
       "लोहा + पानी + ऑक्सीजन = जंग", "how", "pop"),
    Lx("और जंग के ऊपर सीधा पेंट? जंग स्पंज जैसी है, नमी अंदर फँसी रहती है। नीचे जंग बढ़ती है, और पेंट फूल के उखड़ जाता है।",
       "जंग पे पेंट: नीचे जंग बढ़ती रहती", "how2", "pop"),
    Lx("सेव कर लो। अब, तीन स्टेप।", "सेव कर लो: 3 स्टेप", "save", "tick"),
    Lx("एक, तार वाले ब्रश और रेगमाल से, सारी ढीली जंग और उखड़ा पेंट साफ़। फिर धूल और तेल पोंछो, और पूरा सूखने दो।",
       "1. तार ब्रश, रेगमाल: ढीली जंग साफ़", "s1", "pop"),
    Lx("दो, उसी दिन, जंग रोकने वाला प्राइमर, जैसे लाल ऑक्साइड। खुला लोहा, बहुत जल्दी फिर से जंग पकड़ता है।",
       "2. उसी दिन जंग रोकने वाला प्राइमर", "s2", "pop"),
    Lx("तीन, प्राइमर सूखने के बाद, इनेमल। एक मोटा कोट नहीं, पतले कोट, और हर कोट के बीच सूखने दो।",
       "3. इनेमल: पतले कोट, बीच में सुखाओ", "s3", "pop"),
    Lx("जंग पे पेंट चढ़ा दो, जंग रुक जाएगी? नहीं! और अगर लोहा गल के छेद हो गया, तो पेंट नहीं, कारीगर बुलाओ।",
       "जंग पे पेंट = जंग रुकी? नहीं!", "myth", "hit"),
    Lx("ये उसे भेजो, जो हर दिवाली गेट पेंट करवाता है।", "हर दिवाली गेट पेंट? उन्हें भेजो", "cta", "chime"),
    Lx("वरना, अगले साल फिर, गेट पे पेंट, और…", "वरना अगले साल फिर…", "loop", None, .05),
]

PANEL = (90, 500, 990, 890)            # hero panel (y < 900, so the right rail stays clear)
GB = (360, 560, 950, 860)              # gate box inside the panel
WALLB = (236, 226, 206)
RUST = (176, 88, 40); RUST_D = (122, 56, 26); RUST_L = (214, 128, 64)
IRON = (120, 128, 140); IRON_D = (84, 90, 102); IRON_L = (170, 178, 190)
REDOX = (168, 58, 44); ENAMEL = (30, 110, 90); ENAMEL_L = (90, 180, 150)
O2C = (150, 210, 255)

# ---------------- original props ----------------
def _rust_spots(d, x0, y0, x1, y1, seed, k=1.0):
    rnd = random.Random(seed)
    for i in range(7):
        cx = rnd.uniform(x0, x1); cy = rnd.uniform(y0, y1); r = rnd.uniform(8, 18) * k
        if r < 2: continue
        d.ellipse((cx - r, cy - r * 1.3, cx + r, cy + r * 1.3), fill=RUST if i % 2 else RUST_D)
        d.ellipse((cx - r * .4, cy - r * .5, cx + r * .2, cy), fill=RUST_L)

def gate(fr, box=GB, layer="rusty", sweep=1.0, prev="rusty", flakes=0.0, t=0.0):
    """Original iron grill gate: frame + vertical bars with pointed tops + one cross rail.
    layer: rusty / bare / primer / enamel. sweep 0..1 = how far (left to right) the NEW layer has reached; rest shows prev."""
    d = fr.d
    x0, y0, x1, y1 = box
    d.rectangle((x0 - 30, y0 - 20, x1 + 30, y1), fill=WALLB)      # wall behind
    d.rectangle((x0 - 30, y1 - 24, x1 + 30, y1), fill=(190, 170, 140), outline=INK, width=4)
    nb = 7; bw = 26; gap = (x1 - x0 - 40) / (nb - 1)
    def col_of(st):
        return {"rusty": IRON_D, "bare": IRON_L, "primer": REDOX, "enamel": ENAMEL}[st]
    xs = [x0 + 20 + i * gap for i in range(nb)]
    cut = x0 + (x1 - x0) * sweep
    for i, bx in enumerate(xs):
        st = layer if bx < cut else prev
        c = col_of(st)
        d.rectangle((bx - bw / 2, y0 + 30, bx + bw / 2, y1 - 30), fill=c, outline=INK, width=5)
        d.polygon([(bx - bw / 2 - 6, y0 + 32), (bx, y0 - 6), (bx + bw / 2 + 6, y0 + 32)], fill=c, outline=INK, width=5)
        if st == "enamel": d.line((bx - 4, y0 + 50, bx - 4, y1 - 50), fill=ENAMEL_L, width=5)       # gloss streak
        if st == "rusty": _rust_spots(d, bx - bw / 2, y0 + 40, bx + bw / 2, y1 - 40, 30 + i)
    for ry in (y0 + 60, y1 - 70):                                     # cross rails
        segs = [(x0, cut, layer), (cut, x1, prev)]
        for a, b, st in segs:
            if b - a < 2: continue
            d.rectangle((a, ry - 14, b, ry + 14), fill=col_of(st), outline=INK, width=5)
            if st == "rusty": _rust_spots(d, a, ry - 10, b, ry + 10, int(ry), .7)
    d.rectangle((x0, y0 + 30, x1, y1 - 30), outline=INK, width=8)
    if flakes > 0:                                                    # rust flakes falling
        rnd = random.Random(5)
        for i in range(int(14 * flakes)):
            fx_ = rnd.uniform(x0, x1); ph = rnd.random()
            p = (t * .6 + ph) % 1.0; fy = y0 + 60 + p * (y1 - y0 - 80)
            d.polygon([(fx_, fy), (fx_ + 12, fy + 4), (fx_ + 4, fy + 12)], fill=RUST_L if i % 2 else RUST_D, outline=INK, width=2)

def wire_brush(d, x, y, ang=-25, s=1.0):
    c, sn = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def rot(px, py): return (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s)
    d.polygon([rot(-70, -20), rot(70, -20), rot(70, 14), rot(-70, 14)], fill=(170, 110, 60), outline=INK, width=5)
    for k in range(-60, 70, 14): d.line((rot(k, 14), rot(k, 40)), fill=(90, 96, 110), width=4)
    d.polygon([rot(70, -12), rot(170, -8), rot(170, 6), rot(70, 6)], fill=(200, 140, 80), outline=INK, width=5)

def sandpaper(d, x, y, s=1.0):
    d.rounded_rectangle((x, y, x + 90 * s, y + 60 * s), 8, fill=(220, 190, 120), outline=INK, width=4)
    rnd = random.Random(2)
    for i in range(24): px = x + rnd.uniform(8, 82) * s; py = y + rnd.uniform(8, 52) * s; d.point((px, py), fill=INK); d.ellipse((px - 1.5, py - 1.5, px + 1.5, py + 1.5), fill=(150, 120, 70))

def brush(d, x, y, col, ang=-30, s=1.0):
    c, sn = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def rot(px, py): return (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s)
    d.polygon([rot(-22, 0), rot(22, 0), rot(26, 40), rot(-26, 40)], fill=col, outline=INK, width=4)
    d.polygon([rot(-24, -16), rot(24, -16), rot(22, 0), rot(-22, 0)], fill=(200, 205, 215), outline=INK, width=4)
    d.polygon([rot(-10, -16), rot(10, -16), rot(8, -110), rot(-8, -110)], fill=(190, 120, 60), outline=INK, width=4)

def bar_section(fr, box, t, a, dur, mode="rust"):
    """Magnified cut through one iron bar. mode 'rust': water + O2 turn the surface into a growing flaky rust layer.
    mode 'paint': paint film over rust, moisture trapped, rust grows and the film blisters up."""
    d = fr.d
    x0, y0, x1, y1 = box
    base = y1 - 110
    d.rectangle((x0, base, x1, y1), fill=IRON, outline=INK, width=6)
    for xx in range(int(x0) + 30, int(x1), 70): d.line((xx, base + 20, xx + 40, y1 - 14), fill=IRON_L, width=4)
    fr.text((x0 + 20, y1 - 52), "लोहा", HB(36), WHITE, anchor="lm")
    if mode == "rust":
        g = min(1, a / (dur * .8))
        rnd = random.Random(8)
        for i in range(10):                                           # water drops + O2 bubbles falling onto the iron
            bx = rnd.uniform(x0 + 40, x1 - 40); ph = rnd.random(); p = (t * .55 + ph) % 1.0
            yy = y0 + 20 + p * (base - y0 - 40)
            if i % 2: drop(d, bx, yy, 14)
            else:
                d.ellipse((bx - 18, yy - 18, bx + 18, yy + 18), fill=O2C, outline=INK, width=3)
                fr.text((bx, yy), "O", HB(24), NAVY, anchor="mm")
        hgt = 86 * g
        if hgt > 2:
            pts = [(x0 + 6, base)]
            for j in range(0, 21):
                xx = x0 + 6 + (x1 - x0 - 12) * j / 20
                pts.append((xx, base - hgt * (0.6 + 0.4 * math.sin(j * 1.7))))
            pts.append((x1 - 6, base))
            d.polygon(pts, fill=RUST, outline=INK)
            for j in range(6): d.ellipse((x0 + 60 + j * 95, base - hgt * .7, x0 + 84 + j * 95, base - hgt * .35), fill=RUST_L)
            if g > .7: fr.text((x1 - 30, base - 30), "जंग", HB(38), WHITE, anchor="rm")
    else:
        d.rectangle((x0 + 6, base - 50, x1 - 6, base), fill=RUST, outline=INK, width=3)
        fr.text((x1 - 24, base - 25), "जंग", HB(32), WHITE, anchor="rm")
        for j in range(7): drop(d, x0 + 50 + j * 70, base - 20, 10)     # moisture trapped in the porous rust
        g = min(1, a / (dur * .7))
        film = []
        for j in range(0, 41):
            xx = x0 + 6 + (x1 - x0 - 12) * j / 40
            bump = 0
            for cx in (.3, .7):
                dd = (j / 40 - cx) / .09
                bump += 95 * g * math.exp(-dd * dd)
            film.append((xx, base - 72 - bump))
        poly = film + [(x1 - 6, base - 50), (x0 + 6, base - 50)]
        d.polygon(poly, fill=ENAMEL, outline=INK)
        d.line(film, fill=INK, width=5)
        if g > .3:
            for cx in (.3, .7):
                bx = x0 + 6 + (x1 - x0 - 12) * cx
                d.polygon([(bx - 70 * g, base - 50), (bx - 30 * g, base - 50 - 70 * g), (bx + 30 * g, base - 50 - 70 * g), (bx + 70 * g, base - 50)], fill=RUST, outline=INK)
                drop(d, bx, base - 60 - 20 * g, 10)
        if g > .9:
            xx = x0 + 6 + (x1 - x0 - 12) * .7
            d.line((xx - 26, base - 72 - 95, xx + 4, base - 72 - 70, xx - 10, base - 72 - 50), fill=INK, width=6)  # crack in the film

# ---------------- scenes ----------------
def hook_scene(fr, t, full=1.0):
    panel(fr, PANEL, (246, 238, 226))
    gate(fr, GB, "rusty", flakes=full, t=t)
    if t > .3: label(fr, (380, 524), "फिर जंग!", 44, RED, WHITE)

def intro_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, CREAM)
    a = t - t0
    k = eback(min(1, a / .35))
    wire_brush(d, 470, 640 + (1 - k) * 120, -20, 1.0)
    paint_can(d, 400, 700, REDOX, .9)
    if a > .6: fr.text((760, 620), "जंग", HB(56), RUST, anchor="mm")
    if a > 1.0: fr.text((760, 700), "प्राइमर", HB(52), REDOX, anchor="mm")
    if a > 1.4: fr.text((760, 780), "इनेमल", HB(52), ENAMEL, anchor="mm")

def how_scene(fr, t, t0, dur):
    panel(fr, PANEL, (232, 244, 255))
    a = t - t0
    bar_section(fr, (330, 540, 950, 870), t, a, dur, "rust")
    if a > .5: label(fr, (350, 548), "पानी", 36, SKY, INK)
    if a > 1.0: label(fr, (500, 548), "ऑक्सीजन", 36, O2C, INK)
    if a > dur * .55: label(fr, (740, 548), "= जंग", 40, RUST, WHITE)

def how2_scene(fr, t, t0, dur):
    panel(fr, PANEL, (255, 236, 226))
    a = t - t0
    bar_section(fr, (330, 540, 950, 870), t, a, dur, "paint")
    if a > .4: label(fr, (350, 548), "पेंट", 36, ENAMEL, WHITE)
    if a > dur * .3: label(fr, (500, 548), "नमी फँसी", 36, SKY, INK)
    if a > dur * .65: label(fr, (720, 548), "पेंट उखड़ा", 36, RED, WHITE)

def s1_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (232, 246, 236))
    a = t - t0
    k = min(1, a / (dur * .6))
    gate(fr, GB, "bare", sweep=k, prev="rusty", flakes=1 - k, t=t)
    bx = GB[0] + (GB[2] - GB[0]) * k
    wire_brush(d, bx, 700 + 30 * math.sin(t * 16), -25, .8)
    if a > dur * .3: sandpaper(d, 820, 790 + 10 * math.sin(t * 12), .9)
    if a > .6: label(fr, (380, 524), "ढीली जंग साफ़", 40, GREEN, WHITE)
    if a > dur * .7:
        d.rounded_rectangle((600, 610, 900, 690), 20, fill=SUN, outline=INK, width=5)
        fr.text((750, 650), "पोंछो, सुखाओ", HB(40), INK, anchor="mm")

def s2_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (255, 240, 230))
    a = t - t0
    k = min(1, a / (dur * .65))
    gate(fr, GB, "primer", sweep=k, prev="bare", t=t)
    bx = GB[0] + (GB[2] - GB[0]) * k
    brush(d, bx, 690 + 40 * math.sin(t * 9), REDOX, -30, 1.0)
    if a > .6: label(fr, (380, 524), "उसी दिन प्राइमर", 40, REDOX, WHITE)
    if a > dur * .7:
        d.rounded_rectangle((560, 610, 920, 690), 20, fill=WHITE, outline=INK, width=5)
        fr.text((740, 650), "लाल ऑक्साइड", HB(40), REDOX, anchor="mm")

def s3_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (232, 244, 240))
    a = t - t0
    k1 = min(1, a / (dur * .35)); k2 = min(1, max(0, (a - dur * .5) / (dur * .35)))
    if k2 <= 0:
        gate(fr, GB, "enamel", sweep=k1, prev="primer", t=t); kk = k1
    else:
        gate(fr, GB, "enamel", sweep=1.0, prev="enamel", t=t); kk = k2
        for i in range(7):     # second thin coat: extra gloss
            bx = GB[0] + 20 + i * (GB[2] - GB[0] - 40) / 6
            if bx < GB[0] + (GB[2] - GB[0]) * k2: d.line((bx + 5, GB[1] + 50, bx + 5, GB[3] - 50), fill=(200, 245, 225), width=4)
    bx = GB[0] + (GB[2] - GB[0]) * kk
    if kk < 1: brush(d, bx, 690 + 40 * math.sin(t * 9), ENAMEL, -30, 1.0)
    if a > .5: label(fr, (380, 524), "कोट 1" if k2 <= 0 else "कोट 2", 40, ENAMEL, WHITE)
    if dur * .35 < a < dur * .5 or a > dur * .88:
        d.rounded_rectangle((600, 610, 900, 690), 20, fill=SUN, outline=INK, width=5)
        fr.text((750, 650), "पहले सूखने दो", HB(38), INK, anchor="mm")

def myth_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (255, 236, 236))
    a = t - t0
    fr.text((130, 530), "जंग पे पेंट = जंग रुकी?", HB(46), INK)
    if a > 1.0: fx.strike(d, t, t0 + 1.0, (122, 566), (620, 560), col=RED, width=14)
    if a > 1.3: fx.verdict_pill(fr, t, t0 + 1.3, "नहीं!", (800, 560), size=54, bg=RED, fg=WHITE, font=HB)
    if a > dur * .35:
        # one rotten bar with a hole
        x0, y0, x1, y1 = 400, 640, 460, 870
        d.rectangle((x0, y0, x1, y1), fill=IRON_D, outline=INK, width=5)
        _rust_spots(d, x0, y0 + 10, x1, y1 - 10, 77, 1.2)
        d.ellipse((x0 + 8, 720, x1 - 8, 790), fill=(255, 236, 236), outline=INK, width=5)
        label(fr, (500, 660), "छेद या लोहा गला?", 38, RUST, WHITE)
    if a > dur * .62:
        d.rounded_rectangle((500, 760, 900, 840), 20, fill=SUN, outline=INK, width=5)
        fr.text((700, 800), "कारीगर बुलाओ", HB(42), INK, anchor="mm")

def scene(fr, t, R):
    fr.img = BG.copy(); fr.d = ImageDraw.Draw(fr.img)
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0; dur = (L.t1 - L.t0) if L else 2
    header(fr, ep="एपिसोड 12")
    heads = {"hook": "गेट पे फिर जंग क्यों?", "intro": "जंग का खेल", "how": "लोहा + पानी + हवा",
             "how2": "जंग पे पेंट = धोखा", "save": "जंग पे पेंट = धोखा", "s1": "1: ढीली जंग साफ़",
             "s2": "2: उसी दिन प्राइमर", "s3": "3: पतले कोट इनेमल", "myth": "पेंट से जंग रुकी?",
             "cta": "गेट पे फिर जंग क्यों?", "loop": "गेट पे फिर जंग क्यों?"}
    hl_t0 = 0 if tag == "hook" else (R.T("how2") if tag == "save" else t0)
    headline(fr, t, hl_t0, heads[tag], hi=("जंग", "धोखा", "साफ़", "प्राइमर", "इनेमल", "क्यों?", "रुकी?"))
    if tag in ("hook", "cta", "loop"):
        hook_scene(fr, t, min(1, t / .5) if tag == "hook" else 1.0)
        if tag == "hook" and t > .4: label(fr, (140, 540), "क्यों?", 44, RED, WHITE)
    elif tag == "intro": intro_scene(fr, t, t0, dur)
    elif tag == "how": how_scene(fr, t, t0, dur)
    elif tag in ("how2", "save"): how2_scene(fr, t, R.T("how2"), R.line("how2").t1 - R.T("how2"))
    elif tag == "s1": s1_scene(fr, t, t0, dur)
    elif tag == "s2": s2_scene(fr, t, t0, dur)
    elif tag == "s3": s3_scene(fr, t, t0, dur)
    elif tag == "myth": myth_scene(fr, t, t0, dur)
    if tag not in ("save",) and L and tag != "hook":
        roller_wipe(fr, t, t0, PANEL, SCENE_BG[LINES.index(L) % len(SCENE_BG)])
    mood = "shock" if tag in ("hook", "how2", "myth") else "happy"
    arm = "thumb" if tag in ("save", "s3", "cta") else "roller"
    draw_pintu(fr, t, R, (58, 748), .8, mood, arm)
    if tag == "save": chip(fr, t, t0, "सेव कर लो: 3 स्टेप", "save", y=900, dur=max(1.6, dur + .25), slide=20)

R = make_reel(BASE_NAME, LINES, seed=2031)
R.music_style = "xray"
R.nat_speed = float(os.environ.get("PINTU_NAT_SPEED", "1.3"))   # gentle pace-up for the Parler voice
BG = Image.new("RGB", (W, H), (226, 222, 236))
_d = ImageDraw.Draw(BG)
for i in range(0, W + 400, 60): _d.line((i, 0, i - 400, H), fill=(212, 206, 226), width=22)   # soft diagonal roller texture

def setup(R):
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .05, icon="send", head="इसे भेजो",
                 body="जो हर दिवाली\nगेट पेंट करवाता!", acc=(215, 45, 45), fontfile=FB)
    return R.T("save")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    R.build_audio(f"{out}/cache"); s = setup(R)
    print("duration", round(R.dur, 2), "save at", round(s, 2), f"({s / R.dur:.0%})")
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
