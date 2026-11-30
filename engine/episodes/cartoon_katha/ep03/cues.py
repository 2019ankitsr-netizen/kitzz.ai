def music(S, TL, DUR, perc, flute, P1, P2):
    perc(S['debate'], S['shiva_appear'], 0.16)
    perc(S['birth'], S['wander'], 0.22)
    perc(S['today'], DUR, 0.16)
    flute(P1, 0.3, 0.10); flute(P2, S['kashi_enter'], 0.13); flute(P1, S['shiva_order'], 0.11); flute(P1, S['cta'], 0.10)

def sfxcues(S, TL, DUR, add, sfx, whoosh, pop, chime, thud, bell, sting, na, NUDGE):
    def w(shot, word):
        l = [x for x in TL if x['shot'] == shot][0]
        m = [t for t, x in l['words'] if x.lower().startswith(word.lower())]
        return m[0] if m else l['start']
    add(sfx, 0.2, bell(), .3)
    add(sfx, S['kotwal'], sting(), .25); add(sfx, w('reveal', 'Par'), pop(), .35)
    add(sfx, w('pillar', 'aag'), whoosh(1.2), .5); add(sfx, S['search'], whoosh(1.0, False), .3)
    add(sfx, S['shiva_appear'], sting(), .3); add(sfx, w('shiva_appear', 'stambh'), chime(), .4)
    add(sfx, w('birth', 'janme'), thud(), .5); add(sfx, w('birth', 'janme'), whoosh(0.8), .4)
    add(sfx, w('strike', 'vaar') + 0.2, thud(), .5); add(sfx, w('strike', 'vaar') + 0.2, chime(), .3)
    add(sfx, w('stuck', 'peeche'), sting(), .3)
    add(sfx, w('kashi_enter', 'kapaal'), chime(), .45); add(sfx, S['kapal_mochan'], bell(), .3)
    add(sfx, S['shiva_order'], bell(), .25); add(sfx, S['jayanti'], bell(), .3)
    add(sfx, NUDGE, pop(), .35)
    for dt in (0, .3, .9): add(sfx, S['cta'] + dt, pop(), .35)
