"""Trending Today · Kaam Ki Khabar (Reel B) · Mon 7 Dec 2026 · "Free ChatGPT लिया था? अब ₹399 हर महीने!" — Group Chat (Hindi).
ChatGPT Go free-for-12-months offer in India (claims from 4 Nov 2025) is reaching its end for early claimers:
- ₹399/month after the free year (₹4,788/yr), auto-renews if renewal is on; card/UPI was needed to activate
  (Business Today 1 Dec 2026; Gizbot; EdTechReview)
- to avoid a charge, cancel before the first billing date after the promo, through where you subscribed
  (web / Google Play / Apple) (OpenAI help 12501659; EdTechReview: at least 24 h before)
- after it ends the account returns to the Free plan (EdTechReview)
Generic unbranded chat and a drawn generic "AI chat" bubble: no OpenAI logo, no app UI clone; product name as plain text only.
Usage: python3 episodes/trending_20261207_b_chatgpt_399.py OUT_DIR
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_B", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_B", "1.3"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"; FSB = "/home/claude/gfonts/ofl/hind/Hind-SemiBold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def HS(s): return ImageFont.truetype(FSB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "फ़्री चैट जी पी टी लिया था? अब, हर महीने, तीन सौ निन्यानवे रुपये!", "Free ChatGPT लिया था? अब ₹399 हर महीने!",
         lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "चैट जी पी टी गो, एक साल फ़्री मिला था। वो साल, अब ख़त्म हो रहा है।",
         "ChatGPT Go: 1 साल फ़्री था… अब ख़त्म हो रहा है", lang="hi", tag="what", sfx="pop"),
    Line(V, "लेते समय, कार्ड या यू पी आई लगाया था। तो रिन्यू होते ही, पैसे अपने आप कटेंगे।",
         "कार्ड / UPI लगा है = पैसे अपने आप कटेंगे", lang="hi", tag="how", sfx="tick"),
    Line(V, "तीन सौ निन्यानवे महीना। यानी साल के, चार हज़ार सात सौ अठासी।", "₹399 × 12 = ₹4,788 साल का!",
         lang="hi", tag="year", sfx="hit"),
    Line(V, "नहीं चाहिए? बस तीन काम। सेव कर लो।", "नहीं चाहिए? 3 काम, सेव कर लो", lang="hi", tag="save", sfx="pop"),
    Line(V, "एक। सेटिंग्स में, अपनी रिन्यूअल तारीख़ देखो।", "1. Settings में रिन्यूअल तारीख़ देखो", lang="hi", tag="t1", sfx="pop"),
    Line(V, "दो। तारीख़ से, एक दिन पहले, कैंसल करो। जहाँ से लिया था, वहीं से।",
         "2. 1 दिन पहले कैंसल: जहाँ से लिया, वहीं से", lang="hi", tag="t2", sfx="tick"),
    Line(V, "तीन। घबराओ मत। फ़्री वाला चैट जी पी टी, चलता रहेगा।", "3. फ़्री वाला ChatGPT चलता रहेगा", lang="hi", tag="t3", sfx="pop"),
    Line(V, "उस दोस्त को भेजो, जिसने फ़्री चैट जी पी टी लिया, और भूल गया।", "उस दोस्त को भेजो जो free लेकर भूल गया!",
         lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "वरना, हर महीने, तीन सौ निन्यानवे!", "वरना… हर महीने ₹399!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES:
    _L.speed = SP
    if _L.gap == .35: _L.gap = .25

# generic family-chat look: mint wallpaper, teal header (not any real messenger's colours; differs from 3 Dec lavender)
BG, PAPER, INK = (222, 242, 236), (253, 255, 254), (22, 34, 40)
TEAL, RED, GREEN, GOLD, GREY, BLUE = (20, 120, 130), (215, 45, 45), (32, 140, 90), (245, 180, 40), (150, 160, 166), (40, 95, 190)
ME, THEM = (210, 240, 236), (255, 255, 255)
TIPS = [("1", "Settings: रिन्यूअल तारीख़"), ("2", "1 दिन पहले कैंसल"), ("3", "फ़्री वाला चलता रहेगा")]

CHAT = [
    ("hook", "पिंकी", "₹399 का मैसेज आया!? 😳", False),
    ("what", "बंटी", "ChatGPT Go का फ़्री साल ख़त्म", True),
    ("how", "पापा", "मैंने तो UPI लगाया था!", False),
    ("year", "मम्मी", "₹4,788 साल का?!", False),
    ("t1", "पिंकी", "मेरी तारीख़ तो अगले हफ़्ते है", False),
    ("t2", "बंटी", "Play Store से लिया था, वहीं से", True),
    ("t3", "पापा", "चलो, फ़्री वाला ही ठीक", False),
]

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for y in range(0, H, 50):
        for x in range((y // 50) % 2 * 25, W, 50): d.ellipse((x, y, x + 6, y + 6), fill=(205, 230, 222))
    return im
BASE = base()

def bubble(fr, y, who, text, mine, k):
    text = text.replace(" 😳", "")
    f = HS(48); fw = HB(28)
    tw = fr.d.textlength(text, font=f); w = min(820, tw + 60); h = 100
    x = 900 - w if mine else 80
    dy = (1 - eback(min(1, max(0, k)))) * 40
    fr.d.rounded_rectangle((x, y + dy, x + w, y + h + dy), 26, fill=ME if mine else THEM, outline=(190, 210, 205), width=2)
    fr.text((x + 30, y + 4 + dy), who, fw, TEAL if mine else RED)
    fr.text((x + 30, y + 32 + dy), text, f, INK)

def tickm(d, cx, cy, s, col, w=12):
    d.line([(cx - s, cy), (cx - s * .3, cy + s * .7), (cx + s, cy - s * .8)], fill=col, width=w, joint="curve")

def ai_bubble(d, cx, cy, r, col=TEAL):
    """generic 'AI chat' icon: rounded bubble + 4-point sparkle (not any company's logo)"""
    d.rounded_rectangle((cx - r + 8, cy - r * .8 + 10, cx + r + 8, cy + r * .7 + 10), r * .35, fill=(190, 214, 206))
    d.rounded_rectangle((cx - r, cy - r * .8, cx + r, cy + r * .7), r * .35, fill=col, outline=INK, width=6)
    d.polygon([(cx - r * .55, cy + r * .65), (cx - r * .8, cy + r * 1.1), (cx - r * .15, cy + r * .65)], fill=col, outline=INK)
    s = r * .45
    d.polygon([(cx, cy - s - 10), (cx + s * .25, cy - s * .25 - 10), (cx + s, cy - 10), (cx + s * .25, cy + s * .25 - 10),
               (cx, cy + s - 10), (cx - s * .25, cy + s * .25 - 10), (cx - s, cy - 10), (cx - s * .25, cy - s * .25 - 10)], fill=(255, 236, 150), outline=INK)

def card(d, x, y, s=1.0):
    """generic bank card"""
    w, h = 260 * s, 165 * s
    d.rounded_rectangle((x + 8, y + 10, x + w + 8, y + h + 10), 18, fill=(190, 214, 206))
    d.rounded_rectangle((x, y, x + w, y + h), 18, fill=BLUE, outline=INK, width=5)
    d.rectangle((x, y + 32 * s, x + w, y + 60 * s), fill=INK)
    d.rounded_rectangle((x + 24 * s, y + 80 * s, x + 74 * s, y + 118 * s), 6, fill=GOLD, outline=INK, width=3)

def toggle(d, x, y, on_k):
    """auto-renew switch; on_k 1 = ON (green), 0 = OFF (grey)"""
    col = tuple(int(GREY[i] + (GREEN[i] - GREY[i]) * on_k) for i in range(3))
    d.rounded_rectangle((x, y, x + 170, y + 86), 43, fill=col, outline=INK, width=5)
    cx = x + 43 + 84 * on_k
    d.ellipse((cx - 34, y + 9, cx + 34, y + 77), fill=(255, 255, 255), outline=INK, width=4)

def date_tile(fr, t, h0, cx, cy, size=230, top="रिन्यू", big="?"):
    d = fr.d; k = eback(min(1, max(0, (t - h0) / .25)))
    if k <= .1: return
    s = size * k
    d.rounded_rectangle((cx - s / 2 + 8, cy - s / 2 + 10, cx + s / 2 + 8, cy + s / 2 + 10), 26, fill=(190, 214, 206))
    d.rounded_rectangle((cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2), 26, fill=(255, 255, 255), outline=RED, width=7)
    d.rectangle((cx - s / 2 + 5, cy - s / 2 + 5, cx + s / 2 - 5, cy - s / 2 + s * .27), fill=RED)
    for i in (-1, 1): d.rounded_rectangle((cx + i * s * .25 - 8, cy - s / 2 - 18, cx + i * s * .25 + 8, cy - s / 2 + 18), 6, fill=INK)
    if k > .9:
        fr.text((cx, cy - s / 2 + s * .14), top, HB(38), (255, 255, 255), anchor="mm")
        fr.text((cx, cy + s * .14), big, BK(110), INK, anchor="mm")

def chip(fr, x, y, txt, f, fg, bg, ol):
    w = fr.d.textlength(txt, font=f) + 44
    fr.d.rounded_rectangle((x, y, x + w, y + f.size + 34), 20, fill=bg, outline=ol, width=4)
    fr.text((x + 22, y + 6), txt, f, fg); return w

def hero(fr, t, R, tag, t0):
    d = fr.d
    x0, y0, x1, y1 = 80, 370, 900, 700
    d.rounded_rectangle((x0 + 6, y0 + 8, x1 + 6, y1 + 8), 34, fill=(190, 214, 206))
    d.rounded_rectangle((x0, y0, x1, y1), 34, fill=PAPER, outline=INK, width=4)
    if tag in ("hook", "loop"):
        h0 = t0 if tag == "loop" else 0.0
        fx.slam_word(fr, t, h0 + .02, "Free ख़त्म?", (x0 + 40, y0 + 24), size=84, col=INK, font=HB)
        fx.count_up(fr, t, h0 + .1, 399, (x0 + 40, y0 + 120), size=170, col=RED, dur=.4, fmt="₹{}", font=BK)
        if t > h0 + .5: fr.text((x0 + 470, y0 + 175), "/महीना", HB(64), INK)
        if t > h0 + .2: ai_bubble(d, x1 - 130, y0 + 90, 70 * eback(min(1, (t - h0 - .2) / .3)))
    elif tag == "what":
        ai_bubble(d, x0 + 150, y0 + 150, 90)
        fr.text((x0 + 300, y0 + 26), "ChatGPT Go", BK(64), INK)
        if t > t0 + .3: chip(fr, x0 + 300, y0 + 120, "1 साल फ़्री (नवंबर से)", HB(48), GREEN, (225, 245, 232), GREEN)
        if t > t0 + 1.6:
            fx.verdict_pill(fr, t, t0 + 1.6, "अब ख़त्म!", (x0 + 300, y0 + 210), size=64, bg=RED, font=HB)
    elif tag == "how":
        card(d, x0 + 50, y0 + 40, 1.0)
        if t > t0 + .3: chip(fr, x0 + 50, y0 + 230, "UPI", BK(46), TEAL, (225, 242, 238), TEAL)
        if t > t0 + .8:
            fr.text((x0 + 380, y0 + 40), "Auto-renew", BK(52), INK)
            toggle(d, x0 + 380, y0 + 120, 1.0)
            fr.text((x0 + 570, y0 + 132), "ON", BK(54), GREEN)
        if t > t0 + 1.6:
            fx.verdict_pill(fr, t, t0 + 1.6, "पैसे अपने आप कटेंगे", (x0 + 330, y0 + 225), size=52, bg=RED, font=HB)
    elif tag == "year":
        fr.text((x0 + 40, y0 + 24), "₹399 × 12 महीने =", HB(64), INK)
        fx.count_up(fr, t, t0 + .3, 4788, (x0 + 40, y0 + 130), size=140, col=RED, dur=.6, fmt="₹{:,}", font=BK)
        if t > t0 + 1.0: fr.text((x0 + 590, y0 + 175), "साल का!", HB(64), INK)
    elif tag == "save":
        fr.text((x0 + 40, y0 + 20), "नहीं चाहिए?", HB(64), INK)
        fx.verdict_pill(fr, t, t0 + .2, "बस 3 काम", (x0 + 40, y0 + 130), size=90, bg=RED, fg=(255, 255, 255), font=HB)
        toggle(d, x1 - 260, y0 + 160, 1 - eout((t - t0 - .6) / .5))
    elif tag in ("t1", "t2", "t3", "cta"):
        i = {"t1": 0, "t2": 1, "t3": 2, "cta": 2}[tag]
        fr.text((x0 + 40, y0 + 14), "₹399 से बचना है?", HB(54), INK)
        d.rounded_rectangle((x1 - 150, y0 + 20, x1 - 30, y0 + 84), 20, fill=INK)
        fr.text((x1 - 90, y0 + 52), f"{i + 1}/3", BK(42), (255, 210, 60), anchor="mm")
        for j in range(i + 1):
            n, txt = TIPS[j]; y = y0 + 100 + j * 76; on = j == i and tag != "cta"
            k = eback(min(1, (t - t0) / .35)) if on else 1
            d.rounded_rectangle((x0 + 30, y, x0 + 30 + 760 * k, y + 66), 20, fill=(255, 236, 150) if on else (255, 255, 255), outline=INK, width=4)
            if k > .8:
                d.ellipse((x0 + 42, y + 8, x0 + 92, y + 58), fill=RED); fr.text((x0 + 67, y + 33), n, BK(34), (255, 255, 255), anchor="mm")
                fr.text((x0 + 112, y + 6), txt, HB(48), INK)

def save_chip(fr, t, t0):
    blink = int((t - t0) / .45) % 2 == 0
    bg, fg = ((255, 210, 60), INK) if blink else (INK, (255, 210, 60))
    f = HB(48); txt = "सेव: ₹399/महीना · 1 दिन पहले कैंसल"
    w = fr.d.textlength(txt, font=f) + 120
    fr.d.rounded_rectangle((90, 390, 90 + w, 490), 50, fill=bg, outline=fg, width=4)
    icon(fr.d, "save", 140, 440, 26, fg)
    fr.text((180, 404), txt, f, fg)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    d.rounded_rectangle((80, 280, 900, 352), 22, fill=TEAL)
    d.ellipse((96, 290, 148, 342), fill=(255, 255, 255)); fr.text((122, 316), "गु", HB(34), TEAL, anchor="mm")
    fr.text((166, 284), "गुप्ता परिवार", HB(44), (255, 255, 255))
    d.rounded_rectangle((640, 294, 886, 338), 20, fill=GOLD); fr.text((763, 316), "काम की खबर", HB(32), INK, anchor="mm")
    if tag == "cta":
        save_chip(fr, t, t0); return
    hero(fr, t, R, tag, t0)
    if tag in ("save", "loop"): return
    shown = []
    for i, (tg, who, txt, mine) in enumerate(CHAT):
        try: tt = R.T(tg)
        except KeyError: continue
        delay = .9 if tg == "hook" else (1.2 if tg in ("t1", "t2", "t3") else .5)
        if t >= tt + delay: shown.append((tt + delay, who, txt, mine))
    y = 716
    for ts, who, txt, mine in shown[-3:]:
        bubble(fr, y, who, txt, mine, (t - ts) / .3); y += 110

R = Reel("Trending_20261207_B", "swiss", LINES, tone="warm", seed=1207, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 60), bg=(20, 34, 40, 220), font="xb", who_fg=(255, 210, 60),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("save") - .1
    R.nudge = dict(text="सेव कर लो: ₹399 से बचने के 3 काम", icon="save", at=s, dur=4.5, bg=(255, 210, 60), fg=(20, 20, 20), fontfile=FB)
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="उस दोस्त को भेजो", body="जिसने free ChatGPT\nलिया और भूल गया",
                 acc=(215, 45, 45), fontfile=FB)
    return s

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    R.build_audio(f"{out}/cache"); s = setup(R)
    print("duration", round(R.dur, 2), "save at", round(s, 2), f"({s / R.dur:.0%})")
    if os.environ.get("AUDIO_ONLY"): sys.exit()
    st = [0.3, 0.8, 1.4] + [R.T(L.tag) + .9 for L in LINES] + [R.T(L.tag) + 2.4 for L in LINES] + [R.dur - .5]
    print(R.render(scene, out, stills=sorted(set(round(x, 2) for x in st))))
    print("violations", R.violations[:20])
