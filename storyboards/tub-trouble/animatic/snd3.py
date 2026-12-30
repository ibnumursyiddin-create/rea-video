"""Temp soundtrack: synthesised music and effects, plus the voice takes. 3 minutes, 48 kHz."""
import numpy as np, subprocess, sys, soundfile as sf
from plan3 import *
from scipy.signal import butter, sosfilt, resample
SR=48000; DD=TOTAL; N=SR*DD; mus=np.zeros(N); fx=np.zeros(N); vo=np.zeros(N); r=np.random.default_rng(7)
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
walk=[0,0,76,0,79,0,0,0,0,0,72,0,76,0,0,0]; soft=[0,0,0,0,72,0,76,0,0,0,0,0,69,0,72,0]; skip=[72,0,74,76,0,72,0,0,69,0,71,72,0,67,0,0]
at=lambda n,x=0:S[n]+x
section(0,O,132,["C","F","G","C"],th,ma=.24)
section(at('berry'),at('sticky'),112,["C","F","C","G"],skip)
section(at('sticky'),at('trot'),96,["Am","Dm"],soft,sh=0,bs=.18)
section(at('trot'),at('rule'),124,["C","Am","F","G"],walk)
section(at('rule'),at('drop'),104,["F","G","C","C"],soft,uke=.15,bs=.18)
section(at('drop'),at('drop',4.6),96,["C","G"],[72,0,0,0,76,0,0,0,79,0,0,0,0,0,0,0],uke=0,sh=0,bs=.12)
section(at('drop',4.8),at('pour'),100,["Am","E"],[69,0,68,0,69,0,72,0,71,0,68,0,64,0,0,0],uke=0,sh=0,bs=.3,ma=.22)
section(at('pour'),at('bath'),124,["F","G"],[72,0,74,0,76,0,77,0,79,0,81,0,83,0,84,0],bs=.25)
section(at('bath'),at('swell'),132,["C","F","G"],th)
section(at('swell',1.8),at('snow'),112,["Dm","E"],[62,0,63,0,65,0,63,0,62,0,63,0,65,0,68,0],uke=0,sh=.04,bs=.25)
section(at('snow'),at('peak'),138,["F","C","G","C"],[84,0,79,0,81,0,79,76,77,0,76,0,74,0,72,0],ma=.2)
section(at('lost'),at('slide'),88,["F","Am","Dm","G"],[84,0,88,0,86,0,0,0,81,0,84,0,83,0,0,0],uke=.1,sh=0,bs=.12,ma=.2)
section(at('slide'),at('roll'),168,["Am","F","C","G"],[69,72,76,72,69,72,77,72,67,72,76,72,67,71,74,71],sh=.09)
section(at('roll'),at('roll')+SAY['roll'][0][2],84,["C","F"],[60,0,0,0,64,0,0,0,67,0,0,0,0,0,0,0],uke=0,sh=0,bs=.3)
section(at('roll')+SAY['roll'][0][2],at('bonk',.95),176,["Am","G","F","G"],[69,72,76,72,71,74,79,74,69,72,77,72,71,74,79,83],sh=.1)
section(at('sorry'),at('clean'),88,["Am","F","C","G"],soft,sh=0,bs=.15,uke=.17)
section(at('clean'),at('again'),136,["C","F","G","C"],skip,ma=.2)
section(at('again'),at('enough'),108,["F","G","C","C"],walk,bs=.18)
section(at('enough'),TOTAL-2.3,132,["C","F","G","C"],th,ma=.24)
for j,n in enumerate((60,64,67,72,76)): add(mus,TOTAL-2.1+j*.05,pluck(n+12,1.6),.3)
# effects
def sweep(f0,f1,d,p=1): t=T(d); f=f0+(f1-f0)*(t/d)**p; return np.sin(6.2832*np.cumsum(f)/SR)*np.sin(np.pi*t/d)**.5
def pop(f=900): return sweep(f,f*2.1,.05)
def whoosh(d=.5,lo=500,hi=4000): t=T(d); return filt(filt(r.normal(size=len(t)),lo,"highpass"),hi,"lowpass")*np.sin(np.pi*t/d)**2
def bonk(): t=T(.4); return np.sin(6.2832*(150-60*t)*t)*np.exp(-t*12)+.5*np.sin(6.2832*430*t)*np.exp(-t*28)
def glug(f): return np.concatenate([sweep(f*.7,f*1.5,.13),np.zeros(1500),sweep(f*.8,f*1.3,.07)*.6])
def squeak(): return sweep(1100,1900,.16)*.6
for k,c in enumerate(CUT[:6]): add(fx,c,whoosh(.3),.16); add(fx,c+.42,pop(520+k*90),.3)
T0=CUT[-1]
for k in range(12): add(fx,T0+.35+k*.09,pop(520+k*70),.22)
add(fx,T0+TITLE,whoosh(.45),.35); add(fx,T0+TITLE+.3,pop(700),.35)
def steps(n,x,c,dt=.36):
    for k in range(c): t=T(.09); add(fx,at(n,x+k*dt),filt(r.normal(size=len(t)),1200,"lowpass")*np.exp(-t*45),.5)
def pops(n,x,y,c,g=.12,lo=600,hi=1700):
    for k in range(c): add(fx,at(n,r.uniform(x,y)),pop(r.uniform(lo,hi)),g)
def plink(): t=T(.5); return np.sin(6.2832*(1250+500*np.exp(-t*30))*t)*np.exp(-t*14)
def rumble(d,g): t=T(d); q=filt(r.normal(size=len(t)),170,"lowpass")*np.linspace(.1,1,len(t))**1.5*(1+.3*np.sin(6.2832*5*t)); q[-4000:]*=np.linspace(1,0,4000); return q*g
def twinkle(b,n=6):
    for k in range(n): add(fx,b+k*.07,mar([84,88,91,96,100,103][k%6],.4),.16)
