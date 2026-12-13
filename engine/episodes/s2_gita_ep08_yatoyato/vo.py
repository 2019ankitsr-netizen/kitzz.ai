import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/home/claude/models/kokoro-v1.0.onnx', '/home/claude/models/voices-v1.0.bin')
# key, spoken text, on-screen text (" / " = line break in the shlok card), speed, gap after
LINES = [
 ("hook",  "पढ़ने बैठो, और दो मिनट में फ़ोन हाथ में? क्यों?", "Padhne baitho, aur 2 minute mein phone haath mein? Kyun?", 0.98, 0.35),
 ("fear",  "अर्जुन ने भी कहा था, कृष्ण, ये मन बहुत चंचल है। हवा की तरह, पकड़ में नहीं आता।", "Arjun ne bhi kaha tha, Krishna, ye mann bahut chanchal hai. Hawa ki tarah, pakad mein nahi aata.", 0.95, 0.35),
 ("krishna", "तब कृष्ण बोले,", "Tab Krishna bole,", 0.95, 0.45),
 ("sh1",   "यतो यतो, निश्चरति, मनश् चञ्चलम्, अस्थिरम्।", "यतो यतो निश्चरति / मनश्चञ्चलमस्थिरम् ।", 0.8, 0.35),
 ("sh2",   "ततस् ततो, नियम्य एतद्, आत्मन्य एव, वशं नयेत्।", "ततस्ततो नियम्यैतद् / आत्मन्येव वशं नयेत् ॥", 0.8, 0.55),
 ("mean1", "यानी, ये चंचल, अस्थिर मन, जहाँ जहाँ भी भटके,", "Yaani, ye chanchal, asthir mann, jahan jahan bhi bhatke,", 0.95, 0.25),
 ("mean2", "वहाँ वहाँ से उसे खींचो, और वापस, अपने अंदर ले आओ।", "Wahan wahan se use khincho, aur wapas, apne andar le aao.", 0.93, 0.4),
 ("today", "पढ़ाई में रील? मीटिंग में फ़ोन? पूजा में भी इंस्टा? मन तो भागेगा ही।", "Padhai mein reel? Meeting mein phone? Pooja mein bhi Insta? Mann toh bhaagega hi.", 0.95, 0.35),
 ("shoot", "तो मन भागे, तो खुद को डाँटो मत। बस हर बार, प्यार से, वापस ले आओ।", "Toh mann bhaage, toh khud ko daanto mat. Bas har baar, pyaar se, wapas le aao.", 0.93, 0.5),
 ("cta",   "जिसका मन पढ़ाई में नहीं लगता, उसे ये भेजो। क्योंकि,", "Jiska mann padhai mein nahi lagta, use ye bhejo. Kyunki,", 0.95, 0.35),
]
SR = 24000; out = [np.zeros(int(SR*0.3), dtype=np.float32)]; meta = []; t = 0.3
for key, text, disp, sp, gap in LINES:
    s, sr = k.create(text, voice='hm_omega', speed=sp, lang='hi'); s = s.astype(np.float32)
    idx = np.where(np.abs(s) > 0.01)[0]; s = s[max(0, idx[0]-600): idx[-1]+2400]; f=int(0.012*SR); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f)
    meta.append(dict(key=key, text=disp or text, start=round(t, 3), end=round(t+len(s)/SR, 3)))
    out.append(s); out.append(np.zeros(int(SR*gap), dtype=np.float32)); t += len(s)/SR + gap
sf.write('/home/claude/gita8/vo.wav', np.concatenate(out), SR)
json.dump(dict(lines=meta, total=round(t, 3)), open('/home/claude/gita8/vo.json', 'w'), ensure_ascii=False, indent=1)
for m in meta: print(m['key'], m['start'], m['end'])
print(t)
