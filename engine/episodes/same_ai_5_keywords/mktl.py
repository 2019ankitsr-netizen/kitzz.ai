import json
T=json.load(open('vo/timeline.json'));keys=["hook","hook2","five","k1","k2","k3","k4","k5","cta","loop"]
L={k:l for k,l in zip(keys,T)}
def w(k,word,n=0): return [x[0] for x in L[k]['words'] if x[1].lower().strip('.,!?')==word][n]
S={k:L[k]['start'] for k in keys}
E=round(T[-1]['end']+.12,2)
W=dict(k1t=w('k1','procedural')-.1,k1=w('k1','dekho')-.1,k2t=w('k2','pbr')-.1,k2=w('k2','ab')-.15,k3t=w('k3','shadow')-.1,k3=w('k3','mapping')+.05,k4t=w('k4','water')-.1,k4=w('k4','ab')-.15,
 k5t=w('k5','emissive')-.1,k5=w('k5','aur',1)-.25,lit=w('k5','lucknow')-.35,save=S['k4']+.1,send=w('cta','aur')-.05,end=S['loop']+.55)
C=[]
for l in T:
    ws=l['words'];ends=[ws[i+1][0] if i+1<len(ws) else l['end'] for i in range(len(ws))]
    items=[[a,x,e] for (a,x),e in zip(ws,ends)];chunk=[[]];
    def ln(q): return len(' '.join(i[1] for i in q))
    chunks=[];cur=[[]]
    for it in items:
        if ln(cur[-1]+[it])>21:
            if len(cur)==2: chunks.append(cur);cur=[[]]
            else: cur.append([])
        cur[-1].append(it)
        if it[1][-1] in '.!?' or (it[1][-1]==',' and sum(len(q) for q in cur)>=3): chunks.append(cur);cur=[[]]
    if cur[0]: chunks.append(cur)
    chunks=[[q for q in c if q] for c in chunks if c[0]]
    for i,c in enumerate(chunks): C.append(dict(a=c[0][0][0]-.05 if i==0 else c[0][0][0],b=(chunks[i+1][0][0][0] if i+1<len(chunks) else l['end']+.25),lines=c))
for a,b in zip(C,C[1:]): a['b']=min(a['b'],b['a'])
json.dump(dict(S=S,E=E,w=W,C=C),open('tl.json','w'),ensure_ascii=False)
print(E,{k:round(v,2) for k,v in S.items()},{k:round(v,2) for k,v in W.items()});print([[' '.join(i[1] for i in q) for q in c['lines']] for c in C])
