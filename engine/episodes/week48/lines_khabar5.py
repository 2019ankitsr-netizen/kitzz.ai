"""AI Khabar · Ep 5 · "ChatGPT ki aankhein" — OpenAI GPT-Live-1.2: live camera video + screen sharing in ChatGPT voice (announced 18 Dec 2026).
Spoken text in Devanagari (Indic Parler, Divya news), captions in Roman Hinglish.
Facts (verified 21 Dec 2026, 2+ sources each): The Daily Star (19 Dec), Inside AI News (19 Dec), Sulat (19 Dec), Adgully (19 Dec),
Emergent (18 Dec). See AIKhabar_Ep5_ChatGPTKiAankhein_SOURCES.txt in the code folder.
- OpenAI announced GPT-Live-1.2 on 18 Dec 2026 (US); ChatGPT can see the phone camera live and answer by voice; screen sharing too
- examples OpenAI gave: translating a restaurant menu, identifying an appliance/spare part, furniture assembly steps
- live video + screen sharing: iOS and Android, Plus / Pro / Business / Enterprise; Free and Go get GPT-Live-1.2 Quip (video not listed)
- 15 new voices incl. Indian English
- OpenAI's own caution: may miss quick movements, misread small text, or say you finished a step you skipped"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Line

NEWS = "parler:Divya:news"
KHABAR5 = [
    Line(NEWS, "अब चैट जी पी टी, | आपका कैमरा देखकर जवाब देगा!", "Ab ChatGPT aapka camera dekh ke jawab dega!", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(NEWS, "अठारह दिसंबर को, ओपन ए आई ने, | नया वॉइस मॉडल निकाला। | फ़ोन का कैमरा चालू करो, | और वो देखकर, बोलकर बताएगा।", "18 December ko OpenAI ka naya voice model: camera kholo, woh dekh ke bolega.", lang="hi", tag="launch", sfx="whoosh"),
    Line(NEWS, "मेन्यू का अनुवाद, | मशीन का पुर्ज़ा पहचानना, | या फ़र्नीचर जोड़ने के स्टेप्स।", "Menu ka translation, machine ka purza, furniture jodne ke steps.", lang="hi", tag="uses", sfx="tick"),
    Line(NEWS, "और फ़ोन की स्क्रीन शेयर करके, | मदद भी ले सकते हो।", "Aur phone ki screen share karke madad bhi.", lang="hi", tag="screen", sfx="pop"),
    Line(NEWS, "साथ में, पंद्रह नई आवाज़ें, | जिनमें एक, इंडियन इंग्लिश भी है।", "Saath mein 15 nayi aawaazein… ek Indian English bhi!", lang="hi", tag="voices", sfx="pop"),
    Line(NEWS, "तो आपके घर के लिए, इसका मतलब क्या?", "Toh aapke ghar ke liye iska matlab kya?", lang="hi", tag="q", sfx="whoosh", gap=.2),
    Line(NEWS, "अभी वीडियो, सिर्फ़ पेड प्लान पर है। | फ़्री और गो वालों के लिए, | अभी सिर्फ़ आवाज़।", "Abhi video sirf paid plans pe. Free aur Go pe abhi sirf aawaaz.", lang="hi", tag="plans", sfx="whoosh"),
    Line(NEWS, "और ओपन ए आई खुद कहता है, | ये छोटे अक्षर, गलत पढ़ सकता है।", "Aur OpenAI khud kehta hai: chhote akshar galat padh sakta hai.", lang="hi", tag="warn", sfx="pop"),
    Line(NEWS, "तो एक नियम। | दवाई और बिल, खुद पढ़ो। | और स्क्रीन शेयर में, बैंक ऐप, या ओ टी पी, कभी मत दिखाओ।", "Ek niyam: dawai aur bill khud padho. Screen share mein bank app ya OTP kabhi mat dikhao.", lang="hi", tag="rule", drop=True, pre=.2),
    Line(NEWS, "ये रील फ़ैमिली ग्रुप में भेजो, | और कमेंट में बताओ, आप सबसे पहले इसे क्या दिखाओगे?", "Ye reel family group mein bhejo… aur comment mein batao: sabse pehle ise kya dikhaoge?", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(NEWS, "अब चैट जी पी टी, देख भी सकता है।", "Ab ChatGPT dekh bhi sakta hai.", lang="hi", tag="loop", gap=.05),
]
