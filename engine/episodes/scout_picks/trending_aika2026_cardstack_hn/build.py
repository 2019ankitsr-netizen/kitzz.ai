"""Scout picks · Trending Today (Breaking Board family) · posts Wed 30 Dec 2026 5:13 PM IST
"AI ka 2026, 30 second mein" — Trending_AIKa2026_CardStack_HN (Hinglish). Kit copied from episodes/trending_20261228_388_tie.py.

NEW technique (scout 19 Dec, method only from video-shotcraft "card-stack" recipe, no code reused):
  card-stack entrance — each headline card flies in from below with a small tilt, eased with cubic-bezier(0.16,1,0.3,1),
  lands in 0.55 s; the older cards slide back into the pile (scale + lift + dim); the board title stays fixed.
  Line-rise headline reveal — words rise out of a line mask, 55 ms stagger, every line in place <= 0.8 s.

Facts (each checked against 2+ sources on 29 Dec 2026):
 1 Jan  Top 5 IT firms (TCS, Infosys, Wipro, HCLTech, TechM) added a net 17 employees in the first 9 months of FY26
        (People Matters 20 Jan 2026; BizzBuzz; Communications Today; AI-led delivery cited)
 2 Feb  IT Rules amendment notified 10 Feb, in force 20 Feb 2026: AI/synthetic content must be prominently labelled;
        takedown on lawful orders within 3 hours (was 36) (Business Today 10 Feb 2026; LiveLaw; Hogan Lovells; Business Standard 24 Dec)
 3 Feb  India AI Impact Summit, Bharat Mandapam New Delhi, 16-20 (exhibition to 21) Feb 2026, delegations from 100+ countries
        (Wikipedia; Business Today 27 Dec 2026)
 4 Feb  Sarvam launched the Indus chat app (beta, web/iOS/Android) on Sarvam 105B, 20 Feb 2026 (TechCrunch 20 Feb; Business Today 21 Feb)
 5 Feb  Razorpay + NPCI agentic payments on Claude: Zomato, Swiggy, Zepto orders paid by UPI inside the chat, pilot with limited
        users, UPI Reserve Pay (Business Today 20 Feb 2026; Razorpay newsroom; AIM)
 6 Apr  CBSE launched Computational Thinking & AI curriculum for Classes 3-8 on 1 Apr 2026 (2026-27 session)
        (Business Standard 2 Apr 2026; Careers360 / MoE announcement)
 7 Dec  Phone prices up from 1 Dec 2026, Samsung up to Rs 10,000; cause: memory chip shortage as AI data centres absorb DRAM/NAND
        (NewsBytes 1 Dec; PCQuest 1 Dec; The Open Press) — verified for episodes/trending_20261202_b_phone_mehnga.py
 8 Dec  ChatGPT Go free-12-month India offer (claims from 4 Nov 2025) ending for early claimers: Rs 399/month after
        (Business Today 1 Dec 2026; EdTechReview) — verified for episodes/trending_20261207_b_chatgpt_399.py
 9 Dec  Google India Year in Search 2026 (9 Dec): trending top 10 has Google Gemini #9 and Claude #10
        (Deccan Herald 9 Dec; PPC Land; TechnoSports)
10 Dec  Meta launched its Muse AI agent in India (iOS first, also on WhatsApp), 15 Dec 2026 (TechCrunch 15 Dec; The Star 16 Dec; Inc42)
Skipped: tragic, partisan or private-person stories. Product names as plain text only; no logos, app UIs or faces; generic drawn icons.
Usage: python3 build.py OUT_DIR   (KITZZ_VOICE=hf_alpha for the Kokoro fallback)
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); ENG = os.path.join(HERE, "..", "..", "..")
sys.path.insert(0, HERE); sys.path.insert(0, ENG)
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, F, ease, eout, eback, W, H, icon
from lines import LINES, CARDS

ID = "/usr/share/fonts/opentype/inter/"
def BK(s): return ImageFont.truetype(ID + "InterDisplay-Black.otf", s)
def XB(s): return ImageFont.truetype(ID + "InterDisplay-ExtraBold.otf", s)

# ---------- easing: cubic-bezier(0.16, 1, 0.3, 1) ----------
def bez(x, p1=(0.16, 1.0), p2=(0.3, 1.0)):
    x = min(1.0, max(0.0, x))
    if x in (0.0, 1.0): return x
    cx, cy = p1; dx, dy = p2
    bx = lambda u: 3 * (1 - u) ** 2 * u * cx + 3 * (1 - u) * u * u * dx + u ** 3
    by = lambda u: 3 * (1 - u) ** 2 * u * cy + 3 * (1 - u) * u * u * dy + u ** 3
    lo, hi = 0.0, 1.0
    for _ in range(30):
        m = (lo + hi) / 2
        if bx(m) < x: lo = m
        else: hi = m
    return by((lo + hi) / 2)

INK, WHITE = (14, 12, 22), (255, 255, 255)
BG, DOT = (26, 20, 56), (44, 36, 88)
COL = dict(yel=(255, 214, 64), pink=(255, 132, 172), cyan=(96, 212, 242), mint=(126, 230, 172), orng=(255, 164, 74), lilac=(184, 156, 255))
RED = (232, 52, 64)
CW, CH = 800, 520                       # card size
CX0, CY0 = 110, 520                     # landed card top-left (right edge 910 < 920, bottom 1040 < 1060 captions)
ENTER = .55                             # card lands in 0.55 s

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for y in range(20, H, 48):
        for x in range(20 + (y // 48 % 2) * 24, W, 48): d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=DOT)
    for i in range(-3, 24):              # hazard stripes, outside the safe zone (decoration only)
        x = i * 70
        d.polygon([(x, 150), (x + 35, 150), (x + 95, 230), (x + 60, 230)], fill=(40, 32, 84))
        d.polygon([(x, 1700), (x + 35, 1700), (x + 95, 1780), (x + 60, 1780)], fill=(40, 32, 84))
    return im
BASE = base()

# ---------- generic drawn icons (card-local, centre cx, cy, radius r) ----------
def draw_icon(d, kind, cx, cy, r, col):
    lw = 7
    if kind == "brief":
        d.rounded_rectangle((cx - r * .9, cy - r * .45, cx + r * .9, cy + r * .7), 14, fill=col, outline=INK, width=lw)
        d.rounded_rectangle((cx - r * .35, cy - r * .8, cx + r * .35, cy - r * .45), 10, outline=INK, width=lw)
        d.line((cx - r * .9, cy, cx + r * .9, cy), fill=INK, width=lw)
        d.rectangle((cx - 12, cy - 12, cx + 12, cy + 14), fill=INK)
    elif kind == "tag":
        pts = [(cx - r * .9, cy - r * .5), (cx + r * .4, cy - r * .5), (cx + r * .95, cy), (cx + r * .4, cy + r * .5), (cx - r * .9, cy + r * .5)]
        d.polygon(pts, fill=col, outline=INK, width=lw)
        d.ellipse((cx + r * .3, cy - 12, cx + r * .3 + 24, cy + 12), fill=WHITE, outline=INK, width=5)
        d.text((cx - r * .25, cy), "AI", font=BK(int(r * .62)), fill=INK, anchor="mm")
    elif kind == "globe":
        d.ellipse((cx - r * .85, cy - r * .85, cx + r * .85, cy + r * .85), fill=col, outline=INK, width=lw)
        d.ellipse((cx - r * .38, cy - r * .85, cx + r * .38, cy + r * .85), outline=INK, width=5)
        d.line((cx - r * .85, cy, cx + r * .85, cy), fill=INK, width=5)
        d.arc((cx - r * .8, cy - r * .9, cx + r * .8, cy - r * .1), 20, 160, fill=INK, width=5)
        d.arc((cx - r * .8, cy + r * .1, cx + r * .8, cy + r * .9), 200, 340, fill=INK, width=5)
    elif kind == "chat":
        d.rounded_rectangle((cx - r * .9, cy - r * .7, cx + r * .9, cy + r * .45), 26, fill=col, outline=INK, width=lw)
        d.polygon([(cx - r * .4, cy + r * .4), (cx - r * .6, cy + r * .85), (cx - r * .05, cy + r * .42)], fill=col, outline=INK)
        d.line((cx - r * .4, cy + r * .43, cx - r * .6, cy + r * .85, cx - r * .05, cy + r * .43), fill=INK, width=lw)
        for k in (-1, 0, 1): d.ellipse((cx + k * r * .45 - 11, cy - r * .12 - 11, cx + k * r * .45 + 11, cy - r * .12 + 11), fill=INK)
    elif kind == "plate":
        d.chord((cx - r * .9, cy - r * .55, cx + r * .9, cy + r * .75), 0, 180, fill=col, outline=INK, width=lw)
        d.line((cx - r * .95, cy + r * .1, cx + r * .95, cy + r * .1), fill=INK, width=lw)
        for k in (-1, 0, 1):
            x = cx + k * r * .35
            d.arc((x - 14, cy - r * .85, x + 14, cy - r * .5), 90, 270, fill=WHITE, width=6)
            d.arc((x - 14, cy - r * .5, x + 14, cy - r * .15), 270, 90, fill=WHITE, width=6)
    elif kind == "book":
        d.polygon([(cx, cy - r * .5), (cx - r * .95, cy - r * .7), (cx - r * .95, cy + r * .55), (cx, cy + r * .75)], fill=col, outline=INK)
        d.polygon([(cx, cy - r * .5), (cx + r * .95, cy - r * .7), (cx + r * .95, cy + r * .55), (cx, cy + r * .75)], fill=WHITE, outline=INK)
        d.line((cx, cy - r * .5, cx - r * .95, cy - r * .7, cx - r * .95, cy + r * .55, cx, cy + r * .75, cx + r * .95, cy + r * .55,
                cx + r * .95, cy - r * .7, cx, cy - r * .5, cx, cy + r * .75), fill=INK, width=lw, joint="curve")
        for k in range(3): d.line((cx + r * .2, cy - r * .3 + k * 26, cx + r * .75, cy - r * .4 + k * 26), fill=INK, width=4)
    elif kind == "phone":
        d.rounded_rectangle((cx - r * .5, cy - r * .9, cx + r * .5, cy + r * .9), 22, fill=WHITE, outline=INK, width=lw)
        d.rectangle((cx - r * .28, cy - r * .3, cx + r * .28, cy + r * .26), fill=col, outline=INK, width=5)
        for k in range(4):
            y = cy - r * .22 + k * r * .15
            d.line((cx - r * .42, y, cx - r * .28, y), fill=INK, width=4); d.line((cx + r * .28, y, cx + r * .42, y), fill=INK, width=4)
        d.ellipse((cx - 8, cy + r * .62, cx + 8, cy + r * .62 + 16), fill=INK)
    elif kind == "gift":
        d.rectangle((cx - r * .8, cy - r * .3, cx + r * .8, cy + r * .8), fill=col, outline=INK, width=lw)
        d.rectangle((cx - r * .9, cy - r * .55, cx + r * .9, cy - r * .3), fill=col, outline=INK, width=lw)
        d.rectangle((cx - 14, cy - r * .55, cx + 14, cy + r * .8), fill=WHITE, outline=INK, width=5)
        d.ellipse((cx - r * .55, cy - r * .95, cx - 4, cy - r * .55), outline=INK, width=lw)
        d.ellipse((cx + 4, cy - r * .95, cx + r * .55, cy - r * .55), outline=INK, width=lw)
    elif kind == "search":
        d.ellipse((cx - r * .75, cy - r * .8, cx + r * .35, cy + r * .3), fill=col, outline=INK, width=lw + 3)
        d.line((cx + r * .22, cy + r * .17, cx + r * .85, cy + r * .8), fill=INK, width=24)
    elif kind == "bot":
        d.line((cx, cy - r * .9, cx, cy - r * .55), fill=INK, width=lw); d.ellipse((cx - 13, cy - r * .98 - 8, cx + 13, cy - r * .98 + 18), fill=RED, outline=INK, width=4)
        d.rounded_rectangle((cx - r * .8, cy - r * .55, cx + r * .8, cy + r * .7), 30, fill=col, outline=INK, width=lw)
        d.ellipse((cx - r * .45, cy - r * .2, cx - r * .15, cy + r * .1), fill=INK); d.ellipse((cx + r * .15, cy - r * .2, cx + r * .45, cy + r * .1), fill=INK)
        d.arc((cx - r * .35, cy + r * .05, cx + r * .35, cy + r * .5), 20, 160, fill=INK, width=6)

def fit(text, fnt, size, maxw, mn=40):
    d = ImageDraw.Draw(Image.new("RGB", (4, 4)))
    while size > mn and d.textlength(text, font=fnt(size)) > maxw: size -= 2
    return size

def card_layer(i, a=99.0):
    """Card i as an RGBA image (with shadow). a = seconds since its entrance started (drives the line-rise reveal)."""
    month, key, h1, h2, ic, ck = CARDS[i]; col = COL[ck]
    im = Image.new("RGBA", (CW + 16, CH + 18), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((14, 16, CW + 14, CH + 16), 38, fill=INK + (255,))
    d.rounded_rectangle((0, 0, CW, CH), 38, fill=col + (255,), outline=INK + (255,), width=7)
    d.rounded_rectangle((30, 28, 160, 92), 20, fill=INK + (255,)); d.text((95, 61), month, font=BK(40), fill=WHITE, anchor="mm")
    d.text((CW - 34, 61), f"{i + 1:02d}/10", font=BK(42), fill=INK, anchor="rm")
    d.ellipse((40, 118, 250, 328), fill=WHITE + (255,), outline=INK + (255,), width=7)
    draw_icon(d, ic, 145, 223, 78, col)
    d.line((34, 352, CW - 34, 352), fill=INK, width=5)
    # key text + headline rise out of line masks (line-rise), words staggered 55 ms
    ks = fit(key, BK, 128, CW - 300)
    rise(im, [key], BK(ks), (280, 160), 150, a - .12, 0)
    f = XB(fit(max(h1, h2, key=len), XB, 52, CW - 70, 40))
    rise(im, h1.split(" "), f, (36, 372), 66, a - .18, 0)
    rise(im, h2.split(" "), f, (36, 440), 66, a - .30, 0)
    return im

def rise(im, words, font, xy, lh, a, _):
    """Draw words into a clip strip of height lh at xy; each word rises from below the strip's mask edge."""
    if a <= 0: return
    strip = Image.new("RGBA", (im.width - xy[0], lh), (0, 0, 0, 0)); sd = ImageDraw.Draw(strip); x = 0
    for j, w in enumerate(words):
        k = bez((a - j * .055) / .42)
        if k > 0: sd.text((x, (1 - k) * lh * 1.05 + lh * .02), w, font=font, fill=INK + (255,), anchor="la")
        x += sd.textlength(w + " ", font=font)
    im.alpha_composite(strip, (xy[0], xy[1]))

