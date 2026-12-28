"""Dev Katha · Ep 10 · "Ghar se nikaala gaya chor rajkumar, ek raat bhookha raha, aur raja ban gaya?" (Saphala Ekadashi) — voice + Hindi caption lines.
Story (Saphala Ekadashi vrat katha, Brahmanda/Padma Purana tradition, as retold on Drik Panchang): King Mahishmana of Champavati has
four sons; the eldest, Lumpaka, wastes the treasury and insults gods and Brahmins, so the king banishes him. Lumpaka lives under an
old Peepal tree in the forest and steals from the city at night. On Paush Krishna Dashami night he has no clothes and faints from the
cold; he wakes on Ekadashi afternoon, is too weak to hunt, gathers fallen fruit, cannot bring himself to eat it, offers it at the
Peepal's roots to Shri Hari and weeps all night: an unknowing fast + night vigil. Vishnu is pleased, his sins are washed away, a
divine voice sends him home and his father hands him the kingdom. Saphala Ekadashi 2027 = Sunday 3 Jan 2027 (Paush Krishna Ekadashi;
tithi 2:24 PM 2 Jan to 4:08 PM 3 Jan IST, parana 4 Jan 7:15-9:19 AM Delhi) — checked 28 Dec 2026 against Drik Panchang (via
hindutone.com) and panchangbodh.com. Phrased "कथा के अनुसार / मान्यता है"."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Line

V = os.environ.get("KATHA_VOICE", "parler:Rohit:tense")
HOOK_SAY = "घर से निकाला गया चोर राजकुमार, एक रात भूखा रहा, और राजा बन गया? कैसे?"
HOOK_CAP = "घर से निकाला गया चोर राजकुमार एक रात भूखा रहा… और राजा बन गया? कैसे?"
KATHA10 = [
    Line(V, HOOK_SAY, HOOK_CAP, lang="hi", tag="hook", sfx="dingdong", gap=.25),
    Line(V, "कथा के अनुसार, चंपावती के राजा महिष्मान का, | सबसे बड़ा बेटा था, लुंपक।", "कथा के अनुसार, चंपावती के राजा महिष्मान का सबसे बड़ा बेटा था: लुंपक।", lang="hi", tag="king", sfx="whoosh"),
    Line(V, "पर लुंपक, पिता का सारा धन उड़ाता, | और देवताओं का अपमान करता।", "पर लुंपक पिता का सारा धन उड़ाता… और देवताओं का अपमान करता।", lang="hi", tag="wicked", sfx="hit"),
    Line(V, "तंग आकर राजा ने, उसे राज्य से निकाल दिया!", "तंग आकर राजा ने उसे राज्य से निकाल दिया!", lang="hi", tag="exile", sfx="hit", drop=True),
    Line(V, "जंगल में, एक पुराने पीपल के नीचे रहकर, | लुंपक रात को, नगर में चोरी करता।", "जंगल में एक पुराने पीपल के नीचे रहकर लुंपक रात को नगर में चोरी करता।", lang="hi", tag="peepal", sfx="whoosh"),
    Line(V, "पौष की दशमी की रात, बिना कपड़ों के, | ठंड से वो बेहोश हो गया।", "पौष की दशमी की रात, बिना कपड़ों के… ठंड से वो बेहोश हो गया।", lang="hi", tag="cold", sfx="hit"),
    Line(V, "अगले दिन, एकादशी की दोपहर होश आया। | शिकार की ताकत नहीं थी, तो गिरे हुए फल बीन लाया।", "अगले दिन, एकादशी की दोपहर होश आया। शिकार की ताकत नहीं थी, तो गिरे हुए फल बीन लाया।", lang="hi", tag="fruits", sfx="chime"),
    Line(V, "पर फल खाए नहीं। पीपल की जड़ में रखकर बोला, | हे हरि, ये आप ही लो! और रात भर, रोता जागता रहा।", "पर फल खाए नहीं। पीपल की जड़ में रखकर बोला: हे हरि, ये आप ही लो! और रात भर रोता-जागता रहा।", lang="hi", tag="offer", sfx="chime"),
    Line(V, "अनजाने में, उपवास और जागरण हो गया। | मान्यता है, श्री हरि प्रसन्न हुए, और पिता ने उसे राज्य लौटा दिया!", "अनजाने में उपवास और जागरण हो गया। मान्यता है, श्री हरि प्रसन्न हुए और पिता ने उसे राज्य लौटा दिया!", lang="hi", tag="boon", sfx="dingdong"),
    Line(V, "इस बार, सफला एकादशी, | रविवार, तीन जनवरी को है।", "इस बार सफला एकादशी रविवार, 3 जनवरी को है।", lang="hi", tag="date", sfx="chime"),
    Line(V, "ये कहानी, उस दोस्त को भेजो, जो हर साल, नए साल पर, नई शुरुआत का वादा करता है, | और पूछना,", "ये कहानी उस दोस्त को भेजो जो हर नए साल पर नई शुरुआत का वादा करता है… और पूछना,", lang="hi", tag="cta", sfx="pop", gap=.15),
    Line(V, HOOK_SAY, HOOK_CAP, lang="hi", tag="loop", gap=.05),
]
