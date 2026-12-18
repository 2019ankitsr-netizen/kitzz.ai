def music(S, TL, DUR, perc, flute, P1, P2):
    perc(S['twist'], S['recap'], 0.16, dens=2)
    perc(S['fly_south'], S['name'], 0.18, dens=1)
    perc(S['palani_name'], S['temple_now'], 0.14)
    perc(S['tonsure'], DUR, 0.18)
    flute(P1, 0.3, 0.10); flute(P2, S['upset'], 0.12); flute(P1, S['name'], 0.11)
    flute(P2, S['parvati_talk'], 0.12); flute(P1, S['temple_now'], 0.11); flute(P1, S['cta'], 0.10)

def sfxcues(S, TL, DUR, add, sfx, whoosh, pop, chime, thud, bell, sting, na, NUDGE):
    def w(shot, word):
        l = [x for x in TL if x['shot'] == shot][0]
        m = [t for t, x in l['words'] if x.lower().strip("'.,!?").startswith(word.lower())]
        return m[0] if m else l['start']
    add(sfx, 0.1, bell(), .4); add(sfx, 0.15, whoosh(1.2), .35); add(sfx, w('hook', 'Kyun'), pop(), .35)
    add(sfx, w('twist', 'sanyasi'), sting(), .35); add(sfx, w('twist', 'sanyasi'), whoosh(1.0), .4)
    add(sfx, w('recap', 'chakkar'), whoosh(0.8), .3); add(sfx, w('recap', 'jeet'), chime(), .4)
    add(sfx, S['upset'], whoosh(1.2, False), .5); add(sfx, S['upset'] + 1.3, thud(), .45); add(sfx, w('upset', 'naainsaafi'), sting(), .3)
    add(sfx, S['kartik_angry'], thud(), .35)
    add(sfx, S['fly_south'] + 0.1, whoosh(1.0), .55); add(sfx, w('fly_south', 'dakshin'), whoosh(1.0, False), .4); add(sfx, w('fly_south', 'utre'), thud(), .3)
    for word in ('mukut', 'gehne', 'mundwa', 'langoti'): add(sfx, w('renounce', word), pop(), .35)
    add(sfx, w('renounce', 'danda'), chime(), .45)
    add(sfx, w('name', 'Dandayudhapani'), bell(), .4)
    add(sfx, S['parents_follow'], whoosh(1.0, False), .3)
    add(sfx, w('parvati_talk', 'Tum'), chime(), .4)
    add(sfx, w('palani_name', 'Pazham'), pop(), .4); add(sfx, w('palani_name', 'Palani'), bell(), .45)
    add(sfx, w('temple_now', 'Woh'), chime(), .35)
    for k in range(4): add(sfx, w('tonsure', 'baal') + k*0.35, pop(), .25)
    for k in range(5): add(sfx, w('panchamrit', 'panchamrit') + k*0.3 + 0.55, pop(), .22)
    add(sfx, w('panchamrit', 'manaane'), chime(), .4)
    add(sfx, NUDGE, pop(), .35)
    for dt in (0, .3, .9): add(sfx, S['cta'] + dt, pop(), .35)
