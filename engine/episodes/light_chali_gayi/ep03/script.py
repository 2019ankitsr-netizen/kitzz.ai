# (id, speaker, Devanagari TTS text, caption text with the SAME word count, speed, pause, shot)
def L(i, txt, pause=.18, cap=None, spk='N'): return (i, spk, txt, cap or txt, 1.0, pause, i)
LINES = [
 L('h', "आज रात, वी सी आर चलेगा! याद है, किराए की वो एक रात?", .3, "आज रात, वी सी आर चलेगा! याद है, किराए की वो एक रात?"),
 L('r', "पापा रिक्शे पर उसे ऐसे लाते, जैसे घर में दूल्हा आ रहा हो।", 1.2),
 L('m', "पूरा मोहल्ला एक कमरे में! जिसे जगह नहीं मिली, वो खिड़की पर।"),
 L('f', "और फ़िल्म एक नहीं, पूरी तीन! किराया जो वसूल करना था।"),
 L('s', "बीच में कैसेट अटकती, तो हर अंकल इंजीनियर बन जाता।"),
 L('p', "पहली फ़िल्म में सीटियाँ, दूसरी में मूँगफली।"),
 L('t', "और तीसरी शुरू होते ही, पूरे कमरे में बस खर्राटे!", .5),
 L('d', "बस दादी जागती रहतीं, और सबको चुपचाप चादर ओढ़ा देतीं।", .3),
 L('g', "सुबह सब पूछते, आख़िर में हुआ क्या? और दादी बस मुस्कुरातीं।", .35),
 L('c', "जो सबसे पहले सो जाता था, उस कज़िन को ये भेजो, और बोलो,", .1),
]
NARR = "Rohit speaks in a warm, nostalgic and expressive storytelling voice at a moderately fast pace, with rich emotion and natural intonation"
PVOICES = {'N': (NARR, 0, 2)}
# crowd shouts layered from several voices: name -> (text, at line id, offset s)
CROWD = {'aagaya': ("आ गया! आ गया!", 'r', None)}
HOOK = ("आज रात", "वीसीआर!")
EP_LABEL = "90s की रातें · एपिसोड 3"
SAVE = ("s", "सेव कर लो")          # mid-reel chip: line id, text
CTA = ("सोने वाले कज़िन को", "भेजो")     # end card
CROWD_VOL = .55
DARK = lambda T, E: T('h') + .3
LIFT = lambda T, E: (T('f'), E('p'))
CROWD_AT = lambda T, E: {'aagaya': E("r") - .03}
def SFX(T, E):
    d = lambda i: E(i) - T(i)
    c = [('pop', .12, .5), ('thud', .5, .25), ('shimmer', 1.5, .3)]
    c += [('tring', T('r')+.15, .5), ('tring', T('r')+d('r')*.62, .4)]
    c += [('pop', T('m')+.2+i*d('m')*.055, .35) for i in range(8)] + [('pop', T('m')+d('m')*.74, .6)]
    c += [('clunk', T('f')+d('f')*k, .55) for k in (.12, .3, .46)] + [('clunk', T('f')+d('f')*.82, .7)]
    c += [('static', T('s')+.1, .3), ('static', T('s')+d('s')*.5, .22), ('thud', T('s')+d('s')*.62, .5), ('thud', T('s')+d('s')*.8, .5)]
    c += [('seeti', T('p')+d('p')*.36, .4), ('crackle', T('p')+d('p')*.62, .5), ('crackle', T('p')+d('p')*.85, .5)]
    c += [('snore', T('t')+d('t')*.62, .5), ('snore', E('t')+.05, .55)]
    c += [('swish', T('d')+d('d')*.55, .6), ('shimmer', T('d')+d('d')*.75, .3)]
    return c + [('birds', T('g')+.1, .4), ('snore', T('c')+.5, .3), ('pop', T('c')+.35, .6)]
