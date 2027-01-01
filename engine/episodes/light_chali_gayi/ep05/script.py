# (id, speaker, Devanagari TTS text, caption text with the SAME word count, speed, pause, shot)
def L(i, txt, pause=.18, cap=None, spk='N'): return (i, spk, txt, cap or txt, 1.0, pause, i)
LINES = [
 L('h', "एक रज़ाई, और चार लोग! याद है, सर्दियों की वो रातें?", .3),
 L('a', "बाहर आँगन में अलाव, सब हाथ सेंकते, पर आग कमरे में कभी नहीं।"),
 L('i', "फिर बर्फ़ जैसे पाँव लेकर, सब सीधे एक ही रज़ाई में।"),
 L('f', "बीच वाली जगह के लिए रोज़ लड़ाई, क्योंकि किनारे वाला आधा बाहर!", .3),
 L('p', "मूँगफली खाते दस मिनट, पर बिस्तर में छिलके मिलते पूरी सर्दी।"),
 L('k', "और वो शरारत, खाली छिलका देकर कहना, ले, इसमें दाना है!", .35),
 L('x', "रात में शुरू होती खींचातानी, कभी रज़ाई इधर, कभी रज़ाई उधर।", .3),
 L('d', "सुबह उठो, तो पूरी रज़ाई हम पर, और पापा सिर्फ़ शॉल में।", .4),
 L('e', "आज सबकी अपनी अपनी रज़ाई है, पर वैसी गर्माहट कहाँ?", .35),
 L('c', "जो हर रात रज़ाई खींच लेता था, उसे ये भेजो, और याद दिलाओ,", .1),
]
NARR = "Rohit speaks in a warm, nostalgic and expressive storytelling voice at a moderately fast pace, with rich emotion and natural intonation"
PVOICES = {'N': (NARR, 0, 2)}
CROWD = {}
HOOK = ("एक रज़ाई", "चार लोग!")
EP_LABEL = "90s की रातें · एपिसोड 5"
SAVE = ("p", "सेव कर लो")          # mid-reel chip: line id, text
CTA = ("रज़ाई चोर को", "भेजो")     # end card
CROWD_VOL = .55
DARK = lambda T, E: T('h') + .3
LIFT = lambda T, E: (T('p'), T('x'))
CROWD_AT = lambda T, E: {}
def SFX(T, E):
    d = lambda i: E(i) - T(i)
    c = [('rustle', .0, .45), ('pop', .1, .45), ('pop', .25, .4), ('pop', .4, .4), ('pop', .55, .4)]
    c += [('fire', T('a')+.1+i*1.1, .5) for i in range(int(d('a')/1.1))] + [('crackle', T('a')+d('a')*.45, .3)]
    c += [('swish', T('i')+d('i')*k, .5) for k in (.14, .32, .5)] + [('rustle', T('i')+d('i')*k, .6) for k in (.24, .42, .6)] + [('pop', T('i')+d('i')*.7, .6)]
    c += [('rustle', T('f')+d('f')*k, .5) for k in (.1, .28, .44)] + [('chatter', T('f')+d('f')*.74, .5)]
    c += [('crackle', T('p')+d('p')*k, .5) for k in (.12, .34, .56, .78)]
    c += [('swish', T('k')+d('k')*.35, .4), ('crackle', T('k')+d('k')*.72, .5), ('pop', T('k')+d('k')*.84, .6)]
    c += [('snore', T('x')+.15, .35)] + [('rustle', T('x')+d('x')*k, .7) for k in (.3, .5, .68, .86)]
    c += [('birds', T('d')+.1, .4), ('chatter', T('d')+d('d')*.72, .4), ('shimmer', T('d')+d('d')*.85, .3)]
    c += [('shimmer', T('e')+d('e')*.55, .35)]
    return c + [('rustle', T('c')+.1, .5), ('pop', T('c')+.35, .6), ('rustle', T('c')+d('c')*.5, .5), ('swish', T('c')+d('c')*.86, .6)]
