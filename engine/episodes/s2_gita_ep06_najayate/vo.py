import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/home/claude/models/kokoro-v1.0.onnx', '/home/claude/models/voices-v1.0.bin')
# key, spoken text, on-screen text (" / " = line break in the shlok card), speed, gap after
LINES = [
 ("hook",  "तुम्हारे अंदर क्या है, जो कभी नहीं मरता?", "Tumhare andar kya hai, jo kabhi nahi marta?", 0.97, 0.35),
 ("fear",  "अर्जुन डरा हुआ था। अपनों को खोने का डर, मौत का डर।", "Arjun dara hua tha. Apnon ko khone ka darr, maut ka darr.", 0.95, 0.35),
 ("krishna", "तब कृष्ण बोले,", "Tab Krishna bole,", 0.95, 0.45),
 ("sh1",   "न जायते, म्रियते वा कदाचिन्, नायम् भूत्वा, भविता वा न भूयः।", "न जायते म्रियते वा कदाचि- / न्नायं भूत्वा भविता वा न भूयः ।", 0.8, 0.35),
 ("sh2",   "अजो नित्यः, शाश्वतो ऽयम् पुराणो, न हन्यते, हन्यमाने शरीरे।", "अजो नित्यः शाश्वतोऽयं पुराणो / न हन्यते हन्यमाने शरीरे ॥", 0.8, 0.55),
 ("mean1", "यानी, आत्मा का न जन्म होता है, न मृत्यु। वो कभी ख़त्म नहीं होती।", "Yaani, aatma ka na janm hota hai, na mrityu. Wo kabhi khatam nahi hoti.", 0.95, 0.3),
 ("mean2", "वो अजन्मा है, नित्य है। शरीर मरता है, तुम नहीं।", "Wo ajanma hai, nitya hai. Shareer marta hai, tum nahi.", 0.95, 0.4),
 ("today", "नौकरी गई? दिल टूटा? रिज़ल्ट ख़राब आया? ये सब बदलता है। जो तुम हो, वो नहीं टूटता।", "Naukri gayi? Dil toota? Result kharab aaya? Ye sab badalta hai. Jo tum ho, wo nahi toot-ta.", 0.95, 0.35),
 ("shoot", "तो डर को छोड़ो, और फिर से खड़े हो जाओ।", "Toh darr ko chhodo, aur phir se khade ho jao.", 0.93, 0.5),
 ("cta",   "जो आज किसी को खोने से डर रहा है, उसे ये भेजो। क्योंकि,", "Jo aaj kisi ko khone se darr raha hai, use ye bhejo. Kyunki,", 0.95, 0.35),
]
SR = 24000; out = [np.zeros(int(SR*0.3), dtype=np.float32)]; meta = []; t = 0.3
for key, text, disp, sp, gap in LINES:
    s, sr = k.create(text, voice='hm_omega', speed=sp, lang='hi'); s = s.astype(np.float32)
    idx = np.where(np.abs(s) > 0.01)[0]; s = s[max(0, idx[0]-600): idx[-1]+2400]; f=int(0.012*SR); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f)
    meta.append(dict(key=key, text=disp or text, start=round(t, 3), end=round(t+len(s)/SR, 3)))
    out.append(s); out.append(np.zeros(int(SR*gap), dtype=np.float32)); t += len(s)/SR + gap
sf.write('/home/claude/gita6/vo.wav', np.concatenate(out), SR)
json.dump(dict(lines=meta, total=round(t, 3)), open('/home/claude/gita6/vo.json', 'w'), ensure_ascii=False, indent=1)
for m in meta: print(m['key'], m['start'], m['end'])
print(t)
