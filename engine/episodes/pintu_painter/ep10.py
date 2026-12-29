"""पिंटू पेंटर · Ep 10 · "पेंट की बदबू" (why fresh paint smells, how long to air the room, who should stay out)
Structure: normal B4 (safety/how-it-works topic, not the upgrade format; Ep09 was an upgrade episode).
Facts (checked 29 Dec 2026):
- Paint contains water or organic solvents; as it dries these evaporate. The solvent vapours are VOCs, the "paint smell";
  indoor VOC levels run 2-5x (up to 10x) outdoor levels and much higher during/after painting
  (epa.gov "VOCs' impact on indoor air quality"; healthline.com "paint fumes").
- Oil/solvent-based (alkyd, enamel) paints give off more vapours/VOCs than water-based latex/emulsion
  (healthline.com "paint fumes"; sfenvironment.org "healthier home painting": prefer water-based, avoid oil-based).
- Ventilate: windows open, a box fan in the window blowing air OUT, during painting and for about 2-3 days after;
  an air conditioner is not a substitute (cpsc.gov "painting" fact sheet; healthline.com).
- Keep young children, pregnant people and people with breathing problems out of the freshly painted room for 2-3 days;
  leave for fresh air if you get headache, dizziness or watering eyes (cpsc.gov; sfenvironment.org; healthline.com).
  NOTE: the plan brief also said "pets"; none of the sources checked gives pet guidance, so pets are left out.
- Low-VOC / zero-VOC water-based paints exist: check the VOC level on the label; they still release some VOCs, so ventilate
  anyway (sfenvironment.org; healthline.com; epa.gov).
- Dry vs cure: water-based paint is touch-dry in about 1-2 h, recoat 2-4 h, but cures over about 14-30 days; don't scrub
  or push furniture against the wall until cured (dunnedwards.com "dry time versus cure time";
  asianpaints.com "interior paint drying vs curing"). Myth: "smell gone = paint has set".
Usage: python3 ep10.py OUT_DIR   (AUDIO_ONLY=1 for timing only, STILLS=t1,t2 for stills)
"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(__file__))
from kit import *

V = os.environ.get("PINTU_VOICE", "hm_psi"); SP = float(os.environ.get("PINTU_SPEED", "1.28"))
BASE_NAME = "Painter_Ep10_PaintKiBadbu_HI"

def Lx(say, cap, tag, sfx=None, gap=.2, pre=0): return Line(V, say, cap, speed=SP, lang="hi", tag=tag, sfx=sfx, gap=gap, pre=pre)
LINES = [
    Lx("पेंट के बाद घर में ऐसी बदबू, कि सिर घूम जाए? क्यों?", "पेंट के बाद ऐसी बदबू? क्यों?", "hook", "hit", .1),
    Lx("मैं हूँ, पिंटू पेंटर। आज, पेंट की बदबू का पूरा हिसाब।", "मैं हूँ पिंटू पेंटर। बदबू का हिसाब", "intro", "whoosh"),
    Lx("गीले पेंट में, पानी या सॉल्वेंट होता है। सूखते वक़्त ये हवा में उड़ते हैं। इन्हें कहते हैं, वी ओ सी। यही है बदबू।",
       "सूखते पेंट से उड़ते VOC = बदबू", "how", "pop"),
    Lx("बंद कमरे में, ये भाप जमा होती जाती है। अंदर की हवा, बाहर से कई गुना भारी। तभी सिर दर्द, और आँखों में जलन।",
       "बंद कमरे में भाप जमा", "how2", "pop"),
    Lx("सेव कर लो। अब, तीन काम।", "सेव कर लो: 3 काम", "save", "tick"),
    Lx("एक, खिड़कियाँ खुली, और पंखा, मुँह बाहर की तरफ़। पेंट करते वक़्त, और उसके बाद, दो तीन दिन। ए सी, इसका इलाज नहीं।",
       "1. खिड़की खुली, पंखा बाहर की ओर", "s1", "pop"),
    Lx("दो, छोटे बच्चे, गर्भवती महिलाएँ, और साँस के मरीज़, दो तीन दिन उस कमरे से दूर। सिर दर्द या चक्कर? तुरंत ताज़ी हवा में जाओ।",
       "2. बच्चे, साँस के मरीज़: 2-3 दिन दूर", "s2", "pop"),
    Lx("तीन, पानी वाला, लो वी ओ सी पेंट लो, डिब्बे पे लिखा देखो। ऑयल वाले इनेमल में, बदबू ज़्यादा। हवा फिर भी चाहिए।",
       "3. पानी वाला, लो VOC पेंट", "s3", "pop"),
    Lx("बदबू गई, मतलब पेंट पक गया? नहीं! सूखता है घंटों में, पर पकता है, दो से चार हफ़्ते में। तब तक दीवार मत रगड़ो।",
       "बदबू गई = पेंट पका? नहीं!", "myth", "hit"),
    Lx("ये उस घर को भेजो, जो मेहमानों से पहले पेंट करवा रहा है।", "मेहमानों से पहले पेंट? उन्हें भेजो", "cta", "chime"),
    Lx("वरना, फिर वही बदबू, और…", "वरना फिर वही बदबू…", "loop", None, .05),
]

PANEL = (90, 500, 990, 890)            # hero panel (y < 900, so the right rail stays clear)
RB = (330, 540, 950, 870)              # room cutaway inside the panel
WALLC = (120, 200, 170); WALLC_WET = (96, 184, 150); FLOORC = (214, 170, 120)
FUME = (150, 190, 70); FUME_D = (96, 130, 40); SKYW = (170, 220, 255)
WIN = (790, 590, 920, 740)

# ---------------- original props ----------------
def room(d, box=RB, window_open=False, wet=True):
    """Cut-open room: fresh-painted back wall, floor strip, window on the right."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=WALLC_WET if wet else WALLC, outline=INK, width=6)
    d.rectangle((x0, y1 - 44, x1, y1), fill=FLOORC, outline=INK, width=5)
    for xx in range(int(x0) + 60, int(x1), 90): d.line((xx, y1 - 44, xx - 20, y1), fill=(184, 140, 96), width=4)
    if wet:   # glossy wet streaks
        for xx in (x0 + 40, x0 + 200, x0 + 360):
            d.line((xx, y0 + 30, xx + 30, y0 + 120), fill=(150, 220, 190), width=8)
    wx0, wy0, wx1, wy1 = WIN
    d.rectangle(WIN, fill=SKYW if window_open else (90, 110, 140), outline=INK, width=6)
    if window_open:   # shutters swung open
        d.polygon([(wx0, wy0), (wx0 - 40, wy0 + 14), (wx0 - 40, wy1 - 14), (wx0, wy1)], fill=(230, 200, 150), outline=INK, width=4)
        d.polygon([(wx1, wy0), (wx1 + 26, wy0 + 14), (wx1 + 26, wy1 - 14), (wx1, wy1)], fill=(230, 200, 150), outline=INK, width=4)
        d.ellipse((wx0 + 20, wy0 + 20, wx0 + 70, wy0 + 50), fill=WHITE)   # cloud
    else:
        d.line(((wx0 + wx1) / 2, wy0, (wx0 + wx1) / 2, wy1), fill=INK, width=6)
        d.line((wx0, (wy0 + wy1) / 2, wx1, (wy0 + wy1) / 2), fill=INK, width=6)

