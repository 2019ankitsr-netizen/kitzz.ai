# (id, speaker, Devanagari TTS text, caption text with the SAME word count, speed, pause, shot)
def L(i, txt, pause=.18, cap=None, spk='N'): return (i, spk, txt, cap or txt, 1.0, pause, i)
LINES = [
 L('h', "लाइट चली गई! याद है, पूरा मोहल्ला एक साथ कैसे चिल्लाता था?", .3),
 L('t', "टीवी बीच में ही बंद, और हम खुश, क्योंकि होमवर्क से भी छुट्टी।"),
 L('m', "मम्मी अँधेरे में माचिस ढूँढतीं, और फिर जल उठती, वो पुरानी लालटेन।"),
 L('s', "उसी रोशनी में, दीवार पर हाथों से बनता था कुत्ता, और उड़ती हुई चिड़िया।"),
 L('r', "गर्मी लगी, तो पूरा घर सीधे छत पर।"),
 L('d', "दादी हाथ का पंखा झलतीं, और शुरू होती, वही परियों वाली कहानी।"),
 L('n', "हम तारे गिनते, और गिनते गिनते ही सो जाते।", .35),
 L('b', "तभी अचानक लाइट आ जाती, और फिर वही शोर, आ गई, आ गई!", .4),
 L('e', "आज घर में इन्वर्टर है, पर वो रात, अब कभी नहीं आती।", .3),
 L('c', "जिसके साथ अँधेरे में बैठते थे, उस भाई या बहन को ये भेजो, और कहो,", .1),
]
NARR = "Rohit speaks in a warm, nostalgic and expressive storytelling voice at a moderately fast pace, with rich emotion and natural intonation"
PVOICES = {'N': (NARR, 0, 2)}
# crowd shouts layered from several voices: name -> (text, at line id, offset s)
CROWD = {'gayi': ("अरे! लाइट चली गई!", 'h', 1.05), 'aagayi': ("आ गई! लाइट आ गई!", 'b', None)}
HOOK = ("लाइट", "चली गई!")
EP_LABEL = "90s की रातें · एपिसोड 1"
SAVE = ("r", "सेव कर लो")          # mid-reel chip: line id, text
CTA = ("उस भाई-बहन को", "भेजो")     # end card
# --- sound cues (T = line start, E = line end) ---
CROWD_VOL = .55
DARK = lambda T, E: T('h') + .62                       # power goes: crickets + music start here
LIFT = lambda T, E: (T('b') + (E('b')-T('b'))*.3, T('e'))   # power returns: music opens up
CROWD_AT = lambda T, E: {'aagayi': T('b') + (E('b')-T('b'))*.3 + .35}
def SFX(T, E):
    m = E('m')-T('m'); b = T('b') + (E('b')-T('b'))*.3; c = [('fan', 0, .15), ('powerdown', T('h')+.56, .45)]
    c += [('thud', T('t')+2.5, .35), ('match', T('m')+m*.36, .55), ('shimmer', T('m')+m*.6, .5), ('pop', T('r')+.5, .5), ('splash', T('r')+.3, .5), ('splash', T('r')+1.1, .4)]
    c += [('swish', T('d')+i*1.2, .4) for i in range(int((E('d')-T('d'))/1.2))]
    return c + [('powerup', b-.15, .8), ('shimmer', b, .7), ('pop', T('c')+.35, .6)]
