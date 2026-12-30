# recsoft.py : every line of both episodes in the chosen soft, cheerful child voice (style B). Records all lines, checks them, then records again only those that were not clear, and keeps the best take.
# In episode 1 no line outgrows its place in the finished picture (vo3 holds the lengths the picture was made for).
from soft import *; import soft, script3, script_e2, importlib
B=STY['B']; SIX=('Munchkin','Chillybean','Giggleblossom','Pebblepuff','Splashyfin','Sparklebug'); J=[]
PAIR=[(importlib.import_module(sys.argv[1]),sys.argv[2],None)] if len(sys.argv)>2 else [(script3,'vb1','vo3'),(script_e2,'vb2',None)]   # recsoft.py script_e3 vb3 records one later episode
for M,out,old in PAIR:
    os.makedirs(out,exist_ok=True)
    for k,v in M.L.items():
        if not old and k in('n1','n2','n3','n4','n5','n6','h1'): continue
        J+=[(out,old,f'{k}_{w}',w,v[1]) for w in SIX] if v[0]=='Semua' else [(out,old,k,v[0],v[1])]
os.makedirs('vbt',exist_ok=True); best={}; todo=J
for rnd,pace in enumerate((11.5,10.6,12.0,9.8)):
    t=tts()
    for out,old,k,who,text in todo:
        f=f'vbt/{out}_{k}_{rnd}.wav'
        if os.path.exists(f): continue
        w=len(n(text))/pace+.35
        if old: w=min(w,sf.info(f'{old}/{k}.wav').duration+.3)
        soft.STY['B']=B[:3]+(len(n(text))/max(.3,w-.35),)+B[4:]; x,sr=make(t,who,text,'B'); sf.write(f,x,sr); print('rec',rnd,k,flush=True)
    del t; r=asr(); T=tagger(); nx=[]
    for j in todo:
        out,old,k,who,text=j; f=f'vbt/{out}_{k}_{rnd}.wav'; x,sr=sf.read(f,dtype='float32'); h=hear(r,x,sr); a,b=n(h),n(text); q=1. if b in a and not a.replace(b,'') else like(text,h); g=tags(T,x,sr); ok=g['kid']>g['woman']; sc=q+.2*ok
        if sc>best.get((out,k),(-1,))[0]: best[out,k]=(sc,); sf.write(f'{out}/{k}.wav',x,sr)
        print('CHECK',rnd,out,k,who,round(q,2),round(len(x)/sr,2),'kid',g['kid'],'woman',g['woman'],'|',h,flush=True)
        if q<.93 or not ok: nx.append(j)
    del r,T; todo=nx
    if not todo: break
print('ALLDONE left',[(j[0],j[2]) for j in todo],flush=True)
