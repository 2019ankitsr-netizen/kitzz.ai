def music(S, TL, DUR, perc, flute, P1, P2):
    perc(S['twist'], S['seven_hills'], 0.18, dens=2)
    perc(S['ask_land'], S['grant'], 0.14)
    perc(S['incomplete'], DUR, 0.18)
    flute(P1, 0.3, 0.10); flute(P2, S['seven_hills'], 0.11); flute(P1, S['search'], 0.11); flute(P2, S['grant'], 0.12); flute(P1, S['cta'], 0.10)

def sfxcues(S, TL, DUR, add, sfx, whoosh, pop, chime, thud, bell, sting, na, NUDGE):
    def w(shot, word):
        l = [x for x in TL if x['shot'] == shot][0]
        m = [t for t, x in l['words'] if x.lower().startswith(word.lower())]
        return m[0] if m else l['start']
    add(sfx, 0.1, bell(), .4); add(sfx, 0.15, whoosh(1.2), .35); add(sfx, w('hook', 'Kyun'), pop(), .35)
    add(sfx, w('twist', 'Varaha'), sting(), .35); add(sfx, w('twist', 'Varaha'), whoosh(1.2), .4)
    add(sfx, S['ocean_earth'], whoosh(1.4, False), .4); add(sfx, w('ocean_earth', 'samudra'), thud(), .4)
    add(sfx, w('varaha_lift', 'Varaha'), chime(), .4); add(sfx, w('varaha_lift', 'upar'), whoosh(1.0), .45); add(sfx, w('varaha_lift', 'utha'), chime(), .4)
    add(sfx, S['seven_hills'], bell(), .3); add(sfx, w('seven_hills', 'bas'), chime(), .35)
    add(sfx, w('srinivasa_arrive', 'Srinivas'), chime(), .4)
    add(sfx, S['search'], pop(), .3); add(sfx, w('search', 'jagah'), pop(), .3)
    add(sfx, w('varaha_price', 'badle'), sting(), .3)
    add(sfx, w('no_money', 'vachan'), bell(), .35)
    add(sfx, w('vow', 'darshan'), pop(), .35); add(sfx, w('vow', 'bhog'), pop(), .35)
    add(sfx, w('grant', 'jagah'), chime(), .45); add(sfx, S['grant'] + 0.6, whoosh(1.2), .35)
    add(sfx, w('temple_now', 'Shri'), bell(), .35)
    add(sfx, w('incomplete', 'adhoori'), sting(), .3)
    add(sfx, S['naivedya'], bell(), .3); add(sfx, w('naivedya', 'Varaha'), chime(), .4)
    add(sfx, NUDGE, pop(), .35)
    for dt in (0, .3, .9): add(sfx, S['cta'] + dt, pop(), .35)
