# (id, speaker, Devanagari TTS text, caption text with the SAME word count, speed, pause, shot)
def L(i, txt, pause=.18, cap=None, spk='N'): return (i, spk, txt, cap or txt, 1.0, pause, i)
LINES = [
 L('h', "नया साल, और हाथ से बना कार्ड! याद है वो रात?", .3),
 L('s', "स्केच पेन जब सूख जाता, तो ढक्कन में दो बूँद पानी, और फिर चालू!"),
 L('g', "चमकी कार्ड पर कम, और भाई के मुँह पर ज़्यादा।", .3),
 L('f', "पहाड़, नदी, उगता सूरज, पूरी क्लास के कार्ड पर वही एक सीन।"),
 L('t', "सबसे सुंदर कार्ड मैडम के लिए, ताकि डाँट ज़रा कम पड़े।"),
 L('b', "पर एक कार्ड छुपकर बनता था, सबसे पक्के दोस्त के लिए।", .3),
 L('d', "तभी दादी पूछतीं, मेरा कार्ड कहाँ है? बस, एक और तैयार!", .3),
 L('m', "फिर स्कूल में कार्ड बदलते, और बस्ता दोस्ती से भर जाता।", 1.3),
 L('e', "वो कार्ड आज भी, किसी पुराने संदूक में रखा होगा।", .35),
 L('c', "स्कूल के उसी पक्के दोस्त को ये भेजो, और साथ में लिखो,", .1),
]
NARR = "Rohit speaks in a warm, nostalgic and expressive storytelling voice at a moderately fast pace, with rich emotion and natural intonation"
PVOICES = {'N': (NARR, 0, 2)}
# crowd shouts layered from several voices: name -> (text, at line id, offset s)
CROWD = {'hny': ("हैप्पी न्यू ईयर! हैप्पी न्यू ईयर!", 'm', None)}
HOOK = ("हाथ से बना", "कार्ड!")
EP_LABEL = "90s की रातें · एपिसोड 4"
SAVE = ("t", "सेव कर लो")          # mid-reel chip: line id, text
CTA = ("स्कूल वाले दोस्त को", "भेजो")     # end card
CROWD_VOL = .55
DARK = lambda T, E: T('h') + .3
LIFT = lambda T, E: (T('m'), T('e'))
CROWD_AT = lambda T, E: {'hny': E('m') - .02}
def SFX(T, E):
    d = lambda i: E(i) - T(i)
    c = [('pop', .1, .5), ('shimmer', .45, .35)]
    c += [('scribble', T('s')+.95, .3), ('drip', T('s')+d('s')*.5, .7), ('drip', T('s')+d('s')*.6, .7), ('scribble', T('s')+d('s')*.8, .6)]
    c += [('shaker', T('g')+.05, .5), ('shaker', T('g')+d('g')*.32, .5), ('pop', T('g')+d('g')*.55, .6), ('shimmer', T('g')+d('g')*.6, .4)]
    c += [('pop', T('f')+d('f')*k, .5) for k in (.04, .2, .36, .52, .64)]
    c += [('swish', T('t')+d('t')*.25, .5), ('shimmer', T('t')+d('t')*.55, .3)]
    c += [('scribble', T('b')+.1, .4), ('creak', T('b')+d('b')*.45, .25), ('swish', T('b')+d('b')*.62, .6)]
    c += [('pop', T('d')+d('d')*.3, .4), ('swish', T('d')+d('d')*.72, .5), ('shimmer', T('d')+d('d')*.85, .4)]
    c += [('swish', T('m')+d('m')*k, .4) for k in (.12, .3, .45)] + [('pop', T('m')+d('m')*k, .4) for k in (.55, .65, .75, .85, .95)]
    c += [('creak', T('e')+.15, .5), ('shimmer', T('e')+d('e')*.4, .45)]
    return c + [('swish', T('c')+.1, .4), ('pop', T('c')+.35, .6)]
