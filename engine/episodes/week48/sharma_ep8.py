"""Sharma Ghar AI Wala · Ep 8 · "Chhoti Ka Exam" — STYLE: Video-Call Split (flat, thick outlines), copied from sharma_ep5/ep7.
Little sister Pinky (Kanpur) wants AI to do her homework; Bunty (Bengaluru) shows "explain step by step" + "now quiz me".
Twist: Pinky quizzes Papa on photosynthesis and Papa fails ("Rasoi mein!")."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from kit import *                      # noqa: F401,F403
import lines51 as LN
import sharma_ep5 as E5
from sharma_ep5 import (BGI, papa, bunty, mouth, blinking, PROOM, BROOM, FULL, PBOX, BBOX,
                        ORANGE, MAROON, TEAL, NAVY, PURPLE, SKIN, SKIN2)

NAME = "SharmaGhar_Ep8_ChhotiKaExam"
GREEN = (220, 248, 200); DGREEN = (40, 140, 70); RED = (225, 40, 48); GOLD = (244, 190, 52)
SKY = (150, 205, 245); TIE = (36, 52, 120); HAIR = (34, 26, 28); RIB = (235, 50, 90)
GROUP = {"hook": "split", "where": "split", "fwd": "split", "ask": "split", "result": "split", "quiz": "split", "arre": "split",
         "tip1": "split", "tip2": "split", "turn": "home", "lesson": "home", "galat": "home", "haan": "home", "cta": "cta", "loop": "loop"}

def _dec(room):
    im = room.copy(); d = ImageDraw.Draw(im); w = im.width
    d.rectangle((w - 260, 50, w - 90, 100), fill=(220, 50, 50), outline=OUT, width=5)
    d.text((w - 212, 56), "DEC", font=F("black", 36), fill=(255, 255, 255))
    # school bag + books on a shelf, to make it Pinky's study corner
    d.rounded_rectangle((w - 540, 210, w - 420, 300), 10, fill=(70, 120, 210), outline=OUT, width=5)
    for i, c in enumerate([(230, 80, 80), (90, 180, 110), (250, 190, 60)]):
        d.rectangle((w - 400 + i * 34, 200 + i * 6, w - 372 + i * 34, 300), fill=c, outline=OUT, width=4)
    return im
KROOM = _dec(PROOM)

# ---------------------------------------------------------------- Pinky (original character)
def pinky(d, cx, cy, s=1.0, talk=0.0, blink=False, mood="calm", t=0):
    r = 80 * s
    d.rounded_rectangle((cx - 120 * s, cy + 62 * s, cx + 120 * s, cy + 400 * s), int(60 * s), fill=SKY, outline=OUT, width=6)   # school shirt
    d.polygon([(cx - 40 * s, cy + 70 * s), (cx, cy + 105 * s), (cx + 40 * s, cy + 70 * s)], fill=(255, 255, 255), outline=OUT)   # collar
    d.polygon([(cx - 13 * s, cy + 100 * s), (cx + 13 * s, cy + 100 * s), (cx + 20 * s, cy + 230 * s), (cx, cy + 255 * s), (cx - 20 * s, cy + 230 * s)], fill=TIE, outline=OUT)
    d.rectangle((cx - 22 * s, cy + 52 * s, cx + 22 * s, cy + 92 * s), fill=SKIN2, outline=OUT, width=5)     # neck
    # two plaits with ribbons
    for sx in (-1, 1):
        px = cx + sx * r * 1.05
        for j in range(3): circ(d, px + sx * 6 * s, cy + (20 + j * 34) * s, 20 * s, HAIR)
        bx, by = px + sx * 6 * s, cy + 120 * s
        d.polygon([(bx, by), (bx - 30 * s, by - 18 * s), (bx - 30 * s, by + 18 * s)], fill=RIB, outline=OUT)
        d.polygon([(bx, by), (bx + 30 * s, by - 18 * s), (bx + 30 * s, by + 18 * s)], fill=RIB, outline=OUT)
        circ(d, bx, by, 8 * s, RIB, w=3)
    d.ellipse((cx - r * 1.08, cy - r * 1.12, cx + r * 1.08, cy + r * .6), fill=HAIR, outline=OUT, width=6)
    for sx in (-1, 1): circ(d, cx + sx * r * .97, cy + 8 * s, 17 * s, SKIN)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=SKIN, outline=OUT, width=6)
    # fringe
    d.chord((cx - r * 1.02, cy - r * 1.06, cx + r * 1.02, cy - r * .05), 180, 360, fill=HAIR, outline=OUT, width=5)
    for i in range(5): d.polygon([(cx - r * .9 + i * r * .45, cy - r * .5), (cx - r * .68 + i * r * .45, cy - r * .22), (cx - r * .46 + i * r * .45, cy - r * .5)], fill=HAIR)
    # cheeks
    for sx in (-1, 1): d.ellipse((cx + sx * 52 * s - 14 * s, cy + 22 * s, cx + sx * 52 * s + 14 * s, cy + 36 * s), fill=(245, 150, 150))
    # brows
    for sx in (-1, 1):
        lift = 10 * s if mood in ("wow", "boss") else 0
        tilt = (8 * s if mood == "pout" else (-6 * s if mood == "boss" else 0)) * (1 if sx < 0 else -1) * -1
        d.line((cx + sx * 16 * s, cy - 22 * s - lift + tilt, cx + sx * 46 * s, cy - 26 * s - lift), fill=HAIR, width=int(7 * s))
    # big eyes
    for sx in (-1, 1):
        ex, ey = cx + sx * 32 * s, cy + 2 * s
        if blink: d.line((ex - 11 * s, ey, ex + 11 * s, ey), fill=OUT, width=int(5 * s))
        elif mood == "boss": d.arc((ex - 12 * s, ey - 6 * s, ex + 12 * s, ey + 12 * s), 200, 340, fill=OUT, width=int(5 * s))
        else:
            d.ellipse((ex - 13 * s, ey - 15 * s, ex + 13 * s, ey + 15 * s), fill=OUT)
            d.ellipse((ex - 3 * s, ey - 10 * s, ex + 5 * s, ey - 2 * s), fill=(255, 255, 255))
    d.arc((cx - 8 * s, cy + 10 * s, cx + 8 * s, cy + 28 * s), 300, 120, fill=OUT, width=int(4 * s))
    if talk > .05:
        mo = 5 * s + 20 * s * talk; d.ellipse((cx - 18 * s, cy + 42 * s, cx + 18 * s, cy + 42 * s + mo), fill=(150, 36, 60), outline=OUT, width=int(4 * s))
    elif mood == "pout": d.ellipse((cx - 9 * s, cy + 44 * s, cx + 9 * s, cy + 58 * s), fill=(150, 36, 60), outline=OUT, width=int(4 * s))
    else: d.arc((cx - 22 * s, cy + 32 * s, cx + 22 * s, cy + 60 * s), 20, 160, fill=(150, 36, 60), width=int(6 * s))

CH = {"papa": papa, "bunty": bunty, "pinky": pinky}
SPK = {"papa": LN.PAPA, "bunty": LN.BUNTY, "pinky": LN.PINKY}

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
    fr.text((582, 291), "EP 8", F("black", 36), (255, 214, 80))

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

def leaf(d, cx, cy, s, col=(70, 170, 80), ang=0):
    pts = []
    for i in range(24):
        a = i / 24 * 2 * math.pi; x = math.cos(a) * 60 * s; y = math.sin(a) * 30 * s * (1 - .3 * math.cos(a))
        ca, sa = math.cos(ang), math.sin(ang); pts.append((cx + x * ca - y * sa, cy + x * sa + y * ca))
    d.polygon(pts, fill=col, outline=OUT); d.line((cx - 60 * s * math.cos(ang), cy - 60 * s * math.sin(ang), cx + 60 * s * math.cos(ang), cy + 60 * s * math.sin(ang)), fill=(30, 100, 40), width=max(1, int(4 * s)))

def sun(d, cx, cy, r, t):
    for i in range(10):
        a = i * math.pi / 5 + t * .8
        d.line((cx + math.cos(a) * r * 1.25, cy + math.sin(a) * r * 1.25, cx + math.cos(a) * r * 1.6, cy + math.sin(a) * r * 1.6), fill=(250, 170, 30), width=8)
    circ(d, cx, cy, r, (255, 210, 50))

def chat_box(fr, box, who, col, msg, fsz, k=1.0, cursor=False):
    shadowed(fr, box, 30, (255, 255, 255), outline=OUT, w=5)
    fr.d.rounded_rectangle((box[0] + 24, box[1] - 24, box[0] + 24 + 30 + fr.d.textlength(who, font=F("black", 32)) + 10, box[1] + 22), 23, fill=col)
    fr.text((box[0] + 44, box[1] - 20), who, F("black", 32), (255, 255, 255))
    fr.text((box[0] + 30, box[1] + 36), type_on(msg, k) + ("|" if cursor else ""), F("xb", fsz), OUT, spacing=8)

def scene(fr, t, R):
    compose(fr, t, R, draw, trans={"turn": "zoom", "cta": "iris", "loop": "whip", "*": "whip"},
            same=lambda a, b: GROUP[a] == GROUP[b])

def draw(fr, tag, t, L, R):
    fr.img = BGI.copy(); fr.d = ImageDraw.Draw(fr.img); header(fr, t)
    t0 = L.t0; g = GROUP[tag]
    if g in ("split", "cta", "loop"):
        k = eout(prog(t, .0, .3)) if tag == "hook" else 1
        pm = {"hook": "wow", "loop": "wow", "fwd": "pout", "result": "wow", "arre": "wow"}.get(tag, "calm")
        panel(fr, (PBOX[0] - (1 - k) * 1000, PBOX[1], PBOX[2] - (1 - k) * 1000, PBOX[3]), KROOM, [("pinky", 1.0, (230, 185), pm)], "PINKY · KANPUR", t, R)
        panel(fr, (BBOX[0] + (1 - k) * 1000, BBOX[1], BBOX[2] + (1 - k) * 1000, BBOX[3]), BROOM, [("bunty", 1.0, (230, 175), "calm")], "BUNTY · BENGALURU", t, R)
    if tag in ("hook", "loop"):
        say_bubble(fr, t, max(.06, t0 + .02), (440, 390, 985, 620), "AI se HOMEWORK\nkarwa do!!", F("black", 64), [(470, 560), (400, 600), (510, 590)])
        if tag == "hook" and t > t0 + 1.3:                    # homework pile
            for i in range(4):
                kk = eback(prog(t, t0 + 1.3 + i * .12, .25)); y = 650 - i * 22
                if kk > 0: fr.d.rounded_rectangle((760 - 90 * kk, y - 18 * kk, 760 + 90 * kk, y + 18 * kk), 6, fill=[(230, 80, 80), (90, 180, 110), (250, 190, 60), (70, 120, 210)][i], outline=OUT, width=4)
    elif tag == "where":
        say_bubble(fr, t, t0 + .05, (440, 760, 985, 950), "Par kal test mein\nAI baithega kya?", F("black", 52), [(470, 910), (400, 950), (510, 935)])
    elif tag == "fwd":
        say_bubble(fr, t, t0 + .05, (440, 390, 985, 610), "Photosynthesis\nkuch samajh\nnahi aata!", F("black", 54), [(470, 560), (400, 600), (510, 590)])
        for i in range(3):                                    # swirling question marks
            a = t * 2 + i * 2.1; x = 408 + math.cos(a) * 10; y = 450 + i * 66 + math.sin(a) * 10
            fr.text((x, y), "?", F("black", 60), MAROON)
    elif tag in ("ask", "result"):
        msg = "Step by step samjhao,\njaise Class 7 wale ko."
        k = 1 if tag != "ask" else prog(t, t0 + (L.t1 - t0) * .3, (L.t1 - t0) * .6)
        box = (440, 384, 990, 560) if tag == "ask" else (440, 384, 990, 520)
        chat_box(fr, box, "Pinky", RIB, msg, 44 if tag == "ask" else 36, k, tag == "ask" and int(t * 3) % 2)
        if tag == "result":
            kk = eback(prog(t, t0 + .1, .35)); y = 650 + (1 - kk) * 60
            reply = (150, y, 905, y + 380)
            shadowed(fr, reply, 34, (245, 238, 255), outline=PURPLE, w=6)
            fr.d.rounded_rectangle((reply[0] + 24, reply[1] - 26, reply[0] + 210, reply[1] + 24), 25, fill=PURPLE)
            fr.text((reply[0] + 44, reply[1] - 22), "AI reply", F("black", 34), (255, 255, 255))
            steps = ["1. Patta = plant ka kitchen", "2. Dhoop + paani + CO2", "3. Chlorophyll khaana banata", "4. Oxygen bahar nikalti"]
            for i, s_ in enumerate(steps):
                ts = t0 + .3 + i * (L.t1 - t0 - .4) / 4
                if t > ts: fr.text((reply[0] + 30, reply[1] + 40 + i * 78), s_, F("xb", 44), (60, 30, 130))
            sun(fr.d, 820, y + 70, 30, t)
            leaf(fr.d, 830, y + 300, .8, ang=-.5)
    elif tag in ("quiz", "arre"):
        chat_box(fr, (440, 384, 990, 520), "Pinky", RIB, "Ab mujhse\n5 sawaal poochho.", 40, 1 if tag == "arre" else prog(t, t0 + .5, (L.t1 - t0) * .5),
                 tag == "quiz" and int(t * 3) % 2)
        y = 640
        shadowed(fr, (150, y, 905, y + 370), 34, (245, 238, 255), outline=PURPLE, w=6)
        fr.d.rounded_rectangle((174, y - 26, 380, y + 24), 25, fill=PURPLE)
        fr.text((194, y - 22), "AI quiz", F("black", 34), (255, 255, 255))
        marks = [1, 1, 0, 1, 0]
        n = 5 if tag == "arre" else int(clamp((t - t0 - .6) / max(.5, L.t1 - t0 - .8)) * 5)
        for i in range(5):
            cx = 230 + i * 130; cy = y + 120
            circ(fr.d, cx, cy, 48, (255, 255, 255), w=5); fr.text((cx, cy), f"Q{i + 1}", F("black", 34), OUT, anchor="mm")
            if i < n or tag == "arre":
                ok = marks[i]; col = DGREEN if ok else RED
                circ(fr.d, cx, cy, 48, col, w=5)
                if ok: fr.d.line((cx - 20, cy, cx - 4, cy + 18, cx + 22, cy - 16), fill=(255, 255, 255), width=10)
                else:
                    fr.d.line((cx - 16, cy - 16, cx + 16, cy + 16), fill=(255, 255, 255), width=10); fr.d.line((cx - 16, cy + 16, cx + 16, cy - 16), fill=(255, 255, 255), width=10)
        if tag == "arre":
            kk = eback(prog(t, t0 + .2, .3))
            if kk > .1:
                fr.d.rounded_rectangle((190, y + 205, 190 + 560 * kk, y + 320), 30, fill=(255, 246, 200), outline=OUT, width=5)
                if kk > .8:
                    fr.text((215, y + 214), "Hint: Kaunsi gas", F("xb", 40), OUT)
                    fr.text((215, y + 262), "nikalti hai? O…", F("xb", 40), OUT)
            Confetti(30, 3).draw(fr.d, t, t0, y1=1040)
    elif tag in ("tip1", "tip2"):
        st1 = t0 + .05 if tag == "tip1" else R.T("tip1") + .05
        sticky(fr, t, st1, (95, 380, 760, 690), "1. Answer mat maango", "“Step by step\nsamjhao” bolo.", (255, 226, 90), -3,
               fonts=(F("black", 50), F("xb", 50)))
        if tag == "tip2":
            sticky(fr, t, t0 + .05, (250, 720, 905, 1030), "2. Phir bolo", "“Mujhse sawaal\npoochho.”", (170, 230, 255), 3,
                   fonts=(F("black", 50), F("xb", 50)))
    elif g == "home":
        z = 1 + .03 * prog(t, R.T("turn"), 4)
        pm = {"turn": "calm", "lesson": "star", "galat": "wow", "haan": "calm"}[tag]
        km = {"turn": "boss", "lesson": "calm", "galat": "boss", "haan": "boss"}[tag]
        panel(fr, FULL, KROOM.resize((950, 688)), [("papa", 1.25 * z, (300, 330), pm), ("pinky", 1.1 * z, (700, 360), km)], "KANPUR", t, R)
        if tag == "turn":
            say_bubble(fr, t, t0 + .1, (440, 384, 990, 560), "Papa, aapka test!\nPaudhe khaana\nkahan banate hain?", F("black", 44), [(700, 540), (720, 600), (760, 540)])
        elif tag == "lesson":
            say_bubble(fr, t, t0 + .05, (95, 384, 560, 520), "Aasaan hai!\nRASOI mein!", F("black", 54), [(250, 500), (290, 560), (320, 500)])
        elif tag == "galat":
            k2 = eback(prog(t, t0, .3)); f = HF(int(120 * max(.2, k2)), "bang")
            cx, cy = 560, 470
            fr.d.polygon([(cx + 300 * math.cos(a) * (1 if i % 2 else .78), cy + 95 * math.sin(a) * (1 if i % 2 else .78)) for i, a in enumerate([j * math.pi / 8 for j in range(16)])], fill=(255, 90, 90), outline=OUT)
            fr.text((cx, cy), "GALAT!", f, (255, 255, 255), anchor="mm", stroke=4, stroke_fill=OUT)
            kk = eback(prog(t, t0 + .5, .3))
            if kk > .1:
                fr.d.rounded_rectangle((530, 940, 530 + 380 * kk, 1020), 36, fill=GREEN, outline=OUT, width=5)
                if kk > .8:
                    leaf(fr.d, 590, 980, .45, ang=-.4); fr.text((632, 950), "Patton mein!", F("black", 42), DGREEN)
        else:
            say_bubble(fr, t, t0 + .05, (95, 384, 600, 560), "Bunty… meri bhi\nAI tuition\nlagwa de.", F("black", 48), [(250, 540), (290, 600), (320, 540)])
    if tag == "cta":
        Confetti(40, 2).draw(fr.d, t, t0)

def build(out):
    R = Reel(NAME, "story", LN.SHARMA8, tone="warm", seed=8)
    R.cap_style.update(fg=(255, 255, 255), hi=(255, 196, 60), bg=(30, 20, 22, 230))
    R.nat_speed = 1.12                      # Parler lines run ~59 s raw; pace up to land inside 35-55 s
    dur = R.build_audio(f"{out}/cache")
    R.nudge = dict(text="Chhote bhai-behen ko bhejo", icon="send", at=round(dur * .38, 2), bg=ORANGE, fg=(255, 255, 255))
    R.cta = dict(at=R.T("cta"), icon="send", head="Chhote ko bhejo", body="jo homework se\nbhaagte hain.", sub="Samajh maango.",
                 bg=(255, 255, 255), acc=ORANGE, fg=OUT, until=R.T("loop") - .05)
    stills = sorted([.3, 1.2] + [R.T(x) + .7 for x in ["where", "fwd", "ask", "result", "quiz", "arre", "tip1", "tip2", "turn", "lesson", "galat", "haan", "cta", "loop"]]
                    + [R.line("result").t1 - .3, R.line("quiz").t1 - .2, R.nudge["at"] + 1.0, dur - .2])
    return R, R.render(scene, out, stills=stills)

PREVIEW_STYLE = dict(fg=(255, 255, 255), hi=(255, 196, 60), bg=(30, 20, 22, 230))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out48"
    R, path = build(out)
    print(path, round(R.dur, 1), "s", "violations:", len(R.violations), R.violations[:15])
