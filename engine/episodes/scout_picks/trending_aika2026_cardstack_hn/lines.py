"""Script for Trending_AIKa2026_CardStack_HN (Hinglish). Spoken = Devanagari (acronyms in Devanagari), captions = Roman Hinglish."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", ".."))
from reel import Line

V = os.environ.get("KITZZ_VOICE", "parler:Divya:news")
KOKORO = not V.startswith("parler:")
G = .14
def L(say, cap, tag, sfx=None, gap=G):
    x = Line(V, say, cap, lang="hi", tag=tag, sfx=sfx, gap=gap)
    if KOKORO: x.speed = 1.12
    return x

# (month chip, big key text, headline line 1, headline line 2, icon, colour key)
CARDS = [
    ("JAN", "+17",       "Top 5 IT firms: 9 mahine",  "mein net sirf 17 naye log", "brief", "yel"),
    ("FEB", "LABEL",     "AI wali post par label,",   "order pe 3 ghante mein hatao", "tag", "pink"),
    ("FEB", "100+",      "Delhi mein AI Impact",      "Summit: 100+ desh aaye",     "globe", "cyan"),
    ("FEB", "INDUS",     "Apna desi AI chat app:",    "Sarvam ka Indus",            "chat", "mint"),
    ("FEB", "UPI",       "AI chat ke andar UPI se",   "khaana order (pilot)",       "plate", "orng"),
    ("APR", "CLASS 3",   "Ab Class 3 se",             "AI ki padhai (2026-27)",     "book", "lilac"),
    ("DEC", "₹10,000",   "Phone ₹10,000 tak mehnge:", "AI ne memory chips kha li",  "phone", "yel"),
    ("DEC", "₹399",      "Free ChatGPT Go ka saal",   "khatam: ab ₹399/mahina",     "gift", "pink"),
    ("DEC", "#9 · #10",  "India ke top 10 Google",    "trends mein Gemini, Claude", "search", "cyan"),
    ("DEC", "MUSE",      "WhatsApp par aaya Meta",    "ka Muse AI agent",           "bot", "mint"),
]

LINES = [
    L("दो हज़ार छब्बीस का पूरा ए आई साल, तीस सेकंड में!", "2026 ka poora AI saal, 30 second mein!", "hook", "hit"),
    L("जनवरी। टॉप फ़ाइव आई टी कंपनियाँ, नौ महीने में, सिर्फ़ सत्रह नए लोग।", "Jan: Top 5 IT firms, 9 mahine mein sirf 17 naye log", "c1", "whoosh"),
    L("फ़रवरी। ए आई वाली पोस्ट पर लेबल ज़रूरी, और तीन घंटे में टेकडाउन।", "Feb: AI post par label zaroori, 3 ghante mein takedown", "c2", "whoosh"),
    L("दिल्ली में ए आई इम्पैक्ट समिट, सौ से ज़्यादा देश।", "Delhi mein AI Impact Summit, 100+ desh", "c3", "whoosh"),
    L("अपना देसी ए आई चैट ऐप, सर्वम का इंडस।", "Apna desi AI chat app: Sarvam ka Indus", "c4", "whoosh"),
    L("ए आई चैट में ही, यू पी आई से खाना ऑर्डर, अभी पायलट में।", "AI chat mein hi UPI se khaana order, abhi pilot", "c5", "whoosh"),
    L("अप्रैल। अब क्लास थ्री से, ए आई की पढ़ाई।", "Apr: ab Class 3 se AI ki padhai", "c6", "whoosh"),
    L("दिसंबर। फ़ोन दस हज़ार तक महँगे, ए आई ने मेमोरी चिप खा ली।", "Dec: phone ₹10,000 tak mehnge, AI ne memory chips kha li", "c7", "whoosh"),
    L("फ़्री चैट जी पी टी गो का साल ख़त्म, अब तीन सौ निन्यानवे महीना।", "Free ChatGPT Go ka saal khatam, ab ₹399 mahina", "c8", "whoosh"),
    L("गूगल के टॉप टेन ट्रेंड्स में, जेमिनाई और क्लॉड।", "Google ke top 10 trends mein Gemini aur Claude", "c9", "whoosh"),
    L("और व्हाट्सऐप पर, मेटा का म्यूज़ ए आई एजेंट।", "Aur WhatsApp par Meta ka Muse AI agent", "c10", "whoosh", gap=.25),
    L("दो हज़ार सत्ताईस में सबसे बड़ा कौन होगा? कमेंट करो!", "2027 mein sabse bada kaun hoga? Comment karo!", "cta", "pop"),
    L("और भेजो उस दोस्त को, जिसने न्यूज़ मिस की।", "Aur bhejo us dost ko jisne news miss ki", "send", "pop"),
    L("यही था, दो हज़ार छब्बीस का पूरा ए आई साल!", "Yahi tha 2026 ka poora AI saal!", "loop", gap=.05),
]
