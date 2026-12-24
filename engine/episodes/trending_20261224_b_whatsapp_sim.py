"""Trending Today · Kaam Ki Khabar (Reel B) · Thu 24 Dec 2026 · posts 3:43 PM IST · Group Chat (Hindi).
"1 जनवरी से WhatsApp पर SIM वाला नियम! 8 दिन बचे" — DoT SIM-binding for messaging apps.
Facts (verified):
- DoT deadline 31 Dec 2026; from 1 Jan 2027 new accounts on WhatsApp / Telegram / Signal only via SIM binding; accounts
  active on 31 Dec face automated checks for the registered SIM (Gulf News 18 Dec 2026; Gizbot 18 Dec 2026; Digit)
- What to do: keep the SIM registered to the WhatsApp number inserted and active in the main phone; tap consent / allow on
  the SIM-check permission prompt; Wi-Fi alone without the registered SIM may not be enough; dual-SIM / no-SIM phones may get
  extra prompts (Gulf News; Gizbot: "allow SIM check permission")
- WhatsApp Web / desktop may ask to scan the QR code again (Gulf News)
- No overnight cut-off: graded rollout, warnings first; repeated failures can log out, log back in after meeting the rule
  (Gulf News; Gizbot; The Pioneer 17 Dec 2026: 10 Dec DoT letter, existing users not cut off suddenly)
Generic unbranded chat, drawn phone / SIM card / laptop / QR; no WhatsApp logo or app UI clone, no real people.
Usage: python3 episodes/trending_20261224_b_whatsapp_sim.py OUT_DIR
"""
import os, sys, math, random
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
    Line(V, "एक जनवरी से, व्हाट्सऐप पर, सिम वाला नियम! सिर्फ़ आठ दिन बचे।",
         "1 जनवरी से WhatsApp पर SIM वाला नियम! 8 दिन बचे", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "पापा, आपका व्हाट्सऐप वाला सिम, फ़ोन में है? तीन बातें, नोट करो।",
         "पापा, WhatsApp वाला SIM फ़ोन में है? 3 बातें नोट करो", lang="hi", tag="who", sfx="pop"),
    Line(V, "एक। जिस नंबर पर व्हाट्सऐप है, वही सिम, उसी फ़ोन में, चालू रखो। रिचार्ज भी, करते रहो।",
         "1. WhatsApp वाला SIM उसी फ़ोन में, चालू रखो · रिचार्ज भी", lang="hi", tag="t1", sfx="pop"),
    Line(V, "सेव कर लो, बाकी दो बातें आ रही हैं।", "सेव कर लो, बाकी 2 बातें आ रही हैं", lang="hi", tag="save", sfx="tick"),
    Line(V, "दो। सिम चेक का मैसेज आए, तो अलाउ दबाओ। सिर्फ़ वाई फ़ाई से, शायद काम नहीं चलेगा।",
         "2. SIM check का मैसेज आए तो Allow दबाओ · सिर्फ़ Wi-Fi काफ़ी नहीं", lang="hi", tag="t2", sfx="pop"),
    Line(V, "तीन। लैपटॉप पर व्हाट्सऐप वेब, दोबारा क्यू आर स्कैन, माँग सकता है। घबराओ मत।",
         "3. WhatsApp Web फिर से QR स्कैन माँग सकता है · घबराओ मत", lang="hi", tag="t3", sfx="pop"),
    Line(V, "अच्छी खबर। पुराने अकाउंट, रातों रात बंद नहीं होंगे। पहले वॉर्निंग आएगी।",
         "अच्छी खबर: पुराने अकाउंट रातों-रात बंद नहीं · पहले वॉर्निंग", lang="hi", tag="note", sfx="hit"),
    Line(V, "ये रील, पापा को भेजो, जिनका व्हाट्सऐप, पुराने बंद सिम पर चलता है!",
         "पापा को भेजो जिनका WhatsApp पुराने बंद SIM पर चलता है!", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि एक जनवरी से, सिम ज़रूरी!", "क्योंकि 1 जनवरी से… SIM ज़रूरी!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES:
    _L.speed = SP
    if _L.gap == .35: _L.gap = .22

# generic family chat: pale butter wallpaper, deep indigo-blue header (differs from 22 Dec peach/green, 20 Dec mint/indigo)
BG, PAPER, INK = (250, 243, 214), (255, 255, 252), (30, 26, 40)
TEAL, RED, GREEN, GOLD, GREY, BLUE = (36, 52, 140), (210, 50, 40), (32, 140, 90), (245, 180, 40), (150, 150, 160), (40, 95, 190)
ME, THEM = (222, 232, 252), (255, 255, 255)
SHADOW = (228, 216, 176)
WHITE = (255, 255, 255)

CHAT = [
    ("hook", "बंटी", "पापा, आपका SIM फ़ोन में है?", True),
    ("who", "पापा", "वो पुराना वाला? बंद पड़ा है!", False),
    ("t1", "पिंकी", "उसी पे WhatsApp है, चालू करो!", True),
    ("t2", "पापा", "Allow दबा दिया!", False),
    ("t3", "मम्मी", "लैपटॉप पे फिर QR माँगा!", False),
    ("note", "पिंकी", "घबराओ मत, पहले वॉर्निंग आएगी", True),
]

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for y in range(0, H, 56):
        for x in range((y // 56) % 2 * 28, W, 56): d.ellipse((x, y, x + 6, y + 6), fill=(238, 226, 186))
    return im
BASE = base()

def bubble(fr, y, who, text, mine, k):
    f = HS(48); fw = HB(28)
    tw = fr.d.textlength(text, font=f); w = min(820, tw + 60); h = 100
    x = 900 - w if mine else 80
    dy = (1 - eback(min(1, max(0, k)))) * 40
    fr.d.rounded_rectangle((x, y + dy, x + w, y + h + dy), 26, fill=ME if mine else THEM, outline=(206, 200, 190), width=2)
    fr.text((x + 30, y + 4 + dy), who, fw, TEAL if mine else RED)
    fr.text((x + 30, y + 32 + dy), text, f, INK)

def calendar(fr, d, x, y, s, day, top="जनवरी", col=RED):
    w, h = 260 * s, 260 * s
    d.rounded_rectangle((x + 6, y + 8, x + w + 6, y + h + 8), 20, fill=SHADOW)
    d.rounded_rectangle((x, y, x + w, y + h), 20, fill=WHITE, outline=INK, width=5)
    d.rectangle((x, y, x + w, y + 70 * s), fill=col, outline=INK, width=5)
    fr.text((x + w / 2, y + 36 * s), top, HB(int(36 * s)), WHITE, anchor="mm")
    fr.text((x + w / 2, y + 165 * s), day, BK(int(130 * s)), INK, anchor="mm")

def phone(fr, d, x, y, w=220, h=380, screen=WHITE):
    d.rounded_rectangle((x + 8, y + 10, x + w + 8, y + h + 10), 34, fill=SHADOW)
    d.rounded_rectangle((x, y, x + w, y + h), 34, fill=INK)
    d.rounded_rectangle((x + 14, y + 40, x + w - 14, y + h - 30), 16, fill=screen)
    d.rounded_rectangle((x + w / 2 - 30, y + 16, x + w / 2 + 30, y + 26), 5, fill=GREY)

def simcard(fr, d, x, y, s=1.0, col=GOLD):
    """generic SIM card: notched rectangle + chip, no operator logo"""
    w, h = 150 * s, 200 * s; c = 40 * s
    pts = [(x + c, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y + c)]
    d.polygon([(a + 6, b + 8) for a, b in pts], fill=SHADOW)
    d.polygon(pts, fill=col, outline=INK)
    d.line(pts + [pts[0]], fill=INK, width=5)
    d.rounded_rectangle((x + 35 * s, y + 70 * s, x + 115 * s, y + 150 * s), 10, fill=(250, 220, 120), outline=INK, width=4)
    d.line((x + 75 * s, y + 70 * s, x + 75 * s, y + 150 * s), fill=INK, width=3)
    d.line((x + 35 * s, y + 110 * s, x + 115 * s, y + 110 * s), fill=INK, width=3)
    fr.text((x + w / 2, y + 36 * s), "SIM", BK(int(32 * s)), INK, anchor="mm")

def check(d, cx, cy, r, col=GREEN):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    d.line([(cx - r * .45, cy), (cx - r * .1, cy + r * .38), (cx + r * .5, cy - r * .35)], fill=WHITE, width=max(4, int(r * .22)))

def cross(d, cx, cy, r, col=RED, w=12):
    d.line((cx - r, cy - r, cx + r, cy + r), fill=col, width=w)
    d.line((cx - r, cy + r, cx + r, cy - r), fill=col, width=w)

def wifi(d, cx, cy, s=1.0, col=BLUE):
    for i, r in enumerate((90, 62, 34)):
        r *= s
        d.arc((cx - r, cy - r, cx + r, cy + r), 225, 315, fill=col, width=int(12 * s))
    d.ellipse((cx - 10 * s, cy - 10 * s, cx + 10 * s, cy + 10 * s), fill=col)

QR = [[random.Random(1224 + i * 31 + j).random() > .5 for j in range(11)] for i in range(11)]
def qr(d, x, y, cell, k=1.0):
    n = len(QR)
    for i in range(n):
        for j in range(n):
            corner = (i < 3 and j < 3) or (i < 3 and j > n - 4) or (i > n - 4 and j < 3)
            if corner or (QR[i][j] and (i * n + j) / (n * n) <= k):
                d.rectangle((x + j * cell, y + i * cell, x + (j + 1) * cell - 1, y + (i + 1) * cell - 1), fill=INK)
    for (ci, cj) in ((0, 0), (0, n - 3), (n - 3, 0)):
        d.rectangle((x + cj * cell + cell * .8, y + ci * cell + cell * .8, x + (cj + 3) * cell - cell * .8, y + (ci + 3) * cell - cell * .8), fill=WHITE)
        d.rectangle((x + cj * cell + cell * 1.1, y + ci * cell + cell * 1.1, x + (cj + 3) * cell - cell * 1.1, y + (ci + 3) * cell - cell * 1.1), fill=INK)

def laptop(d, x, y, w=330, h=210):
    d.rounded_rectangle((x + 8, y + 10, x + w + 8, y + h + 10), 16, fill=SHADOW)
    d.rounded_rectangle((x, y, x + w, y + h), 16, fill=INK)
    d.rectangle((x + 14, y + 14, x + w - 14, y + h - 14), fill=WHITE)
    d.polygon([(x - 40, y + h + 4), (x + w + 40, y + h + 4), (x + w + 20, y + h + 34), (x - 20, y + h + 34)], fill=(90, 90, 104), outline=INK)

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
        if k > .05: calendar(fr, d, x0 + 40, y0 + 35, max(.2, k), "1")
        fr.text((x0 + 340, y0 + 30), "1 जनवरी से", HB(60), INK)
        fx.slam_word(fr, t, h0 + .05, "SIM ज़रूरी!", (x0 + 340, y0 + 110), size=100, col=RED, frm=220, font=HB)
        if t > h0 + .5:
            fx.count_up(fr, t, h0 + .5, 8, (x0 + 340, y0 + 228), size=80, col=TEAL, dur=.25, font=BK)
            if t > h0 + .7: fr.text((x0 + 400, y0 + 232), "दिन बचे", HB(58), TEAL)
    elif tag == "who":
        phone(fr, d, x0 + 50, y0 + 20, w=170, h=290)
        if t > t0 + .25:
            kk = eback(min(1, (t - t0 - .25) / .35))
            simcard(fr, d, x0 + 200 - 60 * kk, y0 + 140, .6)
        fr.text((x0 + 340, y0 + 30), "पापा,", HB(64), INK)
        fr.text((x0 + 340, y0 + 110), "SIM फ़ोन में है?", HB(58), INK)
        if t > t0 + .7:
            fx.verdict_pill(fr, t, t0 + .7, "3 बातें नोट करो", (x0 + 340, y0 + 210), size=48, bg=TEAL, fg=WHITE, font=HB)
    elif tag in ("t1", "save"):
        counter(fr, d, x1, y0, 1)
        st = t0 - 5 if tag == "save" else t0
        phone(fr, d, x0 + 40, y0 + 20, w=170, h=290)
        kk = 1 if tag == "save" else eout(min(1, max(0, (t - t0 - .2) / .5)))
        simcard(fr, d, x0 + 70, y0 + 330 - 230 * kk, .6)
        fr.text((x0 + 260, y0 + 30), "वही SIM,", HB(56), INK)
        fr.text((x0 + 260, y0 + 96), "उसी फ़ोन में", HB(56), INK)
        if tag == "save" or t > t0 + dur * .35:
            check(d, x0 + 296, y0 + 196, 30)
            fr.text((x0 + 342, y0 + 162), "चालू रखो", HB(54), GREEN)
        if tag == "save" or t > t0 + dur * .65:
            fx.verdict_pill(fr, t, st if tag == "save" else t0 + dur * .65, "₹ रिचार्ज भी करते रहो", (x0 + 260, y0 + 248), size=44, bg=RED, fg=WHITE, font=HB)
    elif tag == "t2":
        counter(fr, d, x1, y0, 2)
        phone(fr, d, x0 + 40, y0 + 20, w=260, h=290)
        # generic permission dialog drawn on the phone (no app UI clone)
        if t > t0 + .2:
            d.rounded_rectangle((x0 + 68, y0 + 90, x0 + 272, y0 + 250), 14, fill=(236, 240, 252), outline=INK, width=3)
            fr.text((x0 + 170, y0 + 122), "SIM check?", HB(34), INK, anchor="mm")
            on = t > t0 + dur * .35
            d.rounded_rectangle((x0 + 82, y0 + 170, x0 + 258, y0 + 230), 14, fill=GREEN if on else (190, 210, 196))
            fr.text((x0 + 170, y0 + 198), "Allow", BK(36), WHITE, anchor="mm")
            if on: check(d, x0 + 262, y0 + 172, 24)
        fr.text((x0 + 340, y0 + 92), "Allow दबाओ", HB(60), INK)
        if t > t0 + dur * .55:
            wifi(d, x0 + 410, y0 + 290, .7)
            cross(d, x0 + 410, y0 + 258, 40, w=10)
            fr.text((x0 + 480, y0 + 180), "सिर्फ़ Wi-Fi", HB(52), RED)
            fr.text((x0 + 480, y0 + 244), "काफ़ी नहीं", HB(52), RED)
    elif tag == "t3":
        counter(fr, d, x1, y0, 3)
        laptop(d, x0 + 60, y0 + 70)
        qk = min(1, max(0, (t - t0 - .2) / (dur * .4)))
        qr(d, x0 + 160, y0 + 92, 15, qk)
        if t > t0 + dur * .3:
            sy = y0 + 92 + (math.sin((t - t0) * 4) * .5 + .5) * 160
            d.line((x0 + 150, sy, x0 + 340, sy), fill=RED, width=5)
        fr.text((x0 + 430, y0 + 96), "WhatsApp Web", HB(50), INK)
        fr.text((x0 + 430, y0 + 160), "फिर QR स्कैन", HB(50), TEAL)
        if t > t0 + dur * .6:
            fx.verdict_pill(fr, t, t0 + dur * .6, "घबराओ मत!", (x0 + 430, y0 + 236), size=48, bg=GREEN, fg=WHITE, font=HB)
    elif tag == "note":
        # shield
        cx, cy = x0 + 150, y0 + 165
        sh = [(cx, cy - 120), (cx + 100, cy - 80), (cx + 90, cy + 40), (cx, cy + 120), (cx - 90, cy + 40), (cx - 100, cy - 80)]
        d.polygon([(a + 6, b + 8) for a, b in sh], fill=SHADOW)
        d.polygon(sh, fill=GREEN, outline=INK); d.line(sh + [sh[0]], fill=INK, width=5)
        check(d, cx, cy - 5, 50, col=(20, 100, 60))
        fr.text((x0 + 290, y0 + 30), "पुराने अकाउंट:", HB(56), INK)
        fr.text((x0 + 290, y0 + 105), "रातों-रात बंद नहीं", HB(56), GREEN)
        if t > t0 + dur * .45:
            fx.verdict_pill(fr, t, t0 + dur * .45, "पहले वॉर्निंग आएगी", (x0 + 290, y0 + 210), size=48, bg=GOLD, fg=INK, font=HB)

def save_chip(fr, t, t0):
    blink = int((t - t0) / .45) % 2 == 0
    bg, fg = ((255, 210, 60), INK) if blink else (INK, (255, 210, 60))
    f = HB(44); txt = "सेव: 1 जनवरी · SIM फ़ोन में · Allow"
    w = fr.d.textlength(txt, font=f) + 110
    fr.d.rounded_rectangle((90, 390, 90 + w, 488), 49, fill=bg, outline=fg, width=4)
    icon(fr.d, "save", 138, 439, 24, fg)
    fr.text((176, 405), txt, f, fg)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    d.rounded_rectangle((80, 280, 900, 352), 22, fill=TEAL)
    d.ellipse((96, 290, 148, 342), fill=WHITE); fr.text((122, 316), "गु", HB(30), TEAL, anchor="mm")
    fr.text((166, 284), "गुप्ता परिवार", HB(44), WHITE)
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

R = Reel("Trending_20261224_B", "story", LINES, tone="warm", seed=1224, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 60), bg=(30, 40, 110, 228), font="xb", who_fg=(255, 210, 60),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("save") - .1
    R.nudge = dict(text="सेव कर लो: बाकी 2 बातें आ रही हैं", icon="save", at=s, dur=4.5, bg=(255, 210, 60), fg=(20, 20, 20), fontfile=FB)
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="पापा को भेजो", body="जिनका WhatsApp\nपुराने बंद SIM पर!",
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
