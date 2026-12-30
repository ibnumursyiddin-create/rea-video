# soft.py A|B|C : gentler child voices, for the listener to choose from
from kid import *; from scipy.signal import butter,sosfilt,sosfiltfilt
import script3 as M
# who: voice, pitch, tract | style: pitch x, tract x, liveliness, pace (letters/s), breath 0..1, treble cut dB
WHO={'Narator':(1,275,1.18),'Munchkin':(3,290,1.24),'Chillybean':(0,312,1.24),'Giggleblossom':(2,300,1.20),'Splashyfin':(4,280,1.24),'Pebblepuff':(7,278,1.42),'Sparklebug':(1,325,1.27)}
STY={'A':(1.0,1.0,.95,10.5,.10,-4),'B':(1.09,1.03,1.1,11.5,.05,-3),'C':(.93,.97,.8,9.0,.30,-6)}
def soften(x,sr,cut):
    lo=sosfiltfilt(butter(2,3200,'lowpass',fs=sr,output='sos'),x); y=lo+(x-lo)*10**(cut/20); y=sosfiltfilt(butter(2,110,'highpass',fs=sr,output='sos'),y)   # rounder top, no rumble
    y=np.tanh(1.1*y/np.abs(y).max())
    n=int(.35*sr); g=np.random.default_rng(1); ir=g.normal(size=n)*np.exp(-np.arange(n)/sr*16); ir=sosfilt(butter(2,3500,'lowpass',fs=sr,output='sos'),ir); w=np.convolve(y,ir)[:len(y)+n//2]; w/=np.abs(w).max()
    o=np.concatenate([y,np.zeros(len(w)-len(y))])+.09*w; f=int(.035*sr); o[:f]*=np.linspace(0,1,f)**1.5; o[-f:]*=np.linspace(1,0,f); return (o/np.abs(o).max()*.85).astype('f4')
def kid2(x,sr,f0,tract,lively,dur,breath):
    f,sp,ap=world(x,sr); v=f>0; m=np.median(f[v]); L=np.log(np.where(v,f,m)/m); k=np.hanning(9); k/=k.sum(); L=np.convolve(np.pad(L,4,'edge'),k,'valid')   # smooth, unhurried melody
    g=np.where(v,np.clip(f0*np.exp(L*lively),f0*.65,f0*1.55),0); n=sp.shape[1]; q=np.arange(n)/tract; i=np.minimum(q.astype(int),n-2); w=q-i
    sp=np.exp(np.log(sp[:,i]+1e-16)*(1-w)+np.log(sp[:,i+1]+1e-16)*w); ap=ap[:,i]*(1-w)+ap[:,i+1]*w; hi=np.clip((np.arange(n)/n*sr/2-1200)/4000,0,1); ap=np.clip(ap+breath*hi*(1-ap),0,1)
    return pw.synthesize(g,np.ascontiguousarray(sp),np.ascontiguousarray(ap),sr,5*dur*sr/len(x))
def make(t,who,text,sty):
    sid,f0,tr=WHO[who]; pf,pt,lv,pace,br,cut=STY[sty]; w=len(n(text))/pace+.35; x,sr=gen(t,text,sid,.85,1.,16)
    x,sr=gen(t,text,sid,float(np.clip(.85*len(x)/sr/w,.6,1.1)),1.,16); d=float(np.clip(w,len(x)/sr*.88,len(x)/sr*1.18)); return soften(kid2(x,sr,f0*pf,tr*pt,lv,d,br),sr,cut),sr
if __name__=='__main__':
    t=tts(); K=('n1','b1','b2','b3','c3','f1','f2')
    for s in 'ABC':
        for k in K: x,sr=make(t,*M.L[k][:2],s); sf.write(f'opt/{s}_{k}.wav',x,sr); print(s,k,round(len(x)/sr,2),flush=True)
    r=asr(); T=tagger()
    for s in 'ABC':
        for k in K: x,sr=sf.read(f'opt/{s}_{k}.wav',dtype='float32'); g=tags(T,x,sr); h=hear(r,x,sr); print('CHECK',s,k,M.L[k][0],'read',round(like(M.L[k][1],h),2),'kid',g['kid'],'woman',g['woman'],'|',h,flush=True)
