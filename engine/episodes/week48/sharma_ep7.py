"""Sharma Ghar AI Wala · Ep 7 · "Forward Fact Check" — STYLE: Video-Call Split (flat, thick outlines), copied from sharma_ep5.
Papa (Kanpur) believes Mausa ji's forward about a "chip in the new ₹2000 note"; Bunty (Bengaluru) asks AI "is this true? give sources"
and checks one official site. Twist: Papa fact-checks a hoax forward that Bunty himself sent."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from kit import *                      # noqa: F401,F403
import lines50 as LN
import sharma_ep5 as E5
from sharma_ep5 import (BGI, papa, bunty, mouth, blinking, PROOM, BROOM, PBOX, BBOX, FULL,
                        ORANGE, MAROON, TEAL, NAVY, PURPLE)

E5.LN = LN                              # ep5 panel() reads speakers from its LN module; same speaker ids here

def _dec(room):
    """Papa's wall calendar shows DEC (episode posts in December)."""
    im = room.copy(); d = ImageDraw.Draw(im); w = im.width
    d.rectangle((w - 260, 50, w - 90, 100), fill=(220, 50, 50), outline=OUT, width=5)
    d.text((w - 212, 56), "DEC", font=F("black", 36), fill=(255, 255, 255))
    return im
PROOM = _dec(PROOM)
NAME = "SharmaGhar_Ep7_ForwardFactCheck"
GREEN = (220, 248, 200); DGREEN = (40, 140, 70); RED = (225, 40, 48); GOLD = (244, 190, 52)
GROUP = {"hook": "split", "where": "split", "fwd": "split", "ask": "split", "result": "split", "arre": "split",
         "tip1": "split", "tip2": "split", "turn": "papa", "lesson": "papa", "haan": "bunty", "cta": "cta", "loop": "loop"}

def header(fr, t):
    fr.d.rounded_rectangle((65, 286, 545, 340), 27, fill=ORANGE, outline=OUT, width=4)
    fr.text((88, 291), "SHARMA GHAR · AI WALA", F("black", 36), (255, 255, 255))
    fr.d.rounded_rectangle((560, 286, 690, 340), 27, fill=OUT)
    fr.text((582, 291), "EP 7", F("black", 36), (255, 214, 80))

def say_bubble(fr, t, t0, box, txt, font, tail, fill=(255, 255, 255), col=OUT):
    """Ep5 bubble with auto-shrink so text always fits."""
    if t < t0: return
    x0, y0, x1, y1 = box; maxw = x1 - x0 - 64; sz = font.size
    fn = lambda z: F("black", z)
    while sz > 30 and (max(fr.d.textlength(r, font=fn(sz)) for r in txt.split("\n")) > maxw
                       or (sz + 8) * (txt.count("\n") + 1) > y1 - y0 - 40): sz -= 2
    k = eback(prog(t, t0, .28)); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    b = (cx - (cx - x0) * k, cy - (cy - y0) * k, cx + (x1 - cx) * k, cy + (y1 - cy) * k)
    bubble(fr, b, fill, tail if k > .8 else None)
    if k > .7: fr.text((x0 + 32, y0 + 20), txt, fn(sz), col, spacing=6)

def fwd_arrow(d, x, y, s=1.0, col=(120, 120, 120)):
    d.line((x, y + 14 * s, x + 18 * s, y + 4 * s, x + 30 * s, y + 4 * s), fill=col, width=int(5 * s))
    d.polygon([(x + 28 * s, y - 6 * s), (x + 42 * s, y + 4 * s), (x + 28 * s, y + 14 * s)], fill=col)

def forward_card(fr, t, t0, box, lines_, k_in=None):
    """Generic chat-style forwarded message (no app branding)."""
    if t < t0: return
    k = eback(prog(t, t0, .3)) if k_in is None else k_in
    x0, y0, x1, y1 = box; cy = (y0 + y1) / 2; h = (y1 - y0) * k
    b = (x0, cy - h / 2, x1, cy + h / 2)
    if k < .1: return
    shadowed(fr, b, 26, GREEN, outline=OUT, w=5)
    if k > .8:
        fwd_arrow(fr.d, x0 + 26, y0 + 22, 1.0)
        fr.text((x0 + 78, y0 + 12), "Forwarded many times", F("xb", 32), (110, 110, 110))
        yy = y0 + 62
        for txt, f, col in lines_:
            fr.text((x0 + 28, yy), txt, f, col); yy += f.size + 12

