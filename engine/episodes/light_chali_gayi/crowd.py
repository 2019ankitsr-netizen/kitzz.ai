"""Neighbourhood shouts: a few Parler voices, layered into a crowd in post.py.  python3 crowd.py ep01"""
import os,sys,importlib.util,numpy as np,soundfile as sf,torch,librosa
D=sys.argv[1];s=importlib.util.spec_from_file_location('s',f'{D}/script.py');S=importlib.util.module_from_spec(s);s.loader.exec_module(S)
from transformers import AutoTokenizer
from parler_tts import ParlerTTSForConditionalGeneration
torch.set_num_threads(2);R="RXD03/indic-parler-tts";m=ParlerTTSForConditionalGeneration.from_pretrained(R);tok=AutoTokenizer.from_pretrained(R);dt=AutoTokenizer.from_pretrained(m.config.text_encoder._name_or_path)
V=[("Aman speaks in a loud, excited, shouting voice at a fast pace",3),("Divya speaks in a loud, excited, shouting and joyful voice at a fast pace with a high pitch",5),("Rohit shouts loudly and happily at a fast pace",9)]
os.makedirs(f'{D}/takes',exist_ok=True)
for name,(txt,_,_) in S.CROWD.items():
    for i,(d,seed) in enumerate(V):
        p=f'{D}/takes/crowd_{name}_{i}.wav'
        if os.path.exists(p):continue
        torch.manual_seed(seed);a=dt(d+", with a very close recording that has no background noise.",return_tensors='pt');b=tok(txt,return_tensors='pt')
        with torch.no_grad():y=m.generate(input_ids=a.input_ids,attention_mask=a.attention_mask,prompt_input_ids=b.input_ids,prompt_attention_mask=b.attention_mask).cpu().numpy().squeeze().astype('float32')
        y=librosa.resample(y,orig_sr=m.config.sampling_rate,target_sr=24000);k=np.where(abs(y)>.012)[0];y=y[k[0]:k[-1]+2000];sf.write(p,y,24000);print(name,i,round(len(y)/24000,2),flush=True)
