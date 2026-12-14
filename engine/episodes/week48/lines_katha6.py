"""Dev Katha · Ep 6 · "Gita sabse pehle Arjun ne nahin suni thi!" (Gita Jayanti) — voice + Hindi caption lines.
Story (Mahabharata, Bhishma Parva / Bhagavad Gita): armies face each other at Kurukshetra; Arjuna asks Krishna to place the chariot
between them (Gita 1.21-22); he sees Bhishma, Drona and his own kin, his bow Gandiva slips (1.29-30), "I will not fight" (2.9);
Krishna, his charioteer, teaches the Gita; Gita 4.1-2: "I taught this imperishable yoga to Vivasvan (the Sun), Vivasvan to Manu,
Manu to Ikshvaku"; Sanjaya, given divine sight by Vyasa, narrates it to Dhritarashtra in Hastinapur; 2.47 karmanye vadhikaraste;
18.73 Arjuna: "my delusion is destroyed", he takes up the bow.
Gita Jayanti 2026 = Mokshada Ekadashi, Margashirsha Shukla Ekadashi: Sunday 20 Dec 2026 in India
(Prokerala IST: tithi 19 Dec 10:09 PM - 20 Dec 8:15 PM; Drik Panchang tithi times match). Checked 14 Dec 2026.
Phrased "कथा के अनुसार / मान्यता है"."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Line

V = os.environ.get("KATHA_VOICE", "parler:Rohit:tense")
KATHA6 = [
    Line(V, "गीता सबसे पहले, अर्जुन ने नहीं सुनी थी!", "गीता सबसे पहले अर्जुन ने नहीं सुनी थी!", lang="hi", tag="hook", sfx="dingdong", gap=.25),
    Line(V, "कथा के अनुसार, कुरुक्षेत्र में, | दो विशाल सेनाएँ आमने-सामने खड़ी थीं।", "कथा के अनुसार, कुरुक्षेत्र में दो विशाल सेनाएँ आमने-सामने खड़ी थीं।", lang="hi", tag="war", sfx="whoosh"),
    Line(V, "अर्जुन बोले, | कृष्ण, मेरा रथ, दोनों सेनाओं के बीच ले चलो।", "अर्जुन बोले: कृष्ण, मेरा रथ दोनों सेनाओं के बीच ले चलो।", lang="hi", tag="chariot", sfx="tick"),
    Line(V, "सामने थे, दादा भीष्म, गुरु द्रोण, | और अपने ही भाई-बंधु।", "सामने थे दादा भीष्म, गुरु द्रोण… और अपने ही भाई-बंधु।", lang="hi", tag="family", sfx="dingdong"),
    Line(V, "हाथ से गांडीव धनुष छूट गया। | अर्जुन बोले, मैं नहीं लड़ूँगा!", "हाथ से गांडीव धनुष छूट गया। अर्जुन बोले: मैं नहीं लड़ूँगा!", lang="hi", tag="drop", sfx="hit"),
    Line(V, "तब सारथी कृष्ण ने, वहीं रथ पर, | अर्जुन को गीता का ज्ञान दिया।", "तब सारथी कृष्ण ने वहीं रथ पर अर्जुन को गीता का ज्ञान दिया।", lang="hi", tag="gita", sfx="chime"),
    Line(V, "पर गीता में ही कृष्ण कहते हैं, | ये ज्ञान, मैंने सबसे पहले, सूर्य देव को दिया था!", "पर गीता में ही कृष्ण कहते हैं: ये ज्ञान मैंने सबसे पहले सूर्य देव को दिया था!", lang="hi", tag="sun", sfx="hit", drop=True),
    Line(V, "सूर्य से मनु ने सीखा, | और मनु से राजा इक्ष्वाकु ने।", "सूर्य से मनु ने सीखा… और मनु से राजा इक्ष्वाकु ने।", lang="hi", tag="chain", sfx="tick"),
    Line(V, "और दूर हस्तिनापुर में, संजय, | दिव्य दृष्टि से, ये सब धृतराष्ट्र को सुना रहे थे।", "और दूर हस्तिनापुर में संजय दिव्य दृष्टि से ये सब धृतराष्ट्र को सुना रहे थे।", lang="hi", tag="sanjay", sfx="whoosh"),
    Line(V, "सार एक ही था, | कर्म करो, फल की चिंता मत करो।", "सार एक ही था: कर्म करो, फल की चिंता मत करो।", lang="hi", tag="karma", sfx="chime"),
    Line(V, "अर्जुन का मोह टूटा, | और उन्होंने फिर से धनुष उठा लिया।", "अर्जुन का मोह टूटा… और उन्होंने फिर से धनुष उठा लिया।", lang="hi", tag="rise", sfx="hit"),
    Line(V, "मान्यता है, वो दिन था, मार्गशीर्ष शुक्ल एकादशी। | इस साल गीता जयंती, रविवार, बीस दिसंबर को है।", "मान्यता है, वो दिन था मार्गशीर्ष शुक्ल एकादशी। इस साल गीता जयंती: रविवार, 20 दिसंबर।", lang="hi", tag="date", sfx="dingdong"),
    Line(V, "ये कहानी उस दोस्त को भेजो, जो किसी बड़े फ़ैसले में उलझा है, | और याद रखना,", "ये कहानी उस दोस्त को भेजो जो किसी बड़े फ़ैसले में उलझा है… और याद रखना,", lang="hi", tag="cta", sfx="pop", gap=.15),
    Line(V, "गीता सबसे पहले, अर्जुन ने नहीं सुनी थी!", "गीता सबसे पहले अर्जुन ने नहीं सुनी थी!", lang="hi", tag="loop", gap=.05),
]
