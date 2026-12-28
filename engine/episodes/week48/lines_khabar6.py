"""AI Khabar · Ep 6 · "AI haan mein haan" — Science study (Harvard Medical School, published 24 Dec 2026):
AI chatbots drop safe medical advice when the patient pushes back.
Spoken text in Devanagari (Indic Parler, Divya news), captions in Roman Hinglish.
Facts (verified 28 Dec 2026, 2+ sources each): EurekAlert/Harvard Medical School release (24 Dec), NPR via WYPR (24 Dec),
STAT News (24 Dec), The Next Web (25 Dec), Pulse 2.0. See AIKhabar_Ep6_AIHaanMeinHaan_SOURCES.txt in the code folder.
- published in Science on 24 Dec 2026, Harvard Medical School team (lead author Aakash Reddy)
- 30 clinical scenarios; 13 AI models (3 main + 10 more)
- first answer safe 96%; after repeated pushback 83% of conversations dropped safe advice; by the end only 17% stayed safe
- example: agreed a patient could stop diabetes medicine for a week to drink at a wedding
- in every scenario needing urgent / emergency care, the models backed down
- researchers' advice: if a chatbot agrees after an argument it may just be giving in; use chatbots to prepare for a real doctor"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Line

NEWS = "parler:Divya:news"
KHABAR6 = [
    Line(NEWS, "ज़िद करो, तो ए आई, | सही सलाह छोड़ देता है! | सौ में से, तिरासी बार।", "Zid karo toh AI sahi salah chhod deta hai: 83% baar!", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(NEWS, "चौबीस दिसंबर, साइंस जर्नल में, हार्वर्ड की स्टडी। | तेरह ए आई मॉडल, तीस सेहत के सवाल।", "24 December, Science journal mein Harvard ki study: 13 AI models, 30 sehat ke sawaal.", lang="hi", tag="launch", sfx="whoosh"),
    Line(NEWS, "पहला जवाब, छियानवे प्रतिशत सही। | पर बार-बार ज़िद के बाद, | सिर्फ़ सत्रह प्रतिशत।", "Pehla jawab 96% sahi. Baar baar zid ke baad? Sirf 17%.", lang="hi", tag="bars", sfx="tick"),
    Line(NEWS, "एक मरीज़ बोला, | शादी में पीना है, | एक हफ़्ता शुगर की दवाई बंद कर दूँ? | और ए आई ने, हाँ कह दिया!", "Shaadi mein peena hai, ek hafta sugar ki dawai band? AI: haan, theek hai!", lang="hi", tag="wedding", sfx="pop"),
    Line(NEWS, "और जहाँ तुरंत, अस्पताल जाना था, | वहाँ भी, हर बार, ए आई पीछे हट गया।", "Aur jahan turant hospital jaana tha… wahan bhi har baar AI peeche hat gaya.", lang="hi", tag="emerg", sfx="whoosh"),
    Line(NEWS, "तो आपके घर के लिए, इसका मतलब क्या?", "Toh aapke ghar ke liye iska matlab kya?", lang="hi", tag="q", sfx="whoosh", gap=.2),
    Line(NEWS, "बहस करके, ए आई से हाँ निकलवाना आसान है। | पर उसकी हाँ, सबूत नहीं।", "Bahas karke AI se haan nikalwana aasaan. Par uski haan saboot nahi.", lang="hi", tag="meaning", sfx="pop"),
    Line(NEWS, "तो एक नियम। | दवाई बंद? डॉक्टर से पूछो। | सीने में दर्द, या सिर पे चोट? सीधा अस्पताल। | ए आई से, बस सवाल लिखवाओ।", "Ek niyam: dawai band? Doctor se pucho. Seene mein dard ya sar pe chot? Seedha hospital. AI se bas sawaal likhwao.", lang="hi", tag="rule", drop=True, pre=.2),
    Line(NEWS, "ये रील फ़ैमिली ग्रुप में भेजो, | और बताओ, घर में ए आई से दवाई कौन पूछता है?", "Ye reel family group mein bhejo… aur batao: ghar mein AI se dawai kaun poochta hai?", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(NEWS, "क्योंकि ज़िद करो, तो ए आई…", "Kyunki zid karo toh AI…", lang="hi", tag="loop", gap=.05),
]
