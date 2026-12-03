"""Trending Today · Kaam Ki Khabar (Reel B) · Thu 3 Dec 2026 · "1 जनवरी से: SIM नहीं, तो WhatsApp बंद?" — Group Chat (Hindi).
DoT SIM-binding directions for app-based messaging services (WhatsApp, Telegram, Signal, Snapchat, Arattai, ShareChat, Josh, JioChat):
compliance deadline 31 Dec 2026, operational from 1 Jan 2027 (Digit 22 Oct 2026; ThePrint 2 Dec 2026).
- the app works only while the registered, active SIM is in the device; stops if the SIM is removed, replaced or deactivated
- SIM re-verified at least once every 24 hours (ThePrint 2 Dec 2026)
- WhatsApp proposed limiting it to 3-4% "high-risk" users; the inter-departmental committee rejected it (ThePrint 2 Dec 2026)
- web/linked-device users may be asked to reconnect (the old fixed 6-hour logout was replaced by risk-based logouts, Feb 2026)
Generic unbranded chat (no WhatsApp UI, colours or logo); app names as plain text only.
Usage: python3 episodes/trending_20261203_b_sim_whatsapp.py OUT_DIR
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
    Line(V, "एक जनवरी से, फ़ोन में सिम नहीं, तो व्हाट्सऐप बंद!", "1 जनवरी से: SIM नहीं, तो WhatsApp बंद!", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "सरकार का नया, सिम बाइंडिंग नियम। टेलीग्राम, सिग्नल पर भी।",
         "नया नियम: SIM Binding (Telegram, Signal भी)", lang="hi", tag="what", sfx="pop"),
    Line(V, "जिस नंबर का अकाउंट है, वही सिम, उसी फ़ोन में, चालू चाहिए।",
         "जिस नंबर का अकाउंट, वही SIM उसी फ़ोन में चालू", lang="hi", tag="how", sfx="tick"),
    Line(V, "और हर चौबीस घंटे में, सिम की जाँच होगी।", "हर 24 घंटे में SIM की जाँच", lang="hi", tag="h24", sfx="hit"),
    Line(V, "व्हाट्सऐप बोला, सिर्फ़ तीन चार परसेंट पर लागू करो। पैनल ने, मना कर दिया।",
         "WhatsApp: सिर्फ़ 3-4% पर? पैनल: ना!", lang="hi", tag="panel", sfx="whoosh"),
    Line(V, "किसे दिक्कत होगी? तीन तरह के लोग। सेव कर लो।", "किसे दिक्कत? 3 तरह के लोग, सेव कर लो", lang="hi", tag="save", sfx="pop"),
    Line(V, "एक। जिनका व्हाट्सऐप वाला सिम, दूसरे फ़ोन में है।", "1. WhatsApp वाला SIM दूसरे फ़ोन में", lang="hi", tag="t1", sfx="pop"),
    Line(V, "दो। टैबलेट या लैपटॉप पर चलाने वाले। दोबारा लॉगिन करना पड़ सकता है।",
         "2. टैबलेट / लैपटॉप: दोबारा लॉगिन", lang="hi", tag="t2", sfx="tick"),
    Line(V, "तीन। पुराना नंबर, जो रिचार्ज नहीं होता। सिम बंद, तो ऐप भी बंद।", "3. बंद पड़ा नंबर: SIM बंद = ऐप बंद", lang="hi", tag="t3", sfx="pop"),
    Line(V, "पापा को भेजो, जिनका व्हाट्सऐप, पुराने नंबर पर चलता है।", "पापा को भेजो: WhatsApp पुराने नंबर पर?", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि एक जनवरी से, सिम नहीं, तो व्हाट्सऐप बंद।", "क्योंकि 1 जनवरी से… SIM नहीं, तो WhatsApp बंद", lang="hi", tag="loop", gap=.05),
]
for _L in LINES:
    _L.speed = SP
    if _L.gap == .35: _L.gap = .25

# generic family-chat look (lavender wallpaper, indigo header: deliberately not any real messenger's colours)
BG, PAPER, INK = (232, 228, 244), (253, 252, 255), (28, 30, 48)
IND, RED, GREEN, GOLD, GREY, BLUE = (70, 60, 160), (215, 45, 45), (32, 140, 90), (240, 175, 40), (150, 150, 166), (40, 95, 190)
ME, THEM = (226, 222, 255), (255, 255, 255)
TIPS = [("1", "SIM दूसरे फ़ोन में"), ("2", "टैबलेट / लैपटॉप वाले"), ("3", "बंद पड़ा पुराना नंबर")]

CHAT = [
    ("hook", "पापा", "मेरा WhatsApp तो पुराने नंबर पर है", False),
    ("what", "बंटी", "पापा, 1 जनवरी से नया नियम है", True),
    ("how", "मम्मी", "मेरा SIM तो दूसरे फ़ोन में है!", False),
    ("h24", "बंटी", "हर 24 घंटे में चेक होगा मम्मी", True),
    ("panel", "चाचा", "WhatsApp तो मना कर रहा था ना?", False),
    ("panel", "बंटी", "पैनल ने ना बोल दिया चाचा", True),
    ("t1", "मम्मी", "यानी मैं!", False),
    ("t2", "दीदी", "मैं तो लैपटॉप पर चलाती हूँ", False),
    ("t3", "पापा", "आज ही रिचार्ज करता हूँ", False),
]

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for y in range(0, H, 50):
        for x in range((y // 50) % 2 * 25, W, 50): d.ellipse((x, y, x + 6, y + 6), fill=(218, 212, 236))
    return im
BASE = base()

def bubble(fr, y, who, text, mine, k):
    f = HS(48); fw = HB(28)
    tw = fr.d.textlength(text, font=f); w = min(820, tw + 60); h = 100
    x = 900 - w if mine else 80
    dy = (1 - eback(min(1, max(0, k)))) * 40
    fr.d.rounded_rectangle((x, y + dy, x + w, y + h + dy), 26, fill=ME if mine else THEM, outline=(200, 198, 220), width=2)
    fr.text((x + 30, y + 4 + dy), who, fw, IND if mine else GREEN)
    fr.text((x + 30, y + 32 + dy), text, f, INK)

def cross(d, cx, cy, s, col, w=12):
    d.line((cx - s, cy - s, cx + s, cy + s), fill=col, width=w); d.line((cx - s, cy + s, cx + s, cy - s), fill=col, width=w)

def tickm(d, cx, cy, s, col, w=12):
    d.line([(cx - s, cy), (cx - s * .3, cy + s * .7), (cx + s, cy - s * .8)], fill=col, width=w, joint="curve")

def sim(d, x, y, s=1.0, col=GOLD):
    """generic SIM card: clipped corner + contact chip"""
    w, h = 150 * s, 200 * s
    pts = [(x, y), (x + w - 45 * s, y), (x + w, y + 45 * s), (x + w, y + h), (x, y + h)]
    d.polygon([(a + 7, b + 9) for a, b in pts], fill=(200, 196, 214))
    d.polygon(pts, fill=col, outline=INK, width=5)
    cx0, cy0 = x + 30 * s, y + 70 * s
    d.rounded_rectangle((cx0, cy0, cx0 + 90 * s, cy0 + 100 * s), 12, fill=(230, 200, 110), outline=INK, width=4)
    d.line((cx0, cy0 + 50 * s, cx0 + 90 * s, cy0 + 50 * s), fill=INK, width=3)
    d.line((cx0 + 45 * s, cy0, cx0 + 45 * s, cy0 + 100 * s), fill=INK, width=3)

def phone(d, x, y, w=170, h=300, screen=(255, 255, 255)):
    d.rounded_rectangle((x + 8, y + 10, x + w + 8, y + h + 10), 30, fill=(200, 196, 214))
    d.rounded_rectangle((x, y, x + w, y + h), 30, fill=screen, outline=INK, width=6)
    d.rounded_rectangle((x + w / 2 - 28, y + 14, x + w / 2 + 28, y + 24), 5, fill=INK)

def msg_icon(d, cx, cy, r, col=GREEN):
    """generic speech bubble (not any app's logo)"""
    d.rounded_rectangle((cx - r, cy - r * .75, cx + r, cy + r * .55), r * .4, fill=col, outline=INK, width=5)
    d.polygon([(cx - r * .5, cy + r * .5), (cx - r * .75, cy + r * .95), (cx - r * .1, cy + r * .5)], fill=col, outline=INK)
    for i in (-1, 0, 1): d.ellipse((cx + i * r * .45 - 9, cy - 9 - r * .1, cx + i * r * .45 + 9, cy + 9 - r * .1), fill=(255, 255, 255))

def date_tile(fr, t, h0, cx, cy, size=230):
    d = fr.d; k = eback(min(1, max(0, (t - h0) / .25)))
    if k <= .1: return
    s = size * k
    d.rounded_rectangle((cx - s / 2 + 8, cy - s / 2 + 10, cx + s / 2 + 8, cy + s / 2 + 10), 26, fill=(200, 196, 214))
    d.rounded_rectangle((cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2), 26, fill=(255, 255, 255), outline=RED, width=7)
    d.rectangle((cx - s / 2 + 5, cy - s / 2 + 5, cx + s / 2 - 5, cy - s / 2 + s * .27), fill=RED)
    for i in (-1, 1): d.rounded_rectangle((cx + i * s * .25 - 8, cy - s / 2 - 18, cx + i * s * .25 + 8, cy - s / 2 + 18), 6, fill=INK)
    if k > .9:
        fr.text((cx, cy - s / 2 + s * .14), "जनवरी", HB(40), (255, 255, 255), anchor="mm")
        fr.text((cx, cy + s * .14), "1", BK(130), INK, anchor="mm")

def chip(fr, x, y, txt, f, fg, bg, ol):
    w = fr.d.textlength(txt, font=f) + 44
    fr.d.rounded_rectangle((x, y, x + w, y + f.size + 34), 20, fill=bg, outline=ol, width=4)
    fr.text((x + 22, y + 6), txt, f, fg); return w

def hero(fr, t, R, tag, t0):
    d = fr.d
    x0, y0, x1, y1 = 80, 370, 900, 700
    d.rounded_rectangle((x0 + 6, y0 + 8, x1 + 6, y1 + 8), 34, fill=(200, 196, 214))
    d.rounded_rectangle((x0, y0, x1, y1), 34, fill=PAPER, outline=INK, width=4)
    if tag in ("hook", "loop"):
        h0 = t0 if tag == "loop" else 0.0
        date_tile(fr, t, h0 + .02, x0 + 160, y0 + 175, 230)
        fx.slam_word(fr, t, h0 + .1, "SIM नहीं?", (x0 + 320, y0 + 40), size=92, col=INK, font=HB)
        fx.verdict_pill(fr, t, h0 + .45, "WhatsApp बंद!", (x0 + 320, y0 + 190), size=66, bg=RED, font=HB)
    elif tag == "what":
        fr.text((x0 + 40, y0 + 20), "नया नियम: SIM Binding", HB(60), IND)
        apps = ["WhatsApp", "Telegram", "Signal", "+5 और"]
        for i, a in enumerate(apps):
            if t < t0 + .4 + i * .35: continue
            x = x0 + 40 + (i % 2) * 380; y = y0 + 120 + (i // 2) * 100
            chip(fr, x, y, a, BK(46) if i < 3 else HB(46), INK, (238, 236, 250), IND)
    elif tag == "how":
        phone(d, x0 + 60, y0 + 20)
        k = eout((t - t0 - .3) / .6)
        sim(d, x0 + 330 - 120 * k, y0 + 60, .8)
        if t > t0 + 1.0:
            d.line((x0 + 300, y0 + 170, x0 + 250, y0 + 170), fill=INK, width=7)
        if t > t0 + 1.4:
            fr.text((x0 + 420, y0 + 40), "वही नंबर", HB(58), INK)
            fr.text((x0 + 420, y0 + 120), "उसी फ़ोन में", HB(58), INK)
            chip(fr, x0 + 420, y0 + 210, "चालू SIM", HB(52), GREEN, (225, 245, 232), GREEN)
    elif tag == "h24":
        cx, cy, r = x0 + 200, y0 + 165, 125
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255), outline=INK, width=7)
        a = -math.pi / 2 + (t - t0) * 6
        d.line((cx, cy, cx + r * .75 * math.cos(a), cy + r * .75 * math.sin(a)), fill=RED, width=9)
        d.line((cx, cy, cx, cy - r * .5), fill=INK, width=9)
        fx.count_up(fr, t, t0 + .2, 24, (x0 + 380, y0 + 30), size=170, col=RED, dur=.4, font=BK)
        if t > t0 + .5: fr.text((x0 + 600, y0 + 100), "घंटे", HB(70), INK)
        if t > t0 + 1.0: chip(fr, x0 + 380, y0 + 220, "SIM की जाँच", HB(52), IND, (238, 236, 250), IND)
    elif tag == "panel":
        fr.text((x0 + 40, y0 + 20), "WhatsApp की माँग:", HB(56), INK)
        fx.count_up(fr, t, t0 + .3, 4, (x0 + 40, y0 + 95), size=120, col=BLUE, dur=.3, fmt="3-{}%", font=BK)
        if t > t0 + .7: fr.text((x0 + 430, y0 + 125), "लोगों पर ही", HB(56), INK)
        if t > t0 + 2.6:
            cross(d, x0 + 80, y0 + 275, 26, RED, w=13)
            fr.text((x0 + 130, y0 + 235), "सरकारी पैनल: मना!", HB(58), RED)
    elif tag == "save":
        fr.text((x0 + 40, y0 + 20), "किसे दिक्कत होगी?", HB(60), INK)
        fx.verdict_pill(fr, t, t0 + .2, "3 तरह के लोग", (x0 + 40, y0 + 120), size=84, bg=RED, fg=(255, 255, 255), font=HB)
    elif tag in ("t1", "t2", "t3", "cta"):
        i = {"t1": 0, "t2": 1, "t3": 2, "cta": 2}[tag]
        fr.text((x0 + 40, y0 + 14), "किसे दिक्कत?", HB(54), INK)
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
    f = HB(50); txt = "सेव करो: 1 जनवरी · SIM फ़ोन में"
    w = fr.d.textlength(txt, font=f) + 120
    fr.d.rounded_rectangle((90, 390, 90 + w, 490), 50, fill=bg, outline=fg, width=4)
    icon(fr.d, "save", 140, 440, 26, fg)
    fr.text((180, 404), txt, f, fg)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    d.rounded_rectangle((80, 280, 900, 352), 22, fill=IND)
    d.ellipse((96, 290, 148, 342), fill=(255, 255, 255)); fr.text((122, 316), "श", HB(34), IND, anchor="mm")
    fr.text((166, 284), "शर्मा परिवार", HB(44), (255, 255, 255))
    d.rounded_rectangle((640, 294, 886, 338), 20, fill=GOLD); fr.text((763, 316), "काम की खबर", HB(32), INK, anchor="mm")
    if tag == "cta":
        save_chip(fr, t, t0); return
    hero(fr, t, R, tag, t0)
    if tag in ("save", "loop"): return
    shown = []
    for i, (tg, who, txt, mine) in enumerate(CHAT):
        try: tt = R.T(tg)
        except KeyError: continue
        same = [c for c in CHAT if c[0] == tg]; j = same.index((tg, who, txt, mine))
        delay = (.3 if j == 0 else 2.6)
        if tg == "hook": delay = 1.0
        if tg in ("t1", "t2", "t3"): delay = 1.2
        if t >= tt + delay: shown.append((tt + delay, who, txt, mine))
    y = 716
    for ts, who, txt, mine in shown[-3:]:
        bubble(fr, y, who, txt, mine, (t - ts) / .3); y += 110

R = Reel("Trending_20261203_B", "story", LINES, tone="warm", seed=1203, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 60), bg=(24, 22, 44, 220), font="xb", who_fg=(255, 210, 60),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("save") - .1
    R.nudge = dict(text="सेव करो: किसे दिक्कत? 3 लोग", icon="save", at=s, dur=4.5, bg=(255, 210, 60), fg=(20, 20, 20), fontfile=FB)
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="पापा को भेजो", body="जिनका WhatsApp\nपुराने नंबर पर है",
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
