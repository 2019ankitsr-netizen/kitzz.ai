"""Natural narration with Indic Parler-TTS (same engine as the approved Hanuman Chalisa series).
Whole-line takes; narrator lines get 2 seeds and keep the take closest to the reference narrator voice.
usage: python3 voice3.py <episode_dir> [line ids to redo]"""
import os, sys, json, re, subprocess, importlib.util, numpy as np, soundfile as sf, torch, librosa
D = sys.argv[1]; ONLY = sys.argv[2:]
spec = importlib.util.spec_from_file_location('script', f'{D}/script.py'); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
from transformers import AutoTokenizer
from parler_tts import ParlerTTSForConditionalGeneration
REPO = "RXD03/indic-parler-tts"; torch.set_num_threads(2)
m = ParlerTTSForConditionalGeneration.from_pretrained(REPO)
tok = AutoTokenizer.from_pretrained(REPO); dtok = AutoTokenizer.from_pretrained(m.config.text_encoder._name_or_path)
PSR = m.config.sampling_rate; SR = 24000
TAIL = ", with a very close recording that has no background noise."
os.makedirs(f'{D}/takes', exist_ok=True)

def gen(desc, text, seed):
    torch.manual_seed(seed)
    ids = dtok(desc + TAIL, return_tensors='pt'); pids = tok(text, return_tensors='pt')
    with torch.no_grad():
        a = m.generate(input_ids=ids.input_ids, attention_mask=ids.attention_mask,
                       prompt_input_ids=pids.input_ids, prompt_attention_mask=pids.attention_mask).cpu().numpy().squeeze().astype(np.float32)
    a = librosa.resample(a, orig_sr=PSR, target_sr=SR).astype(np.float32)
    idx = np.where(np.abs(a) > 0.012)[0]
    return a[max(0, idx[0] - int(0.02*SR)): idx[-1] + int(0.12*SR)]

def feats(a):
    f0, _, _ = librosa.pyin(a, fmin=60, fmax=400, sr=SR, frame_length=2048); f = f0[~np.isnan(f0)]
    return (float(np.median(f)) if len(f) else 0.0), librosa.feature.mfcc(y=a, sr=SR, n_mfcc=20).mean(1)

ref = None; report = {}
for lid, spk, dev, rom, speed, pause, shot in S.LINES:
    path = f'{D}/takes/{lid}.wav'
    if os.path.exists(path) and not (ONLY and lid in ONLY):
        continue
    desc, st, n_seeds = S.PVOICES[spk]
    text = dev.replace('...', ',')
    takes = []
    for sd in [7, 21][:n_seeds]:
        a = gen(desc, text, sd); takes.append((sd, a, feats(a)))
    if spk == 'N' and ref is None:
        ref_path = f'{D}/takes/_ref.npy'
        if os.path.exists(ref_path): ref = np.load(ref_path, allow_pickle=True).item()
    if spk == 'N' and ref is not None and len(takes) > 1:
        sd, a, f = min(takes, key=lambda t: abs(t[2][0] - ref['f0'])/10 + np.linalg.norm(t[2][1][1:] - ref['mf'][1:])/20)
    else:
        sd, a, f = min(takes, key=lambda t: abs(t[2][0] - 120)) if spk == 'N' else takes[0]
    if spk == 'N' and ref is None:
        ref = dict(f0=f[0], mf=f[1]); np.save(f'{D}/takes/_ref.npy', ref)
    if st:
        sf.write('/tmp/p_in.wav', a, SR)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/p_in.wav', '-af', f'rubberband=pitch={2**(st/12):.4f}', '/tmp/p_out.wav'], check=True)
        a, _ = sf.read('/tmp/p_out.wav', dtype='float32')
    sf.write(path, a, SR)
    print(lid, spk, 'seed', sd, 'f0', round(f[0], 1), 'dur', round(len(a)/SR, 2), flush=True)

# assemble
out = []; t = 0.25; parts = [np.zeros(int(SR*0.25), np.float32)]
for lid, spk, dev, rom, speed, pause, shot in S.LINES:
    a, _ = sf.read(f'{D}/takes/{lid}.wav', dtype='float32')
    dur = len(a)/SR
    dw, rw = dev.split(), rom.split(); assert len(dw) == len(rw)
    wts = [len(re.sub(r'[^\w]', '', w)) + 2 + (5 if re.search(r'(\.\.\.|[।?!,])$', w) else 0) for w in dw]
    tot = sum(wts); acc = 0; words = []
    for w, wt in zip(rw, wts):
        words.append((round(t + dur*acc/tot, 3), w)); acc += wt
    out.append(dict(id=lid, spk=spk, shot=shot, start=round(t, 3), end=round(t + dur, 3), words=words, rom=rom))
    p = max(0.08, pause*0.7)
    parts += [a, np.zeros(int(SR*p), np.float32)]; t += dur + p
full = np.concatenate(parts); full = full/(np.abs(full).max() + 1e-6)*0.9
sf.write(f'{D}/vo.wav', full, SR)
json.dump(out, open(f'{D}/timeline.json', 'w'), ensure_ascii=False, indent=1)
print('total', round(len(full)/SR, 2))
