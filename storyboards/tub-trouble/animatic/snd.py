"""Temp soundtrack: synthesised music and effects, plus the voice takes. 89 s, 48 kHz."""
import numpy as np, subprocess, sys
from scipy.signal import butter, sosfilt, resample
SR=48000; D=89; O=26; N=SR*D; mus=np.zeros(N); fx=np.zeros(N); vo=np.zeros(N); r=np.random.default_rng(7)
def add(b,t,x,g=1.):
    i=int(t*SR); n=min(len(x),N-i)
    if n>0 and i>=0: b[i:i+n]+=x[:n]*g
def T(d): return np.arange(int(d*SR))/SR
hz=lambda m:440*2**((m-69)/12)
def filt(x,f,k): return sosfilt(butter(2,f,k,fs=SR,output="sos"),x)
def pluck(m,d=.9,br=.5):
    p=int(SR/hz(m)); b=r.uniform(-1,1,p); b=np.convolve(b,np.ones(3)/3,"same"); n=int(d*SR); o=np.empty(n+p); o[:p]=b
    for i in range(p,n+p,p):
        a=o[i-p:i]; c=(a*br+np.roll(a,1)*(1-br))*.992; e=min(p,n+p-i); o[i:i+e]=c[:e]
    return o[:n]*np.exp(-T(d)*2.6)[:n]
