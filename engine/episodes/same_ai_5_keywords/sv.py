import time,sys,torch,numpy as np,soundfile as sf
from huggingface_hub import hf_hub_download,list_repo_files,hf_hub_download
fs=[f for f in list_repo_files('mradermacher/svara-tts-v1-GGUF') if 'Q4_K_M' in f];print(fs)
p=hf_hub_download('mradermacher/svara-tts-v1-GGUF',fs[0])
from llama_cpp import Llama
from snac import SNAC
sn=SNAC.from_pretrained('hubertsiuzdak/snac_24khz').eval()
m=Llama(p,n_ctx=4096,n_threads=2,verbose=False,seed=5);print('loaded',m.n_vocab(),flush=True)
TX="ये एआई ने बनाया है! और ये भी एआई ने ही बनाया है! दोनों में फ़र्क है, सिर्फ़ पाँच कीवर्ड्स का।"
def gen(voice,text,seed=5,temp=.7):
    # Orpheus prompt layout
    ids=[128259]+m.tokenize(f"{voice}: {text}".encode(),add_bos=True,special=True)+[128009,128260,128261,128257]
    out=[];n=0
    m.reset();m.set_seed(seed)
    for t in m.generate(ids,temp=temp,top_p=.9,top_k=40,repeat_penalty=1.1):
        n+=1
        if t==128258 or n>1500: break
        if t>=128266: out.append(t-128266)
    out=out[:len(out)//7*7];a,b,c=[],[],[]
    for i in range(0,len(out),7):
        f=[out[i+k]-4096*k for k in range(7)]
        a.append(f[0]);b+=[f[1],f[4]];c+=[f[2],f[3],f[5],f[6]]
    cod=[torch.tensor([x]).clamp(0,4095) for x in(a,b,c)]
    with torch.inference_mode(): w=sn.decode(cod).squeeze().numpy()
    return w
if __name__=='__main__':
    for v in ['Hindi (Male)','Hindi (Female)']:
        a=time.time();w=gen(v,TX+' <happy>' );n='M' if 'Male' in v else 'F';sf.write(f'smp/sv_{n}.wav',w,24000);print(v,len(w)/24000,time.time()-a,flush=True)
