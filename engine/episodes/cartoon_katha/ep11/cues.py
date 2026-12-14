def music(S, TL, DUR, perc, flute, P1, P2):
    perc(S['twist'], S['create'], 0.16)
    perc(S['flood'], S['place_back'], 0.24, dens=2)
    perc(S['aarti'], DUR, 0.18)
    flute(P1, 0.3, 0.10); flute(P2, S['city_light'], 0.11); flute(P1, S['shiva_vow'], 0.11); flute(P2, S['moksha'], 0.12); flute(P1, S['cta'], 0.10)

def sfxcues(S, TL, DUR, add, sfx, whoosh, pop, chime, thud, bell, sting, na, NUDGE):
    def w(shot, word):
        l = [x for x in TL if x['shot'] == shot][0]
        m = [t for t, x in l['words'] if x.lower().startswith(word.lower())]
        return m[0] if m else l['start']
    add(sfx, 0.1, thud(), .45); add(sfx, 0.15, whoosh(1.2), .4); add(sfx, w('hook', 'Kyun'), pop(), .35)
    add(sfx, w('twist', 'Kashi'), bell(), .3); add(sfx, w('twist', 'dharti'), sting(), .3)
    add(sfx, S['trishul_reveal'], whoosh(1.2), .5); add(sfx, w('trishul_reveal', 'trishul'), chime(), .45)
    add(sfx, w('create', 'tej'), chime(), .4); add(sfx, w('city_light', 'Kashi'), bell(), .3)
    add(sfx, w('vishnu_tapas', 'mani'), chime(), .45); add(sfx, w('manikarnika_name', 'Manikarnika'), bell(), .3)
    add(sfx, w('flood', 'pralay'), thud(), .5); add(sfx, w('flood', 'pralay'), whoosh(1.4, False), .4)
    add(sfx, w('lift', 'trishul'), whoosh(1.0), .45); add(sfx, w('lift', 'utha'), thud(), .4)
    add(sfx, w('safe', 'surakshit'), chime(), .4); add(sfx, S['place_back'], whoosh(1.0, False), .3)
    add(sfx, S['shiva_vow'], bell(), .3); add(sfx, w('avimukt', 'Avimukt'), bell(), .3)
    add(sfx, w('taarak', 'Taarak'), chime(), .4); add(sfx, w('moksha', 'moksh'), chime(), .4)
    add(sfx, S['aarti'], bell(), .35); add(sfx, w('aarti', 'Har'), bell(), .3); add(sfx, w('aarti', 'Mahadev'), bell(), .3)
    add(sfx, NUDGE, pop(), .35)
    for dt in (0, .3, .9): add(sfx, S['cta'] + dt, pop(), .35)
