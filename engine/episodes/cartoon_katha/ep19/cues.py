def music(S, TL, DUR, perc, flute, P1, P2):
    perc(S['twist'], S['anala'], 0.16, dens=2)
    perc(S['anala'], S['plea'], 0.18, dens=2)
    perc(S['swallow'], S['belly'], 0.18, dens=2)
    perc(S['tries'], S['rishis'], 0.14, dens=1)
    perc(S['today'], DUR, 0.15)
    flute(P1, 0.3, 0.10); flute(P2, S['anala'], 0.11); flute(P1, S['ganesh_says'], 0.11)
    flute(P2, S['rishis'], 0.12); flute(P1, S['cool'], 0.12); flute(P2, S['today'], 0.12); flute(P1, S['cta'], 0.10)

def sfxcues(S, TL, DUR, add, sfx, whoosh, pop, chime, thud, bell, sting, na, NUDGE):
    def w(shot, word):
        l = [x for x in TL if x['shot'] == shot][0]
        m = [t for t, x in l['words'] if x.lower().strip("'.,!?").startswith(word.lower())]
        return m[0] if m else l['start']
    add(sfx, 0.1, bell(), .4); add(sfx, 0.35, whoosh(0.8), .3); add(sfx, w('hook', 'doorva'), pop(), .3)
    add(sfx, w('hook', 'ikkees'), chime(), .35); add(sfx, w('hook', 'aakhir'), pop(), .3)
    add(sfx, w('twist', 'aag'), sting(), .35); add(sfx, w('twist', 'nigal'), whoosh(1.2), .35); add(sfx, w('twist', 'nigal') + 0.65, thud(), .4)
    add(sfx, w('anala', 'Analasur'), thud(), .4); add(sfx, w('anala', 'aankhon'), sting(), .3); add(sfx, w('anala', 'saans'), whoosh(1.4, False), .35)
    add(sfx, w('burning', 'jungle'), whoosh(1.0, False), .3); add(sfx, w('burning', 'gaon'), thud(), .3); add(sfx, w('burning', 'Devta'), whoosh(0.8), .3)
    add(sfx, S['plea'], bell(), .3); add(sfx, w('plea', 'bachaiye'), pop(), .3)
    add(sfx, S['ganesh_says'], chime(), .45); add(sfx, w('ganesh_says', 'khud'), bell(), .35)
    add(sfx, w('swallow', 'vishaal'), whoosh(1.6, False), .35); add(sfx, w('swallow', 'nigal'), whoosh(1.2), .35); add(sfx, w('swallow', 'nigal') + 0.8, thud(), .45)
    add(sfx, w('belly', 'bach'), chime(), .3); add(sfx, w('belly', 'pet'), sting(), .35)
    add(sfx, w('tries', 'Chandrama'), chime(), .3); add(sfx, w('tries', 'kamal'), pop(), .3); add(sfx, w('tries', 'jal'), whoosh(1.0, False), .3); add(sfx, w('tries', 'par'), thud(), .35)
    add(sfx, w('rishis', 'rishi'), bell(), .3); add(sfx, w('rishis', 'doorva'), chime(), .3)
    t0 = w('place', 'ikkees'); t1 = S['cool'] - 0.4
    for k in range(7): add(sfx, t0 + k*(t1 - t0)/7, pop(), .15)
    add(sfx, w('cool', 'chamatkaar'), chime(), .45); add(sfx, w('cool', 'chamatkaar') + 0.2, bell(), .4); add(sfx, w('cool', 'muskura'), pop(), .3)
    add(sfx, S['boon'], chime(), .4); add(sfx, w('boon', 'priya'), bell(), .35)
    for k in range(9): add(sfx, S['today'] + 0.3 + k*0.16, pop(), .12)
    add(sfx, w('today', 'ikkees'), chime(), .35); add(sfx, w('today', 'sheetalta'), bell(), .35)
    add(sfx, w('thanks', 'Bappa'), bell(), .4)
    add(sfx, NUDGE, pop(), .35)
    for dt in (0, .3, .9): add(sfx, S['cta'] + dt, pop(), .35)
