def music(S, TL, DUR, perc, flute, P1, P2):
    perc(S['twist'], S['shilad'], 0.16, dens=2)
    perc(S['yagya'], S['river'], 0.16, dens=1)
    perc(S['shiva_appear'], S['facing'], 0.18, dens=2)
    perc(S['today'], DUR, 0.15)
    flute(P1, 0.3, 0.10); flute(P2, S['shilad'], 0.12); flute(P1, S['river'], 0.12)
    flute(P2, S['transform'], 0.12); flute(P1, S['dhyan'], 0.11); flute(P2, S['aarti'], 0.12); flute(P1, S['cta'], 0.10)

def sfxcues(S, TL, DUR, add, sfx, whoosh, pop, chime, thud, bell, sting, na, NUDGE):
    def w(shot, word):
        l = [x for x in TL if x['shot'] == shot][0]
        m = [t for t, x in l['words'] if x.lower().strip("'.,!?").startswith(word.lower())]
        return m[0] if m else l['start']
    add(sfx, 0.1, bell(), .4); add(sfx, w('hook', 'kaan'), chime(), .35); add(sfx, w('hook', 'kyun'), pop(), .35)
    add(sfx, w('twist', 'seedhe'), whoosh(1.0), .35); add(sfx, w('twist', 'Mahadev'), bell(), .35)
    add(sfx, S['shilad'], whoosh(1.2, False), .3); add(sfx, w('shilad', 'kabhi'), pop(), .3)
    add(sfx, w('tapas', 'prasann'), chime(), .4); add(sfx, w('tapas', 'putra'), pop(), .3)
    add(sfx, S['yagya'], whoosh(1.0), .35); add(sfx, w('yagya', 'baalak'), chime(), .4); add(sfx, w('yagya', 'Nandi'), bell(), .35)
    add(sfx, w('prophecy', 'aath'), sting(), .35); add(sfx, w('prophecy', 'aath'), thud(), .4)
    add(sfx, S['river'], whoosh(1.4, False), .25)
    add(sfx, S['shiva_appear'], chime(), .45); add(sfx, w('shiva_appear', 'hamesha'), bell(), .35)
    add(sfx, w('transform', 'haar'), pop(), .3); add(sfx, w('transform', 'ban'), chime(), .45); add(sfx, w('transform', 'vahan'), pop(), .3)
    add(sfx, S['facing'], bell(), .3); add(sfx, w('facing', 'aankhen'), pop(), .3)
    add(sfx, w('dhyan', 'jaga'), thud(), .3)
    add(sfx, w('devas', 'khulte'), chime(), .4); add(sfx, w('devas', 'Mahadev'), whoosh(0.8), .3)
    add(sfx, w('today', 'manokaamna'), chime(), .35)
    for k in range(6): add(sfx, w('aarti', 'diye') + k*0.3, pop(), .18)
    add(sfx, w('aarti', 'aarti'), bell(), .35); add(sfx, w('aarti', 'Nandi'), whoosh(0.8), .3)
    add(sfx, S['newyear'], bell(), .35); add(sfx, w('newyear', 'kya'), pop(), .35)
    add(sfx, NUDGE, pop(), .35)
    for dt in (0, .3, .9): add(sfx, S['cta'] + dt, pop(), .35)
