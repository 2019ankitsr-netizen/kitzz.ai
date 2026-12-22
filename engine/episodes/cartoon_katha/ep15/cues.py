def music(S, TL, DUR, perc, flute, P1, P2):
    perc(S['twist'], S['debate'], 0.16, dens=2)
    perc(S['pillar'], S['ketaki_fall'], 0.16, dens=1)
    perc(S['shiva_appear'], S['brahma_temple'], 0.2, dens=2)
    perc(S['today'], DUR, 0.16)
    flute(P1, 0.3, 0.10); flute(P2, S['ketaki_fall'], 0.12); flute(P1, S['ketaki_nod'], 0.11)
    flute(P2, S['brahma_temple'], 0.12); flute(P1, S['lesson'], 0.11); flute(P1, S['cta'], 0.10)

def sfxcues(S, TL, DUR, add, sfx, whoosh, pop, chime, thud, bell, sting, na, NUDGE):
    def w(shot, word):
        l = [x for x in TL if x['shot'] == shot][0]
        m = [t for t, x in l['words'] if x.lower().strip("'.,!?").startswith(word.lower())]
        return m[0] if m else l['start']
    add(sfx, 0.1, bell(), .4); add(sfx, w('hook', 'kevde') - 0.2, whoosh(0.8), .35)
    add(sfx, w('hook', 'nahi'), thud(), .4); add(sfx, w('hook', 'kyun'), pop(), .35)
    add(sfx, w('twist', 'jhoothi'), sting(), .4); add(sfx, w('twist', 'jhoothi'), thud(), .35)
    add(sfx, S['debate'], whoosh(1.2, False), .3); add(sfx, w('debate', 'sabse'), pop(), .3)
    add(sfx, w('pillar', 'aag'), whoosh(1.2), .5); add(sfx, w('pillar', 'aadi'), chime(), .3)
    add(sfx, w('bet', 'Shart'), thud(), .35)
    add(sfx, w('search', 'Varaha'), whoosh(1.0, False), .4); add(sfx, w('search', 'hans'), whoosh(1.0), .4)
    add(sfx, w('noend', 'nahi'), sting(), .3)
    add(sfx, w('ketaki_fall', 'phool'), chime(), .4); add(sfx, w('ketaki_fall', 'Ketaki'), pop(), .35)
    add(sfx, S['ketaki_origin'], bell(), .3)
    add(sfx, w('deal', 'Keh'), pop(), .3)
    add(sfx, w('brahma_lie', 'gavaah'), thud(), .35)
    add(sfx, w('ketaki_nod', 'haan'), pop(), .35)
    add(sfx, S['shiva_appear'], sting(), .35); add(sfx, w('shiva_appear', 'stambh'), chime(), .4); add(sfx, w('shiva_appear', 'jhooth'), thud(), .45)
    add(sfx, S['curse_brahma'], bell(), .3); add(sfx, w('curse_brahma', 'nahi'), thud(), .4)
    add(sfx, w('curse_ketaki', 'nahi'), thud(), .4); add(sfx, w('curse_ketaki', 'nahi'), sting(), .3)
    add(sfx, w('brahma_temple', 'Pushkar'), bell(), .35)
    add(sfx, w('today', 'belpatra'), pop(), .3); add(sfx, w('today', 'dhatura'), pop(), .3); add(sfx, w('today', 'nahi'), thud(), .4)
    add(sfx, S['lesson'], bell(), .3)
    add(sfx, NUDGE, pop(), .35)
    for dt in (0, .3, .9): add(sfx, S['cta'] + dt, pop(), .35)
