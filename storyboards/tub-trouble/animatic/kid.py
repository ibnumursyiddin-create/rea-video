"""Child voices: an adult Supertonic take is taken apart by the WORLD vocoder, then rebuilt with a child's pitch and a child's smaller vocal tract."""
from say import *; import pyworld as pw
from scipy.signal import resample_poly
def world(x,sr):
    x=x.astype('f8'); f,t=pw.harvest(x,sr,f0_floor=70,f0_ceil=600,frame_period=5); f=pw.stonemask(x,f,t,sr); return f,pw.cheaptrick(x,f,t,sr),pw.d4c(x,f,t,sr)
def kid(x,sr,f0,tract=1.2,lively=1.2,dur=None):
    "f0: middle pitch in Hz; tract: how much smaller the vocal tract is; lively: how much wider the melody swings"
    f,sp,ap=world(x,sr); v=f>0; m=np.median(f[v]); g=np.where(v,f0*(np.maximum(f,1)/m)**lively,0); g=np.where(v,np.clip(g,f0*.62,f0*1.75),0)
    n=sp.shape[1]; q=np.arange(n)/tract; i=np.minimum(q.astype(int),n-2); w=q-i
    sp=np.exp(np.log(sp[:,i]+1e-16)*(1-w)+np.log(sp[:,i+1]+1e-16)*w); ap=ap[:,i]*(1-w)+ap[:,i+1]*w
    fp=5. if dur is None else 5*dur*sr/len(x)
    y=pw.synthesize(g,np.ascontiguousarray(sp),np.ascontiguousarray(ap),sr,fp); return (y/np.abs(y).max()*.9).astype('f4')
def tagger():
    d='tag/sherpa-onnx-ced-base-audio-tagging-2024-04-19/'; return so.AudioTagging(so.AudioTaggingConfig(model=so.AudioTaggingModelConfig(ced=d+'model.int8.onnx',num_threads=2),labels=d+'class_labels_indices.csv',top_k=527))
def tags(T,x,sr):
    s=T.create_stream(); s.accept_waveform(sr,x); e={a.name:a.prob for a in T.compute(s)}; return {k:round(e.get(v,0),2) for k,v in dict(kid='Child speech, kid speaking',woman='Female speech, woman speaking',man='Male speech, man speaking',speech='Speech',synth='Speech synthesizer').items()}
