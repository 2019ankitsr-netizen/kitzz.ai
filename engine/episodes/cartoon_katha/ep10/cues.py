def music(S, TL, DUR, perc, flute, P1, P2):
    perc(S['rameshwaram'], S['turtle'], 0.16)
    perc(S['war'], S['krishna_ask'], 0.24, dens=2)
    perc(S['gita'], DUR, 0.16)
    flute(P1, 0.3, 0.10); flute(P2, S['turtle'], 0.11); flute(P1, S['explain'], 0.11); flute(P2, S['moral'], 0.12); flute(P1, S['cta'], 0.10)

def sfxcues(S, TL, DUR, add, sfx, whoosh, pop, chime, thud, bell, sting, na, NUDGE):
    def w(shot, word):
        l = [x for x in TL if x['shot'] == shot][0]
        m = [t for t, x in l['words'] if x.lower().startswith(word.lower())]
        return m[0] if m else l['start']
    add(sfx, 0.15, bell(), .3); add(sfx, w('hook', 'Hanuman'), chime(), .3); add(sfx, w('hook', 'kyun'), pop(), .35)
    add(sfx, w('twist', 'jalkar'), whoosh(1.0), .45); add(sfx, w('twist', 'raakh'), sting(), .35)
    add(sfx, S['rameshwaram'], whoosh(0.8), .3); add(sfx, w('rameshwaram', 'Rameshwaram'), bell(), .25)
    add(sfx, w('setu', 'ghamand'), sting(), .3)
    add(sfx, S['monkey'], pop(), .3)
    add(sfx, S['challenge'], pop(), .3)
    for k in range(5): add(sfx, S['build'] + 0.3 + k*0.35, whoosh(0.4), .3)
    add(sfx, w('break', 'toot'), thud(), .6); add(sfx, w('break', 'toot') + 0.1, whoosh(0.9, up=False), .45)
    add(sfx, w('rebuild', 'Krishna'), chime(), .35)
    add(sfx, w('hold', 'hila'), thud(), .35)
    add(sfx, w('turtle', 'vishaal'), sting(), .3); add(sfx, w('turtle', 'vishaal') + 0.2, chime(), .3)
    add(sfx, S['reveal'], bell(), .3); add(sfx, w('reveal', 'Hanuman'), whoosh(1.0), .4); add(sfx, w('reveal', 'Hanuman') + 0.4, chime(), .35)
    add(sfx, w('promise', 'jhande'), pop(), .35)
    for k in range(6): add(sfx, S['war'] + 0.4 + k*0.55, thud(), .3)
    add(sfx, w('krishna_ask', 'pehle'), pop(), .3)
    add(sfx, w('dismount', 'Hanuman'), chime(), .4)
    add(sfx, S['burn'], whoosh(1.4), .55); add(sfx, S['burn'] + 0.1, thud(), .5)
    add(sfx, S['moral'], bell(), .3)
    add(sfx, w('gita', 'Gita'), chime(), .35); add(sfx, w('gita', 'bees'), bell(), .3)
    add(sfx, NUDGE, pop(), .35)
    for dt in (0, .3, .9): add(sfx, S['cta'] + dt, pop(), .35)
