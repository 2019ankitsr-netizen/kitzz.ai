import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/home/claude/models/kokoro-v1.0.onnx', '/home/claude/models/voices-v1.0.bin')
# key, spoken text, on-screen text (" / " = line break in the shlok card), speed, gap after
LINES = [
 ("hook",  "जो बदल नहीं सकता, उसके लिए कितना रोओगे?", "Jo badal nahi sakta, uske liye kitna rooge?", 0.98, 0.35),
 ("fear",  "अर्जुन रो रहा था, अपनों को खोने के डर से। हाथ से धनुष छूट गया।", "Arjun ro raha tha, apno ko khone ke darr se. Haath se dhanush chhoot gaya.", 0.95, 0.35),
 ("krishna", "तब कृष्ण बोले,", "Tab Krishna bole,", 0.95, 0.45),
 ("sh1",   "जातस्य हि, ध्रुवो मृत्युः, ध्रुवं जन्म, मृतस्य च।", "जातस्य हि ध्रुवो मृत्यु- / र्ध्रुवं जन्म मृतस्य च ।", 0.8, 0.35),
 ("sh2",   "तस्मात्, अपरिहार्ये, अर्थे, न त्वं, शोचितुम्, अर्हसि।", "तस्मादपरिहार्येऽर्थे / न त्वं शोचितुमर्हसि ॥", 0.8, 0.55),
 ("mean1", "यानी, जो जन्मा है, उसका जाना तय है। और जो गया, उसका फिर आना तय है।", "Yaani, jo janma hai, uska jaana tay hai. Aur jo gaya, uska phir aana tay hai.", 0.95, 0.25),
 ("mean2", "तो जो टल ही नहीं सकता, उस पर शोक मत करो।", "Toh jo tal hi nahi sakta, us par shok mat karo.", 0.93, 0.4),
 ("today", "दोस्ती टूटी? नई बनेगी। नौकरी गई? नई मिलेगी। कोई अपना गया? उसकी सीख आपके साथ है।", "Dosti tooti? Nayi banegi. Naukri gayi? Nayi milegi. Koi apna gaya? Uski seekh aapke saath hai.", 0.95, 0.35),
 ("shoot", "तो जो बीत गया, उसे विदा करो। और जो आने वाला है, उसके लिए खड़े हो जाओ।", "Toh jo beet gaya, use vida karo. Aur jo aane wala hai, uske liye khade ho jao.", 0.93, 0.5),
 ("cta",   "जो किसी पुरानी बात पे अटका है, उसे ये भेजो। क्योंकि,", "Jo kisi purani baat pe atka hai, use ye bhejo. Kyunki,", 0.95, 0.35),
]
SR = 24000; out = [np.zeros(int(SR*0.3), dtype=np.float32)]; meta = []; t = 0.3
for key, text, disp, sp, gap in LINES:
    s, sr = k.create(text, voice='hm_omega', speed=sp, lang='hi'); s = s.astype(np.float32)
    idx = np.where(np.abs(s) > 0.01)[0]; s = s[max(0, idx[0]-600): idx[-1]+2400]; f=int(0.012*SR); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f)
    meta.append(dict(key=key, text=disp or text, start=round(t, 3), end=round(t+len(s)/SR, 3)))
    out.append(s); out.append(np.zeros(int(SR*gap), dtype=np.float32)); t += len(s)/SR + gap
sf.write('/home/claude/gita10/vo.wav', np.concatenate(out), SR)
json.dump(dict(lines=meta, total=round(t, 3)), open('/home/claude/gita10/vo.json', 'w'), ensure_ascii=False, indent=1)
for m in meta: print(m['key'], m['start'], m['end'])
print(t)
