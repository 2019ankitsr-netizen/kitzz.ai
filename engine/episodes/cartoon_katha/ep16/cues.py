def music(S, TL, DUR, perc, flute, P1, P2):
    perc(S['twist'], S['ayodhya'], 0.16, dens=2)
    perc(S['idea'], S['arrive'], 0.18, dens=2)
    perc(S['laugh'], S['reply'], 0.14, dens=1)
    perc(S['today'], DUR, 0.16)
    flute(P1, 0.3, 0.10); flute(P2, S['ayodhya'], 0.12); flute(P1, S['answer'], 0.11)
    flute(P2, S['arrive'], 0.12); flute(P1, S['hug'], 0.12); flute(P2, S['today'], 0.11); flute(P1, S['cta'], 0.10)

def sfxcues(S, TL, DUR, add, sfx, whoosh, pop, chime, thud, bell, sting, na, NUDGE):
    def w(shot, word):
        l = [x for x in TL if x['shot'] == shot][0]
        m = [t for t, x in l['words'] if x.lower().strip("'.,!?").startswith(word.lower())]
        return m[0] if m else l['start']
    add(sfx, 0.05, bell(), .45); add(sfx, 0.6, bell(), .3)
    add(sfx, w('hook', 'kyun'), pop(), .35); add(sfx, w('hook', 'poore'), whoosh(0.7), .35)
    add(sfx, w('twist', 'chutki'), chime(), .4); add(sfx, w('twist', 'Hanuman'), pop(), .35)
    add(sfx, S['ayodhya'], whoosh(1.2, False), .35); add(sfx, w('ayodhya', 'Hanuman'), pop(), .3)
    add(sfx, w('mirror', 'sindoor'), chime(), .4)
    add(sfx, w('ask', 'laal'), pop(), .35)
    add(sfx, w('answer', 'umr'), chime(), .35)
    add(sfx, w('think', 'chutki'), pop(), .35)
    add(sfx, w('idea', 'poore'), sting(), .35)
    add(sfx, w('cover', 'dibba'), whoosh(1.0), .45); add(sfx, w('cover', 'sir'), thud(), .35)
    add(sfx, S['arrive'], bell(), .35); add(sfx, w('arrive', 'Ram'), pop(), .3)
    add(sfx, S['laugh'], pop(), .3); add(sfx, w('laugh', 'Par'), thud(), .35)
    add(sfx, w('reply', 'maine'), pop(), .35)
    add(sfx, w('hug', 'gale'), chime(), .4)
    add(sfx, S['bless'], bell(), .4); add(sfx, w('bless', 'mushkil'), chime(), .35)
    add(sfx, S['today'], bell(), .35); add(sfx, w('today', 'chameli'), pop(), .35)
    add(sfx, w('moral', 'bas'), chime(), .4)
    add(sfx, NUDGE, pop(), .35)
    for dt in (0, .3, .9): add(sfx, S['cta'] + dt, pop(), .35)
