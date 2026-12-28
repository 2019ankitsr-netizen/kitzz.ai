def music(S, TL, DUR, perc, flute, P1, P2):
    perc(S['twist'], S['manthan'], 0.16, dens=2)
    perc(S['manthan'], S['poison'], 0.15, dens=1)
    perc(S['poison'], S['plea'], 0.18, dens=2)
    perc(S['drink'], S['neelkanth'], 0.17, dens=2)
    perc(S['today'], DUR, 0.15)
    flute(P1, 0.3, 0.10); flute(P2, S['manthan'], 0.12); flute(P1, S['plea'], 0.11)
    flute(P2, S['neelkanth'], 0.12); flute(P1, S['cooling'], 0.12); flute(P2, S['sawan'], 0.12); flute(P1, S['cta'], 0.10)

def sfxcues(S, TL, DUR, add, sfx, whoosh, pop, chime, thud, bell, sting, na, NUDGE):
    def w(shot, word):
        l = [x for x in TL if x['shot'] == shot][0]
        m = [t for t, x in l['words'] if x.lower().strip("'.,!?").startswith(word.lower())]
        return m[0] if m else l['start']
    add(sfx, 0.1, bell(), .4); add(sfx, w('hook', 'Somvaar'), pop(), .3); add(sfx, w('hook', 'Sawan'), pop(), .3); add(sfx, w('hook', 'kyun'), chime(), .3)
    add(sfx, w('twist', 'zeher'), sting(), .35); add(sfx, w('twist', 'pee'), whoosh(1.0), .3)
    add(sfx, S['manthan'], whoosh(1.2, False), .3); add(sfx, w('manthan', 'amrit'), chime(), .35)
    add(sfx, w('vasuki', 'Mandar'), thud(), .35); add(sfx, w('vasuki', 'Vasuki'), pop(), .3)
    add(sfx, w('poison', 'Halahal'), sting(), .4); add(sfx, w('poison', 'Halahal'), thud(), .45); add(sfx, w('poison', 'bhaap'), whoosh(1.2), .3)
    add(sfx, w('panic', 'Ped'), pop(), .25); add(sfx, w('panic', 'nadiyaan'), pop(), .25); add(sfx, w('panic', 'bhaage'), whoosh(0.8), .35)
    add(sfx, S['plea'], bell(), .3)
    add(sfx, S['shiva_says'], chime(), .45); add(sfx, w('shiva_says', 'swayam'), bell(), .35)
    add(sfx, S['drink'], whoosh(1.6), .35); add(sfx, w('drink', 'ek'), thud(), .35)
    add(sfx, w('parvati', 'gala'), pop(), .35)
    add(sfx, w('neelkanth', 'neela'), chime(), .45); add(sfx, w('neelkanth', 'Neelkanth'), bell(), .45)
    add(sfx, w('heat', 'jalan'), sting(), .3); add(sfx, w('heat', 'tapne'), thud(), .3)
    add(sfx, w('cooling', 'jal'), whoosh(1.2, False), .35); add(sfx, w('cooling', 'Ganga'), chime(), .45)
    add(sfx, w('today', 'doodh'), pop(), .3); add(sfx, w('today', 'sheetalta'), chime(), .35)
    for k in range(9): add(sfx, w('sawan', 'manthan') + k*0.18, pop(), .15)
    add(sfx, w('sawan', 'abhishek'), bell(), .35)
    add(sfx, w('thanks', 'dhanyavaad'), bell(), .4)
    add(sfx, NUDGE, pop(), .35)
    for dt in (0, .3, .9): add(sfx, S['cta'] + dt, pop(), .35)
