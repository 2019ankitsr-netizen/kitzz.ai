"""Dev Katha · Ep 7 · "Brahma, Vishnu, Mahesh ko baccha kisne bana diya?" (Datta Jayanti) — voice + Hindi caption lines.
Story (popular Puranic legend, Markandeya / Bhagavata traditions, retold in Datta sampradaya): Anasuya, wife of sage Atri, famed for
her tapas and pativrata; Brahma, Vishnu and Shiva come to the ashram as ascetics to test her and ask for alms with a difficult
condition; by the power of her tapas she sprinkles water from Atri's kamandalu and turns the three into infants, feeds them and
rocks them in a cradle; Saraswati, Lakshmi and Parvati come looking for their husbands and request their return; Anasuya restores
them; the three bless her that they will be born as her son -> Dattatreya (three heads, six arms, cow and four dogs).
Datta Jayanti 2026 = Margashirsha Purnima: Wednesday 23 Dec 2026 (Prokerala India; Drik Panchang Purnima tithi
22 Dec 9:17 PM PST - 23 Dec 5:27 PM PST = 23 Dec 10:47 AM - 24 Dec 6:57 AM IST). Checked 17 Dec 2026.
Phrased "कथा के अनुसार / मान्यता है"."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Line

V = os.environ.get("KATHA_VOICE", "parler:Rohit:tense")
KATHA7 = [
    Line(V, "ब्रह्मा, विष्णु, महेश को, बच्चा किसने बना दिया?", "ब्रह्मा, विष्णु, महेश को बच्चा किसने बना दिया?", lang="hi", tag="hook", sfx="dingdong", gap=.25),
    Line(V, "कथा के अनुसार, ऋषि अत्रि की पत्नी अनसूया, | अपने तप के लिए प्रसिद्ध थीं।", "कथा के अनुसार, ऋषि अत्रि की पत्नी अनसूया अपने तप के लिए प्रसिद्ध थीं।", lang="hi", tag="ashram", sfx="whoosh"),
    Line(V, "उनकी परीक्षा लेने, | ब्रह्मा, विष्णु और महेश, साधु बनकर आश्रम पहुँचे।", "उनकी परीक्षा लेने ब्रह्मा, विष्णु और महेश साधु बनकर आश्रम पहुँचे।", lang="hi", tag="sadhu", sfx="tick"),
    Line(V, "उन्होंने भिक्षा माँगी, | पर एक बहुत ही कठिन शर्त के साथ।", "उन्होंने भिक्षा माँगी… पर एक बहुत ही कठिन शर्त के साथ।", lang="hi", tag="shart", sfx="dingdong"),
    Line(V, "अनसूया ने आँखें बंद कीं, | और तीनों पर, कमंडल का जल छिड़क दिया।", "अनसूया ने आँखें बंद कीं और तीनों पर कमंडल का जल छिड़क दिया।", lang="hi", tag="jal", sfx="chime"),
    Line(V, "पल भर में, तीनों देव, | छोटे-छोटे बच्चे बन गए!", "पल भर में तीनों देव छोटे-छोटे बच्चे बन गए!", lang="hi", tag="babies", sfx="hit", drop=True),
    Line(V, "अनसूया ने उन्हें दूध पिलाया, | और पालने में झुलाकर, लोरी सुनाई।", "अनसूया ने उन्हें दूध पिलाया और पालने में झुलाकर लोरी सुनाई।", lang="hi", tag="cradle", sfx="tick"),
    Line(V, "उधर सरस्वती, लक्ष्मी और पार्वती, | अपने पतियों को ढूँढती हुई, आश्रम आ पहुँचीं।", "उधर सरस्वती, लक्ष्मी और पार्वती अपने पतियों को ढूँढती हुई आश्रम आ पहुँचीं।", lang="hi", tag="devis", sfx="whoosh"),
    Line(V, "हाथ जोड़कर विनती की, तो अनसूया ने तीनों को फिर से देव बना दिया, | और वरदान मिला, हम तुम्हारे पुत्र बनेंगे।", "विनती पर अनसूया ने तीनों को फिर से देव बना दिया… और वरदान मिला: हम तुम्हारे पुत्र बनेंगे।", lang="hi", tag="boon", sfx="chime"),
    Line(V, "मान्यता है, ऐसे जन्मे भगवान दत्तात्रेय, | तीन मुख, छह हाथ, साथ में एक गाय और चार कुत्ते।", "मान्यता है, ऐसे जन्मे भगवान दत्तात्रेय: तीन मुख, छह हाथ, साथ में एक गाय और चार कुत्ते।", lang="hi", tag="datta", sfx="dingdong"),
    Line(V, "दत्त जयंती, इस साल, बुधवार, तेईस दिसंबर को है।", "दत्त जयंती इस साल: बुधवार, 23 दिसंबर।", lang="hi", tag="date", sfx="dingdong"),
    Line(V, "ये कहानी उस दोस्त को भेजो, जिसकी मम्मी के आगे किसी की नहीं चलती, | और पूछना,", "ये कहानी उस दोस्त को भेजो जिसकी मम्मी के आगे किसी की नहीं चलती… और पूछना,", lang="hi", tag="cta", sfx="pop", gap=.15),
    Line(V, "ब्रह्मा, विष्णु, महेश को, बच्चा किसने बना दिया?", "ब्रह्मा, विष्णु, महेश को बच्चा किसने बना दिया?", lang="hi", tag="loop", gap=.05),
]
