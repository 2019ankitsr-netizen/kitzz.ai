import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/home/claude/models/kokoro-v1.0.onnx', '/home/claude/models/voices-v1.0.bin')
# key, spoken text, on-screen text (" / " = line break in the shlok card), speed, gap after
LINES = [
 ("hook",  "बच्चे आपकी बात नहीं सुनते? वो आपको देखते हैं।", "Bachche aapki baat nahi sunte? Woh aapko dekhte hain.", 0.98, 0.35),
 ("fear",  "अर्जुन सोच रहा था, मैं युद्ध छोड़ भी दूँ, तो किसको फ़र्क पड़ेगा?", "Arjun soch raha tha, main yuddh chhod bhi doon, toh kisko fark padega?", 0.95, 0.35),
 ("krishna", "तब कृष्ण बोले,", "Tab Krishna bole,", 0.95, 0.45),
 ("sh1",   "यद् यद्, आचरति, श्रेष्ठस्, तत् तद् एव, इतरो जनः।", "यद्यदाचरति श्रेष्ठस् / तत्तदेवेतरो जनः ।", 0.8, 0.35),
 ("sh2",   "स यत्, प्रमाणं, कुरुते, लोकस्, तद्, अनुवर्तते।", "स यत्प्रमाणं कुरुते / लोकस्तदनुवर्तते ॥", 0.8, 0.55),
 ("mean1", "यानी, बड़े लोग जो जो करते हैं, बाकी लोग भी वही करते हैं।", "Yaani, bade log jo jo karte hain, baaki log bhi wahi karte hain.", 0.95, 0.25),
 ("mean2", "वो जो मिसाल बनाते हैं, दुनिया उसी पर चलती है।", "Woh jo misaal banaate hain, duniya usi par chalti hai.", 0.93, 0.4),
 ("today", "पापा खाने पे फ़ोन चलाएँ, तो बच्चा भी। बॉस लेट आए, तो टीम भी। दीदी पढ़े, तो छोटा भी।", "Papa khaane pe phone chalaayein, toh bachcha bhi. Boss late aaye, toh team bhi. Didi padhe, toh chhota bhi.", 0.95, 0.35),
 ("shoot", "तो किसी को सिखाना है? बोलो कम, करके दिखाओ ज़्यादा।", "Toh kisi ko sikhaana hai? Bolo kam, karke dikhao zyada.", 0.93, 0.5),
 ("cta",   "जिसको सब फ़ॉलो करते हैं, उसे ये भेजो। क्योंकि,", "Jisko sab follow karte hain, use ye bhejo. Kyunki,", 0.95, 0.35),
]
SR = 24000; out = [np.zeros(int(SR*0.3), dtype=np.float32)]; meta = []; t = 0.3
for key, text, disp, sp, gap in LINES:
    s, sr = k.create(text, voice='hm_omega', speed=sp, lang='hi'); s = s.astype(np.float32)
    idx = np.where(np.abs(s) > 0.01)[0]; s = s[max(0, idx[0]-600): idx[-1]+2400]; f=int(0.012*SR); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f)
    meta.append(dict(key=key, text=disp or text, start=round(t, 3), end=round(t+len(s)/SR, 3)))
    out.append(s); out.append(np.zeros(int(SR*gap), dtype=np.float32)); t += len(s)/SR + gap
sf.write('/home/claude/gita9/vo.wav', np.concatenate(out), SR)
json.dump(dict(lines=meta, total=round(t, 3)), open('/home/claude/gita9/vo.json', 'w'), ensure_ascii=False, indent=1)
for m in meta: print(m['key'], m['start'], m['end'])
print(t)
