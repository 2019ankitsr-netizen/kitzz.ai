"""Shared renderer for the 3D series (raat, gaanv, sharir, naksha, asmr). Styles live in styles.py.
python3 render.py EP still OUT.jpg t1 t2 ...      contact sheet with captions + safe-zone overlay
python3 render.py EP video OUT.mp4                    silent video (captions burned in), then post.py adds sound
TL=path/to/other_timeline.json uses placeholder timing."""
import sys,os,json,base64,threading,subprocess,time,importlib.util,http.server,functools
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from playwright.sync_api import sync_playwright
HERE=os.path.dirname(os.path.abspath(__file__));EP=sys.argv[1];FPS=30;W,H=1080,1920
FD=os.environ.get('FONTS','/home/claude/fonts');THREE=os.environ.get('THREE','/home/claude/npm/node_modules/three')
s=importlib.util.spec_from_file_location('s',f'{HERE}/{EP}/script.py');S=importlib.util.module_from_spec(s);s.loader.exec_module(S)
TLP=os.environ.get('TL',f'{HERE}/{EP}/tl.json');TL=json.load(open(TLP));LN=TL['lines'];END=TL['end'];at={l['id']:l for l in LN}
import sys as _s;_s.path.insert(0,HERE);from styles import STYLES;Z=STYLES[S.SERIES]
SAFE=(65,269,1015,1248);viol=[]
class Hd(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def translate_path(s,p):
        p=p.split('?')[0]
        if p.endswith('timeline.json'):return TLP
        for a,b in(('/three/',THREE+'/'),('/fonts/',FD+'/'),('/lcg/',HERE+'/../light_chali_gayi/'),('/ep/',HERE+'/'),('/ep',HERE)):
            if p.startswith(a):return b+p[len(a):]
        return HERE+p
def serve():
    h=http.server.ThreadingHTTPServer(('127.0.0.1',0),Hd);threading.Thread(target=h.serve_forever,daemon=True).start();return h.server_address[1]
F=lambda n,z:ImageFont.truetype(f'{FD}/{n}.ttf',z,layout_engine=ImageFont.Layout.RAQM)
ez=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
# ---- overlay layers: drawn once each, blended per frame
def layer(draw):
    im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im);b=draw(im,d);bb=im.getbbox();return dict(px=np.asarray(im.crop(bb)),xy=bb[:2],box=b or bb)
def text(d,cx,cy,t,f,fill,st=6,sf=(20,8,4,255)):
    d.text((cx,cy),t,font=f,fill=fill,stroke_width=st,stroke_fill=sf,anchor='mm')
def note(l,name):
    x0,y0=l['xy'];y1=y0+l['px'].shape[0];x1=x0+l['px'].shape[1]
    if x0<SAFE[0] or y0<SAFE[1] or x1>SAFE[2] or y1>SAFE[3] or (y1>900 and x1>920):viol.append((name,(x0,y0,x1,y1)))
    return l
