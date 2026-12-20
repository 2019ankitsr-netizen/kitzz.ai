"""Voice + caption lines for Sharma Ghar AI Wala Ep9 · "Budget 2027".
Spoken text in Devanagari (natural Indic Parler voices), captions in Roman Hinglish.
Facts checked 20 Dec 2026: 50/30/20 rule = 50% needs, 30% wants, 20% savings (popularised by Elizabeth Warren, "All Your Worth");
security advice (Norton, Bitdefender, ESET): never paste account numbers, passwords or OTPs into an AI chatbot; share only totals.
Example numbers (Rs 60,000 income, Rs 3,000 samosa) are fictional."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Line

MUMMY, BUNTY, PAPA = "parler:Rani:calm", "parler:Aman:bright", "parler:Rohit:calm"
SHARMA9 = [
    Line(MUMMY, "बंटी! | दो हज़ार सत्ताईस का बजट, | एआई से बनवाना है!", "Bunty! 2027 ka budget AI se banwana hai!", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(BUNTY, "बढ़िया मम्मी! | पर रुको, | पासबुक की फ़ोटो मत डालना!", "Badhiya Mummy! Par ruko, passbook ki photo mat daalna!", lang="hi", tag="where", sfx="pop", gap=.15),
    Line(MUMMY, "अरे! | मैं तो खाता नंबर, | और ओटीपी भी लिखने वाली थी!", "Arre! Main toh khaata number aur OTP bhi likhne wali thi!", lang="hi", tag="fwd", sfx="tick"),
    Line(BUNTY, "बिल्कुल नहीं। | एआई को सिर्फ़ टोटल बताओ। | महीने की कमाई, और ख़र्चे।", "Bilkul nahi. AI ko sirf total batao: mahine ki kamaai aur kharche.", lang="hi", tag="ask", sfx="tick"),
    Line(BUNTY, "अब बोलो, | इसे पचास, तीस, बीस में बाँट दो, | और बचत कहाँ हो सकती है?", "Ab bolo: 'Ise 50-30-20 mein baant do. Bachat kahan ho sakti hai?'", lang="hi", tag="quiz", sfx="pop"),
    Line(MUMMY, "अरे वाह! | आधा ज़रूरत, | तीस शौक़, | और बीस बचत!", "Arre wah! Aadha zaroorat, 30 shauk, aur 20 bachat!", lang="hi", tag="result", sfx="chime", gap=.2),
    Line(BUNTY, "तो याद रखो। | पहली बात, | सिर्फ़ टोटल बताओ। | खाता नंबर, पासवर्ड, ओटीपी, कभी नहीं।", "Toh yaad rakho. Pehli baat: sirf total batao. Khaata number, password, OTP kabhi nahi.", lang="hi", tag="tip1", sfx="whoosh"),
    Line(BUNTY, "दूसरी, | बोलो, पचास तीस बीस में बाँटो, | और बचत ढूँढो।", "Doosri: bolo '50-30-20 mein baanto aur bachat dhoondho.'", lang="hi", tag="tip2", sfx="whoosh"),
    Line(MUMMY, "सुनिए जी! | एआई कह रहा है, | एक ख़र्चा बहुत बढ़ गया है।", "Suniye ji! AI keh raha hai, ek kharcha bahut badh gaya hai.", lang="hi", tag="turn", pre=.3, drop=True),
    Line(PAPA, "कौन सा? | बिजली का बिल?", "Kaunsa? Bijli ka bill?", lang="hi", tag="lesson", drop=True, gap=.3),
    Line(MUMMY, "आपका समोसा बजट! | महीने के तीन हज़ार!", "Aapka samosa budget! Mahine ke 3,000!", lang="hi", tag="galat", drop=True, gap=.2),
    Line(PAPA, "बंटी, | ये एआई, | मेरे ख़िलाफ़ है।", "Bunty… ye AI mere khilaaf hai.", lang="hi", tag="haan", drop=True, gap=.35),
    Line(BUNTY, "ये रील घर के फ़ाइनेंस मिनिस्टर को भेजो, | जो हर महीने का हिसाब रखते हैं।", "Ye reel ghar ke finance minister ko bhejo, jo har mahine ka hisaab rakhte hain.", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(MUMMY, "बंटी! | एआई से बजट बनवाना है!", "Bunty! AI se budget banwana hai!", lang="hi", tag="loop", gap=.05),
]
