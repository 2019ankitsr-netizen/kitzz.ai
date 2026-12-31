"""Dev Katha · Ep 11 · "Ganga dharti par utrin, to Shiv ne unhe jataon mein kyon rok liya?" (Ganga Avataran / Bhagirath) — voice + Hindi caption lines.
Story (Valmiki Ramayana Bala Kanda 38-44; also Bhagavata, Padma and Narada Purana tradition): King Sagara of Ayodhya performs an
Ashvamedha; Indra steals the horse and leaves it in Patala near sage Kapila. Sagara's 60,000 sons dig through the earth, find the
horse, take Kapila for the thief, and are burnt to ash by his gaze. Their liberation needs Ganga's water; Anshuman and Dilipa try
for generations; Bhagiratha's tapasya wins Brahma's boon, but Ganga's force would wash the earth away, so Bhagiratha pleases Shiva,
who catches her in his matted locks and releases a gentle stream. Ganga follows Bhagiratha's chariot to the sea (Ganga Sagar, Sagar
Island, Kapil Muni ashram), the ashes are washed and the sons freed; she is called Bhagirathi.
Date card: Makar Sankranti 2027 = Friday 15 Jan 2027 (Sun enters Makar ~9:14 PM IST on 14 Jan; punya kaal 15 Jan 7:15 AM-5:46 PM,
Delhi) — checked 31 Dec 2026 on aajtak.in (panchang) and prokerala.com; Gangasagar Mela snan is on Makar Sankranti.
Phrased "कथा के अनुसार / मान्यता है"."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Line as _Line

V = os.environ.get("KATHA_VOICE", "parler:Rohit:tense")
SP = float(os.environ.get("KATHA_SPEED", "1.3"))   # Kokoro pace (ignored for Parler voices)
def Line(*a, **k): k.setdefault("speed", SP); k.setdefault("gap", .25); return _Line(*a, **k)
HOOK_SAY = "गंगा धरती पर उतरीं, तो शिव ने उन्हें जटाओं में क्यों रोक लिया?"
HOOK_CAP = "गंगा धरती पर उतरीं… तो शिव ने उन्हें जटाओं में क्यों रोक लिया?"
KATHA11 = [
    Line(V, HOOK_SAY, HOOK_CAP, lang="hi", tag="hook", sfx="dingdong", gap=.25),
    Line(V, "कथा के अनुसार, राजा सगर ने, | अश्वमेध का घोड़ा छोड़ा।", "कथा के अनुसार, राजा सगर ने अश्वमेध का घोड़ा छोड़ा।", lang="hi", tag="sagar", sfx="whoosh"),
    Line(V, "इंद्र ने घोड़ा चुराकर, | कपिल मुनि के पास बाँध दिया।", "इंद्र ने घोड़ा चुराकर कपिल मुनि के पास बाँध दिया।", lang="hi", tag="horse", sfx="hit"),
    Line(V, "सगर के साठ हज़ार बेटे, खोदते हुए पहुँचे, | और मुनि को ही चोर समझ बैठे!", "सगर के 60,000 बेटे खोदते हुए पहुँचे… और मुनि को ही चोर समझ बैठे!", lang="hi", tag="sons", sfx="whoosh"),
    Line(V, "कपिल मुनि ने आँखें खोलीं, | और साठ हज़ार बेटे, राख हो गए!", "कपिल मुनि ने आँखें खोलीं… और 60,000 बेटे राख हो गए!", lang="hi", tag="ash", sfx="hit", drop=True),
    Line(V, "मुक्ति के लिए, गंगा का जल चाहिए था, | पर पीढ़ियों तक, कोई ला न सका।", "मुक्ति के लिए गंगा का जल चाहिए था… पर पीढ़ियों तक कोई ला न सका।", lang="hi", tag="gens", sfx="chime"),
    Line(V, "फिर भगीरथ की तपस्या से, | ब्रह्मा जी ने, गंगा को धरती पर भेजने का वर दिया।", "फिर भगीरथ की तपस्या से ब्रह्मा जी ने गंगा को धरती पर भेजने का वर दिया।", lang="hi", tag="tapas", sfx="chime"),
    Line(V, "पर गंगा के वेग से, | पूरी धरती बह जाती!", "पर गंगा के वेग से पूरी धरती बह जाती!", lang="hi", tag="force", sfx="hit"),
    Line(V, "मान्यता है, तब शिव ने, गंगा को जटाओं में बाँध लिया, | और धीरे से, एक धारा छोड़ी।", "मान्यता है, तब शिव ने गंगा को जटाओं में बाँध लिया… और धीरे से एक धारा छोड़ी।", lang="hi", tag="jata", sfx="dingdong"),
    Line(V, "गंगा, भगीरथ के रथ के पीछे, सागर तक पहुँचीं, | और साठ हज़ार बेटों को मुक्ति मिली।", "गंगा भगीरथ के रथ के पीछे सागर तक पहुँचीं… और 60,000 बेटों को मुक्ति मिली।", lang="hi", tag="sea", sfx="chime"),
    Line(V, "इस मकर संक्रांति, शुक्रवार, पंद्रह जनवरी को, | गंगासागर में लाखों लोग डुबकी लगाएँगे।", "इस मकर संक्रांति, शुक्रवार 15 जनवरी को गंगासागर में लाखों लोग डुबकी लगाएँगे।", lang="hi", tag="date", sfx="chime"),
    Line(V, "ये कहानी उस दोस्त को भेजो, जो कोई काम बीच में नहीं छोड़ता, | और पूछना,", "ये कहानी उस दोस्त को भेजो जो कोई काम बीच में नहीं छोड़ता… और पूछना,", lang="hi", tag="cta", sfx="pop", gap=.15),
    Line(V, HOOK_SAY, HOOK_CAP, lang="hi", tag="loop", gap=.05),
]
