"""Trending Today · Kaam Ki Khabar (Reel B) · Wed 30 Dec 2026 · posts 3:43 PM IST · Breaking Board (Hindi).
"1 जनवरी को बैंक बंद? ज़्यादातर राज्यों में नहीं!" — January 2027 bank holidays.
Facts (Upstox News "Bank holidays: When will banks remain closed in January 2027?" updated 29 Dec 2026, RBI-based list;
cross-checked with Navbharat Live 27 Dec 2026 list):
- Fri 1 Jan New Year: only Mizoram, Tamil Nadu, Sikkim, Manipur, Arunachal Pradesh, Nagaland, Meghalaya, West Bengal (8 states);
  Delhi, UP, Maharashtra not listed -> branches open there
- Sat 9 Jan = 2nd Saturday, Sat 23 Jan = 4th Saturday (all India); Tue 26 Jan Republic Day (nationwide); Sundays 3/10/17/24/31
- Thu 14 Jan Makar Sankranti: Gujarat, Odisha, Arunachal Pradesh, Uttar Pradesh
- Fri 15 Jan Pongal / Sankranti / Magh Bihu: Karnataka, Tamil Nadu, Sikkim, Assam, Telangana, Andhra Pradesh
- Other local days: 2 Jan Kerala + Mizoram, 11 Jan Mizoram, 12 Jan West Bengal, 16 + 22 Jan Tamil Nadu, 19-20 Jan Manipur, 23 Jan Tripura/Odisha/WB
- UPI, ATMs, mobile + net banking keep working on bank holidays
No bank logos: drawn breaking board, January calendar grid with circled dates, generic bank building (pillars), state name chips.
Usage: python3 episodes/trending_20261230_b_bank_january.py OUT_DIR
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_B", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_B", "1.45"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "एक जनवरी को, बैंक बंद? ज़्यादातर राज्यों में, नहीं!", "1 जनवरी को बैंक बंद? ज़्यादातर राज्यों में नहीं!", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "पापा, जनवरी में बैंक जाना है? ये तारीखें, नोट करो।", "पापा, जनवरी में बैंक जाना है? ये तारीखें नोट करो", lang="hi", tag="who", sfx="pop"),
    Line(V, "एक। एक जनवरी की छुट्टी, सिर्फ आठ राज्यों में। तमिलनाडु, बंगाल, और नॉर्थ ईस्ट के छह राज्य। दिल्ली, यूपी, महाराष्ट्र में, बैंक खुले रहेंगे।",
         "1. 1 जनवरी: सिर्फ 8 राज्य · दिल्ली, UP, महाराष्ट्र में बैंक खुले", lang="hi", tag="t1", sfx="pop"),
    Line(V, "सेव कर लो, पूरी लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="save", sfx="tick"),
    Line(V, "दो। पूरे देश में बंद: नौ जनवरी, दूसरा शनिवार। तेईस, चौथा शनिवार। और छब्बीस, गणतंत्र दिवस।",
         "2. पूरे देश में बंद: 9 · 23 (शनिवार) · 26 गणतंत्र दिवस", lang="hi", tag="t2", sfx="pop"),
    Line(V, "तीन। संक्रांति। चौदह जनवरी, यूपी, गुजरात, ओडिशा में। पंद्रह को, पोंगल, साउथ और असम में।",
         "3. 14 जनवरी: UP, गुजरात, ओडिशा · 15: साउथ + असम", lang="hi", tag="t3", sfx="pop"),
    Line(V, "और हाँ, यू पी आई, ए टी एम, नेट बैंकिंग, छुट्टी में भी, चालू। अपनी ब्रांच से, एक बार, पक्का कर लो।",
         "UPI, ATM, नेट बैंकिंग: छुट्टी में भी चालू · ब्रांच से पक्का कर लो", lang="hi", tag="tip", sfx="hit"),
    Line(V, "ये रील, पापा को भेजो, जो हर काम, बैंक जाकर ही करते हैं!", "पापा को भेजो, जो हर काम बैंक जाकर ही करते हैं!", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि एक जनवरी को, आपका बैंक, शायद खुला है!", "क्योंकि 1 जनवरी को… आपका बैंक शायद खुला है!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# deep plum breaking board, saffron + mint accents (differs from 28 Dec dark-teal board)
BG, GRID, INK, WHITE = (44, 18, 52), (60, 30, 70), (14, 6, 18), (255, 255, 255)
RED, YEL, MINT, PINK, GREY, ORNG, BLUE = (236, 60, 70), (255, 200, 60), (110, 230, 180), (255, 120, 170), (150, 130, 160), (255, 140, 40), (120, 180, 255)
CARD = (70, 34, 82)
POINTS = [("1", "1 जनवरी: सिर्फ 8 राज्य", YEL), ("2", "9 · 23 · 26: पूरे देश में बंद", PINK), ("3", "14-15: संक्रांति / पोंगल", MINT)]

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for x in range(0, W, 60): d.line((x, 0, x, H), fill=GRID, width=2)
    for y in range(0, H, 60): d.line((0, y, W, y), fill=GRID, width=2)
    for i in range(-2, 20):
        x = i * 90
        d.polygon([(x, 120), (x + 45, 120), (x + 105, 200), (x + 60, 200)], fill=(80, 36, 90))
    for r in range(5):
        for x in range((r % 2) * 30, W, 60):
            d.rounded_rectangle((x, 1460 + r * 80, x + 40, 1500 + r * 80), 8, fill=(58, 26, 66))
    return im
BASE = base()

def header(fr, d, t, idx):
    d.rectangle((80, 284, 600, 346), fill=RED)
    if int(t / .5) % 2 == 0: d.ellipse((98, 302, 124, 328), fill=WHITE)
    fr.text((140, 287), "BREAKING · बैंक छुट्टी", HB(42), WHITE)
    if idx:
        d.rounded_rectangle((770, 284, 900, 346), 18, fill=WHITE)
        fr.text((835, 315), f"{idx}/3", BK(46), INK, anchor="mm")
    else:
        d.rounded_rectangle((620, 284, 900, 346), 18, fill=YEL)
        fr.text((760, 315), "जनवरी 2027", HB(40), INK, anchor="mm")

def bank(d, x, y, s=1.0, shut=0.0):
    """generic bank building: pediment, 4 pillars, steps; optional shutter coming down"""
    d.polygon([(x, y + 70 * s), (x + 150 * s, y), (x + 300 * s, y + 70 * s)], fill=(240, 232, 220), outline=INK)
    d.rectangle((x, y + 70 * s, x + 300 * s, y + 90 * s), fill=(220, 210, 200))
    for k in range(4):
        px = x + 30 * s + k * 70 * s
        d.rectangle((px, y + 90 * s, px + 30 * s, y + 230 * s), fill=(250, 244, 236), outline=INK)
    d.rectangle((x - 10 * s, y + 230 * s, x + 310 * s, y + 255 * s), fill=(210, 200, 190), outline=INK)
    if shut > 0:
        hh = 140 * s * shut
        d.rectangle((x + 20 * s, y + 90 * s, x + 280 * s, y + 90 * s + hh), fill=GREY)
        for j in range(int(hh / (14 * s))): d.line((x + 20 * s, y + 90 * s + j * 14 * s, x + 280 * s, y + 90 * s + j * 14 * s), fill=(110, 95, 120), width=2)

def compact(fr, d, upto, y0=376):
    for i in range(upto):
        n, txt, col = POINTS[i]; y = y0 + i * 70
        d.rounded_rectangle((90, y, 900, y + 62), 16, fill=CARD, outline=col, width=3)
        d.ellipse((102, y + 6, 152, y + 56), fill=col); fr.text((127, y + 31), n, BK(34), INK, anchor="mm")
        fr.text((172, y + 2), txt, HB(46), WHITE)

def bigcard(fr, d, t, t0, i, y0, y1=1040):
    n, txt, col = POINTS[i]; k = eback(min(1, (t - t0) / .35)); dy = (1 - k) * 160
    d.rounded_rectangle((98, y0 + dy + 10, 908, y1 + dy + 10), 34, fill=INK)
    d.rounded_rectangle((90, y0 + dy, 900, y1 + dy), 34, fill=CARD, outline=col, width=6)
    d.ellipse((115, y0 + dy + 22, 225, y0 + dy + 132), fill=col)
    fr.text((170, y0 + dy + 77), n, BK(84), INK, anchor="mm")
    return dy

def chips(fr, d, t, ts, items, x0, y0, col, maxx=890, step=.08, size=44, fg=INK):
    x, y = x0, y0; f = HB(size)
    for j, s in enumerate(items):
        if t < ts + j * step: break
        w = fr.d.textlength(s, font=f) + 40
        if x + w > maxx: x = x0; y += size + 34
        k = eback(min(1, (t - ts - j * step) / .2)); yy = y + (1 - k) * 20
        d.rounded_rectangle((x, yy, x + w, yy + size + 22), 18, fill=col)
        fr.text((x + 20, yy + 4), s, f, fg)
        x += w + 14

def calendar(fr, d, t, ts, x0, y0, marks, cell=106, row=64):
    """January 2027 grid (1 Jan = Friday); marks: {day: colour}"""
    days = ["र", "सो", "मं", "बु", "गु", "शु", "श"]
    for i, s in enumerate(days): fr.text((x0 + i * cell + cell / 2, y0 + 20), s, HB(36), GREY, anchor="mm")
    for day in range(1, 32):
        pos = day + 4; r, c = divmod(pos, 7)
        cx, cy = x0 + c * cell + cell / 2, y0 + 66 + r * row
        col = marks.get(day)
        if col and t > ts + .1 * list(marks).index(day):
            k = eback(min(1, (t - ts - .1 * list(marks).index(day)) / .25))
            rr = 30 * k
            d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=col)
            fr.text((cx, cy), str(day), BK(36), INK, anchor="mm")
        else:
            fr.text((cx, cy), str(day), F("b", 32), (200, 190, 210) if c else (255, 150, 150), anchor="mm")

def hook_vis(fr, d, t, h0, loop=False):
    fx.slam_word(fr, t, h0, "1 जनवरी", (100, 380), size=150, col=YEL, frm=260, font=HB)
    if t > h0 + .3: fr.text((100, 560), "बैंक बंद?", HB(100), WHITE)
    fx.verdict_pill(fr, t, h0 + .6, "सिर्फ 8 राज्यों में!", (100, 700), size=80, bg=RED, fg=WHITE, font=HB)
    if t > h0 + .2:
        k = eback(min(1, (t - h0 - .2) / .35))
        bank(d, 560, 860, .95 * max(.15, k), shut=0)
    if not loop and t > h0 + 1.0:
        fx.words_in(fr, t, h0 + 1.0, ["दिल्ली,", "UP:", "खुले"], (100, 900), size=64, col=MINT, gap=.08, font=HB)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    dur = (L.t1 - L.t0) if L else 1
    idx = {"t1": 1, "save": 1, "t2": 2, "t3": 3, "tip": 3}.get(tag, 0)
    header(fr, d, t, idx)
    if tag == "hook":
        hook_vis(fr, d, t, 0.0)
    elif tag == "loop":
        hook_vis(fr, d, t, t0, loop=True)
    elif tag == "who":
        fr.text((100, 400), "पापा,", HB(110), YEL)
        fr.text((100, 540), "जनवरी में", HB(80), WHITE)
        fr.text((100, 640), "बैंक जाना है?", HB(80), WHITE)
        bank(d, 560, 760, .95)
        if t > t0 + dur * .5: fx.verdict_pill(fr, t, t0 + dur * .5, "नोट करो!", (100, 800), size=72, bg=MINT, fg=INK, font=HB)
    elif tag == "t1":
        dy = bigcard(fr, d, t, t0, 0, y0=380)
        fr.text((250, 405 + dy), "1 जनवरी · शुक्रवार", HB(58), WHITE)
        if dy < 5:
            fr.text((130, 530), "छुट्टी सिर्फ यहाँ:", HB(50), YEL)
            chips(fr, d, t, t0 + .3, ["तमिलनाडु", "बंगाल", "मिज़ोरम", "सिक्किम", "मणिपुर", "अरुणाचल", "नागालैंड", "मेघालय"], 130, 600, YEL, step=.12)
            if t > t0 + dur * .62:
                fr.text((130, 860), "बैंक खुले:", HB(50), MINT)
                chips(fr, d, t, t0 + dur * .64, ["दिल्ली", "UP", "महाराष्ट्र"], 360, 852, MINT, step=.12, size=48)
    elif tag == "save":
        compact(fr, d, 1)
        d.rounded_rectangle((90, 470, 900, 1040), 34, fill=CARD, outline=GREY, width=4)
        for j in range(3):
            y = 510 + j * 160; ok = j == 0
            d.ellipse((120, y, 230, y + 110), fill=POINTS[j][2] if ok else GREY)
            fr.text((175, y + 55), str(j + 1), BK(60), INK, anchor="mm")
            if ok: fr.text((260, y + 22), "1 जनवरी: 8 राज्य", HB(58), WHITE)
            else: d.rounded_rectangle((260, y + 36, 260 + 460 + int(50 * math.sin(t * 6 + j)), y + 76), 20, fill=(96, 50, 110))
    elif tag == "t2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, y0=450)
        fr.text((250, 475 + dy), "पूरे देश में बंद", HB(58), WHITE)
        if dy < 5:
            calendar(fr, d, t, t0 + .3, 140, 565, {9: PINK, 23: PINK, 26: ORNG})
    elif tag == "t3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, y0=520)
        fr.text((250, 545 + dy), "संक्रांति / पोंगल", HB(58), WHITE)
        if dy < 5:
            fx.slam_word(fr, t, t0 + .2, "14", (130, 660), size=110, col=MINT, frm=200, font=BK)
            chips(fr, d, t, t0 + .4, ["UP", "गुजरात", "ओडिशा", "अरुणाचल"], 300, 680, MINT, step=.1)
            if t > t0 + dur * .5:
                fx.slam_word(fr, t, t0 + dur * .5, "15", (130, 850), size=110, col=BLUE, frm=200, font=BK)
                chips(fr, d, t, t0 + dur * .55, ["कर्नाटक", "तमिलनाडु", "तेलंगाना", "आंध्र", "असम"], 300, 850, BLUE, step=.1, size=40)
    elif tag == "tip":
        compact(fr, d, 3)
        fr.text((100, 620), "छुट्टी में भी चालू:", HB(62), WHITE)
        chips(fr, d, t, t0 + .2, ["UPI", "ATM", "नेट बैंकिंग"], 100, 710, MINT, step=.2, size=60)
        if t > t0 + dur * .55:
            fx.verdict_pill(fr, t, t0 + dur * .55, "ब्रांच से पक्का कर लो", (100, 880), size=64, bg=YEL, fg=INK, font=HB)

def save_chip(fr, t, t0):
    blink = int((t - t0) / .45) % 2 == 0
    bg, fg = (YEL, INK) if blink else (INK, YEL)
    f = HB(44); txt = "सेव: 9 · 23 · 26 जनवरी = पूरे देश में बंद"
    w = fr.d.textlength(txt, font=f) + 110
    fr.d.rounded_rectangle((90, 380, 90 + w, 476), 48, fill=bg, outline=YEL, width=4)
    icon(fr.d, "save", 140, 428, 24, fg)
    fr.text((180, 392), txt, f, fg)

R = Reel("Trending_20261230_B", "cctv", LINES, tone="warm", seed=1230, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 200, 60), bg=(150, 30, 50, 230), font="xb", who_fg=(255, 200, 60),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def scene_all(fr, t, R):
    L = R.active(t)
    if L and L.tag == "cta":
        fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d; header(fr, d, t, 0)
        save_chip(fr, t, L.t0)
    else:
        scene(fr, t, R)

def setup(R):
    s = R.T("save") - .1
    R.nudge = dict(text="सेव कर लो: जनवरी की लिस्ट आ रही है", icon="save", at=s, dur=4.5, bg=(255, 200, 60), fg=(20, 20, 20), fontfile=FB)
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="पापा को भेजो", body="जो हर काम\nबैंक जाकर ही करते हैं!",
                 acc=(205, 40, 60), fontfile=FB)
    return s

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    R.build_audio(f"{out}/cache"); s = setup(R)
    print("duration", round(R.dur, 2), "save at", round(s, 2), f"({s / R.dur:.0%})")
    if os.environ.get("AUDIO_ONLY"): sys.exit()
    st = [0.3, 0.8, 1.4] + [R.T(L.tag) + .9 for L in LINES] + [R.T(L.tag) + 2.2 for L in LINES] + [R.dur - .5]
    print(R.render(scene_all, out, stills=sorted(set(round(x, 2) for x in st))))
    print("violations", R.violations[:20])