STATIC = [card_layer(i) for i in range(len(CARDS))]

def place(fr, layer, x, y, scale=1.0, rot=0.0, dim=0.0):
    im = layer
    if scale != 1.0: im = im.resize((int(im.width * scale), int(im.height * scale)), Image.BICUBIC)
    if dim > 0:
        sh = Image.new("RGBA", im.size, BG + (int(255 * dim),)); sh.putalpha(Image.eval(im.getchannel("A"), lambda v: int(v * dim)))
        im = Image.alpha_composite(im, sh)
    if abs(rot) > .05: im = im.rotate(rot, Image.BICUBIC, expand=True)
    cx, cy = x + layer.width * scale / 2 * 1, y + layer.height * scale / 2
    fr.img.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)), im)
    return (cx - im.width / 2, cy - im.height / 2, cx + im.width / 2, cy + im.height / 2)

def stack_pose(level):
    """Pose of a card `level` places behind the top card (0 = top, landed)."""
    s = 1 - .055 * level; w = CW * s
    return dict(x=CX0 + (CW - w) / 2, y=CY0 - 30 * level, scale=s, rot=(1.6 if level % 2 else -1.6) * min(level, 1) * (1 + .3 * level),
                dim=min(.55, .2 * level))

def lerp(a, b, k): return a + (b - a) * k
def draw_stack(fr, behind, kshift):
    """behind = list of card indices under the top card (nearest first); kshift = progress of the slide back."""
    for lvl in range(min(len(behind), 4), 0, -1):
        i = behind[lvl - 1]; p0, p1 = stack_pose(lvl - 1), stack_pose(lvl)
        p = {k: lerp(p0[k], p1[k], kshift) for k in p0}
        if lvl == 4: p["dim"] = lerp(p0["dim"], 1.0, kshift)
        place(fr, STATIC[i], p["x"], p["y"], p["scale"], p["rot"], p["dim"])

