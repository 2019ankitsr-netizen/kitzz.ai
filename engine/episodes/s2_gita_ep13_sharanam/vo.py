import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/home/claude/models/kokoro-v1.0.onnx', '/home/claude/models/voices-v1.0.bin')
# key, spoken text, on-screen text (" / " = line break in the shlok card), speed, gap after
LINES = [
 ("hook",  "सब कुछ कंट्रोल करके भी, नींद नहीं आती?", "Sab kuch control karke bhi, neend nahi aati?", 0.98, 0.35),
 ("fear",  "अर्जुन का मन उलझ गया था। कौन सा धर्म सही, कौन सा ग़लत?", "Arjun ka mann ulajh gaya tha. Kaunsa dharm sahi, kaunsa galat?", 0.95, 0.35),
 ("krishna", "तब कृष्ण बोले,", "Tab Krishna bole,", 0.95, 0.45),
 ("sh1",   "सर्व धर्मान्, परित्यज्य, माम्, एकं, शरणं, व्रज।", "सर्वधर्मान्परित्यज्य / मामेकं शरणं व्रज ।", 0.8, 0.35),
 ("sh2",   "अहं, त्वां, सर्व पापेभ्यो, मोक्षयिष्यामि, मा, शुचः।", "अहं त्वां सर्वपापेभ्यो / मोक्षयिष्यामि मा शुचः ॥", 0.8, 0.55),
 ("mean1", "यानी, सारी उलझन छोड़ो, और बस मेरी शरण में आओ।", "Yaani, saari uljhan chhodo, aur bas meri sharan mein aao.", 0.95, 0.25),
 ("mean2", "मैं तुम्हें हर पाप से मुक्त करूँगा। शोक मत करो।", "Main tumhe har paap se mukt karunga. Shok mat karo.", 0.93, 0.4),
 ("today", "रिज़ल्ट का क्या होगा? लोग क्या कहेंगे? कल क्या होगा? जो हाथ में नहीं, उसे छोड़ दो।", "Result ka kya hoga? Log kya kahenge? Kal kya hoga? Jo haath mein nahi, use chhod do.", 0.95, 0.35),
 ("shoot", "तो मुट्ठी खोलो, भरोसा रखो, और हल्के हो जाओ।", "Toh mutthi kholo, bharosa rakho, aur halke ho jao.", 0.93, 0.5),
 ("cta",   "जो हर बात की टेंशन लेता है, उसे ये भेजो। क्योंकि,", "Jo har baat ki tension leta hai, use ye bhejo. Kyunki,", 0.95, 0.35),
]
SR = 24000; out = [np.zeros(int(SR*0.3), dtype=np.float32)]; meta = []; t = 0.3
for key, text, disp, sp, gap in LINES:
    s, sr = k.create(text, voice='hm_omega', speed=sp, lang='hi'); s = s.astype(np.float32)
    idx = np.where(np.abs(s) > 0.01)[0]; s = s[max(0, idx[0]-600): idx[-1]+2400]; f=int(0.012*SR); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f)
    meta.append(dict(key=key, text=disp or text, start=round(t, 3), end=round(t+len(s)/SR, 3)))
    out.append(s); out.append(np.zeros(int(SR*gap), dtype=np.float32)); t += len(s)/SR + gap
sf.write('/home/claude/gita13/vo.wav', np.concatenate(out), SR)
json.dump(dict(lines=meta, total=round(t, 3)), open('/home/claude/gita13/vo.json', 'w'), ensure_ascii=False, indent=1)
for m in meta: print(m['key'], m['start'], m['end'])
print(t)
