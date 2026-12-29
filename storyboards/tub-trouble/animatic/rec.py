from say import *; from script3 import *; import json
t=tts(); r=asr(); os.makedirs('vo3',exist_ok=True); A=sys.argv[1:] or list(L); R={}
def one(k,who,text,tag=''):
    sid,p,sp=V[who]; best=(-1,)
    for tr in range(3):
        x,sr=gen(t,text,sid,sp*(1-.05*tr),p,steps=12+4*tr); low=resample_poly(x,100*0+int(round(100*p)),100).astype('f4') if p!=1 else x; h=hear(r,low,sr); q=like(text,h)
        if q>best[0]: best=(q,x,h)
        if q>.93 or h.count(text.split()[0].strip('!,.'))>2: break
    sf.write(f'vo3/{k}{tag}.wav',best[1],sr); print(k,tag,who,round(float(best[0]),2),round(len(best[1])/sr,2),'|',best[2],flush=True)
for k in A:
    who,text=L[k][:2]
    if who=='Semua': [one(k,w,text,'_'+w) for w in V if w!='Narator']
    else: one(k,who,text)