def header(fr, d, t, R):
    d.rounded_rectangle((80, 290, 620, 384), 26, fill=INK, outline=COL["yel"], width=5)
    d.ellipse((104, 322, 134, 352), fill=RED if int(t / .5) % 2 == 0 else (110, 30, 40))
    fr.text((152, 337), "AI ka 2026", BK(66), COL["yel"], anchor="lm")
    c1, c10 = R.line("c1"), R.line("c10")
    p = min(1, max(0, (t - c1.t0) / max(.1, c10.t1 - c1.t0)))
    secs = 30 - int(30 * p) if p < 1 else 0
    d.rounded_rectangle((760, 290, 1000, 384), 26, fill=WHITE, outline=INK, width=5)
    a = 2 * math.pi * (1 - p)
    d.ellipse((784, 309, 840, 365), fill=COL["yel"], outline=INK, width=4)
    if p > 0: d.pieslice((784, 309, 840, 365), -90, -90 + 360 * p, fill=INK)
    fr.text((975, 337), f"{secs}s", BK(56), INK, anchor="rm")

def hook_vis(fr, d, t, h0, deck=True):
    a = t - h0
    if deck:                                    # the closed deck of 10 cards waiting behind
        for k in range(4, 0, -1):
            pz = stack_pose(k); s = pz["scale"]
            x0, y0 = pz["x"], pz["y"]
            ck = list(COL)[k % len(COL)]
            d.rounded_rectangle((x0 + 12, y0 + 14, x0 + CW * s + 12, y0 + CH * s + 14), 38, fill=INK)
            d.rounded_rectangle((x0, y0, x0 + CW * s, y0 + CH * s), 38, fill=tuple(int(c * (1 - .12 * k)) for c in COL[ck]), outline=INK, width=6)
    d.rounded_rectangle((CX0 + 14, CY0 + 16, CX0 + CW + 14, CY0 + CH + 16), 38, fill=INK)
    d.rounded_rectangle((CX0, CY0, CX0 + CW, CY0 + CH), 38, fill=WHITE, outline=INK, width=7)
    lay = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    rise(lay, ["2026"], BK(250), (40, 20), 270, a + .3, 0)          # frame 0 already shows most of "2026"
    rise(lay, ["ka", "poora", "AI", "saal"], BK(84), (46, 290), 100, a + .2, 0)
    fr.img.paste(lay, (CX0, CY0), lay); fr.d = ImageDraw.Draw(fr.img); d = fr.d
    fr.box((CX0, CY0, CX0 + CW, CY0 + CH), "hook card")
    if a > .45:
        k = bez((a - .45) / .35); w = 520 * k
        d.rounded_rectangle((CX0 + 40, CY0 + 405, CX0 + 40 + w, CY0 + 490), 42, fill=RED, outline=INK, width=5)
        if k > .85: fr.text((CX0 + 70, CY0 + 447), "30 second mein!", BK(54), WHITE, anchor="lm")
    return d

