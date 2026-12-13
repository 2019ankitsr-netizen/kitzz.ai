def journey_grid(c, tau, T):
    n = 22; span = durs['journey'] * 0.8
    for i in range(n):
        r_, j = divmod(i, 6); cols = 6 if r_ < 3 else 4
        x = 540 + (j - (cols - 1) / 2) * 148; y = 400 + r_ * 140
        t0 = 0.15 + span * i / (n - 1)
        if tau < t0:
            p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=4, Color=C(INK, 70 * clamp(tau / 0.3))); c.drawCircle(x, y, 50, p)
        else:
            badge(c, str(i + 1), None, x, y, 50, alpha=clamp((tau - t0) / 0.15), scale=0.8 + 0.2 * back((tau - t0) / 0.3))
        rec(x - 50, y - 50, x + 50, y + 50, 'day')

def scene(c, i, tau, T):
    k = KEYS[i]
    if k == 'hook':
        headline(c, EP['title'][0], tau, 0.0, 345, 84, RED); headline(c, EP['title'][1], tau, 0.2, 455, 78, INK)
        motif(c, 'diya', tau, T, y=780, s=1.1)
    elif k == 'journey':
        journey_grid(c, tau, T); chips_row(c, k, EP[k]['chips'], tau, y=990)
    elif k == 'recite':
        card(c, k, tau); diya(Ink(c, tau), 520, 1040, 0.9, 0.2, 0.7, T)
        tag(c, "शुरुआत से अंत तक", 560, 395, tau, 0.1, size=42, bg=GOLDL, out=2.6)
    elif k in ('thanks', 'ins'):
        d = EP[k]
        tag(c, d['head'], 560, 345, tau, 0.15, size=52, bg=CREAM if k != 'ins' else RED, fg=INK if k != 'ins' else CREAM)
        motif(c, d['motif'], tau, T, y=690, s=1.0, t0=0.05, t1=0.95)
        chips_row(c, k, d['chips'], tau)
    elif k == 'ask':
        headline(c, EP[k]['head'], tau, 0.0, 350, 84, RED)
        for j, (t, w) in enumerate(EP[k]['chips']):
            tag(c, t, 540, 540 + j * 150, tau, cue(k, w), size=64, bg=[GOLDL, CREAM, SAF][j], maxw=700)
        t0 = cue(k, 'कमेंट')
        if tau >= t0:
            bl = 1 + 0.06 * math.sin(T * 9)
            r = chip(c, "कमेंट में लिखिए", 540, 985, 60, RED, CREAM, clamp((tau - t0) / 0.2), scale=(0.8 + 0.2 * back((tau - t0) / 0.3)) * bl)
            rec(540 + r.left() * 1.1, 985 + r.top() * 1.1, 540 + r.right() * 1.1, 985 + r.bottom() * 1.1, 'comment')
    elif k == 'cta':
        hanuman_at(c, tau, T)
        ch = chunks(k, CAPS[k]); a, b = EP['cta_chips']
        mid = ch[-1][0] if len(ch) > 1 else durs[k] * 0.6
        bl = 1 + 0.05 * math.sin(T * 9)
        if tau < mid + 0.2:
            al = clamp((tau - 0.3) / 0.15) * (1 - clamp((tau - mid) / 0.2))
            if al > 0:
                r = chip(c, a, 560, 345, 60, RED, CREAM, al, scale=(0.8 + 0.2 * back((tau - 0.3) / 0.3)) * bl)
                rec(560 + r.left() * 1.1, 345 + r.top() * 1.1, 560 + r.right() * 1.1, 345 + r.bottom() * 1.1, 'follow')
        tag(c, b, 560, 345, tau, mid, size=56, bg=GOLDL)
