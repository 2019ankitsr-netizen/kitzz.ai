import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/home/claude/models/kokoro-v1.0.onnx', '/home/claude/models/voices-v1.0.bin')
# key, spoken text, on-screen text (" / " = line break in the shlok card), speed, gap after
LINES = [
 ("hook",  "दस कोर्स किए, फिर भी कुछ आता क्यों नहीं?", "Das course kiye, phir bhi kuch aata kyun nahi?", 0.98, 0.35),
 ("fear",  "अर्जुन उलझन में था। ज्ञान सामने था, पर मन शक में अटका था।", "Arjun uljhan mein tha. Gyaan saamne tha, par mann shak mein atka tha.", 0.95, 0.35),
 ("krishna", "तब कृष्ण बोले,", "Tab Krishna bole,", 0.95, 0.45),
 ("sh1",   "श्रद्धावान्, लभते, ज्ञानं, तत्परः, संयतेन्द्रियः।", "श्रद्धावाँल्लभते ज्ञानं / तत्परः संयतेन्द्रियः ।", 0.8, 0.35),
 ("sh2",   "ज्ञानं, लब्ध्वा, परां, शान्तिम्, अचिरेण, अधिगच्छति।", "ज्ञानं लब्ध्वा परां / शान्तिमचिरेणाधिगच्छति ॥", 0.8, 0.55),
 ("mean1", "यानी, जिसे भरोसा है, जो पूरा लगा है, और जिसने मन को साधा है, वही सच में सीखता है।", "Yaani, jise bharosa hai, jo poora laga hai, aur jisne mann ko saadha hai, wahi sach mein seekhta hai.", 0.95, 0.25),
 ("mean2", "और सीख मिलते ही, उसे जल्दी शांति मिलती है।", "Aur seekh milte hi, use jaldi shaanti milti hai.", 0.93, 0.4),
 ("today", "दस टैब नहीं, एक स्किल। फ़ोन दूर। रोज़ एक घंटा, पूरे भरोसे से।", "Das tab nahi, ek skill. Phone door. Roz ek ghanta, poore bharose se.", 0.95, 0.35),
 ("shoot", "तो शक कम करो, फ़ोकस बढ़ाओ। ज्ञान खुद आएगा, और शांति भी।", "Toh shak kam karo, focus badhao. Gyaan khud aayega, aur shaanti bhi.", 0.93, 0.5),
 ("cta",   "जो हर दिन नया कोर्स शुरू करता है, उसे ये भेजो। क्योंकि,", "Jo har din naya course shuru karta hai, use ye bhejo. Kyunki,", 0.95, 0.35),
]
SR = 24000; out = [np.zeros(int(SR*0.3), dtype=np.float32)]; meta = []; t = 0.3
for key, text, disp, sp, gap in LINES:
    s, sr = k.create(text, voice='hm_omega', speed=sp, lang='hi'); s = s.astype(np.float32)
    idx = np.where(np.abs(s) > 0.01)[0]; s = s[max(0, idx[0]-600): idx[-1]+2400]; f=int(0.012*SR); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f)
    meta.append(dict(key=key, text=disp or text, start=round(t, 3), end=round(t+len(s)/SR, 3)))
    out.append(s); out.append(np.zeros(int(SR*gap), dtype=np.float32)); t += len(s)/SR + gap
sf.write('/home/claude/gita11/vo.wav', np.concatenate(out), SR)
json.dump(dict(lines=meta, total=round(t, 3)), open('/home/claude/gita11/vo.json', 'w'), ensure_ascii=False, indent=1)
for m in meta: print(m['key'], m['start'], m['end'])
print(t)
