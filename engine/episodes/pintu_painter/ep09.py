"""पिंटू पेंटर · Ep 09 · "बाथरूम वॉटरप्रूफिंग" (why the ceiling below a bathroom gets damp, and the 4-step fix before tiling)
Structure: UPGRADE format (engine/STYLE_KEYWORD_UPGRADE.md, part A): one bathroom floor (cut open, with the neighbour's
ceiling below) fixed step by step. Ep07 and Ep08 were normal-structure episodes; Ep06 was the last upgrade episode.
Facts (checked 28 Dec 2026):
- Tiles and grout are not fully waterproof; grout lines crack and let water reach the base layer; the membrane under the
  tiles is what waterproofs (asianpaints.com "waterproofing bathrooms guide"; studiomatrx.org "bathroom waterproofing guide
  india": tiles are "water-resistant, not waterproof"; bostik.com/india "how to waterproof a bathroom": grout isn't waterproof).
- Water seeping through the floor soaks the slab and shows up as stains / damp patches on the ceiling below
  (asianpaints.com bathrooms guide; studiomatrx.org).
- Sequence: clean the surface, repair cracks and holes, seal pipe joints and drain outlets, prime, coat, reinforce corners and
  joints with mesh/tape, cure, ponding test, then tile (asianpaints.com bathrooms guide; studiomatrx.org).
- Corners: wall-floor junctions are where leaks most often start (branz.co.nz "waterproofing tiled showers");
  rounded fillet + mesh / fillet tape, no hard 90 degree corners (studiomatrx.org; asianpaints.com).
- Coats: two or more (studiomatrx.org); "multiple coats depending on the system" / follow the maker (asianpaints.com; branz).
- Height: at least 300 mm (about 1 ft) up the walls in dry zones, shower walls up to 1800 mm (about 6 ft) (studiomatrx.org);
  branz: upstands at least 150 mm, shower enclosure 1800 mm.
- Ponding test after the coating cures and BEFORE tiling: plug the drain, 25-50 mm (studiomatrx) / 2-4 in (asianpaints) of
  water for 24-48 h, check the ceiling below; damp or a dropping level = repair and retest (asianpaints.com test guide; studiomatrx).
Usage: python3 ep09.py OUT_DIR   (AUDIO_ONLY=1 for timing only, STILLS=t1,t2 for stills)
"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(__file__))
from kit import *

V = os.environ.get("PINTU_VOICE", "hm_psi"); SP = float(os.environ.get("PINTU_SPEED", "1.28"))
BASE_NAME = "Painter_Ep09_BathroomWaterproofing_HI"

def Lx(say, cap, tag, sfx=None, gap=.2, pre=0): return Line(V, say, cap, speed=SP, lang="hi", tag=tag, sfx=sfx, gap=gap, pre=pre)
LINES = [
    Lx("नीचे वाले की छत टपक रही है? क्यों?", "नीचे वाले की छत टपकती है? क्यों?", "hook", "hit", .1),
    Lx("और ये भी, वही बाथरूम है!", "और ये भी वही बाथरूम है!", "reveal", "whoosh", .1),
    Lx("फ़र्क सिर्फ़ चार स्टेप का। मैं हूँ पिंटू पेंटर।", "फ़र्क सिर्फ़ 4 स्टेप का", "n", "pop"),
    Lx("अंदर देखो। पानी ग्राउट की दरारों से रिसता है, स्लैब भीगता है, और नीचे की छत पे निकलता है।",
       "ग्राउट से रिसकर, स्लैब से, नीचे की छत पे", "how", "pop"),
    Lx("टाइल तो वॉटरप्रूफ है ना? नहीं! टाइल और ग्राउट, पानी नहीं रोकते।",
       "टाइल, ग्राउट वॉटरप्रूफ नहीं!", "myth", "hit"),
    Lx("पहली गलती? टूटा फ़र्श, और खुले पाइप जोड़।", "गलती: टूटा फ़र्श, खुले पाइप जोड़", "w1", "hit"),
    Lx("स्टेप एक, फ़र्श साफ़ करो, दरारें भरो, और पाइप, नाली के जोड़ सील करो।",
       "1/4 साफ़ करो, दरार भरो, पाइप सील", "s1", "pop"),
    Lx("सेव कर लो, ये चार स्टेप।", "सेव कर लो: ये 4 स्टेप", "save", "tick"),
    Lx("पर कोने? लीक सबसे ज़्यादा वहीं से।", "पर कोनों से सबसे ज़्यादा लीक", "w2", "hit"),
    Lx("स्टेप दो, दीवार और फ़र्श का कोना गोल करो, जोड़ों पे जाली वाला टेप।",
       "2/4 कोने गोल, जोड़ों पे जाली टेप", "s2", "pop"),
    Lx("अब भी पानी का रास्ता खुला है।", "अब भी पानी का रास्ता खुला", "w3", "hit"),
    Lx("स्टेप तीन, वॉटरप्रूफ कोटिंग, दो कोट। पूरा फ़र्श, दीवार पे लगभग एक फ़ुट, और शावर के पास छह फ़ुट तक।",
       "3/4 कोटिंग 2 कोट: दीवार 1 फ़ुट, शावर 6 फ़ुट", "s3", "pop"),
    Lx("पर टाइल से पहले, पक्का कैसे करोगे?", "टाइल से पहले पक्का कैसे?", "w4", "hit"),
    Lx("स्टेप चार, कोटिंग सूखे, तो नाली बंद करो, दो इंच पानी भरो। चौबीस से अड़तालीस घंटे, नीचे की छत देखो।",
       "4/4 नाली बंद, 2 इंच पानी, 24-48 घंटे", "s4", "pop"),
    Lx("नीचे की छत सूखी रही, तब टाइल लगाओ।", "छत सूखी रही? तब टाइल लगाओ", "s4b", "whoosh", .25),
    Lx("साफ़, कोने, कोटिंग, टेस्ट।", "साफ़, कोने, कोटिंग, टेस्ट", "recap", "chime", .25, 1.0),
    Lx("ये उस दोस्त को भेजो, जो बाथरूम नया बनवा रहा है!",
       "उसे भेजो जो बाथरूम बनवा रहा है", "cta", "chime"),
    Lx("वरना, नीचे वाले की छत फिर…", "वरना नीचे वाले की छत फिर…", "loop", None, .05),
]

PANEL = (90, 470, 990, 890)            # the one bathroom (y < 900 keeps the right rail clear)
LW = (100, 160); RW = (920, 980)       # left / right wall x-ranges (cut open)
FLOOR = 690                            # top of the slab
SLAB = (FLOOR, 752)                    # slab y-range
ROOM = (150, 920)                      # interior x-range
DRAIN = 560                            # floor trap x
BATH_BG = (196, 228, 240); BATH_BG2 = (178, 214, 230)
CONC = (168, 166, 160); CONC_WET = (118, 122, 128); WALLBR = (214, 170, 140)
TILE_OLD = (226, 222, 204); GROUT_BLACK = (52, 50, 46); TILE_NEW = (250, 250, 246); GROUT_NEW = (214, 214, 206)
MEMB = (40, 170, 190); MEMB2 = (24, 140, 160); TAPE = (250, 250, 240); FILL = PUTTY
CEIL_OLD = (232, 226, 208); CEIL_NEW = (250, 248, 240); STAIN = (176, 158, 112); STAIN2 = (150, 130, 86)
BELOW_BG = (255, 236, 200)
GROUTS = list(range(200, 920, 90))     # grout joints on the floor tiles (fixed so every wipe matches)
CRACKS = [(330, 360), (690, 730)]      # slab cracks (x ranges)

def drops_fall(d, t, x, y0, y1, n=2, r=9, speed=1.0, col=WATER):
    for k in range(n):
        ph = (t * speed + k / n) % 1
        drop(d, x, y0 + (y1 - y0) * ph, r, col)

# ---------------- the bathroom, in its states ----------------
def base(fr, ceil=CEIL_OLD, stain=1.0, wet_slab=True, lamp_glow=False):
    d = fr.d; x0, y0, x1, y1 = PANEL
    panel(fr, PANEL, BATH_BG)
    # back wall tiles (decoration, same in every state)
    for gx in range(ROOM[0] + 80, ROOM[1], 80): d.line((gx, y0 + 8, gx, FLOOR), fill=BATH_BG2, width=4)
    for gy in range(y0 + 70, FLOOR, 80): d.line((ROOM[0], gy, ROOM[1], gy), fill=BATH_BG2, width=4)
    # walls, cut open
    for (a, b) in (LW, RW):
        d.rectangle((a, y0 + 7, b, SLAB[1]), fill=WALLBR, outline=INK, width=5)
        for yy in range(y0 + 30, SLAB[0], 40): d.line((a + 6, yy, b - 6, yy), fill=(190, 140, 110), width=3)
    # shower on the right wall
    d.line((RW[0], 520, 860, 520), fill=(150, 156, 164), width=12); d.line((860, 520, 860, 548), fill=(150, 156, 164), width=12)
    d.polygon([(828, 548), (892, 548), (880, 566), (840, 566)], fill=(190, 196, 204), outline=INK)
    # tap on the left wall
    d.rounded_rectangle((LW[1], 600, LW[1] + 46, 616), 6, fill=(190, 196, 204), outline=INK, width=3)
    # slab
    d.rectangle((LW[0], SLAB[0], RW[1], SLAB[1]), fill=CONC, outline=INK, width=5)
    if wet_slab:
        d.rounded_rectangle((600, SLAB[0] + 6, 860, SLAB[1] - 4), 20, fill=CONC_WET)
    # drain pipe through the slab, down into the room below
    d.rectangle((DRAIN - 18, SLAB[0], DRAIN + 18, y1 - 8), fill=(150, 156, 164), outline=INK, width=4)
    d.rectangle((DRAIN - 34, FLOOR - 6, DRAIN + 34, FLOOR + 4), fill=(120, 126, 134), outline=INK, width=3)   # grate
    # room below: ceiling + wall
    d.rectangle((x0 + 7, SLAB[1], x1 - 7, y1 - 7), fill=BELOW_BG)
    d.rectangle((x0 + 7, SLAB[1], x1 - 7, SLAB[1] + 16), fill=ceil, outline=INK, width=3)
    if lamp_glow:
        glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
        for r in range(140, 20, -30): gd.ellipse((430 - r, 850 - r, 430 + r, 850 + r), fill=(255, 240, 160, 34))
        fr.img.paste(Image.alpha_composite(fr.img.convert("RGBA"), glow).convert(fr.img.mode)); fr.d = d = ImageDraw.Draw(fr.img)
    d.line((430, SLAB[1] + 16, 430, 830), fill=INK, width=4)
    d.polygon([(400, 830), (460, 830), (476, 866), (384, 866)], fill=SUN if lamp_glow else (230, 200, 120), outline=INK, width=4)
    if stain > 0:
        d.ellipse((640, SLAB[1] + 6, 640 + 200 * stain, SLAB[1] + 24 + 30 * stain), fill=STAIN)
        d.ellipse((680, SLAB[1] + 10, 680 + 110 * stain, SLAB[1] + 22 + 16 * stain), fill=STAIN2)
    fr.text((488, 842), "नीचे वाला कमरा", HB(30), (140, 110, 80))

def tiles(d, col, grout, gw=8):
    d.rectangle((ROOM[0], FLOOR - 24, ROOM[1], FLOOR), fill=col, outline=INK, width=4)
    for gx in GROUTS:
        if abs(gx - DRAIN) > 50: d.rectangle((gx - gw // 2, FLOOR - 24, gx + gw // 2, FLOOR), fill=grout)
    d.rectangle((DRAIN - 34, FLOOR - 28, DRAIN + 34, FLOOR - 20), fill=(120, 126, 134), outline=INK, width=3)

def state0(fr, t=0, flow=True):
    """BAD: old tiles, black cracked grout, puddle, wet slab, leaking pipe joint, stained dripping ceiling below."""
    base(fr)
    d = fr.d
    tiles(d, TILE_OLD, GROUT_BLACK, 10)
    d.line((470, FLOOR - 24, 500, FLOOR - 8, 486, FLOOR), fill=INK, width=4)                # cracked tile
    d.ellipse((620, FLOOR - 36, 880, FLOOR - 16), fill=(120, 190, 240))                     # puddle
    for (a, b) in CRACKS: d.line((a, SLAB[0] + 4, (a + b) // 2, SLAB[0] + 30, b, SLAB[1] - 6), fill=INK, width=5)
    if flow:
        drops_fall(d, t, 860, 568, FLOOR - 30, 3, 8, 1.4)                                    # shower running
        drops_fall(d, t, 740, SLAB[1] + 28, 860, 2, 10, .9)                                  # drip below
        drops_fall(d, t, DRAIN + 30, SLAB[0] + 10, SLAB[1] - 6, 1, 7, .7)                    # leaking joint

def state1(fr, t=0):
    """PREPPED: old tiles off, slab cleaned, cracks filled, pipe + drain joints sealed. Stain still there, no drips."""
    base(fr, stain=1.0, wet_slab=False)
    d = fr.d
    d.rectangle((ROOM[0], FLOOR - 4, ROOM[1], FLOOR + 2), fill=(190, 188, 182))
    for (a, b) in CRACKS: d.line((a, SLAB[0] + 4, (a + b) // 2, SLAB[0] + 30, b, SLAB[1] - 6), fill=FILL, width=12)
    for (x, y) in ((DRAIN, FLOOR), (RW[0], 520)):
        d.ellipse((x - 30, y - 16, x + 30, y + 16), outline=ORANGE, width=9)                 # sealed joints

def fillet(d, cx, s, r, col, outline=None):
    """Rounded cove where wall meets floor: wall at x=cx, floor at y=FLOOR, s=+1 left corner, -1 right corner."""
    ccx, ccy = cx + s * r, FLOOR - r
    arc = [(ccx + s * r * math.cos(math.radians(a)), ccy + r * math.sin(math.radians(a))) for a in range(90, 181, 9)]
    d.polygon([(cx, FLOOR)] + arc, fill=col, outline=outline)

def mesh(fr, boxes):
    m = Image.new("L", (W, H), 0); md = ImageDraw.Draw(m)
    for b in boxes: md.rectangle(b, fill=255)
    grid = Image.new("RGB", (W, H), TAPE); gd = ImageDraw.Draw(grid)
    for gx in range(0, W, 12): gd.line((gx, 0, gx, H), fill=(200, 196, 170), width=3)
    for gy in range(0, H, 12): gd.line((0, gy, W, gy), fill=(200, 196, 170), width=3)
    fr.img.paste(grid, (0, 0), m); fr.d = ImageDraw.Draw(fr.img)

def state2(fr, t=0):
    """CORNERS: rounded fillets at wall-floor corners, mesh tape over corners and round the pipe joints."""
    state1(fr, t)
    d = fr.d
    for (cx, sg) in ((ROOM[0], 1), (ROOM[1], -1)): fillet(d, cx, sg, 50, (150, 148, 142), INK)
    mesh(fr, [(ROOM[0], FLOOR - 70, ROOM[0] + 70, FLOOR + 2), (ROOM[1] - 70, FLOOR - 70, ROOM[1], FLOOR + 2),
              (DRAIN - 60, FLOOR - 8, DRAIN + 60, FLOOR + 2), (RW[0] - 34, 500, RW[0], 540)])
    d = fr.d
    for (x0_, y0_, x1_, y1_) in [(ROOM[0], FLOOR - 70, ROOM[0] + 70, FLOOR + 2), (ROOM[1] - 70, FLOOR - 70, ROOM[1], FLOOR + 2)]:
        d.rectangle((x0_, y0_, x1_, y1_), outline=INK, width=3)

def coat(fr):
    d = fr.d
    d.rectangle((ROOM[0], FLOOR - 12, ROOM[1], FLOOR + 2), fill=MEMB, outline=INK, width=3)
    d.rectangle((ROOM[0], FLOOR - 80, ROOM[0] + 14, FLOOR), fill=MEMB, outline=INK, width=3)       # 1 ft up the dry wall
    d.rectangle((ROOM[1] - 14, 500, ROOM[1], FLOOR), fill=MEMB, outline=INK, width=3)             # 6 ft up the shower wall
    for (cx, sg) in ((ROOM[0], 1), (ROOM[1], -1)): fillet(d, cx, sg, 56, MEMB2, INK)
    d.ellipse((DRAIN - 30, FLOOR - 14, DRAIN + 30, FLOOR + 4), fill=MEMB2, outline=INK, width=3)

def state3(fr, t=0, dims=True):
    """COATED: waterproof coating, two coats, over the whole floor, ~1 ft up the walls, ~6 ft at the shower."""
    base(fr, stain=1.0, wet_slab=False)
    coat(fr)
    if dims:
        d = fr.d
        d.line((ROOM[0] + 30, FLOOR - 80, ROOM[0] + 30, FLOOR - 14), fill=NAVY, width=5)
        label(fr, (ROOM[0] + 40, FLOOR - 112), "1 फ़ुट", 34, NAVY, WHITE)
        d.line((ROOM[1] - 34, 500, ROOM[1] - 34, FLOOR - 14), fill=NAVY, width=5)
        label(fr, (ROOM[1] - 190, 590), "6 फ़ुट", 34, NAVY, WHITE)
        label(fr, (380, FLOOR - 74), "2 कोट", 36, MEMB2, WHITE)

def state4(fr, t=0):
    """PONDING TEST: drain plugged, 2 inch of water held on the coated floor for 24-48 h; ceiling below checked dry."""
    base(fr, stain=.35, wet_slab=False)
    coat(fr)
    d = fr.d
    wob = 2 * math.sin(t * 3)
    d.rectangle((ROOM[0] + 4, FLOOR - 44 + wob, ROOM[1] - 4, FLOOR - 12), fill=(110, 186, 246))
    for xx in range(ROOM[0] + 40, ROOM[1] - 20, 120): d.arc((xx, FLOOR - 52 + wob, xx + 60, FLOOR - 36 + wob), 200, 340, fill=WHITE, width=4)
    d.rounded_rectangle((DRAIN - 26, FLOOR - 62, DRAIN + 26, FLOOR - 26), 10, fill=RED, outline=INK, width=4)   # plug
    d.line((DRAIN, FLOOR - 62, DRAIN, FLOOR - 82), fill=INK, width=5)
    label(fr, (250, 520), "24-48 घंटे", 40, INK, SUN)
    label(fr, (620, 790), "सूखी?", 38, GREEN, WHITE)

def state5(fr, t=0):
    """FINISHED: new tiles laid on the tested coating, shower water runs to the drain, ceiling below fresh and dry."""
    base(fr, ceil=CEIL_NEW, stain=0, wet_slab=False, lamp_glow=True)
    coat(fr)
    d = fr.d
    tiles(d, TILE_NEW, GROUT_NEW, 6)
    d.rectangle((ROOM[0], FLOOR - 90, ROOM[0] + 18, FLOOR - 24), fill=TILE_NEW, outline=INK, width=3)       # skirting tiles
    d.rectangle((ROOM[1] - 18, 500, ROOM[1], FLOOR - 24), fill=TILE_NEW, outline=INK, width=3)
    drops_fall(d, t, 860, 568, FLOOR - 30, 3, 8, 1.4)
    for k in range(3):                                                                          # water runs to the drain
        ph = (t * .8 + k / 3) % 1; xx = 850 - (850 - DRAIN) * ph
        d.ellipse((xx - 14, FLOOR - 34, xx + 14, FLOOR - 26), fill=(120, 190, 240))
    d.rounded_rectangle((820, 790, 900, 868), 12, fill=ORANGE, outline=INK, width=5)            # plant below
    for a in (-40, -10, 20, 50):
        x = 860 + math.sin(math.radians(a)) * 60; y = 790 - math.cos(math.radians(a)) * 40
        d.ellipse((x - 18, y - 24, x + 18, y + 24), fill=GREEN, outline=INK, width=4)
    for (sx, sy) in ((300, 640), (700, 650), (600, 778)):
        tw = (math.sin(t * 6 + sx) + 1) / 2
        d.line((sx - 16 * tw, sy, sx + 16 * tw, sy), fill=WHITE, width=5); d.line((sx, sy - 16 * tw, sx, sy + 16 * tw), fill=WHITE, width=5)

def how_scene(fr, t, t0, dur):
    """How it works: the same bathroom, one water drop's path: grout joint -> slab soaks -> ceiling below."""
    state0(fr, t, flow=False)
    d = fr.d; a = t - t0
    gx = GROUTS[6]
    path = [(gx, FLOOR - 30), (gx, SLAB[0] + 20), (740, SLAB[1] - 10), (740, SLAB[1] + 40), (740, 860)]
    ph = (a * .55) % 1
    seg = ph * (len(path) - 1); i = int(seg); f = seg - i
    x = path[i][0] + (path[i + 1][0] - path[i][0]) * f; y = path[i][1] + (path[i + 1][1] - path[i][1]) * f
    d.line(path[:4], fill=WATER, width=6)
    drop(d, x, y, 14)
    if a > .3: label(fr, (gx - 300, 540), "ग्राउट से रिसाव", 38, WATER, WHITE)
    if a > 1.4: label(fr, (330, 602), "स्लैब भीगा", 38, INK, WHITE)
    if a > 2.4: label(fr, (500, 780), "नीचे की छत", 38, RED, WHITE)