def caps():
    f=F('Hind-Bold',60);out=[]
    for l in LN:
        if not l.get('words'):continue
        ws=l['words'];ch=[];cur=[];rows=[]
        def wid(a):return f.getlength(' '.join(w for _,w in a))
        for w in ws: # greedy rows <= 730 px, 2 rows per chunk, break after commas when a chunk is long enough
            if cur and wid(cur+[w])>730:rows.append(cur);cur=[]
            cur.append(w)
            if w[1][-1] in ',।?!' and sum(wid(q) for q in rows)+wid(cur)>300:rows.append(cur);cur=[];ch.append(rows);rows=[]
            elif len(rows)==2:ch.append(rows);rows=[]
        if cur:rows.append(cur)
        if rows:ch.append(rows)
        for i,r in enumerate(ch):
            if len(r)>2:ch[i:i+1]=[r[:2],r[2:]]
        flat=lambda r:[w for q in r for w in q]
        if len(ch)>1 and len(flat(ch[-1]))==1: # never leave one word alone as the last caption
            a=flat(ch[-2])+flat(ch[-1]);m=min(range(1,len(a)),key=lambda i:abs(wid(a[:i])-wid(a[i:])));ch[-2:]=[[a[:m]],[a[m:]]];ch=[[r[0][:len(r[0])//2],r[0][len(r[0])//2:]] if len(r)==1 and wid(r[0])>730 else r for r in ch]
        def bal(r): # even out two-row captions so no single word is left alone
            a=[w for q in r for w in q]
            return r if len(r)<2 else min(([a[:i],a[i:]] for i in range(1,len(a))),key=lambda z:max(map(wid,z)))
        ch=[bal(r) for r in ch]
        for i,r in enumerate(ch):
            a=r[0][0][0];b=ch[i+1][0][0][0] if i+1<len(ch) else l['end']+.12
            def dr(im,d,r=r):
                n=len(r);y0=1145-(n-1)*38;w=max(f.getlength(' '.join(w for _,w in q)) for q in r)
                d.rounded_rectangle((520-w/2-30,y0-46,520+w/2+30,y0+(n-1)*76+44),26,fill=Z['cap_bg'])
                for k,q in enumerate(r):text(d,520,y0+k*76+4,' '.join(w for _,w in q),f,Z['cap_fg'],2,Z['stroke'])
            out.append((a-.04,b-.04,note(layer(dr),'cap '+r[0][0][1])))
    return out if not getattr(S,'HOOK_SAYS_LINE1',False) else out[1:]  # the first words are already on screen as the hook title
def pill(d,cx,cy,t,f,bg,fg,ic=None):
    w=f.getlength(t)+(70 if ic else 0);h=f.size*.86;d.rounded_rectangle((cx-w/2-38,cy-h,cx+w/2+38,cy+h),h,fill=bg,outline=(255,240,214,255),width=5)
    x=cx-w/2
    if ic=='save':d.polygon([(x,cy-30),(x+44,cy-30),(x+44,cy+32),(x+22,cy+12),(x,cy+32)],fill=fg);x+=70
    if ic=='send':d.polygon([(x-4,cy-6),(x+54,cy-32),(x+30,cy+32),(x+20,cy+8)],fill=fg);x+=70
    d.text((x,cy+4),t,font=f,fill=fg,anchor='lm')
def fit(name,t,z,mx=850): # largest size that keeps the text inside the safe zone
    while F(name,z).getlength(t)>mx:z-=4
    return F(name,z)
def overlays():
    o=[];q=min(fit(Z['font'],t,Z.get('hook',170)).size for t in S.HOOK);big=F(Z['font'],q);hy=Z.get('hook_y',440)
    def hk(im,d):
        for i,t in enumerate(S.HOOK):text(d,540,hy+int(i*q*1.12),t,big,Z['hook_b'] if i else Z['hook_a'],12,Z['stroke'])
    e1=LN[0]['end']+.1 if LN[0].get('words') else min(2.6,LN[0]['end']);o.append((Z.get('hook_t',.08),e1,note(layer(hk),'hook'),'pop'))
    last=LN[-1]
    if S.LABEL:o.append((LN[1]['start'],last['start']-.05,note(layer(lambda im,d:text(d,540,306,S.LABEL,F('Hind-SemiBold',40),Z['cap_fg'],4,Z['stroke'])),'label'),'fade'))
    for i,off,rows,y in getattr(S,'CARDS',[]): # number cards: (line id, delay, [big, small], y)
        def cd(im,d,rows=rows,y=y):
            fs=[fit(Z['font'],rows[0],150)]+[F('Hind-Bold',70)]*(len(rows)-1);h=60+175+88*(len(rows)-1);w=max(f.getlength(t) for f,t in zip(fs,rows))+110
            d.rounded_rectangle((540-w/2,y-20,540+w/2,y-20+h),46,fill=Z['cap_bg'],outline=Z['hook_b'],width=7)
            text(d,540,y+95,rows[0],fs[0],Z['hook_b'],4,Z['stroke'])
            for j,t in enumerate(rows[1:]):text(d,540,y+222+88*j,t,fs[1],Z['cap_fg'],2,Z['stroke'])
        o.append((at[i]['start']+off,at[i]['end']+.05,note(layer(cd),'card '+rows[0]),'pop'))
    if S.SAVE:a=at[S.SAVE[0]]['start']+.4;o.append((a,a+2.4,note(layer(lambda im,d:pill(d,540,410,S.SAVE[1],F('Hind-Bold',62),Z['chip'],(255,255,255,255),'save')),'save'),'pop'))
    def ct(im,d):
        text(d,540,440,S.CTA[0],fit(Z['font'],S.CTA[0],104),Z['hook_a'],10,Z['stroke']);pill(d,540,600,S.CTA[1],fit('Hind-Bold',S.CTA[1],84,700),Z['btn'],Z['btn_fg'],'send')
    o.append((last['start']+(.35 if last.get('words') else 2.2),END,note(layer(ct),'cta'),'pop'));return o
def blend(fr,l,a=1,sc=1):
    px=l['px'];x,y=l['xy']
    if sc!=1:
        h,w=px.shape[:2];px=cv2.resize(px,(max(1,int(w*sc)),max(1,int(h*sc))),interpolation=cv2.INTER_LINEAR);x+=(w-px.shape[1])//2;y+=(h-px.shape[0])//2
    y0,x0=max(0,y),max(0,x);px=px[y0-y:,x0-x:];h=min(px.shape[0],H-y0);w=min(px.shape[1],W-x0);px=px[:h,:w];r=fr[y0:y0+h,x0:x0+w]
    al=cv2.merge([cv2.convertScaleAbs(px[...,3],alpha=a)]*3);c=px[...,:3]
    r[:]=cv2.add(cv2.multiply(c.copy(),al,scale=1/255),cv2.multiply(r,cv2.bitwise_not(al),scale=1/255))
yy,xx=np.mgrid[0:H//4,0:W//4];rad=np.hypot(xx-W/8,yy-H/8*.8)
vig=cv2.resize((255*np.clip(1.12-(rad/330)**2*.55,0,1)).astype('uint8'),(W,H),interpolation=cv2.INTER_LINEAR);vig=cv2.merge([vig]*3)
CUTS=[l['start']-.06 for l in LN[1:]] if Z['wipe']!='none' else []
CAPS=caps();OV=overlays()
def compose(jpg,t):
    fr=cv2.cvtColor(cv2.imdecode(np.frombuffer(jpg,'uint8'),1),cv2.COLOR_BGR2RGB);fr=cv2.resize(fr,(W,H),interpolation=cv2.INTER_CUBIC);fr=cv2.multiply(fr,vig,scale=1/255) if Z.get('vig',1) else fr
    for c in CUTS: # torch-beam wipe: the circle of light closes, then opens on the next scene
        if -.16<t-c<.2:
            if Z['wipe']=='flash': # short exposure pop instead of the closing circle
                k=1-(abs(t-c)/(.06 if t<c else .2));fr=cv2.addWeighted(fr,1,np.full_like(fr,Z['flash']),max(0,k)*.75,0) if k>0 else fr;continue
            if Z['wipe']=='slide': # soft coloured band sweeps up the frame
                k=(t-c+.16)/.36;y=int(H*(1.25-1.5*k));y0,y1=max(0,y-260),min(H,y+260)
                if y1>y0:fr[y0:y1]=Z['flash']
                continue
            k=(-(t-c)/.16 if t<c else (t-c)/.2);R=20+k*330;m=(255*np.clip((R-rad)/40+.5,0,1)).astype('uint8');m=cv2.resize(m,(W,H),interpolation=cv2.INTER_LINEAR);fr=cv2.multiply(fr,cv2.merge([m]*3),scale=1/255)
    for a,b,l in CAPS:
        if a<=t<b:blend(fr,l)
    for a,b,l,m in OV:
        if a<=t<b:
            i=ez((t-a)/.22);o=1 if b>=END else ez((b-t)/.18);blend(fr,l,i*o,(.82+.18*i+(.025*np.sin((t-a)*7) if m=='pop' and t-a>.3 else 0)) if m=='pop' else 1)
    return fr
def page(p,port):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page();g.on('pageerror',lambda e:print('PAGE ERR',e,flush=True));g.on('console',lambda m:print('console',m.text,flush=True) if m.type=='error' else None)
    g.goto(f'http://127.0.0.1:{port}/index.html?ep={EP}&w={os.environ.get("RW","720")}');g.wait_for_function('window.READY===true',timeout=60000);return b,g
grab=lambda g,t:base64.b64decode(g.evaluate(f'frame({t})').split(',')[1])
def main():
    mode,out=sys.argv[2:4];port=serve()
    if mode=='still':
        ts=[float(x) for x in sys.argv[4:]];ims=[]
        with sync_playwright() as p:
            b,g=page(p,port)
            for t in ts:
                a=time.time();fr=compose(grab(g,t),t).copy();dt=time.time()-a
                if not os.environ.get('CLEAN'):
                    cv2.rectangle(fr,SAFE[:2],SAFE[2:],(255,60,60),3);cv2.line(fr,(920,900),(920,1248),(255,180,0),3)
                cv2.putText(fr,f'{t:.1f}s {dt:.1f}',(20,60),0,1.6,(255,255,255),4);ims.append(cv2.resize(fr,(432,768),interpolation=cv2.INTER_AREA))
            b.close()
        n=int(os.environ.get('COLS',4))
        while len(ims)%n:ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(out,cv2.cvtColor(np.vstack([np.hstack(ims[i:i+n]) for i in range(0,len(ims),n)]),cv2.COLOR_RGB2BGR))
    else:
        N=round(END*FPS);K=2;ps=[]
        if 'SEG' in os.environ:
            k=int(os.environ['SEG']);a,b_=N*k//K,N*(k+1)//K
            ff=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p {out}'.split(),stdin=subprocess.PIPE)
            with sync_playwright() as p:
                b,g=page(p,port);t0=time.time()
                for i in range(a,b_):
                    ff.stdin.write(compose(grab(g,i/FPS),i/FPS).tobytes())
                    if i%90==0:print('seg',k,i-a,'/',b_-a,round(time.time()-t0),'s',flush=True)
                b.close()
            ff.stdin.close();ff.wait()
        else:
            segs=[f'{out}.seg{k}.mp4' for k in range(K)]
            ps=[subprocess.Popen([sys.executable,__file__,EP,'video',segs[k]],env={**os.environ,'SEG':str(k)}) for k in range(K)]
            assert all(p.wait()==0 for p in ps),'a render segment failed'
            open(out+'.txt','w').write(''.join(f"file '{os.path.abspath(s)}'\n" for s in segs));subprocess.run(f'ffmpeg -v error -y -f concat -safe 0 -i {out}.txt -c copy {out}'.split(),check=True)
            for s_ in segs+[out+'.txt']:os.remove(s_)
    print('violations',sorted(set(viol)))
main()
