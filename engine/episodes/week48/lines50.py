"""Voice + caption lines for Sharma Ghar AI Wala Ep7 · "Forward Fact Check".
Spoken text in Devanagari (natural Indic Parler voices), captions in Roman Hinglish.
Facts checked 6 Dec 2026: the "GPS / nano chip in the ₹2000 note" claim is a Nov 2016 hoax that RBI denied
(The News Minute, Deccan Chronicle, The Quint); PIB Fact Check = the Government of India fact-check unit (factcheck.pib.gov.in).
The "phone door rakho, space se radiation" midnight message is a long-running hoax forward."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Line

PAPA, BUNTY = "parler:Rohit:calm", "parler:Aman:bright"
SHARMA7 = [
    Line(PAPA, "बंटी! | नए दो हज़ार के नोट में, | चिप लगी है!", "Bunty! Naye ₹2000 ke note mein chip lagi hai!", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(BUNTY, "पापा, | ये कहाँ पढ़ा?", "Papa, ye kahan padha?", lang="hi", tag="where", sfx="pop", gap=.15),
    Line(PAPA, "मौसा जी ने ग्रुप में भेजा है। | लिखा है, सौ प्रतिशत सच!", "Mausa ji ne group mein bheja hai. Likha hai '100% sach'!", lang="hi", tag="fwd", sfx="tick"),
    Line(BUNTY, "चलिए, एआई से पूछते हैं। | क्या ये सच है? | सोर्स के साथ बताओ।", "Chaliye, AI se poochte hain: 'Kya ye sach hai? Source ke saath batao.'", lang="hi", tag="ask", sfx="tick"),
    Line(BUNTY, "देखिए। | ये अफ़वाह दो हज़ार सोलह से घूम रही है। | आरबीआई ने तभी मना कर दिया था।", "Dekhiye. Ye afwaah 2016 se ghoom rahi hai. RBI ne tabhi mana kar diya tha.", lang="hi", tag="result", sfx="chime", gap=.2),
    Line(PAPA, "अरे! | मौसा जी तो पूरे मोहल्ले को भेज चुके!", "Arre! Mausa ji toh poore mohalle ko bhej chuke!", lang="hi", tag="arre", sfx="pop"),
    Line(BUNTY, "तो याद रखिए। | पहली बात, | एआई से पूछिए, सच है क्या, और सोर्स माँगिए।", "Toh yaad rakhiye. Pehli baat: AI se poochiye 'sach hai kya?' aur source maangiye.", lang="hi", tag="tip1", sfx="whoosh"),
    Line(BUNTY, "दूसरी, | एक सरकारी साइट पर ख़ुद देखिए, | जैसे पीआईबी फ़ैक्ट चेक।", "Doosri: ek sarkari site pe khud dekhiye, jaise PIB Fact Check.", lang="hi", tag="tip2", sfx="whoosh"),
    Line(PAPA, "बढ़िया। | अब ज़रा ये वाला भी चेक कर।", "Badhiya. Ab zara ye wala bhi check kar.", lang="hi", tag="turn", pre=.3, drop=True),
    Line(PAPA, "आज रात बारह बजे फ़ोन दूर रखो, | अंतरिक्ष से रेडिएशन आएगा। | भेजा किसने? | तूने!", "'Aaj raat 12 baje phone door rakho, space se radiation aayega.' Bheja kisne? Tune!", lang="hi", tag="lesson", drop=True, gap=.4),
    Line(BUNTY, "वो तो, | मज़ाक में भेजा था पापा।", "…Woh toh mazaak mein bheja tha, Papa.", lang="hi", tag="haan", drop=True, gap=.35),
    Line(BUNTY, "ये रील उस अंकल को भेजो, | जो सब कुछ फ़ॉरवर्ड करते हैं।", "Ye reel us uncle ko bhejo jo sab kuch forward karte hain.", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(PAPA, "बंटी! | नए नोट में चिप लगी है!", "Bunty! Naye note mein chip lagi hai!", lang="hi", tag="loop", gap=.05),
]
