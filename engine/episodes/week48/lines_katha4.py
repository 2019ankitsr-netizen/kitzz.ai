"""Dev Katha · Ep 4 · "Sita swayamvar ka dhanush, Ram se pehle kisne uthaya?" (Vivah Panchami) — voice + Hindi caption lines.
Legend: Shiva's bow Pinaka kept at King Janak's palace; the popular folk tradition that young Sita moved it while playing;
Janak's vow; the kings fail; on Vishwamitra's signal Ram lifts it, strings it and it breaks; varmala. Phrased "कथा के अनुसार / मान्यता है".
Vivah Panchami: Monday 14 Dec 2026 (Margashirsha Shukla Panchami; Drik Panchang listing + HinduTone, checked 7 Dec 2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Line

V = os.environ.get("KATHA_VOICE", "parler:Rohit:tense")
KATHA4 = [
    Line(V, "सीता स्वयंवर का धनुष, | राम से पहले किसने उठाया था? | मान्यता है, एक छोटी सी बच्ची ने!", "सीता स्वयंवर का धनुष राम से पहले किसने उठाया? मान्यता है… एक छोटी बच्ची ने!", lang="hi", tag="hook", sfx="dingdong", gap=.25),
    Line(V, "ये था भगवान शिव का धनुष, पिनाक। | कथा के अनुसार, ये राजा जनक के महल में रखा था।", "ये था भगवान शिव का धनुष: पिनाक। कथा के अनुसार, ये राजा जनक के महल में रखा था।", lang="hi", tag="pinaka", sfx="whoosh"),
    Line(V, "मान्यता है, एक दिन नन्ही सीता ने, खेल खेल में, | वो भारी धनुष उठाकर, एक तरफ़ रख दिया!", "मान्यता है, एक दिन नन्ही सीता ने खेल-खेल में वो भारी धनुष उठाकर एक तरफ़ रख दिया!", lang="hi", tag="sita", sfx="dingdong"),
    Line(V, "राजा जनक ने प्रण लिया, | सीता का विवाह उसी से होगा, | जो इस धनुष पर प्रत्यंचा चढ़ा दे।", "राजा जनक ने प्रण लिया: सीता का विवाह उसी से होगा, जो इस धनुष पर प्रत्यंचा चढ़ा दे।", lang="hi", tag="pran", sfx="hit"),
    Line(V, "स्वयंवर में, दूर दूर से राजा आए। | पर कोई धनुष, हिला तक न सका!", "स्वयंवर में दूर-दूर से राजा आए… पर कोई धनुष हिला तक न सका!", lang="hi", tag="kings", sfx="whoosh"),
    Line(V, "जनक जी बोले, | क्या धरती वीरों से खाली हो गई?", "जनक जी बोले: क्या धरती वीरों से खाली हो गई?", lang="hi", tag="nirash", sfx="tick"),
    Line(V, "तब गुरु विश्वामित्र का इशारा मिला, | और श्री राम उठे।", "तब गुरु विश्वामित्र का इशारा मिला… और श्री राम उठे।", lang="hi", tag="ram", sfx="chime"),
    Line(V, "राम ने धनुष उठाया, प्रत्यंचा खींची, | और एक गर्जना के साथ, | धनुष बीच से टूट गया!", "राम ने धनुष उठाया, प्रत्यंचा खींची… और गर्जना के साथ धनुष बीच से टूट गया!", lang="hi", tag="break", sfx="hit", drop=True),
    Line(V, "सीता जी ने, श्री राम को वरमाला पहनाई। | वही दिन, आज विवाह पंचमी कहलाता है।", "सीता जी ने श्री राम को वरमाला पहनाई। वही दिन आज विवाह पंचमी कहलाता है।", lang="hi", tag="varmala", sfx="dingdong"),
    Line(V, "इस साल विवाह पंचमी, | सोमवार, चौदह दिसंबर को है।", "इस साल विवाह पंचमी: सोमवार, 14 दिसंबर।", lang="hi", tag="date", sfx="tick"),
    Line(V, "ये कहानी उस दोस्त को भेजो, जिसकी इस सीज़न शादी है, | और पूछो,", "ये कहानी उस दोस्त को भेजो जिसकी इस सीज़न शादी है… और पूछो,", lang="hi", tag="cta", sfx="pop", gap=.15),
    Line(V, "सीता स्वयंवर का धनुष, राम से पहले किसने उठाया था?", "सीता स्वयंवर का धनुष राम से पहले किसने उठाया?", lang="hi", tag="loop", gap=.05),
]
