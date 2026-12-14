"""AI Khabar · Ep 4 · "Ek sawal = 2 minute TV" — OpenAI's per-query electricity + water report (released 9 Dec 2026).
Spoken text in Devanagari (Indic Parler, Divya news), captions in Roman Hinglish.
Facts (verified 14 Dec 2026, 2+ sources each): AFP via Khaleej Times (10 Dec), ThePrint (10 Dec), Windows Report (10 Dec),
Fox Business (10 Dec). See AIKhabar_Ep4_EkSawal2MinuteTV_SOURCES.txt in the code folder.
- report released Wed 9 Dec 2026, based on ChatGPT + Codex requests from July 2026
- average 2.9 Wh per query ~ "slightly more than two minutes of television"; median (typical) 0.33 Wh ~ 15 s of TV
- on-site data-centre water: average 0.97 ml (~1/5 teaspoon), median 0.002 ml; power-generation water extra (~11 ml avg, US)
- average ~9x median because demanding tasks (long code work etc.) use far more"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Line

NEWS = "parler:Divya:news"
KHABAR4 = [
    Line(NEWS, "एक चैट जी पी टी सवाल, | दो मिनट टीवी जितनी बिजली!", "1 ChatGPT sawal = 2 minute TV jitni bijli!", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(NEWS, "नौ दिसंबर को ओपन ए आई ने, | अपनी रिपोर्ट में बताया, | एक सवाल पर कितनी बिजली, और कितना पानी लगता है।", "9 December ko OpenAI ne report mein bataya: ek sawal pe kitni bijli, kitna paani lagta hai.", lang="hi", tag="launch", sfx="whoosh"),
    Line(NEWS, "औसत सवाल: | दो दशमलव नौ वॉट आवर। | यानी, दो मिनट से थोड़ा ज़्यादा टीवी।", "Average sawal: 2.9 Wh. Yaani 2 minute se thoda zyada TV.", lang="hi", tag="avg", sfx="tick"),
    Line(NEWS, "पर आम, छोटा सवाल? | सिर्फ़ शून्य दशमलव तीन तीन। | करीब पंद्रह सेकंड टीवी।", "Par aam, chhota sawal? Sirf 0.33 Wh… lagbhag 15 second TV.", lang="hi", tag="median", sfx="pop"),
    Line(NEWS, "और पानी? | डेटा सेंटर में, औसतन एक मिलीलीटर से भी कम। | चम्मच का पाँचवाँ हिस्सा।", "Aur paani? Data centre mein average 1 ml se bhi kam. Chammach ka 5va hissa.", lang="hi", tag="water", sfx="pop"),
    Line(NEWS, "भारी काम, | जैसे लंबा कोड, या बड़ी फ़ाइलें, | कई गुना ज़्यादा लेते हैं।", "Bhaari kaam, jaise lamba code ya badi files… kai guna zyada lete hain.", lang="hi", tag="heavy", sfx="whoosh"),
    Line(NEWS, "तो आपके घर के लिए, इसका मतलब क्या?", "Toh aapke ghar ke liye iska matlab kya?", lang="hi", tag="q", sfx="whoosh", gap=.2),
    Line(NEWS, "रिया का होमवर्क सवाल, बहुत हल्का है। | पर वही सवाल, दस बार दोबारा पूछा, | तो दस गुना बिजली।", "Riya ka homework sawal? Bahut halka. Par wahi sawal 10 baar dobara poochha… toh 10 guna bijli.", lang="hi", tag="riya", sfx="pop"),
    Line(NEWS, "तो एक नियम अपनाओ। | पहली बार में ही, पूरी बात साफ़ लिखो। | कम कोशिशें, बेहतर जवाब।", "Ek niyam apnao: pehli baar mein hi poori baat saaf likho. Kam retry, behtar jawab.", lang="hi", tag="rule", drop=True, pre=.2),
    Line(NEWS, "ये रील फ़ैमिली ग्रुप में भेजो, | और कमेंट में बताओ, आप दिन में कितने सवाल पूछते हो?", "Ye reel family group mein bhejo… aur comment mein batao: aap din mein kitne sawal poochhte ho?", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(NEWS, "एक सवाल, दो मिनट टीवी।", "1 sawal = 2 minute TV.", lang="hi", tag="loop", gap=.05),
]
