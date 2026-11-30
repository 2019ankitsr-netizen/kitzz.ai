def music(S, TL, DUR, perc, flute, P1, P2):
    perc(S['family'], S['meet'], 0.18)
    perc(S['arrow_tree'], S['reveal'], 0.2, dens=1)
    perc(S['hilltop'], S['boon2'], 0.12)
    perc(S['cta'], DUR, 0.2)
    flute(P1, 0.3, 0.10)
    flute(P1, S['meet'], 0.08)
    flute(P2, S['reveal'] + 0.5, 0.13)
    flute(P2, S['boon2'], 0.12)
    flute(P1, S['temple'], 0.12)
    flute(P1, S['cta'] + 1.0, 0.10)

def sfxcues(S, TL, DUR, add, sfx, whoosh, pop, chime, thud, bell, sting, na, NUDGE):
    def w(line, word):
        l = [x for x in TL if x['shot'] == line][0]
        return [t for t, x in l['words'] if x.startswith(word)][0]
    add(sfx, 1.2, whoosh(0.8), .3)
    add(sfx, S['hook'] + 4.0, chime(), .3)
    add(sfx, S['who'] + 0.4, pop(), .4)
    add(sfx, w('family', 'Bheem'), pop(), .35); add(sfx, w('family', 'Ghatotkach'), pop(), .35)
    add(sfx, S['boon'] + 1.0, chime(), .4); add(sfx, S['boon'] + 1.2, bell(), .2)
    for k in range(3): add(sfx, S['arrows'] + 0.2 + k*1.4, whoosh(0.9), .35)
    add(sfx, w('arrows', 'doosra'), whoosh(1.2), .5)
    add(sfx, w('meet', 'Krishna'), chime(), .35)
    add(sfx, w('hide_leaf', 'chupke'), pop(), .25)
    add(sfx, S['arrow_tree'], whoosh(1.4), .55); add(sfx, w('arrow_tree', 'Phir'), whoosh(0.8, False), .35)
    for k in range(4): add(sfx, w('seesaw', ['jeetne', 'badlega', 'baar-baar', 'senayein'][k]), thud(), .35)
    add(sfx, S['reveal'] + 0.6, sting(), .3); add(sfx, S['reveal'] + 0.9, chime(), .45)
    add(sfx, S['hilltop'], bell(), .25)
    add(sfx, w('boon2', 'Shyam'), chime(), .45)
    add(sfx, S['temple'], bell(), .35); add(sfx, w('temple', 'haare'), pop(), .35)
    add(sfx, NUDGE, pop(), .35)
    for dt in (0, .3, .9): add(sfx, S['cta'] + dt, pop(), .35)