for k in range(3): add(fx,at('berry',4.2+k*.35),filt(r.normal(size=2400),2500,"lowpass")*np.exp(-T(.05)*50),.35)
add(fx,at('sticky',.4),squeak(),.2); add(fx,at('sticky',2.9),squeak(),.14)
steps('trot',.2,6); add(fx,at('trot',2.4),pop(600),.3); pops('warm',.3,4.5,10,.1); add(fx,at('mind',.15),whoosh(.35,900,6000),.25); twinkle(at('mind',.2))
f=SAY['drop'][0][2]-.35; add(fx,at('drop',f+.42),plink(),.55); add(fx,at('drop',f+.8),pop(900),.25); add(fx,at('drop',4.55),sweep(520,260,.35),.22)
add(fx,at('idea',.5),sweep(500,900,.18),.2)
for k,q in enumerate((420,340,270)): add(fx,at('pour',1.35+k*.6),glug(q),.4)
pops('pour',2.6,4.4,10); add(fx,at('bath',1.3),whoosh(.35,800,6000),.3); pops('bath',1.4,6.8,18,.12)
add(fx,at('swell',.4),rumble(LEN['swell']-.5,1.4)); pops('swell',1.6,5.8,20,.12,400,1100)
pops('snow',.2,5,14,.08,1200,2600); add(fx,at('snow',.45),sweep(500,1100,.25),.25)
add(fx,at('peak',.3),sweep(400,1700,1.0),.2); add(fx,at('peak',1.4),pop(400),.5); add(fx,at('peak',1.4),whoosh(.5),.3); pops('peak',1.5,6.5,12)
twinkle(at('lost',1.9)); twinkle(at('lost',2.6)); add(fx,at('lost',2.0),whoosh(.7,600,5000),.3); pops('lost',.3,6,10)
t=T(1.0); add(fx,at('slide',.0),np.sign(np.sin(6.2832*np.cumsum(140+60*t)/SR))*np.exp(-((t-.5)/.3)**2)*.25,.3)
add(fx,at('slide',.9),whoosh(1.4,300,3500),.7); add(fx,at('slide',3.6),whoosh(2.2,300,3500),.4)
for k in range(8): add(fx,at('slide',1.4+k*.55),squeak(),.11)
add(fx,at('ride',.1),whoosh(1.3,400,5000),.5); add(fx,at('ride',1.2),sweep(600,1500,.3),.22); add(fx,at('ride',3.2),whoosh(1.6,400,4000),.4); add(fx,at('ride',4.6),pop(500),.3)
add(fx,at('warn',0),whoosh(1.,600,5000),.35); add(fx,at('warn',3.),whoosh(1.2,600,5000),.25)
g=SAY['roll'][0][2]-.1; n=LEN['roll']-g; t=T(n); q=filt(r.normal(size=len(t)),420,"lowpass")*(.55+.45*np.sin(6.2832*3*t))*np.minimum(1,t*4); add(fx,at('roll',g),q,1.3); add(fx,at('roll',g),whoosh(.5),.4)
add(fx,at('bonk',.45),whoosh(.5,300,3500),.5); add(fx,at('bonk',.9),bonk(),.9); pops('bonk',1.7,3.8,16,.12,300,700); add(fx,at('bonk',3.6),pop(1200),.2)
add(fx,at('sorry',4.8),sweep(700,500,.12),.15); add(fx,at('sorry',8.1),pop(800),.2)
add(fx,at('clean',1.2),whoosh(1.2,500,5000),.35); add(fx,at('clean',3.2),whoosh(1.4,500,5000),.3); pops('clean',1.6,7,34,.13); twinkle(at('clean',6.2))
f=SAY['again'][0][2]+.1; add(fx,at('again',f+.42),plink(),.55); pops('again',f+.8,f+2.6,9,.12); twinkle(at('again',f+2.))
pops('enough',.4,6,14,.1); pops('bye',.4,6,12,.1); add(fx,at('bye',LEN['bye']-.9),pop(1100),.5); add(fx,TOTAL-END+.1,whoosh(.4),.3)
# voices
def put(k,b,g=1.):
    x,q=sf.read(f'vb1/{k}.wav'); x=resample(x,int(len(x)*SR/q)); e=np.minimum(1,np.minimum(np.arange(len(x)),np.arange(len(x))[::-1])/400); x=x*e; add(vo,b,x/np.sqrt(np.mean(x[np.abs(x)>.05]**2))*.16,g)
for i in range(6): put(f'n{i+1}',CUT[i]+.35)
for n,q in SAY.items():
    for l,a,b in q:
        if l=='h1': [put(f'h1_{w}',at(n,a+j*.04),.55) for j,w in enumerate(('Munchkin','Giggleblossom','Chillybean','Splashyfin','Pebblepuff','Sparklebug'))]
        else: put(l,at(n,a),1.25 if l=='e2' else 1.)
env=filt(np.abs(vo),4,"lowpass"); duck=1-.62*np.clip(env*9,0,1)
mus/=np.abs(mus).max(); fx=np.tanh(fx*1.1); mix=mus*.42*duck+fx*.5*(.4+.6*duck)+vo
mix=np.tanh(mix*1.05); mix[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR))
sos=mix/np.abs(mix).max()*.84
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar","48000","-ac","1","-i","-","-af","loudnorm=I=-16:TP=-1.5:LRA=11","-ar","48000","-ac","2","hf/assets/mix3.wav"],input=sos.astype("f4").tobytes(),check=True)