def myth_scene(fr, t, t0, dur):
    state0(fr, t)
    d = fr.d; a = t - t0
    x0, y0 = 330, 520
    if a > .2:
        d.rounded_rectangle((x0, y0, x0 + 440, y0 + 130), 26, fill=WHITE, outline=INK, width=6)
        d.rectangle((x0 + 30, y0 + 40, x0 + 190, y0 + 92), fill=TILE_OLD, outline=INK, width=4)
        d.rectangle((x0 + 190, y0 + 40, x0 + 210, y0 + 92), fill=GROUT_BLACK)
        d.rectangle((x0 + 210, y0 + 40, x0 + 410, y0 + 92), fill=TILE_OLD, outline=INK, width=4)
        drops_fall(d, t, x0 + 200, y0 + 10, y0 + 120, 2, 9, 1.2)
    if a > dur * .45:
        fx.verdict_pill(fr, t, t0 + dur * .45, "वॉटरप्रूफ नहीं", (550, 700), size=50, bg=RED, fg=WHITE, font=HB)

def recap_card(fr, t, t0):
    a = t - t0
    if a < 0: return
    k = eback(min(1, a / .3))
    x0, y0 = 330, 492 + (1 - k) * 60
    fr.d.rounded_rectangle((x0, y0, x0 + 560, y0 + 360), 30, fill=WHITE, outline=INK, width=7)
    for i, r in enumerate(["साफ़, दरार, पाइप सील", "कोने गोल + टेप", "कोटिंग, 2 कोट", "पानी भरके टेस्ट"]):
        if a > .15 + i * .3:
            yy = y0 + 30 + i * 80
            fr.d.ellipse((x0 + 26, yy, x0 + 82, yy + 56), fill=GREEN, outline=INK, width=4)
            fr.d.line((x0 + 40, yy + 30, x0 + 52, yy + 42, x0 + 70, yy + 16), fill=WHITE, width=7)
            fr.text((x0 + 104, yy - 2), r, HB(42), INK)