def fumes(d, t, box, n=18, k=1.0, to_window=0.0, seed=7):
    """Wobbly fume blobs rising from the wall. k = how full the room is; to_window bends them out of the window."""
    x0, y0, x1, y1 = box
    rnd = random.Random(seed)
    show = int(n * max(0, min(1, k)))
    wx, wy = (WIN[0] + WIN[2]) / 2, (WIN[1] + WIN[3]) / 2
    for i in range(n):
        bx = rnd.uniform(x0 + 30, x1 - 160); ph = rnd.random(); sp = rnd.uniform(.25, .45); r = rnd.uniform(10, 18)
        if i >= show: continue
        p = (t * sp + ph) % 1.0
        x = bx + 18 * math.sin(t * 3 + i); y = y1 - 60 - p * (y1 - y0 - 100)
        if to_window > 0:
            x = x + (wx + 60 - x) * p * to_window; y = y + (wy - y) * p * to_window
        if x > x1 - 8 and to_window == 0: continue
        d.ellipse((x - r, y - r, x + r, y + r), fill=FUME, outline=FUME_D, width=3)

def squiggle(d, x, y, h=70, t=0.0, col=FUME_D, w=6):
    pts = [(x + 10 * math.sin(t * 4 + j * .9), y - j * h / 8) for j in range(9)]
    d.line(pts, fill=col, width=w, joint="curve")

