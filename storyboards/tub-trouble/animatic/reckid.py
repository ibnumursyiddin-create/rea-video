# reckid.py <script module> <out dir> <old dir or -> ids...   : children's voices; with an old dir every line keeps its old length so the picture still fits
from kid import *; from cast import KID; import importlib,json
M=importlib.import_module(sys.argv[1]); out,old=sys.argv[2:4]; os.makedirs(out,exist_ok=True); t=tts(); r=asr(); T=tagger()
PACE=float(os.environ.get('PACE','12'))
def one(k,who,text,tag=''):
    sid,f0,tr,sp,lv=KID[who]; best=(-1,); want=sf.info(f'{old}/{k}{tag}.wav').duration if old!='-' else None
    for n in range(3):
        x,sr=gen(t,text,sid,sp*(1-.05*n),1.,12+4*n)
        w=want or max(len(x)/sr,len(n_(text))/PACE+.25)   # small children need time: at most PACE letters a second
        if len(x)/sr<.88*w: x,sr=gen(t,text,sid,sp*(1-.05*n)*len(x)/sr/w,1.,12+4*n)
        d=float(np.clip(w,len(x)/sr*.8,len(x)/sr*1.25)); y=kid(x,sr,f0,tr,lv,d); h=hear(r,y,sr); a=re.sub(r'[^a-z]','',h.lower()); b=globals()['n_'](text); q=1. if b and a.replace(b,'')=='' and b in a else like(text,h)
        if q>best[0]: best=(q,y,h)
        if q>.93: break
    y=best[1]; sf.write(f'{out}/{k}{tag}.wav',y,sr); g=tags(T,y,sr); print(k+tag,who,round(best[0],2),round(len(y)/sr,2),'kid',g['kid'],'woman',g['woman'],'man',g['man'],'|',best[2],flush=True)
n_=lambda s:re.sub(r'[^a-z]','',s.lower())
for k in sys.argv[4:]:
    who,text=M.L[k][:2]
    if who=='Semua': [one(k,w,text,'_'+w) for w in KID if w!='Narator']
    else: one(k,who,text)
