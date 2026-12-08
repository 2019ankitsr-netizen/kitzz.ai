def music(S, TL, DUR, perc, flute, P1, P2):
    perc(S['rampage'], S['indra'], 0.18)
    perc(S['garuda'], S['reveal'], 0.24)
    perc(S['today'], DUR, 0.16)
    flute(P1, 0.3, 0.10); flute(P2, S['bhudevi'], 0.10); flute(P1, S['reveal'], 0.13); flute(P2, S['wish2'], 0.12); flute(P1, S['cta'], 0.10)

def sfxcues(S, TL, DUR, add, sfx, whoosh, pop, chime, thud, bell, sting, na, NUDGE):
    def w(shot, word):
        l = [x for x in TL if x['shot'] == shot][0]
        m = [t for t, x in l['words'] if x.lower().startswith(word.lower())]
        return m[0] if m else l['start']
    add(sfx, 0.15, bell(), .3); add(sfx, w('hook', 'kyun'), pop(), .35)
    add(sfx, w('twist', 'asur'), sting(), .3); add(sfx, w('twist', 'maa'), whoosh(0.8), .4); add(sfx, w('twist', 'maa') + 0.3, chime(), .35)
    add(sfx, w('bhudevi', 'Narakasur'), sting(), .3)
    add(sfx, w('boon', 'vardaan'), chime(), .35)
    add(sfx, S['rampage'], thud(), .45); add(sfx, w('rampage', 'kaid'), thud(), .5)
    add(sfx, w('kundal', 'chheen'), whoosh(0.6), .4)
    add(sfx, w('indra', 'Shri'), bell(), .3)
    add(sfx, S['garuda'], whoosh(1.4), .5)
    add(sfx, w('krishna_fall', 'baan'), whoosh(0.5), .45); add(sfx, w('krishna_fall', 'moorchhit'), thud(), .5)
    add(sfx, w('satya_angry', 'gussa'), sting(), .4)
    add(sfx, w('arrow', 'ek'), whoosh(0.6), .5); add(sfx, w('arrow', 'ek') + 0.5, thud(), .6)
    add(sfx, w('reveal', 'raaz'), chime(), .4); add(sfx, w('reveal', 'avatar'), bell(), .35)
    add(sfx, w('boon_true', 'maa'), chime(), .35)
    add(sfx, w('wish2', 'diye'), chime(), .3)
    add(sfx, w('freed', 'azaad'), chime(), .4); add(sfx, w('freed', 'diye'), bell(), .3)
    add(sfx, w('today', 'Narak'), pop(), .35); add(sfx, w('today', 'Choti'), bell(), .3)
    add(sfx, NUDGE, pop(), .35)
    for dt in (0, .3, .9): add(sfx, S['cta'] + dt, pop(), .35)
