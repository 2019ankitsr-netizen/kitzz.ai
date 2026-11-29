"""Voice + caption lines for Sharma Ghar AI Wala Ep6 · "Nakli Awaaz Call" (AI voice-clone scam).
Spoken text in Devanagari (natural Indic Parler voices), captions in Roman Hinglish.
Facts checked 29 Nov 2026: family code word + call back on the saved number (bank/police advisories, Business Standard Jan 2026);
1930 = National Cyber Crime Reporting Helpline (cybercrime.gov.in)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Line

MUMMY, BUNTY, FAKE = "parler:Rani:calm", "parler:Aman:bright", "parler:Aman:tense"
SHARMA6 = [
    Line(FAKE, "मम्मी! | मैं मुसीबत में हूँ! | जल्दी पचास हज़ार भेजो!", "Mummy! Main musibat mein hoon! Jaldi 50 hazaar bhejo!", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(MUMMY, "बंटी? | तेरी आवाज़ ऐसी क्यों लग रही है?", "Bunty? Teri awaaz aisi kyun lag rahi hai?", lang="hi", tag="awaaz", sfx="pop", gap=.2),
    Line(FAKE, "फ़ोन मत काटना मम्मी, | और किसी को मत बताना!", "Phone mat kaatna Mummy, aur kisi ko mat batana!", lang="hi", tag="secret", sfx="tick", gap=.2),
    Line(MUMMY, "रुक। | पहले बता, | हमारा कोड वर्ड क्या है?", "Ruk. Pehle bata, humara code word kya hai?", lang="hi", tag="code", pre=.15, sfx="whoosh"),
    Line(FAKE, "हाँ मम्मी, | कोड वर्ड है, | बंटी वन टू थ्री!", "Haan Mummy, code word hai… 'Bunty 123'!", lang="hi", tag="fakeans", sfx="tick", gap=.25),
    Line(MUMMY, "ग़लत जवाब, | फ़ोन रखो!", "Galat jawaab. Phone rakho!", lang="hi", tag="galat", sfx="hit", gap=.35),
    Line(BUNTY, "मम्मी! | वो मैं नहीं था। | आजकल ठग, एआई से किसी की भी आवाज़ बना लेते हैं।", "Mummy! Woh main nahi tha. Aajkal thug AI se kisi ki bhi awaaz bana lete hain.", lang="hi", tag="real", sfx="whoosh"),
    Line(BUNTY, "पहली बात, | ऐसा फ़ोन आए तो काटो, | और सेव किए नंबर पर ख़ुद कॉल करो।", "Pehli baat: aisa phone aaye toh kaato, aur saved number pe khud call karo.", lang="hi", tag="tip1", sfx="whoosh"),
    Line(BUNTY, "दूसरी, | घर का एक कोड वर्ड रखो, | जो सिर्फ़ फ़ैमिली को पता हो।", "Doosri: ghar ka ek code word rakho, jo sirf family ko pata ho.", lang="hi", tag="tip2", sfx="whoosh"),
    Line(BUNTY, "और पैसे चले जाएँ, | तो फ़ौरन एक नौ तीन शून्य पर कॉल करो।", "Aur paise chale jaayein, toh turant 1930 pe call karo.", lang="hi", tag="help", sfx="chime", gap=.25),
    Line(BUNTY, "पर मम्मी, | आपको पता कैसे चला?", "Par Mummy, aapko pata kaise chala?", lang="hi", tag="how", sfx="pop", gap=.2),
    Line(MUMMY, "असली बंटी होता, तो पूछता, | कौन सा कोड वर्ड? | उसे तो ख़ुद याद नहीं रहता।", "Asli Bunty hota, toh poochta: 'Kaunsa code word?' Use toh khud yaad nahi rehta.", lang="hi", tag="twist", pre=.25, drop=True, gap=.4),
    Line(BUNTY, "वैसे, | क्या था कोड वर्ड?", "…Waise, kya tha code word?", lang="hi", tag="haan", drop=True, gap=.35),
    Line(BUNTY, "ये रील फ़ैमिली ग्रुप में भेजो, | और आज ही कोड वर्ड तय करो।", "Ye reel family group mein bhejo… aur aaj hi code word tay karo.", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(FAKE, "मम्मी! | मैं मुसीबत में हूँ!", "Mummy! Main musibat mein hoon!", lang="hi", tag="loop", gap=.05),
]