def box_fan(d, x, y, t, s=1.0):
    d.rounded_rectangle((x - 60 * s, y - 60 * s, x + 60 * s, y + 60 * s), 12, fill=(220, 226, 232), outline=INK, width=5)
    d.ellipse((x - 48 * s, y - 48 * s, x + 48 * s, y + 48 * s), fill=(250, 250, 250), outline=INK, width=4)
    for b in range(3):
        a = t * 14 + b * 2.094
        d.polygon([(x, y), (x + 44 * s * math.cos(a), y + 44 * s * math.sin(a)), (x + 44 * s * math.cos(a + .7), y + 44 * s * math.sin(a + .7))], fill=SKY, outline=INK, width=3)
    d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=INK)

def ac_unit(d, x, y, s=1.0):
    d.rounded_rectangle((x - 90 * s, y - 30 * s, x + 90 * s, y + 30 * s), 14, fill=(245, 245, 245), outline=INK, width=5)
    for k in range(3): d.line((x - 70 * s, y + (8 + k * 7) * s, x + 70 * s, y + (8 + k * 7) * s), fill=(160, 160, 170), width=3)

def kid(d, x, y, s=1.0, col=(255, 160, 60)):
    """Generic simple child figure (original, no likeness)."""
    d.ellipse((x - 26 * s, y - 100 * s, x + 26 * s, y - 48 * s), fill=(228, 166, 122), outline=INK, width=4)
    d.rounded_rectangle((x - 30 * s, y - 50 * s, x + 30 * s, y + 20 * s), 14, fill=col, outline=INK, width=4)
    d.line((x - 14 * s, y + 20 * s, x - 14 * s, y + 56 * s), fill=INK, width=8); d.line((x + 14 * s, y + 20 * s, x + 14 * s, y + 56 * s), fill=INK, width=8)
    d.ellipse((x - 12 * s, y - 80 * s, x - 4 * s, y - 72 * s), fill=INK); d.ellipse((x + 4 * s, y - 80 * s, x + 12 * s, y - 72 * s), fill=INK)
    d.arc((x - 10 * s, y - 70 * s, x + 10 * s, y - 56 * s), 20, 160, fill=INK, width=3)

def door(d, x0, y0, x1, y1, open_k=0.0):
    d.rectangle((x0, y0, x1, y1), fill=(60, 50, 50), outline=INK, width=5)
    w = (x1 - x0) * (1 - .6 * open_k)
    d.rectangle((x0, y0, x0 + w, y1), fill=(176, 110, 60), outline=INK, width=5)
    d.ellipse((x0 + w - 24, (y0 + y1) / 2 - 8, x0 + w - 8, (y0 + y1) / 2 + 8), fill=SUN, outline=INK, width=3)

def can_label(fr, x, y, col, top, bottom, ok=True, t=0.0, wisps=0):
    d = fr.d
    paint_can(d, x, y, col, .9)
    fr.text((x + 68, y + 72), top, HB(30), INK if col[0] > 150 else WHITE, anchor="mm")
    for w in range(wisps): squiggle(d, x + 30 + w * 40, y - 30, 80, t + w)
    fr.text((x + 68, y + 190), bottom, HB(32), GREEN if ok else RED, anchor="mm")

# ---------------- scenes ----------------
def hook_scene(fr, t, full=1.0):
    d = fr.d
    panel(fr, PANEL, (240, 250, 236))
    room(d, RB, window_open=False)
    fumes(d, t, RB, n=22, k=full)
    for i, xx in enumerate((420, 600, 760)): squiggle(d, xx, 700, 110, t + i)
    if t > .3: label(fr, (350, 552), "बदबू!", 44, RED, WHITE)

