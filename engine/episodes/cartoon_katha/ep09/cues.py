def music(S, TL, DUR, perc, flute, P1, P2):
    perc(S['duryo'], S['pray'], 0.18)
    perc(S['river'], S['moral'], 0.2)
    perc(S['cta'], DUR, 0.16)
    flute(P1, 0.3, 0.10); flute(P2, S['patra'], 0.10); flute(P1, S['arrive'], 0.12); flute(P2, S['moral'], 0.12)

def sfxcues(S, TL, DUR, add, sfx, whoosh, pop, chime, thud, bell, sting, na, NUDGE):
    def w(shot, word):
        l = [x for x in TL if x['shot'] == shot][0]
        m = [t for t, x in l['words'] if x.lower().startswith(word.lower())]
        return m[0] if m else l['start']
    add(sfx, 0.1, chime(), .35); add(sfx, w('hook', 'das'), pop(), .35); add(sfx, w('hook', 'Kaise'), pop(), .35)
    add(sfx, w('twist', 'khaali'), sting(), .3)
    add(sfx, w('patra', 'Surya'), bell(), .3); add(sfx, w('patra', 'Akshaya'), chime(), .4)
    add(sfx, w('rule', 'Draupadi'), pop(), .3)
    add(sfx, w('duryo', 'chaal'), sting(), .35)
    add(sfx, w('durvasa', 'Durvasa'), thud(), .5); add(sfx, w('durvasa', 'das'), whoosh(0.8), .4)
    add(sfx, w('empty', 'chuki'), thud(), .4)
    add(sfx, S['order'], thud(), .5)
    add(sfx, w('panic', 'shraap'), sting(), .4)
    add(sfx, w('pray', 'Krishna'), chime(), .35)
    add(sfx, S['arrive'], whoosh(1.0), .45); add(sfx, S['arrive'] + 0.5, bell(), .3)
    add(sfx, w('shock', 'khaali'), pop(), .35)
    add(sfx, w('grain', 'daana'), chime(), .45); add(sfx, w('grain', 'patta'), pop(), .35)
    add(sfx, w('eat', 'sansaar'), bell(), .35)
    add(sfx, w('river', 'achaanak'), pop(), .4)
    for k in ('Dakaar', 'dakaar!'): add(sfx, w('burp', k), thud(), .45)
    add(sfx, w('flee', 'chupchaap'), whoosh(1.2), .45)
    add(sfx, w('moral', 'daana'), chime(), .35)
    add(sfx, NUDGE, pop(), .35)
    for dt in (0, .3, .9): add(sfx, S['cta'] + dt, pop(), .35)
