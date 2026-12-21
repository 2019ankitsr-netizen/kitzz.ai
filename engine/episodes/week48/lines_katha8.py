"""Dev Katha · Ep 8 · "Yamraj ka paash ek 16 saal ke bachche par fail kyon hua?" (Markandeya) — voice + Hindi caption lines.
Story (Markandeya Purana / Shiva Purana tradition, the Kalantaka legend, temple lore of Thirukkadaiyur): sage Mrikandu and his wife
Marudvati are childless and do tapas to Shiva; Shiva offers a choice: a long-lived ordinary son, or a gifted, devoted son who
will live only 16 years; they choose the gifted son, Markandeya; he grows into a great Shiva bhakt; in his 16th year he learns the
truth and sits before a Shivling in worship; Yama comes on his buffalo and throws his noose (pasha); Markandeya clings to the
linga, so the noose falls around the linga too; Shiva emerges, stops/strikes Yama (Kalantaka, "ender of death"); Markandeya is
blessed to stay 16 forever (chiranjeevi). Popular belief links the Mahamrityunjaya mantra (Rigveda 7.59.12) with this story.
No festival this episode: the closing card is the Mahamrityunjaya mantra. Checked 21 Dec 2026 (Wikipedia: Markandeya, Kalantaka).
Phrased "कथा के अनुसार / मान्यता है"."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Line

V = os.environ.get("KATHA_VOICE", "parler:Rohit:tense")
HOOK_SAY = "यमराज का पाश, एक सोलह साल के बच्चे पर, फेल क्यों हुआ?"
HOOK_CAP = "यमराज का पाश एक 16 साल के बच्चे पर फेल क्यों हुआ?"
KATHA8 = [
    Line(V, HOOK_SAY, HOOK_CAP, lang="hi", tag="hook", sfx="dingdong", gap=.25),
    Line(V, "कथा के अनुसार, ऋषि मृकंडु की कोई संतान नहीं थी, | तो उन्होंने शिव जी का कठोर तप किया।", "कथा के अनुसार, ऋषि मृकंडु की कोई संतान नहीं थी, तो उन्होंने शिव जी का कठोर तप किया।", lang="hi", tag="tapas", sfx="whoosh"),
    Line(V, "शिव जी ने पूछा, लंबी उम्र वाला साधारण पुत्र, | या गुणी पुत्र, जो सिर्फ़ सोलह साल जिए?", "शिव जी ने पूछा: लंबी उम्र वाला साधारण पुत्र… या गुणी पुत्र, जो सिर्फ़ 16 साल जिए?", lang="hi", tag="choice", sfx="dingdong"),
    Line(V, "उन्होंने गुणी पुत्र चुना, | और जन्म हुआ, मार्कण्डेय का।", "उन्होंने गुणी पुत्र चुना… और जन्म हुआ मार्कण्डेय का।", lang="hi", tag="birth", sfx="chime"),
    Line(V, "मार्कण्डेय, महान शिव भक्त बने। | पर सोलहवें साल, माता-पिता उदास रहने लगे।", "मार्कण्डेय महान शिव भक्त बने। पर सोलहवें साल माता-पिता उदास रहने लगे।", lang="hi", tag="sixteen", sfx="tick"),
    Line(V, "सच जानकर, मार्कण्डेय, शिवलिंग के सामने बैठ गए, | और दिन-रात, शिव का जाप करने लगे।", "सच जानकर मार्कण्डेय शिवलिंग के सामने बैठ गए और दिन-रात शिव का जाप करने लगे।", lang="hi", tag="jaap", sfx="chime"),
    Line(V, "तय दिन, भैंसे पर सवार होकर, | खुद यमराज आ पहुँचे।", "तय दिन, भैंसे पर सवार होकर खुद यमराज आ पहुँचे।", lang="hi", tag="yama", sfx="hit", drop=True),
    Line(V, "मार्कण्डेय ने शिवलिंग को, कसकर पकड़ लिया। | यमराज ने पाश फेंका, तो वो शिवलिंग पर भी जा गिरा!", "मार्कण्डेय ने शिवलिंग को कसकर पकड़ लिया। यमराज ने पाश फेंका… तो वो शिवलिंग पर भी जा गिरा!", lang="hi", tag="paash", sfx="whoosh"),
    Line(V, "तभी शिवलिंग से, क्रोधित शिव प्रकट हुए! | इसी रूप को कहते हैं, कालांतक।", "तभी शिवलिंग से क्रोधित शिव प्रकट हुए! इसी रूप को कहते हैं: कालांतक।", lang="hi", tag="shiva", sfx="hit"),
    Line(V, "मान्यता है, शिव ने वरदान दिया, | कि मार्कण्डेय, हमेशा सोलह साल के ही रहेंगे। चिरंजीवी!", "मान्यता है, शिव ने वरदान दिया कि मार्कण्डेय हमेशा 16 साल के ही रहेंगे। चिरंजीवी!", lang="hi", tag="boon", sfx="chime"),
    Line(V, "मान्यता है, महामृत्युंजय मंत्र, इसी कथा से जुड़ा है। | ओम त्र्यम्बकं यजामहे।", "मान्यता है, महामृत्युंजय मंत्र इसी कथा से जुड़ा है। ॐ त्र्यम्बकं यजामहे।", lang="hi", tag="date", sfx="dingdong"),
    Line(V, "ये कहानी उस दोस्त को भेजो, जो हर बार, आख़िरी मिनट पर बच निकलता है, | और पूछना,", "ये कहानी उस दोस्त को भेजो जो हर बार आख़िरी मिनट पर बच निकलता है… और पूछना,", lang="hi", tag="cta", sfx="pop", gap=.15),
    Line(V, HOOK_SAY, HOOK_CAP, lang="hi", tag="loop", gap=.05),
]
