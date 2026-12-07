"""AI Khabar · Ep 3 · "Papa ka naam, nakli call" — Google's fake call detection reaches India (announced 1 Dec 2026).
Spoken text in Devanagari (Indic Parler, Divya news), captions in Roman Hinglish.
Facts (verified 7 Dec 2026, 2 sources each): Google security blog 1 Dec 2026; Deccan Herald 2 Dec; Outlook Money 3 Dec.
- fake call detection expanding to India "this month" (Dec 2026), making it available worldwide
- flagged "more than 1 million suspected fake calls from users' contacts" (since June launch)
- needs Android 12 or newer"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Line

NEWS = "parler:Divya:news"
KHABAR3 = [
    Line(NEWS, "दस लाख से ज़्यादा फ़र्ज़ी कॉल। | और स्क्रीन पर नाम था, आपके अपनों का।", "10 lakh+ farzi calls. Aur screen pe naam tha… aapke apno ka.", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(NEWS, "एक दिसंबर को गूगल ने बताया, | एंड्रॉयड का फ़ेक कॉल डिटेक्शन, अब भारत आ रहा है।", "1 December ko Google ne bataya: Android ka Fake Call Detection, ab India aa raha hai.", lang="hi", tag="launch", sfx="whoosh"),
    Line(NEWS, "स्कैमर, आपके किसी सेव्ड कॉन्टैक्ट का नाटक करके कॉल करता है। | ये फ़ीचर जाँचता है, कि कॉल सच में उसी फ़ोन से आई या नहीं।", "Scammer aapke saved contact ka naatak karke call karta hai. Ye feature check karta hai: call sach mein usi phone se aayi ya nahi?", lang="hi", tag="how", sfx="tick"),
    Line(NEWS, "जून से अब तक, | दुनिया भर में, दस लाख से ज़्यादा ऐसी कॉल पकड़ी गईं।", "June se ab tak, duniya bhar mein, 10 lakh se zyada aisi calls pakdi gayi.", lang="hi", tag="million", sfx="hit"),
    Line(NEWS, "शर्त बस एक: | एंड्रॉयड बारह, या उससे नया फ़ोन।", "Shart bas ek: Android 12 ya usse naya phone.", lang="hi", tag="phone", sfx="pop"),
    Line(NEWS, "तो आपके घर के लिए, इसका मतलब क्या?", "Toh aapke ghar ke liye iska matlab kya?", lang="hi", tag="q", sfx="whoosh", gap=.2),
    Line(NEWS, "दादाजी को कॉल आई। | नाम दिखा, पापा का। | आवाज़ बोली, जल्दी पैसे भेजो!", "Dadaji ko call aayi. Naam dikha: PAPA. Awaaz boli: \"Jaldi paise bhejo!\"", lang="hi", tag="dadaji", sfx="pop"),
    Line(NEWS, "अब फ़ोन चेतावनी दे सकता है, | ये कॉल नकली हो सकती है।", "Ab phone warning de sakta hai: ye call nakli ho sakti hai.", lang="hi", tag="warn", sfx="tick"),
    Line(NEWS, "पर एक नियम ख़ुद अपनाओ। | पैसे की बात आए, तो कॉल काटो, | और सेव्ड नंबर पर, ख़ुद वापस कॉल करो।", "Par ek niyam khud apnao: paise ki baat aaye, toh call kaato… aur saved number pe khud wapas call karo.", lang="hi", tag="rule", drop=True, pre=.2),
    Line(NEWS, "ये रील फ़ैमिली ग्रुप में भेजो, | और आज ही, घर का एक कोड वर्ड तय करो।", "Ye reel family group mein bhejo… aur aaj hi ghar ka ek code-word tay karo.", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(NEWS, "दस लाख से ज़्यादा फ़र्ज़ी कॉल।", "10 lakh+ farzi calls.", lang="hi", tag="loop", gap=.05),
]
