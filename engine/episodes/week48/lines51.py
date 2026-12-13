"""Voice + caption lines for Sharma Ghar AI Wala Ep8 · "Chhoti Ka Exam".
Spoken text in Devanagari (natural Indic Parler voices), captions in Roman Hinglish.
Facts checked 13 Dec 2026: photosynthesis = leaves make food from sunlight, water and carbon dioxide (chlorophyll), releasing oxygen;
taught in NCERT Class 7 Science (Curiosity Ch 10 "Life Processes in Plants" / older "Nutrition in Plants")."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Line

PAPA, BUNTY, PINKY = "parler:Rohit:calm", "parler:Aman:bright", "parler:Divya:bright"
SHARMA8 = [
    Line(PINKY, "भैया! | एआई से, | मेरा पूरा होमवर्क करवा दो!", "Bhaiya! AI se mera poora homework karwa do!", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(BUNTY, "करवा दूँगा। | पर कल टेस्ट में, | एआई बैठेगा क्या?", "Karwa dunga. Par kal test mein AI baithega kya?", lang="hi", tag="where", sfx="pop", gap=.15),
    Line(PINKY, "उफ़्फ़! | फ़ोटोसिंथेसिस, | कुछ समझ नहीं आता!", "Uff! Photosynthesis kuch samajh nahi aata!", lang="hi", tag="fwd", sfx="tick"),
    Line(BUNTY, "तो एआई से ऐसे बोलो। | स्टेप बाय स्टेप समझाओ, | जैसे सातवीं क्लास वाले को।", "Toh AI se aise bolo: 'Step by step samjhao, jaise Class 7 wale ko.'", lang="hi", tag="ask", sfx="tick"),
    Line(PINKY, "अरे वाह! | पत्ते, धूप, पानी और कार्बन डाइऑक्साइड से, | खाना बनाते हैं!", "Arre wah! Patte dhoop, paani aur carbon dioxide se khaana banate hain!", lang="hi", tag="result", sfx="chime", gap=.2),
    Line(BUNTY, "अब दूसरा जादू। | बोलो, | अब मुझसे पाँच सवाल पूछो।", "Ab doosra jaadu. Bolo: 'Ab mujhse 5 sawaal poochho.'", lang="hi", tag="quiz", sfx="pop"),
    Line(PINKY, "तीन सही! | दो ग़लत, | पर एआई ने हिंट देकर समझाया!", "3 sahi! 2 galat, par AI ne hint dekar samjhaya!", lang="hi", tag="arre", sfx="chime"),
    Line(BUNTY, "तो याद रखो। | पहली बात, | आंसर मत माँगो, | स्टेप बाय स्टेप समझाने को बोलो।", "Toh yaad rakho. Pehli baat: answer mat maango, step by step samjhane ko bolo.", lang="hi", tag="tip1", sfx="whoosh"),
    Line(BUNTY, "दूसरी, | फिर बोलो, मुझसे सवाल पूछो। | तभी याद रहेगा।", "Doosri: phir bolo 'mujhse sawaal poochho'. Tabhi yaad rahega.", lang="hi", tag="tip2", sfx="whoosh"),
    Line(PINKY, "पापा! | अब आपका टेस्ट। | पौधे खाना कहाँ बनाते हैं?", "Papa! Ab aapka test. Paudhe khaana kahan banate hain?", lang="hi", tag="turn", pre=.3, drop=True),
    Line(PAPA, "आसान है! | रसोई में!", "Aasaan hai! Rasoi mein!", lang="hi", tag="lesson", drop=True, gap=.3),
    Line(PINKY, "ग़लत पापा! | पत्तों में!", "Galat Papa! Patton mein!", lang="hi", tag="galat", drop=True, gap=.2),
    Line(PAPA, "बंटी, | मेरी भी एआई ट्यूशन लगवा दे।", "Bunty… meri bhi AI tuition lagwa de.", lang="hi", tag="haan", drop=True, gap=.35),
    Line(BUNTY, "ये रील अपने छोटे भाई या बहन को भेजो, | जो होमवर्क से भागते हैं।", "Ye reel apne chhote bhai ya behen ko bhejo, jo homework se bhaagte hain.", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(PINKY, "भैया! | एआई से होमवर्क करवा दो!", "Bhaiya! AI se homework karwa do!", lang="hi", tag="loop", gap=.05),
]
