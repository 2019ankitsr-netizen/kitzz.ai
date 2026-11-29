"""Trending Today · Kaam Ki Khabar · Sun 29 Nov 2026 · "25-26-27 दिसंबर: लगातार 3 दिन बैंक बंद!" — Group Chat style (Hindi).
December 2026 bank holidays (BankBazaar Dec 2026 table; Bajaj Finserv Dec 2026 list, Oct 2026):
25 Dec = Friday, Christmas (BankBazaar: "National except Chattisgarh"); 26 Dec = 4th Saturday; 27 Dec = Sunday -> 3 days in a row.
12 Dec = 2nd Saturday + 13 Dec Sunday. Sundays 6/13/20/27 -> nationwide at least 7 closed days (most states).
State extras: Goa 3 Dec (St Francis Xavier) + 19 Dec (Liberation Day); Meghalaya/Mizoram 24 Dec; Sikkim 30 Dec; Manipur/Mizoram 31 Dec.
UPI / ATM / net banking keep working on bank holidays.
Usage: python3 episodes/trending_20261129_b_bank_band_december.py OUT_DIR
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H
import fx

V = os.environ.get("KITZZ_VOICE_B", "parler:Rohit:calm")
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"; FSB = "/home/claude/gfonts/ofl/hind/Hind-SemiBold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def HS(s): return ImageFont.truetype(FSB, s)

LINES = [
    Line(V, "पच्चीस, छब्बीस, सत्ताईस दिसंबर। लगातार तीन दिन, बैंक बंद!", "25-26-27 दिसंबर: लगातार 3 दिन बैंक बंद!", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "पच्चीस को क्रिसमस, शुक्रवार। छब्बीस को चौथा शनिवार। और सत्ताईस को रविवार।",
         "25 क्रिसमस (शुक्र) · 26 चौथा शनिवार · 27 रविवार", lang="hi", tag="why", sfx="pop"),
    Line(V, "उससे पहले, बारह और तेरह दिसंबर भी बंद। दूसरा शनिवार, और रविवार।",
         "12-13 दिसंबर भी: दूसरा शनिवार + रविवार", lang="hi", tag="d12", sfx="tick"),
    Line(V, "यानी ज़्यादातर राज्यों में, दिसंबर में कम से कम सात दिन, ब्रांच बंद।",
         "ज़्यादातर राज्यों में: कम से कम 7 दिन ब्रांच बंद", lang="hi", tag="total", sfx="hit"),
    Line(V, "ये कैलेंडर सेव कर लो, सातों तारीख़ें एक ही जगह।", "सेव करो: दिसंबर की 7 तारीख़ें एक जगह", lang="hi", tag="save", sfx="pop"),
    Line(V, "गोवा में तीन और उन्नीस भी। नॉर्थ ईस्ट के कुछ राज्यों में, चौबीस, तीस, इकतीस भी।",
         "गोवा: 3, 19 · नॉर्थ-ईस्ट के कुछ राज्य: 24, 30, 31", lang="hi", tag="state", sfx="tick"),
    Line(V, "पर घबराओ मत। यू पी आई, ए टी एम, और नेट बैंकिंग, सब चलते रहेंगे।",
         "घबराओ मत: UPI, ATM, नेट बैंकिंग सब चालू", lang="hi", tag="works", sfx="chime"),
    Line(V, "चेक, लॉकर, या लोन के कागज़? ये काम, चौबीस दिसंबर से पहले निपटा लो।",
         "चेक, लॉकर, लोन के कागज़: 24 दिसंबर से पहले", lang="hi", tag="tip", sfx="whoosh"),
    Line(V, "पापा को भेजो, जिनका ब्रांच वाला काम बाकी है।", "पापा को भेजो, जिनका ब्रांच वाला काम बाकी है", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि पच्चीस, छब्बीस, सत्ताईस, लगातार तीन दिन, बैंक बंद।", "क्योंकि 25-26-27… लगातार 3 दिन बैंक बंद", lang="hi", tag="loop", gap=.05),
]

BG, PAPER, INK = (226, 230, 236), (250, 251, 253), (28, 34, 44)
GREEN, RED, BLUE, GOLD, GREY = (32, 140, 90), (215, 45, 45), (40, 95, 190), (240, 175, 40), (150, 156, 166)
ME, THEM = (214, 245, 200), (255, 255, 255)

CHAT = [
    ("hook", "पापा", "25 को ब्रांच जाके FD का काम करूँगा", False),
    ("hook", "पिंकी", "पापा, 25-26-27 तीनों दिन बंद!", True),
    ("why", "पापा", "अरे! 26 को तो शनिवार है ना?", False),
    ("why", "पिंकी", "चौथा शनिवार है, उस दिन बंद", True),
    ("d12", "मम्मी", "शादी के गहने लॉकर से निकालने हैं", False),
    ("state", "बुआ", "हम गोवा में हैं, हमारा?", False),
    ("state", "पिंकी", "बुआ, आपके 3 और 19 भी बंद", True),
    ("works", "पापा", "UPI तो चलेगा ना?", False),
    ("works", "पिंकी", "हाँ, UPI, ATM सब चालू", True),
    ("tip", "मम्मी", "ठीक है, लॉकर 24 से पहले", False),
]

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for y in range(0, H, 46):
        for x in range((y // 46) % 2 * 23, W, 46): d.ellipse((x, y, x + 5, y + 5), fill=(214, 219, 227))
    return im
BASE = base()

def bubble(fr, y, who, text, mine, k):
    f = HS(48); fw = HB(28)
    tw = fr.d.textlength(text, font=f); w = min(820, tw + 60); h = 100
    x = 900 - w if mine else 80
    dy = (1 - eback(min(1, max(0, k)))) * 40
    fr.d.rounded_rectangle((x, y + dy, x + w, y + h + dy), 26, fill=ME if mine else THEM, outline=(200, 204, 210), width=2)
    fr.text((x + 30, y + 4 + dy), who, fw, GREEN if not mine else BLUE)
    fr.text((x + 30, y + 32 + dy), text, f, INK)

def tick(d, cx, cy, s, col, w=12):
    d.line([(cx - s, cy), (cx - s * .3, cy + s * .7), (cx + s, cy - s * .8)], fill=col, width=w, joint="curve")

def lock(d, cx, cy, s, col):
    """simple original padlock"""
    d.arc((cx - s * .35, cy - s * .75, cx + s * .35, cy - s * .05), 180, 360, fill=col, width=max(4, int(s * .12)))
    d.line((cx - s * .35, cy - s * .4, cx - s * .35, cy - s * .1), fill=col, width=max(4, int(s * .12)))
    d.line((cx + s * .35, cy - s * .4, cx + s * .35, cy - s * .1), fill=col, width=max(4, int(s * .12)))
    d.rounded_rectangle((cx - s * .55, cy - s * .15, cx + s * .55, cy + s * .6), int(s * .12), fill=col)
    d.ellipse((cx - s * .1, cy + s * .08, cx + s * .1, cy + s * .28), fill=(255, 255, 255))

def chip(fr, x, y, txt, f, fg, bg, ol):
    w = fr.d.textlength(txt, font=f) + 44
    fr.d.rounded_rectangle((x, y, x + w, y + f.size + 34), 20, fill=bg, outline=ol, width=4)
    fr.text((x + 22, y + 6), txt, f, fg); return w

def tiles(fr, t, h0, x, y, size=190, labels=("शुक्र", "शनि", "रवि")):
    """three date tiles 25 26 27 popping in"""
    d = fr.d
    for i, n in enumerate((25, 26, 27)):
        k = eback(min(1, max(0, (t - h0 - i * .08) / .25)))
        if k <= .15: continue
        s = size * k; cx = x + i * (size + 30) + size / 2; cy = y + size / 2
        d.rounded_rectangle((cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2), int(min(24, s / 4)), fill=(255, 255, 255), outline=RED, width=6)
        d.rectangle((cx - s / 2 + 4, cy - s / 2 + 4, cx + s / 2 - 4, cy - s / 2 + s * .26), fill=RED)
        if k > .9:
            fr.text((cx, cy - s / 2 + s * .13), labels[i], HB(34), (255, 255, 255), anchor="mm")
            fr.text((cx, cy + s * .15), str(n), F("black", 104), INK, anchor="mm")

# Sunday-first December 2026 grid: 1 Dec = Tuesday
CLOSED = {6: "रवि", 12: "शनि", 13: "रवि", 20: "रवि", 25: "क्रिस", 26: "शनि", 27: "रवि"}
STATE = {3: "गोवा", 19: "गोवा", 24: "NE", 30: "NE", 31: "NE"}

def calendar(fr, t, t0, x0, y0, show_state=False, reveal=True):
    d = fr.d; cw, ch = 112, 92
    days = ["र", "सो", "मं", "बु", "गु", "शु", "श"]
    for i, s in enumerate(days):
        fr.text((x0 + i * cw + cw / 2, y0 + 22), s, HB(38), RED if i in (0, 6) else INK, anchor="mm")
    order = sorted(CLOSED)
    for day in range(1, 32):
        idx = day + 1; r, c = divmod(idx, 7)
        bx, by = x0 + c * cw, y0 + 52 + r * ch
        d.rounded_rectangle((bx + 4, by + 4, bx + cw - 4, by + ch - 4), 14, fill=(255, 255, 255), outline=(210, 214, 222), width=2)
        col = INK
        if day in CLOSED:
            k = 1.0 if not reveal else eout(min(1, max(0, (t - t0 - .25 - order.index(day) * .22) / .25)))
            if k > 0:
                d.rounded_rectangle((bx + 4, by + 4, bx + cw - 4, by + ch - 4), 14, fill=(255, 226, 222), outline=RED, width=int(2 + 4 * k))
                col = RED
        if show_state and day in STATE:
            d.rounded_rectangle((bx + 4, by + 4, bx + cw - 4, by + ch - 4), 14, fill=(255, 243, 205), outline=GOLD, width=5)
            col = (150, 100, 0)
            fr.text((bx + cw / 2, by + ch - 20), STATE[day], HB(24), (150, 100, 0), anchor="mm")
            fr.text((bx + cw / 2, by + 32), str(day), F("black", 40), col, anchor="mm")
        else:
            fr.text((bx + cw / 2, by + ch / 2), str(day), F("black", 44), col, anchor="mm")

def hero(fr, t, R, tag, t0):
    d = fr.d
    big = tag in ("total", "save", "state")
    x0, y0, x1, y1 = 80, 370, 900, (1010 if big else (560 if tag == "cta" else 700))
    d.rounded_rectangle((x0 + 6, y0 + 8, x1 + 6, y1 + 8), 34, fill=(196, 202, 212))
    d.rounded_rectangle((x0, y0, x1, y1), 34, fill=PAPER, outline=INK, width=4)
    if tag in ("hook", "loop"):
        h0 = t0 if tag == "loop" else 0.0
        fx.slam_word(fr, t, h0 + .02, "दिसंबर", (x0 + 40, y0 + 14), size=70, col=INK, font=HB)
        tiles(fr, t, h0 + .05, x0 + 40, y0 + 110, size=180)
        lock(d, x0 + 720, y0 + 200, 110, RED)
        fx.verdict_pill(fr, t, h0 + .45, "3 दिन बैंक बंद!", (x0 + 330, y0 + 22), size=60, bg=RED, font=HB)
    elif tag == "why":
        rows = [("25", "शुक्र", "क्रिसमस"), ("26", "शनि", "चौथा शनिवार"), ("27", "रवि", "रविवार")]
        for i, (n, dname, why) in enumerate(rows):
            if t < t0 + .2 + i * 1.3: continue
            y = y0 + 30 + i * 95
            chip(fr, x0 + 40, y, n, F("black", 52), RED, (255, 236, 230), RED)
            fr.text((x0 + 190, y + 10), dname, HB(54), INK); fr.text((x0 + 360, y + 10), why, HB(54), BLUE)
    elif tag == "d12":
        fr.text((x0 + 40, y0 + 20), "पहला लंबा वीकेंड", HB(56), INK)
        if t > t0 + .2: chip(fr, x0 + 40, y0 + 120, "12 शनि", HB(64), RED, (255, 236, 230), RED)
        if t > t0 + .9: chip(fr, x0 + 330, y0 + 120, "13 रवि", HB(64), RED, (255, 236, 230), RED)
        if t > t0 + 1.6: fr.text((x0 + 40, y0 + 250), "दूसरा शनिवार + रविवार", HB(50), BLUE)
    elif tag in ("total", "save", "state"):
        fr.text((x0 + 40, y0 + 18), "दिसंबर 2026 · बैंक बंद", HB(54), INK)
        if tag == "total":
            k = eout(min(1, max(0, (t - t0 - .3) / 1.5))); n = int(round(7 * k))
            fr.text((x0 + 610, y0 + 4), f"{n} दिन", HB(66), RED)
        else:
            fr.text((x0 + 610, y0 + 4), "7 दिन", HB(66), RED)
        calendar(fr, t, t0, x0 + 18, y0 + 92, show_state=(tag == "state"), reveal=(tag == "total"))
    elif tag == "works":
        fr.text((x0 + 40, y0 + 20), "ब्रांच बंद, पर ये चालू:", HB(58), INK)
        for i, s in enumerate(("UPI", "ATM", "नेट बैंकिंग")):
            if t < t0 + .5 + i * .7: continue
            x = x0 + 40 + [0, 230, 460][i]
            tick(d, x + 34, y0 + 170, 26, GREEN, w=10)
            fr.text((x + 76, y0 + 130), s, HB(60) if i < 2 else HB(48), GREEN)
        if t > t0 + 2.8: fr.text((x0 + 40, y0 + 250), "छुट्टी में भी पेमेंट होंगे", HB(48), BLUE)
    elif tag == "tip":
        fr.text((x0 + 40, y0 + 20), "ये काम पहले निपटाओ", HB(58), INK)
        for i, s in enumerate(("चेक", "लॉकर", "लोन के कागज़")):
            if t > t0 + .3 + i * .6: chip(fr, x0 + 40 + [0, 180, 390][i], y0 + 115, s, HB(52), INK, (255, 243, 205), GOLD)
        if t > t0 + 2.0: chip(fr, x0 + 40, y0 + 225, "24 दिसंबर से पहले", HB(56), RED, (255, 236, 230), RED)
    elif tag == "cta":
        fr.text((x0 + 40, y0 + 20), "याद रखो", HB(60), INK)
        chip(fr, x0 + 40, y0 + 100, "25-26-27 दिसंबर", HB(52), RED, (255, 236, 230), RED)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    d.rounded_rectangle((80, 280, 900, 352), 22, fill=GREEN)
    d.ellipse((96, 290, 148, 342), fill=(255, 255, 255)); fr.text((122, 316), "श", HB(34), GREEN, anchor="mm")
    fr.text((166, 284), "शर्मा परिवार", HB(44), (255, 255, 255))
    d.rounded_rectangle((640, 294, 886, 338), 20, fill=GOLD); fr.text((763, 316), "काम की खबर", HB(32), INK, anchor="mm")
    hero(fr, t, R, tag, t0)
    if tag in ("total", "save", "state", "cta", "loop"): return
    shown = []
    for i, (tg, who, txt, mine) in enumerate(CHAT):
        try: tt = R.T(tg)
        except KeyError: continue
        same = [c for c in CHAT if c[0] == tg]; j = same.index((tg, who, txt, mine))
        delay = (.3 if j == 0 else 1.4)
        if tg == "hook": delay = 1.2 if j == 0 else 2.1
        if t >= tt + delay: shown.append((tt + delay, who, txt, mine))
    y = 716
    for ts, who, txt, mine in shown[-3:]:
        bubble(fr, y, who, txt, mine, (t - ts) / .3); y += 110

R = Reel("Trending_20261129_B", "story", LINES, tone="warm", seed=29)
R.nat_speed = 1.2
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 60), bg=(20, 24, 30, 215), font="xb", who_fg=(255, 210, 60),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = max(R.T("total") + 1.0, R.T("save") - 2.5)
    R.nudge = dict(text="सेव करो: दिसंबर की बैंक छुट्टियाँ", icon="save", at=s, dur=4.5, bg=(255, 210, 60), fg=(20, 20, 20), fontfile=FB)
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="पापा को भेजो", body="जिनका ब्रांच वाला\nकाम बाकी है",
                 acc=(215, 45, 45), fontfile=FB)
    return s

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    R.build_audio(f"{out}/cache"); s = setup(R)
    print("duration", round(R.dur, 2), "save at", round(s, 2), f"({s / R.dur:.0%})")
    if os.environ.get("AUDIO_ONLY"): sys.exit()
    st = [0.3, 0.8, 1.4] + [R.T(L.tag) + .9 for L in LINES] + [R.dur - .5]
    print(R.render(scene, out, stills=sorted(set(round(x, 2) for x in st))))
    print("violations", R.violations[:20])