def ring(fr, t, xy, r=90, col=RED):
    p = 1 + .06 * math.sin(t * 10)
    x, y = xy
    fr.d.ellipse((x - r * p, y - r * p, x + r * p, y + r * p), outline=col, width=9)

STEP_OF = {"hook": 0, "reveal": 0, "n": 0, "how": 0, "myth": 0, "w1": 0, "s1": 1, "save": 1, "w2": 1, "s2": 2, "w3": 2,
           "s3": 3, "w4": 3, "s4": 4, "s4b": 4, "recap": 4, "cta": 4, "loop": 0}
STATES = [state0, state1, state2, state3, state4]
TITLES = {"s1": (1, "साफ़ करो, सील करो"), "s2": (2, "कोने गोल, जाली टेप"), "s3": (3, "कोटिंग, 2 कोट"), "s4": (4, "पानी भरके टेस्ट")}

def scene(fr, t, R):
    fr.img = BG.copy(); fr.d = ImageDraw.Draw(fr.img)
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0; dur = (L.t1 - L.t0) if L else 2
    header(fr, ep="एपिसोड 9")
    heads = {"hook": "नीचे की छत टपकती है? क्यों?", "reveal": "और ये भी वही बाथरूम!", "n": "फ़र्क सिर्फ़ 4 स्टेप का",
             "how": "अंदर क्या होता है?", "myth": "टाइल तो वॉटरप्रूफ है?", "w1": "टूटा फ़र्श, खुले जोड़",
             "s1": "1: साफ़ करो, सील करो", "save": "1: साफ़ करो, सील करो", "w2": "कोनों से लीक",
             "s2": "2: कोने गोल, जाली टेप", "w3": "रास्ता अब भी खुला", "s3": "3: कोटिंग, 2 कोट",
             "w4": "टाइल से पहले पक्का?", "s4": "4: पानी भरके टेस्ट", "s4b": "4: पानी भरके टेस्ट",
             "recap": "बस यही 4 स्टेप", "cta": "बस यही 4 स्टेप", "loop": "नीचे की छत टपकती है? क्यों?"}
    hl_t0 = {"save": R.T("s1"), "cta": R.T("recap"), "s4b": R.T("s4")}.get(tag, 0 if tag == "hook" else t0)
    if not (tag == "s4b" and t > t0 + .6):                                       # hold the finished bathroom with no title
        headline(fr, t, hl_t0, heads[tag], hi=("टपकती", "क्यों?", "4", "वॉटरप्रूफ", "लीक", "खुला", "पक्का?", "टूटा", "खुले"))
    if tag == "hook":
        state0(fr, t)
        if t > .35: label(fr, (780, 790), "क्यों?", 44, RED, WHITE)
    elif tag == "reveal":
        wipe_states(fr, t, t0, PANEL, lambda f: state0(f, t), lambda f: state5(f, t), .5)
    elif tag == "n":
        wipe_states(fr, t, t0 + dur - .55, PANEL, lambda f: state5(f, t), lambda f: state0(f, t), .5)
        a = t - t0
        if 0 < a < dur - .55:
            k = eback(min(1, a / .3)); f = YO(int(220 * k) + 1)
            fr.d.ellipse((440, 520, 640, 720), fill=RED, outline=INK, width=8)
            fr.text((540, 630), "4", f, WHITE, anchor="mm")
    elif tag == "how":
        how_scene(fr, t, t0, dur)
    elif tag == "myth":
        myth_scene(fr, t, t0, dur)
        if t > t0 + .5:
            fx.strike(fr.d, t, t0 + .5, (88, 440), (88 + fr.d.textlength(heads["myth"], font=YO(72)) + 10, 430), col=RED, width=12)
    elif tag == "w1":
        state0(fr, t); ring(fr, t, (485, FLOOR - 12), 70); ring(fr, t, (DRAIN + 30, SLAB[0] + 20), 60)
    elif tag in ("s1", "s2", "s3", "s4"):
        n = STEP_OF[tag]
        wipe_states(fr, t, t0 + 1.05, PANEL, lambda f: STATES[n - 1](f, t), lambda f: STATES[n](f, t), .55)
        nn, title = TITLES[tag]
        step_title(fr, t, t0, nn, 4, title, dur=1.35)
    elif tag == "save":
        state1(fr, t)
    elif tag == "w2":
        state1(fr, t); ring(fr, t, (ROOM[0] + 10, FLOOR - 10), 60); ring(fr, t, (ROOM[1] - 10, FLOOR - 10), 60)
    elif tag == "w3":
        state2(fr, t)
        drops_fall(fr.d, t, 640, FLOOR - 20, SLAB[1] - 4, 2, 8, 1.0)
        if t > t0 + .3: label(fr, (560, 560), "रास्ता खुला", 40, RED, WHITE)
    elif tag == "w4":
        state3(fr, t, dims=False)
        if t > t0 + .3: label(fr, (600, 560), "पक्का?", 44, RED, WHITE)
    elif tag == "s4b":
        wipe_states(fr, t, t0, PANEL, lambda f: state4(f, t), lambda f: state5(f, t), .55)
    elif tag == "recap":
        state5(fr, t); recap_card(fr, t, t0)
    elif tag == "cta":
        state5(fr, t)
    elif tag == "loop":
        wipe_states(fr, t, t0, PANEL, lambda f: state5(f, t), lambda f: state0(f, t), .4)
    if tag not in ("hook", "reveal", "n", "how", "myth", "loop", "cta"):
        step_dots(fr, STEP_OF[tag], 4)
    mood = "shock" if tag in ("hook", "w1", "myth", "w2", "w3", "w4") else "happy"
    arm = "thumb" if tag in ("reveal", "save", "recap", "cta", "s4b") else "roller"
    draw_pintu(fr, t, R, (58, 748), .8, mood, arm)
    if tag == "save": chip(fr, t, t0, "सेव कर लो: ये 4 स्टेप", "save", y=900, dur=max(1.6, dur + .25), slide=20)

R = make_reel(BASE_NAME, LINES, seed=2029)
R.music_style = "xray"
R.nat_speed = float(os.environ.get("PINTU_NAT_SPEED", "1.39"))
BG = Image.new("RGB", (W, H), (190, 230, 236))
_d = ImageDraw.Draw(BG)
for i in range(0, W + 400, 60): _d.line((i, 0, i - 400, H), fill=(176, 220, 228), width=22)

def setup(R):
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .05, icon="send", head="इसे भेजो",
                 body="उस दोस्त को जो\nबाथरूम बनवा रहा है", acc=(215, 45, 45), fontfile=FB)
    return R.T("save")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    R.build_audio(f"{out}/cache"); s = setup(R)
    print("duration", round(R.dur, 2), "save at", round(s, 2), f"({s / R.dur:.0%})", "reveal at", round(R.T("reveal"), 2))
    for L in LINES: print(f"{L.tag:7s} {L.t0:6.2f} {L.t1:6.2f}")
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
