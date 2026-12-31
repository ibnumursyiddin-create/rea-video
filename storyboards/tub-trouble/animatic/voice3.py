# voice3.py 1|2|3 : three gentler child voices, to choose from
import sys,soft; from soft import *
WHO.update(Narator=(1,275,1.18))
# pitch x, tract x, liveliness, pace, breath, treble cut dB
STY.update({'1':(1.03,1.02,.82,9.6,.16,-8),'2':(.98,1.0,.70,8.8,.26,-10),'3':(1.17,1.07,.85,9.8,.14,-8)})
def soften3(x,sr,cut): # rounder top, even level, slow start and end, a little room
    lo=sosfiltfilt(butter(2,2800,'lowpass',fs=sr,output='sos'),x); y=lo+(x-lo)*10**(cut/20); y=sosfiltfilt(butter(2,120,'highpass',fs=sr,output='sos'),y); y/=np.abs(y).max()
    e=np.sqrt(sosfiltfilt(butter(1,7,'lowpass',fs=sr,output='sos'),y*y).clip(1e-7)); y=y*np.clip((.16/np.maximum(e,.03)),.3,2.2)**.5   # gentle levelling: no loud peaks
    y/=np.abs(y).max(); n=int(.45*sr); g=np.random.default_rng(1); ir=g.normal(size=n)*np.exp(-np.arange(n)/sr*12); ir=sosfilt(butter(2,2600,'lowpass',fs=sr,output='sos'),ir); w=np.convolve(y,ir)[:len(y)+n//2]; w/=np.abs(w).max()
    o=np.concatenate([y,np.zeros(len(w)-len(y))])+.10*w; f=int(.05*sr); o[:f]*=np.linspace(0,1,f)**1.5; o[-f:]*=np.linspace(1,0,f); return (o/np.abs(o).max()*.8).astype('f4')
soft.soften=soften3
if __name__=='__main__':
    K=('n1','b1','b2','b3','a2','c3','d3','f2','g3'); t=tts(); s=sys.argv[1]
    for k in K: x,sr=make(t,*M.L[k][:2],s); sf.write(f'opt3/v{s}_{k}.wav',x,sr)
    del t; r=asr(); T=tagger()
    for k in K: x,sr=sf.read(f'opt3/v{s}_{k}.wav',dtype='float32'); g=tags(T,x,sr); h=hear(r,x,sr); print('CHECK',s,k,M.L[k][0],round(len(x)/sr,2),'read',round(like(M.L[k][1],h),2),'kid',g['kid'],'woman',g['woman'],'|',h,flush=True)
