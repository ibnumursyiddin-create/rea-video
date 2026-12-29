"""Voices: Supertonic 3 (open model) speaks Indonesian; resampling makes the characters small or big; Whisper listens back."""
import sherpa_onnx as so,numpy as np,soundfile as sf,sys,os,re,difflib
from scipy.signal import resample_poly
D='tts/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'; W='tts/sherpa-onnx-whisper-turbo/turbo-'
def tts():
    c=so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(D+'duration_predictor.int8.onnx',D+'text_encoder.int8.onnx',D+'vector_estimator.int8.onnx',D+'vocoder.int8.onnx',D+'tts.json',D+'unicode_indexer.bin',D+'voice.bin'),num_threads=3)); return so.OfflineTts(c)
def gen(t,text,sid,speed=1.,pitch=1.,steps=12):
    g=so.GenerationConfig(); g.sid=sid; g.speed=speed/pitch; g.num_steps=steps; g.extra={'lang':'id'}
    a=t.generate(text,g); x=np.array(a.samples,'f4'); sr=a.sample_rate
    if pitch!=1: x=resample_poly(x,100,int(round(100*pitch))).astype('f4')   # played faster: higher and smaller voice
    k=np.where(np.abs(x)>.015*max(np.abs(x).max(),1e-3))[0]; x=x[max(0,k[0]-int(.03*sr)):k[-1]+int(.08*sr)]; return x/np.abs(x).max()*.9,sr
def asr(): return so.OfflineRecognizer.from_whisper(encoder=W+'encoder.int8.onnx',decoder=W+'decoder.int8.onnx',tokens=W+'tokens.txt',language='id',task='transcribe',num_threads=3)
def hear(r,x,sr):
    s=r.create_stream(); s.accept_waveform(sr,np.concatenate([np.zeros(sr//4,'f4'),x,np.zeros(sr//2,'f4')])); r.decode_stream(s); return s.result.text.strip()
n=lambda s:re.sub(r'[^a-z]','',s.lower())
def like(a,b): return difflib.SequenceMatcher(None,n(a),n(b)).ratio()
