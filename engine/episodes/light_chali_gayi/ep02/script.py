# (id, speaker, Devanagari TTS text, caption text with the SAME word count, speed, pause, shot)
def L(i, txt, pause=.18, cap=None, spk='N'): return (i, spk, txt, cap or txt, 1.0, pause, i)
LINES = [
 L('h', "आया? नहीं आया! याद है, छत पर एंटीना घुमाने वाली वो रातें?", .3),
 L('t', "टीवी पर चींटियाँ ही चींटियाँ, और पापा भागते सीधे छत पर।"),
 L('w', "भाई खिड़की से चिल्लाता, थोड़ा दाएँ! अरे नहीं, अब बाएँ!"),
 L('s', "बहन टीवी से चिपकी, पल पल की खबर देती।"),
 L('b', "और फिर अचानक, तस्वीर साफ़! बस, वहीं रुको!", 1.3),
 L('p', "पर जैसे ही पापा हाथ हटाते, तस्वीर फिर गायब।"),
 L('f', "तो पापा एंटीना पकड़कर, मूर्ति बनकर वहीं खड़े रहते।"),
 L('m', "मम्मी चाय भी छत पर ही दे आतीं।"),
 L('d', "नीचे पूरा घर साथ हँसता, और ऊपर पापा अकेले तारे देखते।", .25),
 L('e', "पूछो तो कहते, अरे, मुझे तो वैसे भी नहीं देखना था।", .35),
 L('c', "जिसकी ड्यूटी हमेशा छत पर लगती थी, उस भाई या बहन को ये भेजो, और पूछो,", .1),
]
NARR = "Rohit speaks in a warm, nostalgic and expressive storytelling voice at a moderately fast pace, with rich emotion and natural intonation"
PVOICES = {'N': (NARR, 0, 2)}
# crowd shouts layered from several voices: name -> (text, at line id, offset s)
CROWD = {'aagaya': ("आ गया! आ गया!", 'b', None)}
HOOK = ("आया?", "नहीं आया!")
EP_LABEL = "90s की रातें · एपिसोड 2"
SAVE = ("p", "सेव कर लो")          # mid-reel chip: line id, text
CTA = ("छत वाले भाई को", "भेजो")     # end card
CROWD_VOL = .5
DARK = lambda T, E: T('h') + .5
LIFT = lambda T, E: (T('b') + (E('b')-T('b'))*.42, T('p') + .8)
CROWD_AT = lambda T, E: {'aagaya': E("b") - .03}
def SFX(T, E):
    b = T('b') + (E('b')-T('b'))*.42; p = E('p')-T('p')
    c = [('static', 0.42, .34), ('thud', .5, .5), ('static', T('t')-.02, .4), ('static', T('s')+.1, .2), ('static', T('b'), .22)]
    c += [('creak', T('w')+i*(E('w')-T('w'))/3+.25, .4) for i in range(3)]
    c += [('shimmer', b, .7), ('pop', b, .5)]
    c += [('static', T('p')+p*k, .3) for k in (.48,)] + [('flap', T('f')+.55, .5), ('hoot', T('f')+(E('f')-T('f'))*.72, .45)]
    return c + [('clink', T('m')+(E('m')-T('m'))*.5, .5), ('shimmer', T('e')+.2, .35), ('pop', T('c')+.35, .6)]
