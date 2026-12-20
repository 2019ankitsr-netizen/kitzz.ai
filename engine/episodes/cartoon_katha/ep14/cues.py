def music(S, TL, DUR, perc, flute, P1, P2):
    perc(S['twist'], S['meditate'], 0.16, dens=2)
    perc(S['angry'], S['riddhi_siddhi'], 0.18, dens=2)
    perc(S['counter'], S['sorry'], 0.16, dens=1)
    perc(S['today'], DUR, 0.16)
    flute(P1, 0.3, 0.10); flute(P2, S['meditate'], 0.12); flute(P1, S['proposal'], 0.11)
    flute(P2, S['riddhi_siddhi'], 0.12); flute(P1, S['sorry'], 0.12); flute(P2, S['today'], 0.11); flute(P1, S['cta'], 0.10)

def sfxcues(S, TL, DUR, add, sfx, whoosh, pop, chime, thud, bell, sting, na, NUDGE):
    def w(shot, word):
        l = [x for x in TL if x['shot'] == shot][0]
        m = [t for t, x in l['words'] if x.lower().strip("'.,!?").startswith(word.lower())]
        return m[0] if m else l['start']
    add(sfx, 0.1, bell(), .4); add(sfx, w('hook', 'Tulsi') - 0.3, whoosh(0.8), .35)
    add(sfx, w('hook', 'nahi'), thud(), .4); add(sfx, w('hook', 'kyun'), pop(), .35)
    add(sfx, w('twist', 'shraap'), sting(), .4); add(sfx, w('twist', 'shraap'), thud(), .35); add(sfx, w('twist', 'khud'), pop(), .3)
    add(sfx, S['meditate'], whoosh(1.2, False), .35); add(sfx, w('meditate', 'dhyaan'), bell(), .35)
    add(sfx, w('tulsi_sees', 'Tulsi'), pop(), .3); add(sfx, w('tulsi_sees', 'dekhti'), chime(), .4)
    add(sfx, w('proposal', 'vivaah'), chime(), .35)
    add(sfx, w('decline', 'brahmachari'), thud(), .35)
    add(sfx, w('angry', 'gussa'), sting(), .35)
    add(sfx, S['curse'], whoosh(1.0), .45); add(sfx, w('curse', 'do-do'), thud(), .5); add(sfx, w('curse', 'do-do'), sting(), .35)
    add(sfx, w('riddhi_siddhi', 'Riddhi'), chime(), .4); add(sfx, w('riddhi_siddhi', 'Siddhi'), chime(), .4)
    add(sfx, S['counter'], whoosh(1.0, False), .35)
    add(sfx, w('plant_curse', 'asur'), thud(), .35); add(sfx, w('plant_curse', 'paudha'), whoosh(0.8), .35); add(sfx, w('plant_curse', 'paudha') + 0.3, pop(), .3)
    add(sfx, w('sorry', 'pighal'), chime(), .4)
    add(sfx, w('boon', 'Vishnu'), bell(), .4); add(sfx, w('boon', 'par'), thud(), .35)
    add(sfx, S['today'], bell(), .3); add(sfx, w('today', 'par'), whoosh(0.8), .35); add(sfx, w('today', 'nahi'), pop(), .35)
    add(sfx, NUDGE, pop(), .35)
    for dt in (0, .3, .9): add(sfx, S['cta'] + dt, pop(), .35)
