# (id, speaker, devanagari for TTS, roman caption, speed, pause_after_s, shot)
# Roman and Devanagari are word-aligned 1:1 (same number of space-separated tokens).
LINES = [
 ("01","N","पूरी दुनिया की रेस... और गणेश जी ने एक कदम भी नहीं दौड़ा।",
          "Poori duniya ki race... aur Ganesh ji ne ek kadam bhi nahi dauda.",1.08,0.15,"hook"),
 ("02","N","फिर भी वो जीत गए। पर कैसे?","Phir bhi woh jeet gaye. Par kaise?",1.0,0.35,"hook2"),
 ("03","N","एक दिन, कैलाश पर नारद मुनि आए... हाथ में एक सुनहरा फल।",
          "Ek din, Kailash par Narad Muni aaye... haath mein ek sunehra phal.",1.02,0.2,"narad_arrive"),
 ("04","NARAD","नारायण नारायण! ये ज्ञान का फल है... पर सिर्फ़ एक के लिए।",
          "Narayan Narayan! Ye gyaan ka phal hai... par sirf ek ke liye.",1.05,0.25,"narad_talk"),
 ("05","N","शिव जी के दो बेटे। फल एक।","Shiv ji ke do bete. Phal ek.",0.95,0.3,"family"),
 ("06","PARVATI","जो सबसे पहले पूरी दुनिया का चक्कर लगाकर लौटेगा, फल उसी का।",
          "Jo sabse pehle poori duniya ka chakkar lagakar lautega, phal usi ka.",1.0,0.2,"parvati"),
 ("07","KARTIK","ये तो बहुत आसान है!","Ye toh bahut aasaan hai!",1.1,0.1,"kartik"),
 ("08","N","कार्तिकेय अपने मोर पर बैठे... और ज़ूम! उड़ गए।",
          "Kartikeya apne mor par baithe... aur zoom! Udd gaye.",1.15,0.2,"fly"),
 ("09","N","और गणेश जी? उनकी सवारी... एक छोटा सा चूहा।",
          "Aur Ganesh ji? Unki sawaari... ek chhota sa chooha.",1.0,0.15,"mouse"),
 ("10","MUSHAK","प्रभु... हम तो अगले साल पहुँचेंगे।","Prabhu... hum toh agle saal pahunchenge.",1.1,0.35,"mouse_talk"),
 ("11","N","गणेश जी मुस्कुराए। उठे... और माता-पिता के चारों ओर... तीन चक्कर लगाए।",
          "Ganesh ji muskuraaye. Uthe... aur Mata-Pita ke chaaron or... teen chakkar lagaaye.",0.92,0.2,"circle"),
 ("12","GANESH","माँ, पिताजी... मेरी पूरी दुनिया तो आप ही हो।",
          "Maa, Pitaji... meri poori duniya toh aap hi ho.",0.92,0.4,"ganesh_talk"),
 ("13","N","शिव जी मुस्कुराए... और फल गणेश के हाथ में रख दिया।",
          "Shiv ji muskuraaye... aur phal Ganesh ke haath mein rakh diya.",0.97,0.2,"give_fruit"),
 ("14","N","तभी कार्तिकेय लौटे। पूरी दुनिया घूमकर।",
          "Tabhi Kartikeya laute. Poori duniya ghoomkar.",1.05,0.1,"return"),
 ("15","KARTIK","मैं जीत गया! ...ये फल इसके पास कैसे?",
          "Main jeet gaya! ...Ye phal iske paas kaise?",1.08,0.35,"kartik_shock"),
 ("16","N","दुनिया घूमने से नहीं... जिनसे आपकी दुनिया है, उन्हें पूजने से जीत मिलती है।",
          "Duniya ghoomne se nahi... jinse aapki duniya hai, unhe poojne se jeet milti hai.",0.93,0.35,"moral"),
 ("17","N","पर कार्तिकेय नाराज़ होकर कैलाश छोड़ गए। कहाँ? पार्ट दो में।",
          "Par Kartikeya naraaz hokar Kailash chhod gaye. Kahan? Part 2 mein.",1.02,0.15,"leave"),
 ("18","N","फ़ॉलो करो... और ये रील उसे भेजो जिसकी दुनिया उसके मम्मी-पापा हैं।",
          "Follow karo... aur ye reel use bhejo jiski duniya uske mummy-papa hain.",1.05,0.6,"cta"),
]
# voice, pitch semitones, formant shift (True = cartoony, formants move with pitch)
VOICES = {
 "N":      ("hm_omega", -1.0, False),
 "NARAD":  ("hm_omega",  3.5, True),
 "PARVATI":("hf_beta",   0.0, False),
 "KARTIK": ("hm_psi",    2.0, False),
 "MUSHAK": ("hf_alpha",  6.0, True),
 "GANESH": ("hm_psi",    4.5, True),
}

# Indic Parler-TTS voices: (description, extra pitch semitones, seeds)
NARR = "Rohit speaks in a deep, expressive and dramatic storytelling voice at a moderately fast pace, with rich emotion and natural intonation"
PVOICES = {
 "N":       (NARR, 0, 2),
 "NARAD":   ("Aman speaks in a playful, cheerful and lively voice at a fast pace with a high pitch", 1.5, 1),
 "PARVATI": ("Divya speaks in a warm, gentle and loving motherly voice at a moderate pace", 0, 1),
 "KARTIK":  ("Aman speaks in a confident, excited and energetic young voice at a fast pace", 0, 1),
 "MUSHAK":  ("Divya speaks in a squeaky, nervous and funny voice at a fast pace with a very high pitch", 3, 1),
 "GANESH":  ("Divya speaks in a sweet, soft and innocent childlike voice at a slow pace", 2, 1),
}
