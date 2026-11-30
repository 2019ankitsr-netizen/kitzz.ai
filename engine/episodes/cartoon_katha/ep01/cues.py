def music(S, TL, DUR, perc, flute, P1, P2):
    perc(S['narad_arrive'], S['fly'], 0.18)
    perc(S['fly'], S['circle'], 0.24, dens=1)
    perc(S['circle'], S['moral'], 0.16)
    perc(S['leave'], S['cta'], 0.12)
    perc(S['cta'], DUR, 0.22)
    flute(P1, 0.4, 0.10)
    flute(P1, S['narad_talk'], 0.08)
    flute(P2, S['ganesh_talk'], 0.12)
    flute(P2, S['moral'] + 0.2, 0.14); flute(P1, S['moral'] + 6.5, 0.10)
    flute(P1, S['cta'], 0.12)

def sfxcues(S, TL, DUR, add, sfx, whoosh, pop, chime, thud, bell, sting, na, NUDGE):
    add(sfx, 0.1, whoosh(1.2), .5); add(sfx, 2.25, whoosh(1.2), .35)
    add(sfx, S['narad_arrive'] - 0.9, pop(), .4)  # qmark at end of hook2
    add(sfx, S['narad_arrive'] + 3.0, chime(), .35)
    add(sfx, S['narad_talk'] + 0.1, chime(), .15)
    add(sfx, S['fly'] + 0.15, whoosh(1.0), .6); add(sfx, S['fly'] + 1.25, whoosh(0.9, False), .45)
    add(sfx, NUDGE, pop(), .35)
    for k in range(14): add(sfx, S['circle'] + 1.5 + k*0.31, na(), .12)
    add(sfx, S['give_fruit'] + 1.4, whoosh(0.6), .25); add(sfx, S['give_fruit'] + 3.0, chime(), .4)
    add(sfx, S['return'], whoosh(1.2, False), .55); add(sfx, S['return'] + 1.2, thud(), .5)
    add(sfx, S['kartik_shock'] + 1.25, sting(), .35)
    add(sfx, S['moral'], bell(), .3)
    kq = [w for w in TL[16]['words'] if w[1].startswith('Kahan')][0][0]
    add(sfx, kq, pop(), .4)
    for k, dt in enumerate([0, .3, .9]): add(sfx, S['cta'] + dt, pop(), .35)
