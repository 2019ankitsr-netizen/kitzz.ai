def music(S, TL, DUR, perc, flute, P1, P2):
    perc(S['ravan_court'], S['prison'], 0.16)
    perc(S['hanuman_arrive'], S['wounded'], 0.22)
    perc(S['today'], DUR, 0.16)
    flute(P1, 0.3, 0.10); flute(P2, S['prison'], 0.10); flute(P2, S['healed'], 0.13); flute(P1, S['shani_promise2'], 0.11); flute(P1, S['cta'], 0.10)

def sfxcues(S, TL, DUR, add, sfx, whoosh, pop, chime, thud, bell, sting, na, NUDGE):
    def w(shot, word):
        l = [x for x in TL if x['shot'] == shot][0]
        m = [t for t, x in l['words'] if x.lower().startswith(word.lower())]
        return m[0] if m else l['start']
    add(sfx, 0.15, bell(), .3); add(sfx, w('hook', 'kyun'), pop(), .35)
    add(sfx, w('twist', 'Hanuman'), whoosh(0.8), .4); add(sfx, w('twist', 'Hanuman') + 0.3, chime(), .35)
    add(sfx, S['ravan_court'], sting(), .3); add(sfx, w('ravan_court', 'navgrah'), pop(), .3)
    add(sfx, w('gaze', 'nazar'), whoosh(0.6), .35); add(sfx, w('gaze', 'bure'), thud(), .4)
    add(sfx, S['ravan_angry'], sting(), .35)
    add(sfx, S['prison'], thud(), .45)
    add(sfx, S['hanuman_arrive'], whoosh(1.4), .5); add(sfx, w('hanuman_arrive', 'Ram'), thud(), .4)
    add(sfx, w('hear', 'karaah'), sting(), .25)
    add(sfx, w('break', 'jhatke') + 0.15, thud(), .6); add(sfx, w('break', 'jhatke') + 0.15, whoosh(0.8), .4)
    add(sfx, w('oil', 'sarson'), chime(), .3)
    add(sfx, w('healed', 'gaayab'), chime(), .45); add(sfx, w('healed', 'gaayab') + 0.2, bell(), .25)
    add(sfx, S['shani_promise'], bell(), .25)
    add(sfx, w('today', 'Hanuman'), pop(), .35); add(sfx, S['today'], bell(), .3)
    add(sfx, w('sadesati', 'halka'), chime(), .35)
    add(sfx, NUDGE, pop(), .35)
    for dt in (0, .3, .9): add(sfx, S['cta'] + dt, pop(), .35)
