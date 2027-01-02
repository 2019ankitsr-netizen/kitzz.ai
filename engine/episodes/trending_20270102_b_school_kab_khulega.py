"""Trending Today · Kaam Ki Khabar (Reel B) · Sat 2 Jan 2027 · posts 3:43 PM IST · Group Chat (Hindi).
"स्कूल कब खुलेगा? Delhi: 16 जनवरी!" — winter vacation end / reopening dates by state.
Facts (verified in two sources: india.com 29 Dec 2026 "School Holidays in January 2027" and
Jagran English "School Winter Vacation 2026-27", updated 29 Dec 2026):
- Delhi (DoE schools) 1-15 Jan 2027 -> reopen 16 Jan; Haryana 1-15 Jan -> 16 Jan
- Uttar Pradesh 31 Dec - 14 Jan -> 15 Jan
- Kendriya Vidyalaya (plain regions) 23 Dec - 11 Jan -> 12 Jan
- Rajasthan 31 Dec - 10 Jan -> 11 Jan
- Madhya Pradesh until 4 Jan -> 5 Jan (Tue)
- District administrations may extend holidays / change timings if fog or cold wave intensifies (Jagran)
Generic unbranded family chat; drawn school, calendar cards, snowflake, scarf; no logos, no portal UI, no faces.
Usage: python3 episodes/trending_20270102_b_school_kab_khulega.py OUT_DIR
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_B", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_B", "1.35"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"; FSB = "/home/claude/gfonts/ofl/hind/Hind-SemiBold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def HS(s): return ImageFont.truetype(FSB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "मम्मी, स्कूल कब खुलेगा? दिल्ली में, सोलह जनवरी को!",
         "स्कूल कब खुलेगा? Delhi: 16 जनवरी!", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "सर्दी की छुट्टियाँ, किस राज्य में, कब तक? तीन बातें, नोट करो।",
         "सर्दी की छुट्टियाँ कब तक? 3 बातें नोट करो", lang="hi", tag="who", sfx="pop"),
    Line(V, "एक। दिल्ली के सरकारी स्कूल, और हरियाणा। छुट्टी, पंद्रह जनवरी तक। स्कूल, सोलह को खुलेंगे।",
         "1. Delhi, Haryana: 15 तक छुट्टी · 16 को स्कूल", lang="hi", tag="t1", sfx="pop"),
    Line(V, "सेव कर लो, बाकी राज्य, आ रहे हैं।", "सेव कर लो, बाकी राज्य आ रहे हैं", lang="hi", tag="save", sfx="tick"),
    Line(V, "दो। उत्तर प्रदेश में, चौदह जनवरी तक, यानी पंद्रह को स्कूल। केंद्रीय विद्यालय, बारह जनवरी से।",
         "2. UP: 15 को स्कूल · KV: 12 जनवरी से", lang="hi", tag="t2", sfx="pop"),
    Line(V, "तीन। राजस्थान में, ग्यारह जनवरी को स्कूल। और मध्य प्रदेश में, मंगलवार, पाँच जनवरी को ही!",
         "3. राजस्थान: 11 · MP: मंगलवार 5 जनवरी को ही!", lang="hi", tag="t3", sfx="pop"),
    Line(V, "ठंड और कोहरा बढ़ा, तो ज़िले, छुट्टी आगे बढ़ा सकते हैं। प्राइवेट स्कूल की तारीख, अलग हो सकती है। स्कूल का नोटिस, ज़रूर देखें।",
         "ठंड बढ़ी तो छुट्टी बढ़ सकती है · स्कूल का notice देखें", lang="hi", tag="note", sfx="hit"),
    Line(V, "ये रील, पेरेंट्स ग्रुप में डाल दो, इससे पहले कि कोई पूछे!",
         "Parents group में डाल दो, इससे पहले कि कोई पूछे!", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि हर घर में, एक ही सवाल है, स्कूल कब खुलेगा?", "क्योंकि सवाल एक ही है… स्कूल कब खुलेगा?", lang="hi", tag="loop", gap=.05),
]
for _L in LINES:
    _L.speed = SP
    if _L.gap == .35: _L.gap = .22

# generic family chat: icy-blue wallpaper, deep indigo header (vs 31 Dec peach/forest-green, 29 Dec lavender/teal)
BG, PAPER, INK = (222, 236, 248), (255, 254, 250), (24, 26, 40)
TEAL, RED, GREEN, GOLD, GREY, BLUE = (46, 48, 130), (205, 45, 40), (32, 140, 90), (245, 180, 40), (150, 150, 160), (40, 95, 190)
ME, THEM = (224, 236, 255), (255, 255, 255)
SHADOW = (196, 212, 230)
WHITE = (255, 255, 255)
BRICK, ROOF, SNOW = (200, 90, 60), (150, 40, 40), (150, 200, 240)

CHAT = [
    ("hook", "बंटी", "मम्मी, स्कूल कब खुलेगा?", True),
    ("who", "मम्मी", "दिल्ली में 16 को, पढ़ाई शुरू करो!", False),
    ("t1", "पिंकी", "हरियाणा वाली मौसी के यहाँ भी 16", True),
    ("t2", "मामा", "लखनऊ में 15 को खुलेंगे", False),
    ("t3", "बुआ", "हमारे भोपाल में तो 5 को ही!", False),
    ("note", "पापा", "स्कूल का notice भी देख लेना", False),
]

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for y in range(0, H, 64):
        for x in range((y // 64) % 2 * 32, W, 64):
            cx, cy = x + 6, y + 6
            for a in range(3):
                an = a * math.pi / 3
                d.line((cx - 7 * math.cos(an), cy - 7 * math.sin(an), cx + 7 * math.cos(an), cy + 7 * math.sin(an)), fill=(206, 224, 242), width=2)
    return im
BASE = base()

def bubble(fr, y, who, text, mine, k):
    f = HS(48); fw = HB(28)
    tw = fr.d.textlength(text, font=f); w = min(820, tw + 60); h = 100
    x = 900 - w if mine else 80
    dy = (1 - eback(min(1, max(0, k)))) * 40
    fr.d.rounded_rectangle((x, y + dy, x + w, y + h + dy), 26, fill=ME if mine else THEM, outline=(190, 205, 225), width=2)
    fr.text((x + 30, y + 4 + dy), who, fw, TEAL if mine else RED)
    fr.text((x + 30, y + 32 + dy), text, f, INK)

def school(fr, d, x, y, s=1.0, shut=True, t=0):
    w, h = 250 * s, 190 * s
    d.polygon([(x - 14 * s, y + 60 * s), (x + w / 2, y - 10 * s), (x + w + 14 * s, y + 60 * s)], fill=ROOF, outline=INK)
    d.line([(x - 14 * s, y + 60 * s), (x + w / 2, y - 10 * s), (x + w + 14 * s, y + 60 * s)], fill=INK, width=5)
    d.rectangle((x, y + 60 * s, x + w, y + h + 60 * s), fill=(250, 220, 150), outline=INK, width=5)
    # bell tower dot + windows
    d.ellipse((x + w / 2 - 16 * s, y + 18 * s, x + w / 2 + 16 * s, y + 50 * s), fill=GOLD, outline=INK, width=3)
    for wx in (x + 24 * s, x + w - 74 * s):
        d.rectangle((wx, y + 90 * s, wx + 50 * s, y + 140 * s), fill=(180, 220, 250), outline=INK, width=4)
    dx0, dx1 = x + w / 2 - 34 * s, x + w / 2 + 34 * s
    d.rectangle((dx0, y + 150 * s, dx1, y + h + 60 * s), fill=(120, 70, 40) if shut else (255, 240, 200), outline=INK, width=4)
    if shut:
        d.rectangle((x + 10 * s, y + 160 * s, x + w - 10 * s, y + 200 * s), fill=RED, outline=INK, width=3)
        fr.text((x + w / 2, y + 180 * s), "छुट्टी", HB(int(34 * s)), WHITE, anchor="mm")
    # snow cap on roof
    d.line([(x + 10 * s, y + 52 * s), (x + w / 2, y - 2 * s), (x + w - 10 * s, y + 52 * s)], fill=WHITE, width=int(8 * s))

def snowflake(d, cx, cy, r, col=SNOW, rot=0):
    for a in range(3):
        an = rot + a * math.pi / 3
        d.line((cx - r * math.cos(an), cy - r * math.sin(an), cx + r * math.cos(an), cy + r * math.sin(an)), fill=col, width=7)

def calendar(fr, d, x, y, n, sub, col=RED, s=1.0):
    w, h = 220 * s, 220 * s
    d.rounded_rectangle((x + 6, y + 8, x + w + 6, y + h + 8), 18, fill=SHADOW)
    d.rounded_rectangle((x, y, x + w, y + h), 18, fill=WHITE, outline=INK, width=5)
    d.rounded_rectangle((x, y, x + w, y + 58 * s), 18, fill=col, outline=INK, width=5)
    d.rectangle((x + 3, y + 40 * s, x + w - 3, y + 58 * s), fill=col)
    for rx in (x + 55 * s, x + w - 55 * s): d.rounded_rectangle((rx - 8, y - 16, rx + 8, y + 22), 6, fill=INK)
    fr.text((x + w / 2, y + 120 * s), str(n), BK(int(96 * s)), INK, anchor="mm")
    fr.text((x + w / 2, y + 186 * s), sub, HB(int(36 * s)), INK, anchor="mm")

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
        fx.slam_word(fr, t, h0 + .02, "स्कूल कब खुलेगा?", (x0 + 40, y0 + 24), size=70, col=TEAL, frm=220, font=HB)
        if t > h0 + .15: fr.text((x0 + 40, y0 + 128), "Delhi:", HB(60), INK)
        fx.count_up(fr, t, h0 + .15, 16, (x0 + 215, y0 + 100), size=120, col=RED, dur=.3, font=BK)
        if t > h0 + .35: fr.text((x0 + 370, y0 + 128), "जनवरी!", HB(60), RED)
        school(fr, d, x1 - 200, y0 + 110, .62, shut=True)
        if t > h0 + .5:
            fx.verdict_pill(fr, t, h0 + .5, "सर्दी की छुट्टी: कहाँ कब तक?", (x0 + 40, y0 + 236), size=46, bg=RED, fg=WHITE, font=HB)
    elif tag == "who":
        school(fr, d, x0 + 50, y0 + 60, .9, shut=True)
        for i, (cx, cy) in enumerate(((x0 + 420, y0 + 70), (x1 - 80, y0 + 90), (x1 - 60, y0 + 250))):
            snowflake(d, cx, cy, 26, rot=t * (1 + i * .3))
        fr.text((x0 + 340, y0 + 60), "सर्दी की छुट्टियाँ", HB(58), INK)
        fr.text((x0 + 340, y0 + 140), "किस राज्य में, कब तक?", HB(48), INK)
        if t > t0 + .7:
            fx.verdict_pill(fr, t, t0 + .7, "3 बातें नोट करो", (x0 + 340, y0 + 225), size=48, bg=TEAL, fg=WHITE, font=HB)
    elif tag in ("t1", "save"):
        counter(fr, d, x1, y0, 1)
        calendar(fr, d, x0 + 40, y0 + 60, 16, "जनवरी", GREEN, .95)
        fr.text((x0 + 300, y0 + 34), "Delhi, Haryana", HB(50), INK)
        old = tag == "save"
        if old or t > t0 + dur * .45:
            fx.verdict_pill(fr, t, (t0 - 5 if old else t0 + dur * .45), "छुट्टी: 15 जनवरी तक", (x0 + 300, y0 + 118), size=46, bg=RED, fg=WHITE, font=HB)
        if old or t > t0 + dur * .72:
            fx.verdict_pill(fr, t, (t0 - 5 if old else t0 + dur * .72), "स्कूल: 16 जनवरी", (x0 + 300, y0 + 210), size=46, bg=GREEN, fg=WHITE, font=HB)
    elif tag == "t2":
        counter(fr, d, x1, y0, 2)
        calendar(fr, d, x0 + 40, y0 + 60, 15, "UP", GREEN, .95)
        if t > t0 + dur * .55:
            k = eback(min(1, (t - t0 - dur * .55) / .3))
            calendar(fr, d, x0 + 300, y0 + 60 + (1 - k) * 60, 12, "KV", BLUE, .95)
        fr.text((x0 + 560, y0 + 100), "UP: 14 तक", HB(44), INK)
        fr.text((x0 + 560, y0 + 155), "छुट्टी", HB(44), INK)
        if t > t0 + dur * .7:
            fx.verdict_pill(fr, t, t0 + dur * .7, "KV: 12 से", (x0 + 560, y0 + 225), size=46, bg=BLUE, fg=WHITE, font=HB)
    elif tag == "t3":
        counter(fr, d, x1, y0, 3)
        calendar(fr, d, x0 + 40, y0 + 60, 11, "राजस्थान", GREEN, .95)
        if t > t0 + dur * .5:
            k = eback(min(1, (t - t0 - dur * .5) / .3))
            calendar(fr, d, x0 + 300, y0 + 60 + (1 - k) * 60, 5, "MP", RED, .95)
        if t > t0 + dur * .62:
            fx.slam_word(fr, t, t0 + dur * .62, "मंगलवार!", (x0 + 560, y0 + 105), size=60, col=RED, frm=200, font=HB)
        if t > t0 + dur * .75:
            fx.verdict_pill(fr, t, t0 + dur * .75, "सबसे पहले", (x0 + 560, y0 + 220), size=46, bg=GOLD, fg=INK, font=HB)
    elif tag == "note":
        for i, (cx, cy) in enumerate(((x0 + 90, y0 + 90), (x0 + 200, y0 + 200), (x0 + 80, y0 + 250))):
            snowflake(d, cx, cy, 34 - i * 4, col=BLUE, rot=t * (1.2 + i * .4))
        fr.text((x0 + 280, y0 + 30), "ठंड-कोहरा बढ़ा?", HB(58), TEAL)
        if t > t0 + dur * .2:
            fx.verdict_pill(fr, t, t0 + dur * .2, "छुट्टी बढ़ सकती है", (x0 + 280, y0 + 115), size=48, bg=RED, fg=WHITE, font=HB)
        if t > t0 + dur * .6:
            fx.verdict_pill(fr, t, t0 + dur * .6, "स्कूल का notice देखें", (x0 + 280, y0 + 212), size=48, bg=GOLD, fg=INK, font=HB)

def save_chip(fr, t, t0):
    blink = int((t - t0) / .45) % 2 == 0
    bg, fg = ((255, 210, 60), INK) if blink else (INK, (255, 210, 60))
    f = HB(42); txt = "सेव: Delhi 16 · UP 15 · KV 12 · MP 5"
    w = fr.d.textlength(txt, font=f) + 110
    fr.d.rounded_rectangle((90, 390, 90 + w, 488), 49, fill=bg, outline=fg, width=4)
    icon(fr.d, "save", 138, 439, 24, fg)
    fr.text((176, 406), txt, f, fg)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    d.rounded_rectangle((80, 280, 900, 352), 22, fill=TEAL)
    d.ellipse((96, 290, 148, 342), fill=WHITE); fr.text((122, 316), "व", HB(30), TEAL, anchor="mm")
    fr.text((166, 284), "वर्मा परिवार", HB(44), WHITE)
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

R = Reel("Trending_20270102_B", "story", LINES, tone="warm", seed=102, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 60), bg=(34, 36, 100, 228), font="xb", who_fg=(255, 210, 60),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("save") - .1
    R.nudge = dict(text="सेव कर लो: बाकी राज्य आ रहे हैं", icon="save", at=s, dur=4.5, bg=(255, 210, 60), fg=(20, 20, 20), fontfile=FB)
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="पेरेंट्स ग्रुप में",
                 body="डाल दो, इससे पहले\nकि कोई पूछे!", acc=(205, 45, 40), fontfile=FB)
    return s

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    R.build_audio(f"{out}/cache"); s = setup(R)
    print("duration", round(R.dur, 2), "save at", round(s, 2), f"({s / R.dur:.0%})")
    if os.environ.get("AUDIO_ONLY"): sys.exit()
    st = [0.3, 0.8, 1.4] + [R.T(L.tag) + .9 for L in LINES] + [R.T(L.tag) + 2.4 for L in LINES] + [L.t1 - .3 for L in LINES] + [R.dur - .5]
    print(R.render(scene, out, stills=sorted(set(round(x, 2) for x in st))))
    print("violations", R.violations[:20])