def chip_icon(d, cx, cy, s, t):
    d.rounded_rectangle((cx - 40 * s, cy - 40 * s, cx + 40 * s, cy + 40 * s), int(10 * s), fill=GOLD, outline=OUT, width=5)
    for i in range(4):
        o = -27 * s + i * 18 * s
        for sx in (-1, 1): d.line((cx + sx * 40 * s, cy + o, cx + sx * 56 * s, cy + o), fill=OUT, width=int(5 * s))
        for sy in (-1, 1): d.line((cx + o, cy + sy * 40 * s, cx + o, cy + sy * 56 * s), fill=OUT, width=int(5 * s))
    d.rounded_rectangle((cx - 18 * s, cy - 18 * s, cx + 18 * s, cy + 18 * s), int(4 * s), fill=(200, 140, 30), outline=OUT, width=3)

def scene(fr, t, R):
    compose(fr, t, R, draw, trans={"turn": "zoom", "haan": "whip", "cta": "iris", "loop": "whip", "*": "whip"},
            same=lambda a, b: GROUP[a] == GROUP[b])

def draw(fr, tag, t, L, R):
    fr.img = BGI.copy(); fr.d = ImageDraw.Draw(fr.img); header(fr, t)
    t0 = L.t0; g = GROUP[tag]
    if g in ("split", "cta", "loop"):
        k = eout(prog(t, .0, .3)) if tag == "hook" else 1
        pm = {"hook": "wow", "fwd": "wow", "loop": "wow", "arre": "wow"}.get(tag, "calm")
        E5.panel(fr, (PBOX[0] - (1 - k) * 1000, PBOX[1], PBOX[2] - (1 - k) * 1000, PBOX[3]), PROOM, "papa", "PAPA · KANPUR", t, R, mood=pm)
        E5.panel(fr, (BBOX[0] + (1 - k) * 1000, BBOX[1], BBOX[2] + (1 - k) * 1000, BBOX[3]), BROOM, "bunty", "BUNTY · BENGALURU", t, R)
    if tag in ("hook", "loop"):
        say_bubble(fr, t, max(.06, t0 + .02), (470, 395, 975, 610), "Naye ₹2000 note\nmein CHIP!!", F("black", 66), [(500, 560), (430, 600), (540, 590)])
        if t > max(.06, t0 + .02) + .25:
            chip_icon(fr.d, 915, 548 + math.sin(t * 8) * 4, .55, t)
    elif tag == "where":
        say_bubble(fr, t, t0 + .05, (470, 770, 900, 930), "Papa, ye\nkahan padha?", F("black", 56), [(500, 900), (430, 940), (540, 925)])
    elif tag == "fwd":
        forward_card(fr, t, t0 + .1, (430, 384, 990, 646),
                     [("Naye ₹2000 note mein", F("xb", 40), OUT), ("GPS CHIP lagi hai!", F("black", 50), RED), ("100% SACH. Sabko bhejo!!", F("xb", 36), OUT)])
        if t > t0 + .9:
            kk = eback(prog(t, t0 + .9, .3))
            fr.d.rounded_rectangle((470, 770, 470 + 400 * kk, 850), 40, fill=(255, 255, 255), outline=OUT, width=5)
            if kk > .8: fr.text((496, 780), "— Mausa ji", F("black", 48), MAROON)
    elif tag in ("ask", "result"):
        msg = "Kya ye sach hai?\nSource ke saath batao."
        k = 1 if tag != "ask" else prog(t, t0 + (L.t1 - t0) * .35, (L.t1 - t0) * .55)
        box = (440, 384, 990, 600) if tag == "ask" else (440, 384, 990, 540)
        fsz = 48 if tag == "ask" else 38
        shadowed(fr, box, 30, (255, 255, 255), outline=OUT, w=5)
        fr.d.rounded_rectangle((box[0] + 24, box[1] - 24, box[0] + 170, box[1] + 22), 23, fill=TEAL)
        fr.text((box[0] + 44, box[1] - 20), "Bunty", F("black", 32), (255, 255, 255))
        fr.text((box[0] + 30, box[1] + 36), type_on(msg, k) + ("|" if tag == "ask" and int(t * 3) % 2 else ""), F("xb", fsz), OUT, spacing=8)
        if tag == "result":
            kk = eback(prog(t, t0 + .1, .35)); y = 680 + (1 - kk) * 60
            reply = (180, y, 905, y + 350)
            shadowed(fr, reply, 34, (245, 238, 255), outline=PURPLE, w=6)
            fr.d.rounded_rectangle((reply[0] + 24, reply[1] - 26, reply[0] + 210, reply[1] + 24), 25, fill=PURPLE)
            fr.text((reply[0] + 44, reply[1] - 22), "AI reply", F("black", 34), (255, 255, 255))
            fr.text((reply[0] + 30, reply[1] + 34), "Sach nahi hai.", F("black", 54), RED)
            for i, s_ in enumerate(["Ye afwaah 2016 se", "ghoom rahi hai.", "RBI ne tabhi mana kiya tha."]):
                fr.text((reply[0] + 30, reply[1] + 104 + i * 54), s_, F("xb", 44), (60, 30, 130))
            if t > t0 + (L.t1 - t0) * .5:
                k3 = eback(prog(t, t0 + (L.t1 - t0) * .5, .3))
                fr.d.rounded_rectangle((reply[0] + 30, reply[1] + 274, reply[0] + 30 + 300 * k3, reply[1] + 330), 28, fill=(225, 215, 255), outline=PURPLE, width=4)
                if k3 > .8: fr.text((reply[0] + 52, reply[1] + 280), "Source: RBI", F("black", 36), PURPLE)
    elif tag == "arre":
        say_bubble(fr, t, t0 + .05, (470, 395, 975, 615), "Mausa ji toh\npoore mohalle ko\nbhej chuke!", F("black", 54), [(500, 560), (430, 600), (540, 590)])
        for i in range(5):                                   # forwards flying out
            a = (t - t0) * 1.4 - i * .18
            if 0 < a < 1:
                x = 160 + 760 * a; y = 760 - 90 * math.sin(a * math.pi) + i * 30
                if x < 900: fwd_arrow(fr.d, x, y, 1.6, (40, 140, 70))
    elif tag in ("tip1", "tip2"):
        st1 = t0 + .05 if tag == "tip1" else R.T("tip1") + .05
        sticky(fr, t, st1, (95, 380, 720, 690), "1. AI se poocho", "“Sach hai kya?\nSource do.”", (255, 226, 90), -3,
               fonts=(F("black", 52), F("xb", 50)))
        if tag == "tip2":
            sticky(fr, t, t0 + .05, (250, 720, 905, 1030), "2. Sarkari site check", "Jaise PIB\nFact Check.", (170, 230, 255), 3,
                   fonts=(F("black", 46), F("xb", 50)))
    elif g == "papa":
        z = 1 + .04 * prog(t, t0, 3)
        E5.panel(fr, FULL, PROOM.resize((950, 688)), "papa", "PAPA · KANPUR", t, R, s=1.55 * z, mood="calm", head=(290, 250))
        if tag == "turn":
            say_bubble(fr, t, t0 + .1, (520, 420, 980, 620), "Ab ye wala\nbhi check kar.", F("black", 58), [(540, 580), (470, 630), (590, 610)])
        else:
            forward_card(fr, t, t0 + .1, (515, 410, 990, 745),
                         [("Aaj raat 12 baje", F("xb", 44), OUT), ("phone door rakho,", F("xb", 44), OUT),
                          ("space se", F("black", 48), RED), ("radiation aayega!", F("black", 48), RED)])
            k2 = prog(t, t0 + (L.t1 - t0) * .55, .25)
            if k2 > 0:
                kk = eback(k2); y = 905
                fr.d.rounded_rectangle((110, y, 110 + 790 * kk, y + 110), 30, fill=(255, 250, 236), outline=OUT, width=6)
                if kk > .8:
                    fr.text((140, y + 18), "Bheja kisne?", F("xb", 50), OUT)
                    if t > t0 + (L.t1 - t0) * .82: fr.text((520, y + 4), "TUNE!", HF(84, "bang"), MAROON)
    elif g == "bunty":
        E5.panel(fr, FULL, BROOM.resize((950, 688)), "bunty", "BUNTY · BENGALURU", t, R, s=1.6, mood="sheepish", head=(300, 300))
        say_bubble(fr, t, t0 + .1, (530, 395, 985, 655), "Woh toh\nmazaak tha\nPapa…", F("black", 58), [(550, 610), (480, 660), (600, 640)])
    if tag == "cta":
        Confetti(40, 2).draw(fr.d, t, t0)

