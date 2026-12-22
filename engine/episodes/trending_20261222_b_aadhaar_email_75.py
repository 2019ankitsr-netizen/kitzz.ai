"""Trending Today · Kaam Ki Khabar (Reel B) · Tue 22 Dec 2026 · posts 3:43 PM IST · Group Chat (Hindi).
"31 दिसंबर के बाद ₹75! Aadhaar में email अभी फ़्री" — free Aadhaar email add/update window ends 31 Dec 2026.
Facts (verified):
- Adding / changing email on Aadhaar is free until 31 Dec 2026; after that Rs 75
  (AajTak 18 Dec 2026 aadhaar-email-update-free-deadline-31-december-2026; Business Today 18 Dec 2026 "Free Aadhaar email
  update ends December 31"; Udaipur Times 20 Dec 2026: "normally cost Rs 75 but free until December 31, 2026")
- Steps in the new Aadhaar app (AajTak): log in (PIN / biometrics, or 12-digit Aadhaar first time) -> OTP on Aadhaar-linked
  mobile -> Services -> "Email Add/Update" -> OTP on the new email -> face authentication -> submit
- Email gets important notices / service information (AajTak); 56.5 lakh email additions/updates via the app (Business Today)
Generic unbranded chat, drawn ID card / phone / envelope; no UIDAI logo, no app UI clone, no real people.
Usage: python3 episodes/trending_20261222_b_aadhaar_email_75.py OUT_DIR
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
    Line(V, "इकत्तीस दिसंबर के बाद, पचहत्तर रुपये! आधार में ईमेल, अभी फ़्री में जोड़ो।",
         "31 दिसंबर के बाद ₹75! Aadhaar में email अभी फ़्री", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "पापा, आपके आधार में, ईमेल है? नहीं? तो तीन बातें, नोट करो।",
         "पापा, Aadhaar में email है? नहीं? 3 बातें नोट करो", lang="hi", tag="who", sfx="pop"),
    Line(V, "एक। ईमेल जोड़ना, या बदलना, इकत्तीस दिसंबर तक, बिल्कुल फ़्री। उसके बाद, पचहत्तर रुपये।",
         "1. Email जोड़ो/बदलो: 31 दिसंबर तक फ़्री · फिर ₹75", lang="hi", tag="t1", sfx="pop"),
    Line(V, "सेव कर लो, स्टेप्स आ रहे हैं।", "सेव कर लो, स्टेप्स आ रहे हैं", lang="hi", tag="save", sfx="tick"),
    Line(V, "दो। घर बैठे, आधार ऐप खोलो। सर्विसेज़ में, ईमेल ऐड, या अपडेट चुनो।",
         "2. Aadhaar ऐप खोलो · Services · Email Add/Update", lang="hi", tag="t2", sfx="pop"),
    Line(V, "तीन। दो ओ टी पी आएँगे। आधार वाले मोबाइल पर, और नए ईमेल पर। फिर फ़ेस स्कैन, और सबमिट।",
         "3. 2 OTP: मोबाइल + नया email · फिर फ़ेस स्कैन, सबमिट", lang="hi", tag="t3", sfx="pop"),
    Line(V, "ईमेल जुड़ा हो, तो आधार की ज़रूरी सूचनाएँ, सीधे ईमेल पर आती हैं।",
         "फ़ायदा: Aadhaar की ज़रूरी सूचनाएँ सीधे email पर", lang="hi", tag="note", sfx="hit"),
    Line(V, "ये रील, पापा को भेजो, जिनके आधार में, अभी तक ईमेल नहीं है!",
         "पापा को भेजो जिनके Aadhaar में अभी तक email नहीं है!", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि इकत्तीस दिसंबर के बाद, पचहत्तर रुपये!", "क्योंकि 31 दिसंबर के बाद… ₹75!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES:
    _L.speed = SP
    if _L.gap == .35: _L.gap = .22

# generic family chat: warm peach wallpaper, deep green header (differs from 20 Dec mint/indigo)
BG, PAPER, INK = (252, 234, 220), (255, 255, 252), (30, 26, 40)
TEAL, RED, GREEN, GOLD, GREY, BLUE = (20, 96, 78), (210, 50, 40), (32, 140, 90), (245, 180, 40), (150, 150, 160), (40, 95, 190)
ME, THEM = (220, 244, 230), (255, 255, 255)
SHADOW = (232, 205, 186)
WHITE = (255, 255, 255)

CHAT = [
    ("hook", "बंटी", "पापा, Aadhaar में email है?", True),
    ("who", "पापा", "वो कब डाला था? पता नहीं!", False),
    ("t1", "पिंकी", "31 दिसंबर तक फ़्री है!", True),
    ("t2", "पापा", "दुकान जाना पड़ेगा?", False),
    ("t3", "पिंकी", "नहीं! फ़ोन से हो जाएगा", True),
    ("note", "मम्मी", "मेरा भी कर दो!", False),
]

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for y in range(0, H, 56):
        for x in range((y // 56) % 2 * 28, W, 56): d.ellipse((x, y, x + 6, y + 6), fill=(240, 214, 196))
    return im
BASE = base()

def bubble(fr, y, who, text, mine, k):
    f = HS(48); fw = HB(28)
    tw = fr.d.textlength(text, font=f); w = min(820, tw + 60); h = 100
    x = 900 - w if mine else 80
    dy = (1 - eback(min(1, max(0, k)))) * 40
    fr.d.rounded_rectangle((x, y + dy, x + w, y + h + dy), 26, fill=ME if mine else THEM, outline=(210, 200, 196), width=2)
    fr.text((x + 30, y + 4 + dy), who, fw, TEAL if mine else RED)
    fr.text((x + 30, y + 32 + dy), text, f, INK)

def calendar(fr, d, x, y, s, day, top="दिसंबर", col=RED):
    w, h = 260 * s, 260 * s
    d.rounded_rectangle((x + 6, y + 8, x + w + 6, y + h + 8), 20, fill=SHADOW)
    d.rounded_rectangle((x, y, x + w, y + h), 20, fill=WHITE, outline=INK, width=5)
    d.rectangle((x, y, x + w, y + 70 * s), fill=col, outline=INK, width=5)
    fr.text((x + w / 2, y + 36 * s), top, HB(int(36 * s)), WHITE, anchor="mm")
    fr.text((x + w / 2, y + 165 * s), day, BK(int(130 * s)), INK, anchor="mm")

def idcard(fr, d, x, y, s=1.0):
    """generic ID card: no emblem, no logo"""
    w, h = 300 * s, 190 * s
    d.rounded_rectangle((x + 6, y + 8, x + w + 6, y + h + 8), 18, fill=SHADOW)
    d.rounded_rectangle((x, y, x + w, y + h), 18, fill=WHITE, outline=INK, width=5)
    d.rectangle((x, y + 18 * s, x + w, y + 46 * s), fill=GOLD)
    d.rounded_rectangle((x + 20 * s, y + 62 * s, x + 100 * s, y + 160 * s), 12, fill=(230, 230, 236), outline=INK, width=3)
    d.ellipse((x + 42 * s, y + 74 * s, x + 78 * s, y + 110 * s), fill=GREY)
    d.pieslice((x + 30 * s, y + 112 * s, x + 90 * s, y + 172 * s), 180, 360, fill=GREY)
    for j in range(3):
        d.line((x + 120 * s, y + (80 + j * 30) * s, x + (270 - j * 40) * s, y + (80 + j * 30) * s), fill=GREY, width=6)
    d.rectangle((x + 120 * s, y + 160 * s, x + 270 * s, y + 172 * s), fill=INK)

def envelope(d, x, y, w, h, col=WHITE, flap=RED):
    d.rounded_rectangle((x + 5, y + 7, x + w + 5, y + h + 7), 10, fill=SHADOW)
    d.rounded_rectangle((x, y, x + w, y + h), 10, fill=col, outline=INK, width=5)
    d.line([(x + 4, y + 6), (x + w / 2, y + h * .58), (x + w - 4, y + 6)], fill=flap, width=7)

def phone(fr, d, x, y, w=220, h=380):
    d.rounded_rectangle((x + 8, y + 10, x + w + 8, y + h + 10), 34, fill=SHADOW)
    d.rounded_rectangle((x, y, x + w, y + h), 34, fill=INK)
    d.rounded_rectangle((x + 14, y + 40, x + w - 14, y + h - 30), 16, fill=WHITE)
    d.rounded_rectangle((x + w / 2 - 30, y + 16, x + w / 2 + 30, y + 26), 5, fill=GREY)

def check(d, cx, cy, r, col=GREEN):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    d.line([(cx - r * .45, cy), (cx - r * .1, cy + r * .38), (cx + r * .5, cy - r * .35)], fill=WHITE, width=max(4, int(r * .22)))

def counter(fr, d, x1, y0, i):
    d.rounded_rectangle((x1 - 150, y0 + 20, x1 - 30, y0 + 84), 20, fill=INK)
    fr.text((x1 - 90, y0 + 52), f"{i}/3", BK(42), (255, 210, 60), anchor="mm")

def hero(fr, t, R, tag, t0):
    d = fr.d
    x0, y0, x1, y1 = 80, 370, 900, 700
    d.rounded_rectangle((x0 + 6, y0 + 8, x1 + 6, y1 + 8), 34, fill=SHADOW)
    d.rounded_rectangle((x0, y0, x1, y1), 34, fill=PAPER, outline=INK, width=4)
    L = R.line(tag); dur = L.t1 - L.t0
    if tag in ("hook", "loop"):
        h0 = t0 if tag == "loop" else 0.0
        k = eback(min(1, max(0, (t - h0) / .3)))
        if k > .05: calendar(fr, d, x0 + 40, y0 + 35, max(.2, k), "31")
        fr.text((x0 + 340, y0 + 30), "31 के बाद", HB(60), INK)
        fx.slam_word(fr, t, h0 + .05, "₹75!", (x0 + 340, y0 + 100), size=150, col=RED, frm=220, font=BK)
        if t > h0 + .6:
            fx.verdict_pill(fr, t, h0 + .6, "Aadhaar email: अभी फ़्री", (x0 + 340, y0 + 252), size=42, bg=GREEN, fg=WHITE, font=HB)
    elif tag == "who":
        idcard(fr, d, x0 + 30, y0 + 50, .9)
        if t > t0 + .3: envelope(d, x0 + 150, y0 + 200, 130, 86)
        fr.text((x0 + 340, y0 + 30), "पापा,", HB(64), INK)
        fr.text((x0 + 340, y0 + 110), "email है?", HB(60), INK)
        if t > t0 + .7:
            fx.verdict_pill(fr, t, t0 + .7, "3 बातें नोट करो", (x0 + 340, y0 + 210), size=48, bg=TEAL, fg=WHITE, font=HB)
    elif tag in ("t1", "save"):
        counter(fr, d, x1, y0, 1)
        fr.text((x0 + 40, y0 + 18), "कब तक फ़्री?", HB(58), INK)
        st = t0 - 5 if tag == "save" else t0
        bx0, bx1, by = x0 + 40, x1 - 40, y0 + 130; mid = bx0 + (bx1 - bx0) * .5
        k = 1 if tag == "save" else min(1, max(0, (t - t0 - .2) / (dur * .55)))
        d.rounded_rectangle((bx0, by, bx1, by + 76), 18, fill=(236, 236, 242), outline=INK, width=4)
        fillx = bx0 + (bx1 - bx0) * k
        d.rounded_rectangle((bx0, by, min(fillx, mid), by + 76), 18, fill=GREEN)
        if fillx > mid: d.rounded_rectangle((mid, by, fillx, by + 76), 18, fill=RED)
        d.line((mid, by - 14, mid, by + 90), fill=INK, width=5)
        if k > .3: fr.text((bx0 + (mid - bx0) / 2, by + 38), "₹0 फ़्री", HB(46), WHITE, anchor="mm")
        if k > .7: fr.text((mid + (bx1 - mid) / 2, by + 38), "₹75", BK(50), WHITE, anchor="mm")
        fr.text((mid, by + 104), "31 दिसंबर", HB(40), INK, anchor="mm")
        if tag == "save" or t > t0 + dur * .72:
            fx.verdict_pill(fr, t, (t0 - 5) if tag == "save" else t0 + dur * .72, "जोड़ना या बदलना, दोनों", (x0 + 40, y0 + 266), size=40, bg=TEAL, fg=WHITE, font=HB)
    elif tag == "t2":
        counter(fr, d, x1, y0, 2)
        phone(fr, d, x0 + 40, y0 - 10 + 30, w=180, h=300)
        # three generic rows on the drawn phone (no app UI clone)
        for j in range(3):
            yy = y0 + 90 + j * 66
            on = t > t0 + .3 + j * dur * .22
            d.rounded_rectangle((x0 + 66, yy, x0 + 194, yy + 48), 10, fill=GOLD if on else (230, 230, 236))
        steps = ["ऐप खोलो", "Services", "Email Add/Update"]
        for j, s in enumerate(steps):
            ts = t0 + .3 + j * dur * .22
            if t < ts: continue
            yy = y0 + 40 + j * 88
            d.ellipse((x0 + 270, yy + 8, x0 + 330, yy + 68), fill=TEAL)
            fr.text((x0 + 300, yy + 38), str(j + 1), BK(36), WHITE, anchor="mm")
            fr.text((x0 + 350, yy + 6), s, HB(54), INK)
    elif tag == "t3":
        counter(fr, d, x1, y0, 3)
        fr.text((x0 + 40, y0 + 18), "2 OTP + फ़ेस स्कैन", HB(56), INK)
        if t > t0 + .2:
            phone(fr, d, x0 + 50, y0 + 110, w=110, h=180)
            fr.text((x0 + 105, y0 + 210), "OTP", BK(30), INK, anchor="mm")
        if t > t0 + dur * .3:
            envelope(d, x0 + 210, y0 + 150, 150, 100)
            fr.text((x0 + 285, y0 + 275), "OTP", BK(30), INK, anchor="mm")
        if t > t0 + dur * .55:
            cx, cy = x0 + 500, y0 + 200
            d.ellipse((cx - 70, cy - 70, cx + 70, cy + 70), outline=BLUE, width=8)
            d.ellipse((cx - 22, cy - 30, cx - 8, cy - 16), fill=INK); d.ellipse((cx + 8, cy - 30, cx + 22, cy - 16), fill=INK)
            d.arc((cx - 30, cy - 10, cx + 30, cy + 34), 20, 160, fill=INK, width=6)
        if t > t0 + dur * .78:
            check(d, x0 + 680, y0 + 200, 58)
            fr.text((x0 + 680, y0 + 285), "सबमिट", HB(36), INK, anchor="mm")
    elif tag == "note":
        envelope(d, x0 + 50, y0 + 90, 220, 150)
        # bell
        bx, by = x0 + 240, y0 + 80
        d.pieslice((bx - 40, by - 30, bx + 40, by + 60), 180, 360, fill=GOLD, outline=INK)
        d.rectangle((bx - 40, by + 14, bx + 40, by + 34), fill=GOLD, outline=INK, width=3)
        d.ellipse((bx - 10, by + 30, bx + 10, by + 50), fill=INK)
        fr.text((x0 + 320, y0 + 40), "ज़रूरी सूचनाएँ", HB(58), INK)
        fr.text((x0 + 320, y0 + 120), "सीधे email पर", HB(54), TEAL)
        if t > t0 + dur * .5:
            fx.verdict_pill(fr, t, t0 + dur * .5, "घर बैठे, फ़ोन से", (x0 + 320, y0 + 210), size=46, bg=RED, fg=WHITE, font=HB)

def save_chip(fr, t, t0):
    blink = int((t - t0) / .45) % 2 == 0
    bg, fg = ((255, 210, 60), INK) if blink else (INK, (255, 210, 60))
    f = HB(44); txt = "सेव: 31 दिसंबर तक फ़्री · फिर ₹75"
    w = fr.d.textlength(txt, font=f) + 110
    fr.d.rounded_rectangle((90, 390, 90 + w, 488), 49, fill=bg, outline=fg, width=4)
    icon(fr.d, "save", 138, 439, 24, fg)
    fr.text((176, 405), txt, f, fg)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    d.rounded_rectangle((80, 280, 900, 352), 22, fill=TEAL)
    d.ellipse((96, 290, 148, 342), fill=WHITE); fr.text((122, 316), "श", HB(30), TEAL, anchor="mm")
    fr.text((166, 284), "शर्मा परिवार", HB(44), WHITE)
    d.rounded_rectangle((640, 294, 886, 338), 20, fill=GOLD); fr.text((763, 316), "काम की खबर", HB(32), INK, anchor="mm")
    if tag == "cta":
        save_chip(fr, t, t0)
        return
    hero(fr, t, R, tag, t0)
    if tag in ("save", "loop"): return
    shown = []
    for (tg, who, txt, mine) in CHAT:
        tt = R.T(tg)
        delay = .9 if tg == "hook" else 1.2
        if t >= tt + delay: shown.append((tt + delay, who, txt, mine))
    y = 716
    for ts, who, txt, mine in shown[-3:]:
        bubble(fr, y, who, txt, mine, (t - ts) / .3); y += 110

R = Reel("Trending_20261222_B", "story", LINES, tone="warm", seed=1222, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 60), bg=(20, 70, 58, 228), font="xb", who_fg=(255, 210, 60),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("save") - .1
    R.nudge = dict(text="सेव कर लो: स्टेप्स आ रहे हैं", icon="save", at=s, dur=4.5, bg=(255, 210, 60), fg=(20, 20, 20), fontfile=FB)
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="पापा को भेजो", body="जिनके Aadhaar में\nअभी तक email नहीं!",
                 acc=(210, 50, 40), fontfile=FB)
    return s

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    R.build_audio(f"{out}/cache"); s = setup(R)
    print("duration", round(R.dur, 2), "save at", round(s, 2), f"({s / R.dur:.0%})")
    if os.environ.get("AUDIO_ONLY"): sys.exit()
    st = [0.3, 0.8, 1.4] + [R.T(L.tag) + .9 for L in LINES] + [R.T(L.tag) + 2.4 for L in LINES] + [R.dur - .5]
    print(R.render(scene, out, stills=sorted(set(round(x, 2) for x in st))))
    print("violations", R.violations[:20])
