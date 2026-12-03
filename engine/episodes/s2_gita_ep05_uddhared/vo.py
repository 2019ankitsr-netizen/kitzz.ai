import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/home/claude/models/kokoro-v1.0.onnx', '/home/claude/models/voices-v1.0.bin')
# key, spoken text, on-screen text, speed, gap after
LINES = [
 ("hook",  "तुम्हारा सबसे बड़ा दुश्मन? शायद तुम ख़ुद हो।", "Tumhara sabse bada dushman? Shayad tum khud ho.", 0.97, 0.35),
 ("fear",  "अर्जुन हार मान चुका था। धनुष नीचे, हिम्मत टूटी हुई।", "Arjun haar maan chuka tha. Dhanush neeche, himmat tooti hui.", 0.95, 0.35),
 ("krishna", "तब कृष्ण बोले,", "Tab Krishna bole,", 0.95, 0.45),
 ("sh1",   "उद्धरेद् आत्मना आत्मानम्, न आत्मानम् अवसादयेत्।", "उद्धरेदात्मनात्मानं नात्मानमवसादयेत् ।", 0.8, 0.35),
 ("sh2",   "आत्मैव ह्यात्मनो बन्धुः, आत्मैव रिपुर् आत्मनः।", "आत्मैव ह्यात्मनो बन्धुरात्मैव रिपुरात्मनः ॥", 0.8, 0.55),
 ("mean1", "यानी, अपने आप को, ख़ुद ऊपर उठाओ। ख़ुद को कभी नीचे मत गिराओ।", "Yaani, apne aap ko, khud upar uthao. Khud ko kabhi neeche mat giraao.", 0.95, 0.3),
 ("mean2", "क्योंकि तुम ही अपने सबसे बड़े दोस्त हो, और तुम ही अपने सबसे बड़े दुश्मन।", "Kyunki tum hi apne sabse bade dost ho, aur tum hi apne sabse bade dushman.", 0.95, 0.4),
 ("today", "वो अंदर की आवाज़, तुमसे नहीं होगा, रहने दो, कल करना। वही रिपु है।", "Wo andar ki awaaz: tumse nahi hoga, rehne do, kal karna. Wahi ripu hai.", 0.95, 0.35),
 ("shoot", "आज एक सीढ़ी चढ़ो। ख़ुद का हाथ पकड़ो, और उठो।", "Aaj ek seedhi chadho. Khud ka haath pakdo, aur utho.", 0.93, 0.5),
 ("cta",   "जिसे आज ये सुनना ज़रूरी है, उसे ये भेजो। क्योंकि,", "Jise aaj ye sunna zaroori hai, use ye bhejo. Kyunki,", 0.95, 0.35),
]
SR = 24000; out = [np.zeros(int(SR*0.3), dtype=np.float32)]; meta = []; t = 0.3
for key, text, disp, sp, gap in LINES:
    s, sr = k.create(text, voice='hm_omega', speed=sp, lang='hi'); s = s.astype(np.float32)
    idx = np.where(np.abs(s) > 0.01)[0]; s = s[max(0, idx[0]-600): idx[-1]+2400]; f=int(0.012*SR); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f)
    meta.append(dict(key=key, text=disp or text, start=round(t, 3), end=round(t+len(s)/SR, 3)))
    out.append(s); out.append(np.zeros(int(SR*gap), dtype=np.float32)); t += len(s)/SR + gap
sf.write('/home/claude/gita5/vo.wav', np.concatenate(out), SR)
json.dump(dict(lines=meta, total=round(t, 3)), open('/home/claude/gita5/vo.json', 'w'), ensure_ascii=False, indent=1)
for m in meta: print(m['key'], m['start'], m['end'])
print(t)
