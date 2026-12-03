"""Dev Katha · Ep 3 · "Ganesh ji ne apna hi daant kyon toda?" (Ekadanta) — voice + Hindi caption lines.
Legend per the popular Mahabharata-scribe tradition (Vyasa dictates, Ganesha's condition "never pause", Vyasa's counter
"understand every verse", the pen breaks and Ganesha writes on with his own tusk). Phrased "कथा के अनुसार / मान्यता है".
Next Vinayaka (Krichchhra) Chaturthi: Sunday 13 Dec 2026 (Drik Panchang + HinduTone, checked 3 Dec 2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Line

V = os.environ.get("KATHA_VOICE", "parler:Rohit:tense")
KATHA3 = [
    Line(V, "गणेश जी ने, अपना ही दाँत क्यों तोड़ा? | कथा के अनुसार, | एक किताब लिखने के लिए!", "गणेश जी ने अपना ही दाँत क्यों तोड़ा? कथा के अनुसार… एक किताब लिखने के लिए!", lang="hi", tag="hook", sfx="dingdong", gap=.25),
    Line(V, "महर्षि वेद व्यास के मन में, पूरी महाभारत थी। | मान्यता है, एक लाख श्लोक!", "महर्षि वेद व्यास के मन में पूरी महाभारत थी। मान्यता है, 1 लाख श्लोक!", lang="hi", tag="epic", sfx="whoosh"),
    Line(V, "पर इतनी तेज़ी से, लिखेगा कौन? | ब्रह्मा जी ने कहा, | गणेश जी से कहिए।", "पर इतनी तेज़ी से लिखेगा कौन? ब्रह्मा जी ने कहा: गणेश जी से कहिए।", lang="hi", tag="who", sfx="tick"),
    Line(V, "गणेश जी मान गए, पर एक शर्त पर। | आप बोलते हुए, एक पल भी रुके, | तो मैं लिखना छोड़ दूँगा।", "गणेश जी मान गए, पर एक शर्त पर: आप एक पल भी रुके, तो मैं लिखना छोड़ दूँगा।", lang="hi", tag="shart1", sfx="hit"),
    Line(V, "व्यास जी बोले, ठीक है, | पर आप हर श्लोक का अर्थ समझकर ही लिखेंगे।", "व्यास जी बोले: ठीक है, पर हर श्लोक का अर्थ समझकर ही लिखिए।", lang="hi", tag="shart2", sfx="hit"),
    Line(V, "लिखाई शुरू हुई। | जब व्यास जी को सोचने का समय चाहिए होता, | वो एक कठिन श्लोक बोल देते।", "लिखाई शुरू हुई। जब व्यास जी को सोचने का समय चाहिए होता, वो एक कठिन श्लोक बोल देते।", lang="hi", tag="likh", sfx="whoosh"),
    Line(V, "और फिर, लिखते लिखते, | गणेश जी की कलम टूट गई!", "और फिर, लिखते-लिखते… गणेश जी की कलम टूट गई!", lang="hi", tag="break", sfx="hit", drop=True),
    Line(V, "रुकते, तो शर्त टूट जाती। | तो गणेश जी ने, अपना ही दाँत तोड़ा, | और उसी से लिखते रहे!", "रुकते, तो शर्त टूट जाती। तो गणेश जी ने अपना ही दाँत तोड़ा… और उसी से लिखते रहे!", lang="hi", tag="tusk", sfx="dingdong"),
    Line(V, "इसीलिए उन्हें कहते हैं, एकदंत। | वादा निभाने के लिए, अपना दाँत दे दिया।", "इसीलिए उन्हें कहते हैं एकदंत। वादा निभाने के लिए, अपना दाँत दे दिया।", lang="hi", tag="ekdant", sfx="chime"),
    Line(V, "अगली विनायक चतुर्थी, | रविवार, तेरह दिसंबर को है।", "अगली विनायक चतुर्थी: रविवार, 13 दिसंबर।", lang="hi", tag="date", sfx="tick"),
    Line(V, "ये कहानी उस दोस्त को भेजो, जो क्लास में सबसे तेज़ नोट्स लिखता है, | और पूछो,", "ये कहानी उस दोस्त को भेजो जो सबसे तेज़ नोट्स लिखता है… और पूछो,", lang="hi", tag="cta", sfx="pop", gap=.15),
    Line(V, "गणेश जी ने, अपना ही दाँत क्यों तोड़ा?", "गणेश जी ने अपना ही दाँत क्यों तोड़ा?", lang="hi", tag="loop", gap=.05),
]