def intro_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, CREAM)
    a = t - t0
    k = eback(min(1, a / .35))
    paint_can(d, 400, 640 + (1 - k) * 120, (120, 200, 170), 1.1)
    for w in range(3): squiggle(d, 440 + w * 40, 610, 90, t + w)
    if a > .6: fr.text((720, 640), "सूखना", HB(52), INK, anchor="mm")
    if a > 1.0: fr.text((720, 720), "बदबू", HB(52), RED, anchor="mm")
    if a > 1.4: fr.text((720, 800), "पकना", HB(52), GREEN, anchor="mm")

def how_scene(fr, t, t0, dur):
    """Magnified wet paint film: water / solvent molecules leaving the film = VOC."""
    d = fr.d
    panel(fr, PANEL, (232, 244, 255))
    a = t - t0
    bricks(d, (330, 790, 950, 870), row=40, bw=100)
    d.rectangle((330, 760, 950, 790), fill=PLASTER, outline=INK, width=4)
    thick = 50 * max(.35, 1 - a / (dur * 1.2))
    d.rectangle((330, 760 - thick, 950, 760), fill=WALLC_WET, outline=INK, width=5)
    rnd = random.Random(3)
    for i in range(16):
        bx = rnd.uniform(360, 920); ph = rnd.random()
        p = (t * .5 + ph) % 1.0
        y = 760 - thick - p * 170; x = bx + 14 * math.sin(t * 3 + i)
        col = SKY if i % 2 else FUME
        d.ellipse((x - 13, y - 13, x + 13, y + 13), fill=col, outline=INK, width=3)
    fr.text((350, 840 - 70), "गीला पेंट", HB(32), WHITE, anchor="lm")
    if a > .8: label(fr, (350, 548), "पानी", 38, SKY, INK)
    if a > 1.4: label(fr, (520, 548), "सॉल्वेंट", 38, FUME, INK)
    if a > dur * .6: label(fr, (760, 548), "= VOC", 40, RED, WHITE)

def how2_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (255, 236, 226))
    a = t - t0
    room(d, RB, window_open=False)
    fumes(d, t, RB, n=30, k=.3 + .7 * min(1, a / (dur * .6)), seed=11)
    if a > dur * .3:
        d.rounded_rectangle((560, 552, 940, 640), 20, fill=WHITE, outline=INK, width=5)
        fr.text((750, 596), "अंदर: कई गुना", HB(40), RED, anchor="mm")
    if a > dur * .6: label(fr, (350, 552), "सिर दर्द", 40, RED, WHITE)

def s1_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (232, 246, 236))
    a = t - t0
    room(d, RB, window_open=True)
    fumes(d, t, RB, n=20, k=1 - .5 * min(1, a / dur), to_window=1.0, seed=5)
    box_fan(d, WIN[0] - 10, 790, t, .75)
    if a > .8: label(fr, (350, 552), "पंखा: बाहर की ओर", 38, GREEN, WHITE)
    if a > dur * .45:
        d.rounded_rectangle((360, 640, 560, 730), 20, fill=SUN, outline=INK, width=5)
        fr.text((460, 685), "2-3 दिन", HB(44), INK, anchor="mm")
    if a > dur * .75:
        ac_unit(d, 560, 790, .7)
        fx.strike(d, t, t0 + dur * .75, (480, 760), (640, 820), col=RED, width=12)

def s2_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (240, 232, 255))
    a = t - t0
    d.rectangle((560, 560, 950, 870), fill=WALLC_WET, outline=INK, width=6)          # painted room behind the door
    fumes(d, t, (560, 560, 950, 870), n=10, k=1, seed=9)
    door(d, 600, 620, 740, 870, open_k=0)
    d.rounded_rectangle((610, 650, 730, 710), 12, fill=WHITE, outline=INK, width=4)
    fr.text((670, 680), "2-3 दिन", HB(30), RED, anchor="mm")
    k = eback(min(1, a / .4))
    kid(d, 420 - (1 - k) * 60, 790, 1.3)
    if a > .6: label(fr, (350, 552), "अभी नहीं!", 40, RED, WHITE)
    if a > dur * .6:
        d.rounded_rectangle((780, 600, 940, 680), 18, fill=SKYW, outline=INK, width=5)
        fr.text((860, 640), "ताज़ी हवा", HB(30), NAVY, anchor="mm")

