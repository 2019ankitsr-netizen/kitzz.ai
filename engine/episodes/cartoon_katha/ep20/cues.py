def music(S, TL, DUR, perc, flute, P1, P2):
    perc(S['twist'], S['village'], 0.15, dens=1)
    perc(S['flood'], S['shepherds'], 0.18, dens=2)
    perc(S['redstream'], S['dream'], 0.16, dens=2)
    perc(S['promise'], S['today'], 0.15, dens=1)
    perc(S['evening'], DUR, 0.15)
    flute(P1, 0.3, 0.10); flute(P2, S['village'], 0.11); flute(P1, S['dream'], 0.12)
    flute(P2, S['sky_roof'], 0.12); flute(P1, S['today'], 0.12); flute(P2, S['evening'], 0.12); flute(P1, S['cta'], 0.10)

def sfxcues(S, TL, DUR, add, sfx, whoosh, pop, chime, thud, bell, sting, na, NUDGE):
    def w(shot, word):
        l = [x for x in TL if x['shot'] == shot][0]
        m = [t for t, x in l['words'] if x.lower().strip("'.,!?").startswith(word.lower())]
        return m[0] if m else l['start']
    add(sfx, 0.1, bell(), .4); add(sfx, 0.35, whoosh(0.8), .3); add(sfx, w('hook', 'darwaaze'), pop(), .3)
    add(sfx, w('hook', 'taala'), thud(), .35); add(sfx, w('hook', 'aakhir'), pop(), .3)
    add(sfx, w('twist', 'rakhwaali'), pop(), .3); add(sfx, w('twist', 'Shani'), sting(), .35); add(sfx, w('twist', 'Shani'), bell(), .35)
    add(sfx, w('village', 'Shingnapur'), chime(), .3); add(sfx, w('village', 'Maharashtra'), pop(), .3); add(sfx, w('village', 'kaise'), pop(), .3)
    add(sfx, S['flood'], whoosh(1.6, False), .35); add(sfx, w('flood', 'baadh'), whoosh(1.4, False), .4); add(sfx, w('flood', 'shila'), thud(), .45)
    add(sfx, w('shepherds', 'charwaahe'), pop(), .3); add(sfx, w('shepherds', 'chhua'), thud(), .35)
    add(sfx, w('redstream', 'laal'), sting(), .4); add(sfx, w('redstream', 'behne'), chime(), .3)
    add(sfx, S['shock'], pop(), .35); add(sfx, w('shock', 'aam'), thud(), .3)
    t0 = w('dream', 'diye')
    for k in range(6): add(sfx, t0 + k*0.18, chime(), .12)
    add(sfx, w('dream', 'sapne'), whoosh(1.2), .3); add(sfx, w('dream', 'Shani'), bell(), .35)
    add(sfx, S['shani_says'], chime(), .4); add(sfx, w('shani_says', 'pooja'), bell(), .3); add(sfx, w('shani_says', 'tel'), pop(), .3)
    add(sfx, w('offer', 'mandir'), pop(), .3)
    add(sfx, w('sky_roof', 'chhat'), thud(), .3); add(sfx, w('sky_roof', 'aasmaan'), chime(), .45); add(sfx, w('sky_roof', 'aasmaan') + 0.2, bell(), .35)
    add(sfx, w('promise', 'darwaazon'), whoosh(1.0), .3); add(sfx, w('promise', 'raksha'), bell(), .45)
    add(sfx, w('today', 'khule'), chime(), .35); add(sfx, w('today', 'bina'), pop(), .3)
    add(sfx, w('doors_today', 'darwaaze'), pop(), .3); add(sfx, w('doors_today', 'darwaaze') + 0.25, pop(), .3); add(sfx, w('doors_today', 'darwaaze') + 0.5, pop(), .3)
    for k in range(10): add(sfx, S['evening'] + 0.2 + k*0.22, chime(), .1)
    add(sfx, w('evening', 'tel'), pop(), .3); add(sfx, w('evening', 'bharosa'), bell(), .4)
    add(sfx, NUDGE, pop(), .35)
    for dt in (0, .3, .9): add(sfx, S['cta'] + dt, pop(), .35)