def ask_card(fr, d, t, t0, R):
    a = t - t0; k = bez(a / ENTER)
    y = lerp(CY0 + 1000, CY0, k); rot = lerp(-9, 0, k)
    lay = Image.new("RGBA", (CW + 16, CH + 18), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle((14, 16, CW + 14, CH + 16), 38, fill=INK + (255,))
    ld.rounded_rectangle((0, 0, CW, CH), 38, fill=WHITE + (255,), outline=RED + (255,), width=8)
    icon(ld, "comment", 92, 92, 46, RED + (255,))
    ld.text((160, 92), "Comment karo", font=BK(64), fill=RED, anchor="lm")
    rise(lay, ["2027", "mein", "sabse"], BK(74), (40, 160), 88, a - .15, 0)
    rise(lay, ["bada", "kaun", "hoga?"], BK(74), (40, 248), 88, a - .27, 0)
    sa = t - R.T("send")
    if sa > 0:                                   # send chip, blinking
        blink = int(sa / .45) % 2 == 0; bg, fg = (COL["yel"], INK) if blink else (INK, COL["yel"])
        kk = bez(sa / .35)
        ld.rounded_rectangle((30, 366, 30 + 740 * kk, 496), 40, fill=bg + (255,), outline=INK + (255,), width=5)
        if kk > .9:
            icon(ld, "send", 96, 431, 34, fg + (255,))
            ld.text((156, 398), "Bhejo us dost ko", font=XB(48), fill=fg, anchor="lm")
            ld.text((156, 462), "jisne news miss ki", font=XB(48), fill=fg, anchor="lm")
    wob = math.sin(t * 7) * 10                   # arrow toward the comment button, left of the rail
    ld.line((690, 70 + wob, 690, 130 + wob), fill=RED, width=12)
    ld.polygon([(668, 125 + wob), (712, 125 + wob), (690, 158 + wob)], fill=RED)
    bb = place(fr, lay, CX0, y, 1.0, rot)
    fr.d = ImageDraw.Draw(fr.img)
    if k > .98: fr.box((CX0, CY0, CX0 + CW, CY0 + CH), "ask card (Comment karo / Bhejo...)")

def scene(fr, t, R):
    fr.img = BASE.copy(); fr.d = d = ImageDraw.Draw(fr.img)
    header(fr, d, t, R)
    L = R.active(t); tag = L.tag if L else "hook"
    if tag == "hook":
        hook_vis(fr, d, t, 0.0)
        return
    if tag[0] == "c" and tag[1:].isdigit():
        i = int(tag[1:]) - 1; a = t - L.t0; k = bez(a / ENTER)
        draw_stack(fr, list(range(i - 1, -1, -1)), k)
        if i == 0 and k < 1:                     # the hook card slides back as the first headline lands
            pass
        lay = card_layer(i, a) if a < 1.2 else STATIC[i]
        y = lerp(CY0 + 1000, CY0, k); rot = lerp(-9 if i % 2 else 9, 0, k); x = lerp(CX0 + (120 if i % 2 else -120), CX0, k)
        place(fr, lay, x, y, 1.0, rot)
        fr.d = ImageDraw.Draw(fr.img)
        if k > .98:
            fr.box((CX0, CY0, CX0 + CW + 14, CY0 + CH + 16), f"card {i + 1}: {CARDS[i][2]} {CARDS[i][3]}")
            fr.box((CX0, CY0 - 30 * 3, CX0 + CW, CY0), "stack pile")
        return
    # ask + send + loop: the ask card lands on top of the full stack and stays to the end
    t0 = R.T("cta"); a = t - t0
    draw_stack(fr, list(range(9, -1, -1)), bez(a / ENTER))
    ask_card(fr, d, t, t0, R)

R = Reel("Trending_AIKa2026_CardStack_HN", "swiss", LINES, tone="bright", seed=1230, tail=.4)
R.nat_speed = float(os.environ.get("KITZZ_NAT_SPEED", "1.0"))
R.cap_style = dict(fg=WHITE, hi=COL["yel"], bg=(14, 12, 22, 225), font="xb", who_fg=COL["yel"],
                   fontfile=ID + "InterDisplay-ExtraBold.otf", size=50, lh=62, maxchars=24)

def setup(R):
    s = R.dur * .40
    R.nudge = dict(text="Save karo: 2026 ki AI list", icon="save", at=s, dur=1.6, bg=COL["yel"], fg=INK,
                   fontfile=ID + "InterDisplay-ExtraBold.otf")
    R.cta = None
    return s

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    R.build_audio(f"{out}/cache"); s = setup(R)
    print("duration", round(R.dur, 2), "nudge at", round(s, 2), f"({s / R.dur:.0%})",
          "cards", round(R.line("c10").t1 - R.T("c1"), 2), "ask from end", round(R.dur - R.T("cta"), 2))
    if os.environ.get("AUDIO_ONLY"): sys.exit()
    st = [0.0, 0.3, 0.7, 1.4] + [R.T(L.tag) + .35 for L in LINES] + [R.T(L.tag) + 1.0 for L in LINES] + [s + .5, R.dur - .3]
    print(R.render(scene, out, stills=sorted(set(round(x, 2) for x in st))))
    print("violations", R.violations[:20])