def s3_scene(fr, t, t0, dur):
    panel(fr, PANEL, (255, 244, 220))
    a = t - t0
    if a > .1: can_label(fr, 380, 640, (150, 220, 250), "पानी", "लो VOC", True, t, 1)
    if a > dur * .45: can_label(fr, 700, 640, (120, 80, 50), "ऑयल", "बदबू ज़्यादा", False, t, 4)
    if a > .8: label(fr, (350, 540), "डिब्बे पे देखो", 38, GREEN, WHITE)

def myth_scene(fr, t, t0, dur):
    d = fr.d
    panel(fr, PANEL, (255, 236, 236))
    a = t - t0
    fr.text((130, 530), "बदबू गई = पेंट पका?", HB(46), INK)
    if a > 1.0: fx.strike(d, t, t0 + 1.0, (122, 566), (560, 560), col=RED, width=14)
    if a > 1.3: fx.verdict_pill(fr, t, t0 + 1.3, "नहीं!", (760, 560), size=54, bg=RED, fg=WHITE, font=HB)
    # time bar: dry (hours) vs cure (weeks)
    if a > dur * .3:
        k = min(1, (a - dur * .3) / (dur * .35))
        x0, x1, y = 340, 950, 690
        d.rounded_rectangle((x0, y, x1, y + 50), 25, fill=WHITE, outline=INK, width=5)
        d.rounded_rectangle((x0, y, x0 + 90, y + 50), 25, fill=SKY, outline=INK, width=5)
        if k > 0: d.rounded_rectangle((x0 + 90, y, x0 + 90 + (x1 - x0 - 90) * k, y + 50), 25, fill=GREEN, outline=INK, width=5)
        fr.text((x0 + 4, y + 86), "सूखा: घंटे", HB(34), NAVY, anchor="lm")
        if k > .6: fr.text((x1, y + 86), "पका: 2-4 हफ़्ते", HB(34), GREEN, anchor="rm")
    if a > dur * .8:
        cx = 640 + math.sin(t * 10) * 30
        d.rounded_rectangle((cx - 50, 800, cx + 50, 860), 14, fill=(120, 200, 255), outline=INK, width=4)
        fx.strike(d, t, t0 + dur * .8, (560, 790), (720, 870), col=RED, width=12)
        label(fr, (740, 806), "मत रगड़ो", 34, RED, WHITE)

def scene(fr, t, R):
    fr.img = BG.copy(); fr.d = ImageDraw.Draw(fr.img)
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0; dur = (L.t1 - L.t0) if L else 2
    header(fr, ep="एपिसोड 10")
    heads = {"hook": "पेंट की बदबू क्यों?", "intro": "बदबू का हिसाब", "how": "बदबू = उड़ता VOC",
             "how2": "बंद कमरा, भारी हवा", "save": "बंद कमरा, भारी हवा", "s1": "1: खिड़की और पंखा",
             "s2": "2: 2-3 दिन दूर", "s3": "3: लो VOC पेंट", "myth": "बदबू गई = पका?",
             "cta": "पेंट की बदबू क्यों?", "loop": "पेंट की बदबू क्यों?"}
    hl_t0 = 0 if tag == "hook" else (R.T("how2") if tag == "save" else t0)
    headline(fr, t, hl_t0, heads[tag], hi=("बदबू", "VOC", "पंखा", "दूर", "पका?", "क्यों?", "भारी"))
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
    if tag == "save": chip(fr, t, t0, "सेव कर लो: 3 काम", "save", y=900, dur=max(1.6, dur + .25), slide=20)

R = make_reel(BASE_NAME, LINES, seed=2029)
R.music_style = "xray"
R.nat_speed = float(os.environ.get("PINTU_NAT_SPEED", "1.3"))   # gentle pace-up for the Parler voice
BG = Image.new("RGB", (W, H), (214, 238, 206))
_d = ImageDraw.Draw(BG)
for i in range(0, W + 400, 60): _d.line((i, 0, i - 400, H), fill=(200, 228, 192), width=22)   # soft diagonal roller texture

def setup(R):
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .05, icon="send", head="इसे भेजो",
                 body="जो मेहमानों से\nपहले पेंट करवा रहा!", acc=(215, 45, 45), fontfile=FB)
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
