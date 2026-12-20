"""Sharma Ghar AI Wala · Ep 9 · "Budget 2027" — STYLE: Video-Call Split (flat, thick outlines), copied from sharma_ep5/ep8.
Mummy (Kanpur) plans the 2027 family budget with AI; Bunty (Bengaluru) stops her from sharing account no./OTP, says "only totals"
and "split it 50-30-20, find savings". Twist: AI flags Papa's samosa budget (Rs 3,000/month)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from kit import *                      # noqa: F401,F403
import lines52 as LN
from sharma_ep5 import (BGI, papa, bunty, mouth, blinking, PROOM, BROOM, FULL, PBOX, BBOX,
                        ORANGE, MAROON, TEAL, NAVY, PURPLE, SKIN, SKIN2)
from sharma_ep6 import mummy, PINK

NAME = "SharmaGhar_Ep9_Budget2027"
GREEN = (220, 248, 200); DGREEN = (40, 140, 70); RED = (225, 40, 48); GOLD = (244, 190, 52)
CRUST = (232, 168, 70); CRUST2 = (196, 128, 40); BLUE = (70, 120, 210)
GROUP = {"hook": "split", "where": "split", "fwd": "split", "ask": "split", "quiz": "split", "result": "split",
         "tip1": "split", "tip2": "split", "turn": "home", "lesson": "home", "galat": "home", "haan": "home", "cta": "cta", "loop": "loop"}

def _dec(room):
    im = room.copy(); d = ImageDraw.Draw(im); w = im.width
    d.rectangle((w - 260, 50, w - 90, 100), fill=(220, 50, 50), outline=OUT, width=5)
    d.text((w - 220, 56), "2027", font=F("black", 36), fill=(255, 255, 255))
    # piggy bank on the shelf + a hisaab diary
    d.ellipse((w - 560, 200, w - 430, 300), fill=(250, 150, 170), outline=OUT, width=5)
    d.rectangle((w - 515, 206, w - 475, 214), fill=OUT)
    for x in (w - 540, w - 455): d.rectangle((x, 290, x + 16, 312), fill=(250, 150, 170), outline=OUT, width=4)
    d.rounded_rectangle((w - 410, 220, w - 330, 310), 8, fill=(70, 120, 210), outline=OUT, width=5)
    d.text((w - 398, 245), "HISAAB", font=F("black", 16), fill=(255, 255, 255))
    return im
KROOM = _dec(PROOM)

CH = {"papa": papa, "bunty": bunty, "mummy": mummy}
SPK = {"papa": LN.PAPA, "bunty": LN.BUNTY, "mummy": LN.MUMMY}

def place(fr, box, im):
    x0, y0, x1, y1 = box; w, h = int(x1 - x0), int(y1 - y0)
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 36, fill=255)
    fr.img.paste(im, (int(x0), int(y0)), m); fr.d = ImageDraw.Draw(fr.img)
    fr.d.rounded_rectangle(box, 36, outline=OUT, width=7)

def label(fr, box, txt):
    x0, y0, x1, y1 = box; f = F("black", 34); tw = fr.d.textlength(txt, font=f)
    fr.d.rounded_rectangle((x0 + 22, y0 + 20, x0 + 22 + tw + 40, y0 + 72), 26, fill=(255, 255, 255), outline=OUT, width=4)
    fr.text((x0 + 42, y0 + 26), txt, f, OUT)

def timer(fr, box, t):
    x0, y0, x1, y1 = box; sec = int(t) + 9; tm = f"{sec // 60:02d}:{sec % 60:02d}"
    fr.d.ellipse((x0 + 22, y1 - 58, x0 + 42, y1 - 38), fill=(235, 40, 40))
    fr.text((x0 + 50, y1 - 66), tm, F("xb", 32), (255, 255, 255), stroke=3, stroke_fill=OUT)

def panel(fr, box, room, people, txt, t, R):
    """people = [(who, s, (hx, hy), mood)]"""
    w, h = int(box[2] - box[0]), int(box[3] - box[1])
    im = room.resize((w, h)) if room.size != (w, h) else room.copy(); d = ImageDraw.Draw(im)
    for i, (who, s, (hx, hy), mood) in enumerate(people):
        talk = mouth(t, R, SPK[who])
        CH[who](d, hx, hy + math.sin(t * 9) * 4 * talk, s, talk, blinking(t, i * 1.3), mood, t)
    place(fr, box, im); label(fr, box, txt); timer(fr, box, t)

def header(fr, t):
    fr.d.rounded_rectangle((65, 286, 545, 340), 27, fill=ORANGE, outline=OUT, width=4)
    fr.text((88, 291), "SHARMA GHAR · AI WALA", F("black", 36), (255, 255, 255))
    fr.d.rounded_rectangle((560, 286, 690, 340), 27, fill=OUT)
    fr.text((582, 291), "EP 9", F("black", 36), (255, 214, 80))

def say_bubble(fr, t, t0, box, txt, font, tail, fill=(255, 255, 255), col=OUT):
    if t < t0: return
    x0, y0, x1, y1 = box; maxw = x1 - x0 - 64; sz = font.size
    fn = lambda z: F("black", z)
    while sz > 30 and (max(fr.d.textlength(r, font=fn(sz)) for r in txt.split("\n")) > maxw
                       or (sz + 8) * (txt.count("\n") + 1) > y1 - y0 - 40): sz -= 2
    k = eback(prog(t, t0, .28)); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    b = (cx - (cx - x0) * k, cy - (cy - y0) * k, cx + (x1 - cx) * k, cy + (y1 - cy) * k)
    bubble(fr, b, fill, tail if k > .8 else None)
    if k > .7: fr.text((x0 + 32, y0 + 20), txt, fn(sz), col, spacing=6)

def samosa(d, cx, cy, s=1.0, ang=0.0):
    pts = []
    for a in (-math.pi / 2, math.pi / 6, 5 * math.pi / 6):
        a2 = a + ang; pts.append((cx + math.cos(a2) * 70 * s, cy + math.sin(a2) * 70 * s))
    d.polygon(pts, fill=CRUST, outline=OUT); d.line(pts + [pts[0]], fill=OUT, width=max(2, int(6 * s)))
    for i in range(3):
        a2 = -math.pi / 2 + ang; d.ellipse((cx - 8 * s + i * 14 * s - 14 * s, cy + 8 * s, cx + i * 14 * s - 14 * s, cy + 16 * s), fill=CRUST2)

def coin(d, cx, cy, r):
    circ(d, cx, cy, r, GOLD, w=4); d.text((cx, cy), "Rs", font=F("black", int(r * .9)), fill=(150, 100, 20), anchor="mm")

def chat_box(fr, box, who, col, msg, fsz, k=1.0, cursor=False):
    shadowed(fr, box, 30, (255, 255, 255), outline=OUT, w=5)
    fr.d.rounded_rectangle((box[0] + 24, box[1] - 24, box[0] + 24 + 30 + fr.d.textlength(who, font=F("black", 32)) + 10, box[1] + 22), 23, fill=col)
    fr.text((box[0] + 44, box[1] - 20), who, F("black", 32), (255, 255, 255))
    fr.text((box[0] + 30, box[1] + 36), type_on(msg, k) + ("|" if cursor else ""), F("xb", fsz), OUT, spacing=8)

def no_chip(fr, x, y, txt, t, t0):
    k = eback(prog(t, t0, .3))
    if k < .1: return
    f = F("black", 40); tw = fr.d.textlength(txt, font=f)
    fr.d.rounded_rectangle((x, y, x + (tw + 60) * k, y + 66), 33, fill=(255, 235, 235), outline=RED, width=5)
    if k > .8:
        fr.text((x + 30, y + 10), txt, f, RED)
        fr.d.line((x + 18, y + 33, x + tw + 42, y + 33), fill=RED, width=8)

def pie(d, cx, cy, r, k):
    segs = [(50, BLUE), (30, ORANGE), (20, DGREEN)]; a = -90; end = -90 + 360 * k
    for p, col in segs:
        b = min(a + 360 * p / 100, end)
        if b > a: d.pieslice((cx - r, cy - r, cx + r, cy + r), a, b, fill=col, outline=OUT, width=5)
        a += 360 * p / 100
    if k < 1: return
    circ(d, cx, cy, r * .35, (245, 238, 255), w=5)

def scene(fr, t, R):
    compose(fr, t, R, draw, trans={"turn": "zoom", "cta": "iris", "loop": "whip", "*": "whip"},
            same=lambda a, b: GROUP[a] == GROUP[b])

def draw(fr, tag, t, L, R):
    fr.img = BGI.copy(); fr.d = ImageDraw.Draw(fr.img); header(fr, t)
    t0 = L.t0; g = GROUP[tag]
    if g in ("split", "cta", "loop"):
        k = 1
        mm = {"hook": "calm", "loop": "calm", "fwd": "shock", "result": "smug", "where": "doubt"}.get(tag, "calm")
        panel(fr, (PBOX[0] - (1 - k) * 1000, PBOX[1], PBOX[2] - (1 - k) * 1000, PBOX[3]), KROOM, [("mummy", 1.0, (230, 175), mm)], "MUMMY · KANPUR", t, R)
        panel(fr, (BBOX[0] + (1 - k) * 1000, BBOX[1], BBOX[2] + (1 - k) * 1000, BBOX[3]), BROOM, [("bunty", 1.0, (230, 175), "calm")], "BUNTY · BENGALURU", t, R)
    if tag in ("hook", "loop"):
        say_bubble(fr, t, max(.06, t0 + .02), (440, 390, 985, 620), "2027 ka BUDGET\nAI se banwana hai!", F("black", 60), [(470, 560), (400, 600), (510, 590)])
        if tag == "hook" and t > t0 + 1.2:                    # coins pop
            for i in range(4):
                kk = eback(prog(t, t0 + 1.2 + i * .12, .25))
                if kk > 0: coin(fr.d, 560 + i * 110, 660, 34 * kk)
    elif tag == "where":
        say_bubble(fr, t, t0 + .05, (440, 760, 985, 950), "Par ruko! Passbook\nki photo mat daalna!", F("black", 48), [(470, 910), (400, 950), (510, 935)])
    elif tag == "fwd":
        say_bubble(fr, t, t0 + .05, (440, 384, 985, 560), "Main toh khaata no.\naur OTP bhi likhti!", F("black", 46), [(470, 530), (400, 570), (510, 555)])
        no_chip(fr, 470, 590, "OTP", t, t0 + .5); no_chip(fr, 650, 590, "Khaata no.", t, t0 + .7)
    elif tag == "ask":
        msg = "Kamaai: Rs 60,000/mahina\nKharche: ration, bijli,\nfees, doodh, EMI"
        k = prog(t, t0 + (L.t1 - t0) * .25, (L.t1 - t0) * .6)
        chat_box(fr, (440, 384, 990, 600), "Mummy", PINK, msg, 36, k, int(t * 3) % 2)
        f = F("black", 34)
        fr.d.rounded_rectangle((470, 620, 870, 680), 30, fill=GREEN, outline=OUT, width=4)
        fr.text((495, 630), "Sirf TOTAL, no details", f, DGREEN)
    elif tag in ("quiz", "result"):
        msg = "Ise 50-30-20 mein baant do.\nBachat kahan ho sakti hai?"
        k = 1 if tag == "result" else prog(t, t0 + (L.t1 - t0) * .2, (L.t1 - t0) * .6)
        chat_box(fr, (440, 384, 990, 520) if tag == "result" else (440, 384, 990, 560), "Mummy", PINK, msg, 32 if tag == "result" else 34, k, tag == "quiz" and int(t * 3) % 2)
        if tag == "result":
            kk = eback(prog(t, t0 + .1, .35)); y = 640 + (1 - kk) * 60
            reply = (150, y, 905, y + 380)
            shadowed(fr, reply, 34, (245, 238, 255), outline=PURPLE, w=6)
            fr.d.rounded_rectangle((reply[0] + 24, reply[1] - 26, reply[0] + 210, reply[1] + 24), 25, fill=PURPLE)
            fr.text((reply[0] + 44, reply[1] - 22), "AI reply", F("black", 34), (255, 255, 255))
            pie(fr.d, 300, y + 200, 120, clamp(prog(t, t0 + .3, 1.0)))
            rows = [("50% Zaroorat", "Rs 30,000", BLUE), ("30% Shauk", "Rs 18,000", ORANGE), ("20% Bachat", "Rs 12,000", DGREEN)]
            for i, (a, b, col) in enumerate(rows):
                ts = t0 + .4 + i * (L.t1 - t0 - .5) / 3
                if t > ts:
                    yy = y + 70 + i * 100
                    fr.d.rounded_rectangle((450, yy, 480, yy + 30), 8, fill=col, outline=OUT, width=3)
                    fr.text((495, yy - 10), a, F("black", 38), OUT); fr.text((495, yy + 34), b, F("xb", 34), (60, 30, 130))
    elif tag in ("tip1", "tip2"):
        st1 = t0 + .05 if tag == "tip1" else R.T("tip1") + .05
        sticky(fr, t, st1, (95, 380, 760, 690), "1. Sirf TOTAL batao", "Khaata no., password,\nOTP kabhi nahi.", (255, 226, 90), -3,
               fonts=(F("black", 48), F("xb", 46)))
        if tag == "tip2":
            sticky(fr, t, t0 + .05, (250, 720, 905, 1030), "2. Phir bolo", "“50-30-20 mein baanto,\nbachat dhoondho.”", (170, 230, 255), 3,
                   fonts=(F("black", 50), F("xb", 44)))
    elif g == "home":
        z = 1 + .03 * prog(t, R.T("turn"), 4)
        pm = {"turn": "calm", "lesson": "calm", "galat": "wow", "haan": "calm"}[tag]
        mm = {"turn": "doubt", "lesson": "smug", "galat": "stern", "haan": "smug"}[tag]
        panel(fr, FULL, KROOM.resize((950, 688)), [("papa", 1.25 * z, (300, 330), pm), ("mummy", 1.1 * z, (700, 350), mm)], "KANPUR", t, R)
        if tag == "turn":
            say_bubble(fr, t, t0 + .1, (440, 384, 990, 560), "AI bol raha hai:\nek kharcha bahut\nbadh gaya hai!", F("black", 44), [(700, 540), (720, 600), (760, 540)])
        elif tag == "lesson":
            say_bubble(fr, t, t0 + .05, (95, 384, 560, 520), "Kaunsa?\nBijli ka bill?", F("black", 54), [(250, 500), (290, 560), (320, 500)])
        elif tag == "galat":
            k2 = eback(prog(t, t0, .3)); f = HF(int(110 * max(.2, k2)), "bang")
            cx, cy = 560, 470
            fr.d.polygon([(cx + 320 * math.cos(a) * (1 if i % 2 else .78), cy + 95 * math.sin(a) * (1 if i % 2 else .78)) for i, a in enumerate([j * math.pi / 8 for j in range(16)])], fill=(255, 90, 90), outline=OUT)
            fr.text((cx, cy), "SAMOSA!", f, (255, 255, 255), anchor="mm", stroke=4, stroke_fill=OUT)
            kk = eback(prog(t, t0 + .5, .3))
            if kk > .1:
                fr.d.rounded_rectangle((420, 930, 420 + 470 * kk, 1024), 40, fill=(255, 246, 200), outline=OUT, width=5)
                if kk > .8:
                    samosa(fr.d, 478, 982, .55, math.sin(t * 6) * .15); fr.text((535, 952), "Rs 3,000/mahina", F("black", 38), RED)
        else:
            say_bubble(fr, t, t0 + .05, (95, 384, 600, 560), "Bunty… ye AI\nmere khilaaf\nhai!", F("black", 48), [(250, 540), (290, 600), (320, 540)])
    if tag == "cta":
        Confetti(40, 2).draw(fr.d, t, t0)

def build(out):
    R = Reel(NAME, "story", LN.SHARMA9, tone="warm", seed=9)
    R.cap_style.update(fg=(255, 255, 255), hi=(255, 196, 60), bg=(30, 20, 22, 230))
    R.nat_speed = float(os.environ.get("NAT_SPEED", "1.12"))
    dur = R.build_audio(f"{out}/cache")
    R.nudge = dict(text="Ghar ke FM ko bhejo", icon="send", at=round(dur * .38, 2), bg=ORANGE, fg=(255, 255, 255))
    R.cta = dict(at=R.T("cta"), icon="send", head="FM ko bhejo", body="ghar ke finance\nminister ko.", sub="Sirf total, OTP nahi.",
                 bg=(255, 255, 255), acc=ORANGE, fg=OUT, until=R.T("loop") - .05)
    stills = sorted([.3, 1.2] + [R.T(x) + .7 for x in ["where", "fwd", "ask", "quiz", "result", "tip1", "tip2", "turn", "lesson", "galat", "haan", "cta", "loop"]]
                    + [R.line("result").t1 - .3, R.line("ask").t1 - .2, R.nudge["at"] + 1.0, dur - .2])
    return R, R.render(scene, out, stills=stills)

PREVIEW_STYLE = dict(fg=(255, 255, 255), hi=(255, 196, 60), bg=(30, 20, 22, 230))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out48"
    R, path = build(out)
    print(path, round(R.dur, 1), "s", "violations:", len(R.violations), R.violations[:15])
