"""Sharma Ghar AI Wala · Ep 10 · "Resolution Plan" — STYLE: Video-Call Split (flat, thick outlines), copied from sharma_ep5/ep9.
Papa (Kanpur) announces "roz 10 km" on 3 Jan; Bunty (Bengaluru) says ask AI for a SMALL plan (10-min walk, 4 weeks) and
ask it to pre-answer your excuses (if-then). Twist: AI's Day 1 = "subah 6 baje, Mummy ke saath walk"; Mummy arrives with shoes."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from kit import *                      # noqa: F401,F403
import lines53 as LN
from sharma_ep5 import (BGI, papa, bunty, mouth, blinking, PROOM, BROOM, FULL, PBOX, BBOX,
                        ORANGE, MAROON, TEAL, NAVY, PURPLE, SKIN, SKIN2)
from sharma_ep6 import mummy, PINK

NAME = "SharmaGhar_Ep10_ResolutionPlan"
GREEN = (220, 248, 200); DGREEN = (40, 140, 70); RED = (225, 40, 48); GOLD = (244, 190, 52)
BLUE = (70, 120, 210); SHOE = (40, 170, 220); SOLE = (250, 250, 250)
GROUP = {"hook": "split", "where": "split", "fwd": "split", "ask": "split", "quiz": "split", "result": "split",
         "tip1": "split", "tip2": "split", "turn": "home", "lesson": "home", "galat": "home", "joote": "home", "haan": "home",
         "cta": "cta", "loop": "loop"}

def shoe(d, cx, cy, s=1.0, flip=False):
    sx = -1 if flip else 1
    P = lambda x, y: (cx + sx * x * s, cy + y * s)
    d.polygon([P(-60, -10), P(-50, -50), P(-10, -55), P(10, -25), P(60, -15), P(70, 10), P(-62, 12)], fill=SHOE, outline=OUT)
    d.line([P(-60, -10), P(-50, -50), P(-10, -55), P(10, -25), P(60, -15), P(70, 10)], fill=OUT, width=max(2, int(5 * s)))
    d.rounded_rectangle((min(P(-66, 8)[0], P(74, 8)[0]), cy + 6 * s, max(P(-66, 8)[0], P(74, 8)[0]), cy + 24 * s), int(8 * s), fill=SOLE, outline=OUT, width=max(2, int(4 * s)))
    for i in range(3): d.line([P(-30 + i * 12, -45 + i * 6), P(-14 + i * 12, -35 + i * 6)], fill=(255, 255, 255), width=max(2, int(4 * s)))

def _dec(room):
    im = room.copy(); d = ImageDraw.Draw(im); w, h = im.size
    d.rectangle((w - 260, 50, w - 90, 100), fill=(220, 50, 50), outline=OUT, width=5)
    d.text((w - 222, 56), "JAN", font=F("black", 36), fill=(255, 255, 255))
    d.ellipse((w - 216, 108, w - 186, 136), outline=RED, width=5)                       # "3" circled on the calendar
    shoe(d, 120, h - 46, .7); shoe(d, 210, h - 46, .7)                                    # sneakers waiting by the wall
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
    x0, y0, x1, y1 = box; sec = int(t) + 11; tm = f"{sec // 60:02d}:{sec % 60:02d}"
    fr.d.ellipse((x0 + 22, y1 - 58, x0 + 42, y1 - 38), fill=(235, 40, 40))
    fr.text((x0 + 50, y1 - 66), tm, F("xb", 32), (255, 255, 255), stroke=3, stroke_fill=OUT)

def panel(fr, box, room, people, txt, t, R, props=None):
    """people = [(who, s, (hx, hy), mood)]; props(d) draws extra items in panel coordinates."""
    w, h = int(box[2] - box[0]), int(box[3] - box[1])
    im = room.resize((w, h)) if room.size != (w, h) else room.copy(); d = ImageDraw.Draw(im)
    for i, (who, s, (hx, hy), mood) in enumerate(people):
        talk = mouth(t, R, SPK[who])
        CH[who](d, hx, hy + math.sin(t * 9) * 4 * talk, s, talk, blinking(t, i * 1.3), mood, t)
    if props: props(d)
    place(fr, box, im); label(fr, box, txt); timer(fr, box, t)

def header(fr, t):
    fr.d.rounded_rectangle((65, 286, 545, 340), 27, fill=ORANGE, outline=OUT, width=4)
    fr.text((88, 291), "SHARMA GHAR · AI WALA", F("black", 36), (255, 255, 255))
    fr.d.rounded_rectangle((560, 286, 710, 340), 27, fill=OUT)
    fr.text((582, 291), "EP 10", F("black", 36), (255, 214, 80))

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

def chat_box(fr, box, who, col, msg, fsz, k=1.0, cursor=False):
    shadowed(fr, box, 30, (255, 255, 255), outline=OUT, w=5)
    fr.d.rounded_rectangle((box[0] + 24, box[1] - 24, box[0] + 24 + 30 + fr.d.textlength(who, font=F("black", 32)) + 10, box[1] + 22), 23, fill=col)
    fr.text((box[0] + 44, box[1] - 20), who, F("black", 32), (255, 255, 255))
    fr.text((box[0] + 30, box[1] + 36), type_on(msg, k) + ("|" if cursor else ""), F("xb", fsz), OUT, spacing=8)

def chip(fr, x, y, txt, t, t0, fill=GREEN, col=DGREEN, strike=False):
    k = eback(prog(t, t0, .3))
    if k < .1: return
    f = F("black", 38); tw = fr.d.textlength(txt, font=f)
    fr.d.rounded_rectangle((x, y, x + (tw + 56) * k, y + 64), 32, fill=fill, outline=col, width=5)
    if k > .8:
        fr.text((x + 28, y + 9), txt, f, col)
        if strike: fr.d.line((x + 16, y + 32, x + tw + 40, y + 32), fill=col, width=8)

def badge10(fr, cx, cy, k):
    if k < .05: return
    r = 92 * k
    pts = [(cx + r * (1 if i % 2 else .8) * math.cos(i * math.pi / 8), cy + r * (1 if i % 2 else .8) * math.sin(i * math.pi / 8)) for i in range(16)]
    fr.d.polygon(pts, fill=(255, 214, 60), outline=OUT); fr.d.line(pts + [pts[0]], fill=OUT, width=5)
    if k > .7: fr.text((cx, cy), "10 KM", HF(int(52 * k), "bang"), OUT, anchor="mm")

def cal_card(fr, t, t0, x, y):
    k = eback(prog(t, t0, .3))
    if k < .1: return
    w, h = 300 * k, 230 * k
    shadowed(fr, (x, y, x + w, y + h), 18, (255, 255, 255), outline=OUT, w=5)
    fr.d.rectangle((x, y, x + w, y + 60 * k), fill=RED, outline=OUT, width=5)
    if k > .8:
        fr.text((x + 30, y + 8), "2026", F("black", 40), (255, 255, 255))
        fr.text((x + 30, y + 78), "10 KM roz", F("black", 40), OUT)
        fr.text((x + 30, y + 132), "Din 3: band", F("xb", 38), RED)
        fr.d.line((x + 24, y + 100, x + 220, y + 100), fill=RED, width=7)

def scene(fr, t, R):
    compose(fr, t, R, draw, trans={"turn": "zoom", "cta": "iris", "loop": "whip", "*": "whip"},
            same=lambda a, b: GROUP[a] == GROUP[b])

def draw(fr, tag, t, L, R):
    fr.img = BGI.copy(); fr.d = ImageDraw.Draw(fr.img); header(fr, t)
    t0 = L.t0; g = GROUP[tag]
    if g in ("split", "cta", "loop"):
        pm = {"hook": "star", "loop": "star", "fwd": "star", "result": "wow"}.get(tag, "calm")
        bm = {"where": "sheepish"}.get(tag, "calm")
        panel(fr, PBOX, KROOM, [("papa", 1.0, (230, 175), pm)], "PAPA · KANPUR", t, R)
        panel(fr, BBOX, BROOM, [("bunty", 1.0, (230, 175), bm)], "BUNTY · BENGALURU", t, R)
    if tag in ("hook", "loop"):
        say_bubble(fr, t, max(.06, t0 + .02), (440, 384, 985, 600), "Is saal ROZ\n10 KM daudunga!", F("black", 62), [(470, 560), (400, 600), (510, 585)])
        if tag == "hook": badge10(fr, 880, 650, eback(prog(t, t0 + .9, .35)))
    elif tag == "where":
        say_bubble(fr, t, t0 + .05, (440, 760, 900, 950), "Aaj 3 Jan hai.\nPichhle saal bhi!", F("black", 50), [(470, 910), (400, 950), (510, 935)])
        cal_card(fr, t, t0 + .5, 560, 400)
    elif tag == "fwd":
        say_bubble(fr, t, t0 + .05, (440, 384, 985, 560), "Is baar AI se\npoora PLAN!", F("black", 56), [(470, 530), (400, 570), (510, 555)])
    elif tag == "ask":
        msg = "Roz 10 minute walk se\nshuru. 4 hafte ka\nplan do."
        k = prog(t, t0 + (L.t1 - t0) * .35, (L.t1 - t0) * .5)
        chat_box(fr, (440, 384, 990, 600), "Papa", MAROON, msg, 38, k, int(t * 3) % 2)
        chip(fr, 470, 620, "Bada nahi", t, t0 + .4, fill=(255, 235, 235), col=RED, strike=True)
        chip(fr, 700, 620, "Chhota!", t, t0 + .8)
    elif tag in ("quiz", "result"):
        msg = "Mere bahaane pehle se\nsocho, har bahaane ka\njawab do."
        k = 1 if tag == "result" else prog(t, t0 + (L.t1 - t0) * .25, (L.t1 - t0) * .55)
        chat_box(fr, (440, 384, 990, 600) if tag == "quiz" else (440, 384, 990, 560), "Papa", MAROON, msg, 38 if tag == "quiz" else 34, k, tag == "quiz" and int(t * 3) % 2)
        if tag == "result":
            kk = eback(prog(t, t0 + .1, .35)); y = 650 + (1 - kk) * 60
            reply = (120, y, 900, y + 370)
            shadowed(fr, reply, 34, (245, 238, 255), outline=PURPLE, w=6)
            fr.d.rounded_rectangle((reply[0] + 24, reply[1] - 26, reply[0] + 210, reply[1] + 24), 25, fill=PURPLE)
            fr.text((reply[0] + 44, reply[1] - 22), "AI reply", F("black", 34), (255, 255, 255))
            rows = [("Hafta 1: 10 min", "Hafta 4: 25 min", BLUE), ("Thand hai?", "Ghar mein walk", ORANGE), ("Time nahi?", "Khaane ke baad", DGREEN)]
            for i, (a, b, col) in enumerate(rows):
                ts = t0 + .3 + i * (L.t1 - t0 - .4) / 3
                if t > ts:
                    yy = y + 50 + i * 104
                    fr.d.rounded_rectangle((150, yy + 6, 180, yy + 36), 8, fill=col, outline=OUT, width=3)
                    fr.text((200, yy - 4), a, F("black", 40), OUT); fr.text((200, yy + 44), b, F("xb", 36), (60, 30, 130))
    elif tag in ("tip1", "tip2"):
        st1 = t0 + .05 if tag == "tip1" else R.T("tip1") + .05
        sticky(fr, t, st1, (95, 380, 760, 690), "1. Chhota plan maango", "“10 min se shuru,\n4 hafte ka plan.”", (255, 226, 90), -3,
               fonts=(F("black", 46), F("xb", 46)))
        if tag == "tip2":
            sticky(fr, t, t0 + .05, (250, 720, 905, 1030), "2. Bahaane batao", "“Har bahaane ka\njawab pehle se do.”", (170, 230, 255), 3,
                   fonts=(F("black", 50), F("xb", 44)))
    elif g == "home":
        z = 1 + .03 * prog(t, R.T("turn"), 4)
        pm = {"turn": "calm", "lesson": "wow", "galat": "wow", "joote": "calm", "haan": "calm"}[tag]
        mm = {"lesson": "smug", "galat": "stern", "joote": "smug", "haan": "smug"}.get(tag)
        people = [("papa", 1.25 * z, (300, 330), pm)]
        if mm:
            km = eout(prog(t, R.T("lesson"), .45))             # Mummy slides in from the right
            people.append(("mummy", 1.1 * z, (700 + (1 - km) * 500, 350), mm))
        def props(d):
            if tag in ("joote", "haan"):                         # Mummy holds out the sneakers
                wig = math.sin(t * 7) * 6
                shoe(d, 560, 470 + wig, .8); shoe(d, 640, 500 - wig, .8, flip=True)
        panel(fr, FULL, KROOM.resize((950, 688)), people, "KANPUR · 3 JAN", t, R, props)
        if tag == "turn":
            say_bubble(fr, t, t0 + .1, (440, 384, 990, 560), "AI ne DIN 1 par\nkya likha hai?", F("black", 52), [(560, 540), (500, 600), (620, 540)])
        elif tag == "lesson":
            kk = eback(prog(t, t0 + .1, .35))
            if kk > .1:
                box = (300, 400, 300 + 600 * kk, 400 + 190 * kk)
                shadowed(fr, box, 24, (255, 255, 255), outline=PURPLE, w=6)
                fr.d.rectangle((box[0], box[1], box[2], box[1] + 56 * kk), fill=PURPLE)
                if kk > .8:
                    fr.text((330, 404), "AI PLAN · DIN 1", F("black", 36), (255, 255, 255))
                    fr.text((330, 470), "Subah 6:00 baje", F("black", 46), OUT)
                    fr.text((330, 524), "Mummy ke saath walk", F("xb", 40), RED)
        elif tag == "galat":
            k2 = eback(prog(t, t0, .3)); f = HF(int(110 * max(.2, k2)), "bang")
            cx, cy = 520, 470
            fr.d.polygon([(cx + 330 * math.cos(a) * (1 if i % 2 else .78), cy + 95 * math.sin(a) * (1 if i % 2 else .78)) for i, a in enumerate([j * math.pi / 8 for j in range(16)])], fill=(90, 170, 255), outline=OUT)
            fr.text((cx, cy), "6 BAJE?!", f, (255, 255, 255), anchor="mm", stroke=4, stroke_fill=OUT)
            chip(fr, 120, 950, "Bahut thand!", t, t0 + .5, fill=(225, 240, 255), col=BLUE)
        elif tag == "joote":
            say_bubble(fr, t, t0 + .05, (480, 384, 990, 540), "Joote pahaniye ji!\nAI ka plan hai.", F("black", 46), [(760, 520), (800, 580), (840, 520)])
        else:
            say_bubble(fr, t, t0 + .05, (95, 384, 660, 560), "Ye AI phir se\nmere khilaaf hai!", F("black", 52), [(250, 540), (290, 600), (320, 540)])
    if tag == "cta":
        Confetti(40, 2).draw(fr.d, t, t0)

def build(out):
    R = Reel(NAME, "story", LN.SHARMA10, tone="warm", seed=10)
    R.cap_style.update(fg=(255, 255, 255), hi=(255, 196, 60), bg=(30, 20, 22, 230))
    R.nat_speed = float(os.environ.get("NAT_SPEED", "1.12"))
    dur = R.build_audio(f"{out}/cache")
    R.nudge = dict(text="Resolution wale ko bhejo", icon="send", at=round(dur * .38, 2), bg=ORANGE, fg=(255, 255, 255))
    R.cta = dict(at=R.T("cta"), icon="send", head="Usse bhejo", body="jiska resolution\n3 Jan tak toota.", sub="Chhota plan jeetega.",
                 bg=(255, 255, 255), acc=ORANGE, fg=OUT, until=R.T("loop") - .05)
    stills = sorted([.3, 1.2] + [R.T(x) + .7 for x in ["where", "fwd", "ask", "quiz", "result", "tip1", "tip2", "turn", "lesson", "galat", "joote", "haan", "cta", "loop"]]
                    + [R.line("result").t1 - .3, R.line("ask").t1 - .2, R.nudge["at"] + 1.0, dur - .2])
    return R, R.render(scene, out, stills=stills)

PREVIEW_STYLE = dict(fg=(255, 255, 255), hi=(255, 196, 60), bg=(30, 20, 22, 230))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out48"
    R, path = build(out)
    print(path, round(R.dur, 1), "s", "violations:", len(R.violations), R.voice_note if hasattr(R, "voice_note") else "")