def build(out):
    R = Reel(NAME, "story", LN.SHARMA7, tone="warm", seed=7)
    R.cap_style.update(fg=(255, 255, 255), hi=(255, 196, 60), bg=(30, 20, 22, 230))
    dur = R.build_audio(f"{out}/cache")
    R.nudge = dict(text="Forward uncle ko bhejo", icon="send", at=round(dur * .38, 2), bg=ORANGE, fg=(255, 255, 255))
    R.cta = dict(at=R.T("cta"), icon="send", head="Uncle ko bhejo", body="jo sab kuch\nforward karte hain.", sub="Pehle check, phir forward.",
                 bg=(255, 255, 255), acc=ORANGE, fg=OUT, until=R.T("loop") - .05)
    stills = sorted([.3, 1.2] + [R.T(x) + .7 for x in ["where", "fwd", "ask", "result", "arre", "tip1", "tip2", "turn", "lesson", "haan", "cta", "loop"]]
                    + [R.line("lesson").t1 - .2, R.line("result").t1 - .3, R.nudge["at"] + 1.0, dur - .2])
    return R, R.render(scene, out, stills=stills)

PREVIEW_STYLE = dict(fg=(255, 255, 255), hi=(255, 196, 60), bg=(30, 20, 22, 230))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out48"
    R, path = build(out)
    print(path, round(R.dur, 1), "s", "violations:", len(R.violations), R.violations[:15])
