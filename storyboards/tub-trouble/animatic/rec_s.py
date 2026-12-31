# rec_s.py <script> <out> <i/n> : every line in voice 2 (soft and calm); up to four takes, the clearest child voice is kept
import importlib; from voice3 import *; import soft
Mx=importlib.import_module(sys.argv[1]); out=sys.argv[2]; os.makedirs(out,exist_ok=True); SIX=('Munchkin','Chillybean','Giggleblossom','Pebblepuff','Splashyfin','Sparklebug'); J=[]
SK=sys.argv[3].split(',') if len(sys.argv)>3 else []
for k,v in Mx.L.items():
  if k not in SK: J+=[(f'{k}_{w}',w,v[1]) for w in SIX] if v[0]=='Semua' else [(k,v[0],v[1])]
base=STY['2']; best={}; todo=J
for rnd,(pace,br) in enumerate(((9.2,.24),(8.6,.18),(9.8,.20),(8.2,.12))):
    STY['2']=base[:3]+(pace,br,base[5]); t=tts(); X={}
    for k,w,txt in todo: X[k]=soft.make(t,w,txt,'2'); print('rec',rnd,k,flush=True)
    del t; r=asr(); T=tagger(); nx=[]
    for j in todo:
        k,w,txt=j; x,sr=X[k]; h=hear(r,x,sr); a,b=n(h),n(txt); q=1. if b and b in a and not a.replace(b,'') else like(txt,h); g=tags(T,x,sr); ok=g['kid']>g['woman']; sc=q+.1*ok+.05*g['kid']
        if sc>best.get(k,-1): best[k]=sc; sf.write(f'{out}/{k}.wav',x,sr)
        print('CHECK',rnd,k,w,round(q,2),round(len(x)/sr,2),'kid',g['kid'],'woman',g['woman'],'|',h[:70],flush=True)
        if q<.93 or not ok: nx.append(j)
    del r,T; todo=nx
    if not todo: break
print('ALLDONE left',[j[0] for j in todo],flush=True)