def mar(m,d=.5): t=T(d); f=hz(m); return (np.sin(6.2832*f*t)+.35*np.sin(6.2832*4*f*t)*np.exp(-t*30))*np.exp(-t*9)
def bass(m,d=.35): t=T(d); return np.sin(6.2832*hz(m)*t)*np.exp(-t*6)*np.minimum(1,t*200)
def shk(): t=T(.06); return filt(r.normal(size=len(t)),6000,"highpass")*np.exp(-t*70)
C={"C":(60,64,67),"F":(60,65,69),"G":(59,62,67),"Am":(57,60,64),"Dm":(57,62,65),"E":(56,59,64)}
def section(t0,t1,bpm,chords,mel=None,uke=.2,ma=.16,sh=.05,bs=.25):
    b=60/bpm; k=0
    while t0+k*b/2<t1-.02:
        t=t0+k*b/2; ch=C[chords[(k//8)%len(chords)]]
        if uke and k%4 in(0,2,3):
            for j,n in enumerate(ch if k%4!=3 else ch[::-1]): add(mus,t+j*.012,pluck(n+12,.6),uke*(1 if k%4!=3 else .7))
        if bs and k%4==0: add(mus,t,bass(ch[0]-24+(7 if k%8==4 else 0)),bs)
        if sh and k%2: add(mus,t,shk(),sh)
        if mel: 
            m=mel[k%len(mel)]
            if m: add(mus,t,mar(m),ma)
        k+=1
th=[79,0,76,79,84,0,83,81, 81,0,77,81,79,0,0,0, 79,0,76,79,84,0,86,88, 86,84,83,81,84,0,0,0]
section(0,26,132,["C","F","G","C"],th,ma=.24)
section(26,37,124,["C","Am","F","G"],[0,0,76,0,79,0,0,0,0,0,72,0,76,0,0,0])
section(37,41,100,["Am","E"],[69,0,68,0,69,0,72,0,71,0,68,0,64,0,0,0],uke=0,sh=0,bs=.3,ma=.22)
section(41,45,124,["F","G"],[72,0,74,0,76,0,77,0,79,0,81,0,83,0,84,0],bs=.25)
section(45,50,132,["C","F","G"],th)
section(59,67.95,168,["Am","F","C","G"],[69,72,76,72,69,72,77,72,67,72,76,72,67,71,74,71],sh=.09)
section(72,80,92,["C","Am","F","G"],[0,0,0,0,72,0,76,0,0,0,0,0,69,0,72,0],sh=0,bs=.15,uke=.17)
section(80,87.6,132,["C","F","G","C"],th,ma=.24)
for j,n in enumerate((60,64,67,72,76)): add(mus,87.8+j*.05,pluck(n+12,1.2),.3)
# effects
def sweep(f0,f1,d,p=1): t=T(d); f=f0+(f1-f0)*(t/d)**p; return np.sin(6.2832*np.cumsum(f)/SR)*np.sin(np.pi*t/d)**.5
def pop(f=900): return sweep(f,f*2.1,.05)
def whoosh(d=.5,lo=500,hi=4000): t=T(d); return filt(filt(r.normal(size=len(t)),lo,"highpass"),hi,"lowpass")*np.sin(np.pi*t/d)**2
def bonk(): t=T(.4); return np.sin(6.2832*(150-60*t)*t)*np.exp(-t*12)+.5*np.sin(6.2832*430*t)*np.exp(-t*28)
def glug(f): return np.concatenate([sweep(f*.7,f*1.5,.13),np.zeros(1500),sweep(f*.8,f*1.3,.07)*.6])
def squeak(): return sweep(1100,1900,.16)*.6
for k,c in enumerate((0,3.25,6,9.875,13.25,17.375)): add(fx,c,whoosh(.3),.16); add(fx,c+.42,pop(520+k*90),.3)
for k in range(12): add(fx,21.35+k*.09,pop(520+k*70),.22)
add(fx,24.0,whoosh(.45),.35); add(fx,24.3,pop(700),.35)
S=lambda n:O+[0,5,11,15,19,24,28,33,37,42,46,54][n-1]
for k in range(6): t=T(.09); add(fx,S(1)+.2+k*.36,filt(r.normal(size=len(t)),1200,"lowpass")*np.exp(-t*45),.5)
add(fx,S(1)+2.4,pop(600),.3); add(fx,S(3)+1.5,sweep(500,900,.18),.2)
for k,f in enumerate((420,340,270)): add(fx,S(4)+1.35+k*.6,glug(f),.4)
for k in range(9): add(fx,S(4)+2.6+k*.17,pop(r.uniform(600,1500)),.12)
add(fx,S(5)+1.3,whoosh(.35,800,6000),.3)
for k in range(12): add(fx,S(5)+1.4+r.uniform(0,3.2),pop(r.uniform(700,1800)),.13)
t=T(8.2); rum=filt(r.normal(size=len(t)),170,"lowpass")*np.linspace(.1,1,len(t))**1.5*(1+.3*np.sin(6.2832*5*t)); rum[-4000:]*=np.linspace(1,0,4000); add(fx,S(6)+.3,rum[:int(4.9*SR)],1.5)
for k in range(16): add(fx,S(6)+1.2+k*.17,pop(500+k*45),.12)
add(fx,S(7)+.2,sweep(400,1700,1.0),.2); add(fx,S(7)+1.2,pop(400),.5); add(fx,S(7)+1.2,whoosh(.4),.3)
t=T(1.0); add(fx,S(8)+.2,np.sign(np.sin(6.2832*np.cumsum(140+60*t)/SR))*np.exp(-((t-.5)/.3)**2)*.25,.3)
add(fx,S(8)+1.2,whoosh(1.2,300,3500),.7)
for k in range(5): add(fx,S(8)+1.5+k*.45,squeak(),.12)
add(fx,S(9)+.1,whoosh(1.3,400,5000),.5); add(fx,S(9)+1.3,sweep(600,1500,.3),.22); add(fx,S(9)+3.2,whoosh(1.2,400,4000),.4)
add(fx,S(10)+.45,whoosh(.5,300,3500),.5); add(fx,S(10)+.9,bonk(),.9)
for k in range(14): add(fx,S(10)+1.7+r.uniform(0,1.5),pop(r.uniform(300,700)),.12)
add(fx,S(10)+2.9,pop(1200),.2); add(fx,S(11)+4.55,sweep(700,500,.12),.15)
add(fx,S(12)+4.9,pop(1100),.5); add(fx,86.1,whoosh(.4),.3)
# voices: file, cut in, cut out, place, gain, pitch
V=[("intro",0,20.56,.15,1,.95),("cub2",.12,3.66,S(3)+.45,1,1.08),("cub2",4.08,5.45,S(5)+1.65,1,1.08),("cub2",5.85,6.75,S(6)+1.8,.9,1.08),
   ("cub2",7.12,8.28,S(8)+1.45,1,1.08),("cub2",8.72,9.74,S(11)+.3,1,1.08),("cub2",9.86,11.58,S(11)+2.35,1,1.08),("tutul1",.13,3.6,S(1)+2.55,1,1.08),("batu1",.23,4.5,S(2)+1.2,1,.94),("melati",.84,1.95,S(7)+1.75,1,1.06),("salju",.15,1.8,S(9)+1.45,1,1.22),
   ("batu2",.075,2.4,S(11)+4.85,1,.94),("melati",2.52,3.97,S(12)+1.0,.8,1.06),("salju",2.29,3.78,S(12)+1.05,.75,1.22),("batu2",3.17,4.5,S(12)+1.3,.8,.94)]
import os
for extra in sys.argv[1:]: # name:in:out:place:gain:pitch, for takes added later
    a=extra.split(":"); V.append((a[0],*map(float,a[1:])))
for f,a,b,at,g,p in V:
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"vo/{f}.mp3","-ss",str(a),"-to",str(b),"-af",f"asetrate=44100*{p},aresample=48000,atempo={1/p*(1 if p>1 else 1)}" if p!=1 else "anull","-f","f32le","-ac","1","-ar","48000","-"],capture_output=True).stdout,"f4").astype(float)
    e=np.minimum(1,np.minimum(np.arange(len(x)),np.arange(len(x))[::-1])/600); x=x*e; print(f,round(len(x)/SR,2),"at",at); add(vo,at,x/np.abs(x).max()*.8,g)
env=filt(np.abs(vo),4,"lowpass"); duck=1-.62*np.clip(env*9,0,1)
mus/=np.abs(mus).max(); fx=np.tanh(fx*1.1); mix=mus*.42*duck+fx*.5*(.4+.6*duck)+vo
mix=np.tanh(mix*1.05); mix[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR))
sos=mix/np.abs(mix).max()*.84
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar","48000","-ac","1","-i","-","-af","loudnorm=I=-16:TP=-1.5:LRA=11","-ar","48000","-ac","2","hf/assets/mix.wav"],input=sos.astype("f4").tobytes(),check=True)
