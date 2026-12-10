"""Dev Katha · Ep 5 · "Ek bachcha zinda Yamraj ke darwaze par pahuncha" (Nachiketa, Katha Upanishad) — voice + Hindi caption lines.
Story (Katha Upanishad 1.1-1.2): Vajashravas' sarvasva-dana yagya, old barren cows; Nachiketa asks three times "to whom will you give me?";
the father, angry: "to Death"; Nachiketa waits three nights at Yama's door without food; Yama grants three boons:
(1) father calm and welcoming, (2) the fire that leads to heaven (Nachiketa agni), (3) what happens after death;
Yama offers wealth, kingdoms, long life instead; Nachiketa refuses; Yama teaches that the Self is neither born nor dies (KU 1.2.18).
Phrased "कथा के अनुसार / मान्यता है". Checked 10 Dec 2026 (Wikipedia: Nachiketa, Katha Upanishad; sacred-texts SBE 15)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Line

V = os.environ.get("KATHA_VOICE", "parler:Rohit:tense")
KATHA5 = [
    Line(V, "एक बच्चा, ज़िंदा, यमराज के दरवाज़े पर पहुँच गया!", "एक बच्चा, ज़िंदा, यमराज के दरवाज़े पर पहुँच गया!", lang="hi", tag="hook", sfx="dingdong", gap=.25),
    Line(V, "कथा के अनुसार, ऋषि वाजश्रवा ने यज्ञ में, | सब कुछ दान करने का संकल्प लिया।", "कथा के अनुसार, ऋषि वाजश्रवा ने यज्ञ में सब कुछ दान करने का संकल्प लिया।", lang="hi", tag="yagya", sfx="whoosh"),
    Line(V, "पर दान में दीं, बूढ़ी, कमज़ोर गायें, | जो दूध तक नहीं देती थीं।", "पर दान में दीं बूढ़ी, कमज़ोर गायें… जो दूध तक नहीं देती थीं।", lang="hi", tag="cows", sfx="tick"),
    Line(V, "बेटा नचिकेता बोला, | पिताजी, मुझे किसे दान करोगे? | एक बार, दो बार, तीन बार!", "बेटा नचिकेता बोला: पिताजी, मुझे किसे दान करोगे? एक बार, दो बार, तीन बार!", lang="hi", tag="ask", sfx="dingdong"),
    Line(V, "गुस्से में पिता बोले, | जा, तुझे मृत्यु को दिया!", "गुस्से में पिता बोले: जा, तुझे मृत्यु को दिया!", lang="hi", tag="anger", sfx="hit"),
    Line(V, "नचिकेता सच में यमलोक पहुँच गया, | और तीन रात, भूखा प्यासा, दरवाज़े पर बैठा रहा।", "नचिकेता सच में यमलोक पहुँच गया… और तीन रात भूखा-प्यासा दरवाज़े पर बैठा रहा।", lang="hi", tag="wait", sfx="whoosh"),
    Line(V, "लौटकर यमराज बोले, | तीन रातों के बदले, तीन वरदान माँगो!", "लौटकर यमराज बोले: तीन रातों के बदले, तीन वरदान माँगो!", lang="hi", tag="yama", sfx="hit"),
    Line(V, "पहला, पिता का गुस्सा शांत हो। | दूसरा, स्वर्ग तक ले जाने वाली अग्नि का ज्ञान।", "पहला: पिता का गुस्सा शांत हो। दूसरा: स्वर्ग वाली अग्नि का ज्ञान।", lang="hi", tag="boons", sfx="chime"),
    Line(V, "और तीसरा, | मृत्यु के बाद, क्या होता है?", "और तीसरा: मृत्यु के बाद क्या होता है?", lang="hi", tag="third", sfx="dingdong"),
    Line(V, "यमराज ने सोना, राज्य, लंबी उम्र, सब देना चाहा। | नचिकेता बोला, ये सब आप ही रखिए!", "यमराज ने सोना, राज्य, लंबी उम्र सब देना चाहा… नचिकेता बोला: ये सब आप ही रखिए!", lang="hi", tag="tempt", sfx="whoosh", drop=True),
    Line(V, "हारकर यमराज ने आत्मा का ज्ञान दिया, | जो न जन्म लेती है, न मरती है।", "हारकर यमराज ने आत्मा का ज्ञान दिया: जो न जन्म लेती है, न मरती है।", lang="hi", tag="atma", sfx="chime"),
    Line(V, "ये संवाद, कठोपनिषद में मिलता है।", "ये संवाद कठोपनिषद में मिलता है।", lang="hi", tag="date", sfx="tick"),
    Line(V, "ये कहानी उस दोस्त को भेजो, जो सवाल पूछना नहीं छोड़ता, | और बताओ,", "ये कहानी उस दोस्त को भेजो जो सवाल पूछना नहीं छोड़ता… और बताओ,", lang="hi", tag="cta", sfx="pop", gap=.15),
    Line(V, "एक बच्चा, ज़िंदा, यमराज के दरवाज़े पर पहुँच गया!", "एक बच्चा, ज़िंदा, यमराज के दरवाज़े पर पहुँच गया!", lang="hi", tag="loop", gap=.05),
]
