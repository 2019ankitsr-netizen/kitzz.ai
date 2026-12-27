"""Voice + caption lines for Sharma Ghar AI Wala Ep10 · "Resolution Plan" (posts Sun 3 Jan 2027).
Spoken text in Devanagari (natural Indic Parler voices), captions in Roman Hinglish.
Advice checked 27 Dec 2026: habit research (Scientific American, WEF/psychology of resolutions, London Business School)
favours small, specific starting goals and pre-planned "if-then" answers to obstacles (implementation intentions, Gollwitzer).
The 10-minute walk / 4-week plan and the 6 AM twist are fictional comedy, not medical advice."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Line

MUMMY, BUNTY, PAPA = "parler:Rani:calm", "parler:Aman:bright", "parler:Rohit:calm"
SHARMA10 = [
    Line(PAPA, "बंटी! | इस साल, | मैं रोज़ दस किलोमीटर दौड़ूँगा!", "Bunty! Is saal main roz 10 km daudunga!", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(BUNTY, "पापा, | आज तीन जनवरी है। | पिछले साल भी यही बोला था।", "Papa, aaj 3 January hai. Pichhle saal bhi yahi bola tha.", lang="hi", tag="where", sfx="pop", gap=.15),
    Line(PAPA, "इस बार, | एआई से पूरा प्लान बनवाऊँगा!", "Is baar AI se poora plan banwaunga!", lang="hi", tag="fwd", sfx="tick"),
    Line(BUNTY, "ठीक है। | पर बड़ा नहीं, छोटा माँगो। | बोलो, दस मिनट वॉक से शुरू, | चार हफ़्ते का प्लान दो।", "Theek hai. Par bada nahi, chhota maango: '10 minute walk se shuru, 4 hafte ka plan do.'", lang="hi", tag="ask", sfx="tick"),
    Line(BUNTY, "और ये भी बोलो, | मेरे बहाने पहले से सोचो, | और हर बहाने का जवाब दो।", "Aur ye bhi bolo: 'Mere bahaane pehle se socho, har bahaane ka jawab do.'", lang="hi", tag="quiz", sfx="pop"),
    Line(PAPA, "अरे वाह! | ठंड है, तो घर में वॉक। | टाइम नहीं, तो खाने के बाद।", "Arre wah! Thand hai toh ghar mein walk. Time nahi toh khaane ke baad.", lang="hi", tag="result", sfx="chime", gap=.2),
    Line(BUNTY, "तो याद रखो। | पहली बात, | बड़ा नहीं, छोटा प्लान माँगो।", "Toh yaad rakho. Pehli baat: bada nahi, chhota plan maango.", lang="hi", tag="tip1", sfx="whoosh"),
    Line(BUNTY, "दूसरी, | अपने बहाने बताओ, | और उनका जवाब पहले से बनवा लो।", "Doosri: apne bahaane batao, aur unka jawab pehle se banwa lo.", lang="hi", tag="tip2", sfx="whoosh"),
    Line(PAPA, "अच्छा, | पर एआई ने, | पहले दिन क्या लिखा है?", "Achha… par AI ne pehle din kya likha hai?", lang="hi", tag="turn", pre=.3, drop=True),
    Line(MUMMY, "पहला दिन। | सुबह छह बजे, | मम्मी के साथ वॉक!", "Day 1: subah 6 baje, Mummy ke saath walk!", lang="hi", tag="lesson", drop=True, gap=.25),
    Line(PAPA, "छह बजे? | जनवरी में?", "6 baje?! January mein?!", lang="hi", tag="galat", drop=True, gap=.2),
    Line(MUMMY, "जूते पहनिए जी। | एआई का प्लान है।", "Joote pahaniye ji. AI ka plan hai.", lang="hi", tag="joote", drop=True, gap=.2),
    Line(PAPA, "बंटी, | ये एआई, | फिर से मेरे ख़िलाफ़ है!", "Bunty… ye AI phir se mere khilaaf hai!", lang="hi", tag="haan", drop=True, gap=.35),
    Line(BUNTY, "ये रील उसे भेजो, | जिसका रेज़ोल्यूशन, | तीन जनवरी तक टूट जाता है।", "Ye reel usse bhejo, jiska resolution 3 January tak toot jaata hai.", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(PAPA, "बंटी! | इस साल, | रोज़ दस किलोमीटर!", "Bunty! Is saal roz 10 km!", lang="hi", tag="loop", gap=.05),
]
