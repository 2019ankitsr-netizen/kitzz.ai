import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/home/claude/models/kokoro-v1.0.onnx', '/home/claude/models/voices-v1.0.bin')
# key, spoken text, on-screen text (" / " = line break in the shlok card), speed, gap after
LINES = [
 ("hook",  "गुस्सा तुम्हें, पाँच कदम में बर्बाद कर देता है। कैसे?", "Gussa tumhe 5 kadam mein barbaad kar deta hai. Kaise?", 0.98, 0.35),
 ("fear",  "अर्जुन के मन में क्रोध था, मोह था। वो सही सोच ही नहीं पा रहा था।", "Arjun ke mann mein krodh tha, moh tha. Wo sahi soch hi nahi pa raha tha.", 0.95, 0.35),
 ("krishna", "तब कृष्ण बोले,", "Tab Krishna bole,", 0.95, 0.45),
 ("sh1",   "क्रोधाद्, भवति सम्मोहः, सम्मोहात्, स्मृति विभ्रमः।", "क्रोधाद्भवति सम्मोहः / सम्मोहात्स्मृतिविभ्रमः ।", 0.8, 0.35),
 ("sh2",   "स्मृति भ्रंशाद्, बुद्धि नाशो, बुद्धि नाशात्, प्रणश्यति।", "स्मृतिभ्रंशाद्बुद्धिनाशो / बुद्धिनाशात्प्रणश्यति ॥", 0.8, 0.55),
 ("mean1", "यानी, गुस्से से मन पर पर्दा पड़ता है, और याद भटक जाती है।", "Yaani, gusse se mann par parda padta hai, aur yaad bhatak jaati hai.", 0.95, 0.3),
 ("mean2", "याद गई, तो बुद्धि गई। और बुद्धि गई, तो सब गया।", "Yaad gayi, toh buddhi gayi. Aur buddhi gayi, toh sab gaya.", 0.93, 0.4),
 ("today", "मम्मी पर चिल्लाना? दोस्त को गलत मैसेज? ऑफ़िस में गुस्से वाला ईमेल? बाद में, बस पछतावा।", "Mummy pe chillana? Dost ko galat message? Office mein gusse wala email? Baad mein, bas pachhtava.", 0.95, 0.35),
 ("shoot", "तो अगली बार गुस्सा आए, तो दस सेकंड रुको, फिर बोलो।", "Toh agli baar gussa aaye, 10 second ruko, phir bolo.", 0.93, 0.5),
 ("cta",   "जिसे सबसे जल्दी गुस्सा आता है, उसे ये भेजो। क्योंकि,", "Jise sabse jaldi gussa aata hai, use ye bhejo. Kyunki,", 0.95, 0.35),
]
SR = 24000; out = [np.zeros(int(SR*0.3), dtype=np.float32)]; meta = []; t = 0.3
for key, text, disp, sp, gap in LINES:
    s, sr = k.create(text, voice='hm_omega', speed=sp, lang='hi'); s = s.astype(np.float32)
    idx = np.where(np.abs(s) > 0.01)[0]; s = s[max(0, idx[0]-600): idx[-1]+2400]; f=int(0.012*SR); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f)
    meta.append(dict(key=key, text=disp or text, start=round(t, 3), end=round(t+len(s)/SR, 3)))
    out.append(s); out.append(np.zeros(int(SR*gap), dtype=np.float32)); t += len(s)/SR + gap
sf.write('/home/claude/gita7/vo.wav', np.concatenate(out), SR)
json.dump(dict(lines=meta, total=round(t, 3)), open('/home/claude/gita7/vo.json', 'w'), ensure_ascii=False, indent=1)
for m in meta: print(m['key'], m['start'], m['end'])
print(t)
