import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/home/claude/models/kokoro-v1.0.onnx', '/home/claude/models/voices-v1.0.bin')
# key, spoken text, on-screen text (" / " = line break in the shlok card), speed, gap after
LINES = [
 ("hook",  "दूसरों की ज़िंदगी कॉपी करके, खुश हो?", "Doosron ki life copy karke, khush ho?", 0.98, 0.35),
 ("fear",  "अर्जुन सोच रहा था, योद्धा क्यों बनूँ? भिक्षु बन जाऊँ, तो आसान होगा।", "Arjun soch raha tha, yoddha kyun banoon? Bhikshu ban jaaoon, toh aasaan hoga.", 0.95, 0.35),
 ("krishna", "तब कृष्ण बोले,", "Tab Krishna bole,", 0.95, 0.45),
 ("sh1",   "श्रेयान्, स्वधर्मो, विगुणः, परधर्मात्, स्वनुष्ठितात्।", "श्रेयान्स्वधर्मो विगुणः / परधर्मात्स्वनुष्ठितात् ।", 0.8, 0.35),
 ("sh2",   "स्वधर्मे, निधनं, श्रेयः, परधर्मो, भयावहः।", "स्वधर्मे निधनं श्रेयः / परधर्मो भयावहः ॥", 0.8, 0.55),
 ("mean1", "यानी, अपना रास्ता अधूरा भी हो, तो भी दूसरे के परफ़ेक्ट रास्ते से बेहतर है।", "Yaani, apna raasta adhoora bhi ho, toh bhi doosre ke perfect raaste se behtar hai.", 0.95, 0.25),
 ("mean2", "दूसरे की राह पर चलना, डर से भरा है।", "Doosre ki raah pe chalna, darr se bhara hai.", 0.93, 0.4),
 ("today", "दोस्त ने सी ए किया, तो तुम भी? किसी की रील, तुम्हारी लाइफ़ नहीं। अपनी स्पीड, अपना रास्ता।", "Dost ne CA kiya, toh tum bhi? Kisi ki reel, tumhari life nahi. Apni speed, apna raasta.", 0.95, 0.35),
 ("shoot", "तो कॉपी छोड़ो, अपना काम पकड़ो। कच्चा सही, पर तुम्हारा।", "Toh copy chhodo, apna kaam pakdo. Kachcha sahi, par tumhara.", 0.93, 0.5),
 ("cta",   "जो हर किसी से अपनी तुलना करता है, उसे ये भेजो। क्योंकि,", "Jo har kisi se apni tulna karta hai, use ye bhejo. Kyunki,", 0.95, 0.35),
]
SR = 24000; out = [np.zeros(int(SR*0.3), dtype=np.float32)]; meta = []; t = 0.3
for key, text, disp, sp, gap in LINES:
    s, sr = k.create(text, voice='hm_omega', speed=sp, lang='hi'); s = s.astype(np.float32)
    idx = np.where(np.abs(s) > 0.01)[0]; s = s[max(0, idx[0]-600): idx[-1]+2400]; f=int(0.012*SR); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f)
    meta.append(dict(key=key, text=disp or text, start=round(t, 3), end=round(t+len(s)/SR, 3)))
    out.append(s); out.append(np.zeros(int(SR*gap), dtype=np.float32)); t += len(s)/SR + gap
sf.write('/home/claude/gita12/vo.wav', np.concatenate(out), SR)
json.dump(dict(lines=meta, total=round(t, 3)), open('/home/claude/gita12/vo.json', 'w'), ensure_ascii=False, indent=1)
for m in meta: print(m['key'], m['start'], m['end'])
print(t)
