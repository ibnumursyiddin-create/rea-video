"""Temp soundtrack: synthesised music and effects, plus the voice takes. 3 minutes, 48 kHz."""
import numpy as np, subprocess, sys, soundfile as sf
from plan_e3 import *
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
section(at('proud'),at('spot'),104,["F","G","C","C"],soft,uke=.15,bs=.18)
section(at('spot'),at('tempt'),112,["C","F","G","C"],skip,ma=.18)
section(at('tempt'),at('long'),92,["Am","E"],[69,0,68,0,69,0,72,0,71,0,68,0,64,0,0,0],uke=0,sh=0,bs=.28,ma=.2)
section(at('long'),at('stuck'),146,["C","F","G","C"],th,ma=.2)
section(at('stuck'),at('web'),116,["Am","F","Dm","G"],[72,0,0,0,71,0,0,0,69,0,0,0,67,0,69,0],uke=.08,sh=.03,bs=.26,ma=.2)
section(at('web'),at('bare'),96,["Am","E"],soft,uke=0,sh=0,bs=.26)
section(at('bare'),at('sorry'),84,["Am","F"],soft,sh=0,bs=.14,uke=.14)
section(at('sorry'),at('gather'),88,["Am","F","C","G"],soft,sh=0,bs=.15,uke=.17)
section(at('gather'),at('knit'),138,["C","F","G","C"],th,ma=.19)
section(at('knit'),at('warm'),112,["F","G","C","Am"],[76,0,79,0,84,0,79,0,77,0,81,0,83,0,79,0],uke=.15,bs=.16)
section(at('warm'),at('bye'),104,["F","G","C","C"],soft,uke=.16,bs=.18)
section(at('bye'),TOTAL-2.3,132,["C","F","G","C"],th,ma=.24)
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
def sizz(d): t=T(d); return filt(filt(r.normal(size=len(t)),3000,"highpass"),8000,"lowpass")*np.sin(np.pi*t/d)**.7
def tick(f): t=T(.05); return np.sin(6.2832*f*t)*np.exp(-t*90)
def boing(f=300,d=.45): t=T(d); return np.sin(6.2832*np.cumsum(f*(1+.35*np.sin(6.2832*11*t)*np.exp(-t*5)))/SR)*np.exp(-t*7)
def zip_(d,f0=500,f1=1500,rate=26): # yarn running: soft quick ticks that rise
    o=np.zeros(int(d*SR)+3000)
    for k in range(int(d*rate)): x=tick(f0+(f1-f0)*k/(d*rate)); i=int(k/rate*SR); o[i:i+len(x)]+=x
    return o
twinkle(at('proud',.2)); twinkle(at('praise',.15),4); add(fx,at('praise',3.6),squeak(),.12)
steps('spot',.15,5,.3); add(fx,at('spot',1.75),pop(760),.25); add(fx,at('rule',.15),pop(420),.22)
for k in range(4): add(fx,at('tempt',.4+k*1.1),tick(700+90*k),.25)
add(fx,at('pull',.55),sweep(400,760,.35),.16); add(fx,at('pull',.95),pop(620),.3); add(fx,at('pull',1.5),boing(260),.35); add(fx,at('pull',2.),zip_(LEN['pull']-2.4,420,1100),.22)
add(fx,at('long',.1),zip_(LEN['long']-.5,500,1300),.14); pops('long',.4,4,8,.1)
steps('runy',.05,17,.3); add(fx,at('runy',.1),whoosh(1.2,500,5000),.25); add(fx,at('runy',.2),zip_(LEN['runy']-.6,600,1500),.1)
add(fx,at('tickle',.1),zip_(LEN['tickle']-.6,600,1700),.13); [add(fx,at('tickle',.4+k*.55),squeak(),.1) for k in range(3)]
steps('around',.05,20,.28); [add(fx,at('around',.3+k*.85),whoosh(.7,600,5000),.24) for k in range(7)]; add(fx,at('around',.2),zip_(LEN['around']-.6,500,1900),.12)
add(fx,at('stuck',.3),boing(330),.4); add(fx,at('stuck',.75),boing(400,.35),.25); pops('stuck',2.8,4.4,8,.12); add(fx,at('who',.3),boing(380),.35); add(fx,at('who',.75),boing(440,.35),.2)
twinkle(at('follow',.2)); add(fx,at('follow',3.2),whoosh(.9,900,6000),.22); add(fx,at('web',.3),boing(240,.7),.4); add(fx,at('web',1.0),sweep(620,360,.7),.14); add(fx,at('web',5.),boing(300),.2)
add(fx,at('bare',.1),zip_(.4,900,2000),.2); add(fx,at('bare',.52),pop(700),.45); add(fx,at('bare',.6),sweep(900,420,.4),.18)
t=T(LEN['cold']-.2); add(fx,at('cold',.1),filt(filt(r.normal(size=len(t)),500,"highpass"),1600,"lowpass")*(.6+.4*np.sin(6.2832*.6*t))*np.sin(np.pi*t/t[-1])**.6,.22)
for k in range(10): add(fx,at('cold',2.95+k*.12),tick(2100+120*(k%2)),.14)
add(fx,at('oh',.4),sweep(560,340,.7),.13)
add(fx,at('gather',.1),pop(420),.2); add(fx,at('gather',2.4),zip_(1.6,500,1000),.16); pops('gather',2.4,4.8,8,.1)
t=T(LEN['wind']-.3); add(fx,at('wind',.1),filt(r.normal(size=len(t)),380,"lowpass")*(.55+.45*np.sin(6.2832*1.3*t))*np.minimum(1,t*3)*np.minimum(1,(t[-1]-t)*3),.85); add(fx,at('wind',.2),zip_(LEN['wind']-.8,450,1600),.18); steps('wind',.1,16,.33); twinkle(at('wind',LEN['wind']-.6),4)
twinkle(at('light',.2)); add(fx,at('light',3.),whoosh(1.2,900,6000),.22); add(fx,at('big',.25),bonk(),.35); add(fx,at('big',.3),boing(180,.6),.3); pops('big',3.8,5.,8,.12)
for k in range(24): add(fx,at('knit',.5+k*.24),tick((1250,1600)[k%2]),.2)
twinkle(at('knit',LEN['knit']-.8)); twinkle(at('warm',.15)); twinkle(at('warm',3.9),4); add(fx,at('warm',.1),whoosh(.4),.3)
add(fx,at('ask',.3),pop(640),.15); twinkle(at('ask',SAY['ask'][1][2]+.2),4); pops('bye',.4,5.5,10,.1); add(fx,at('bye',.2),boing(300),.2); add(fx,TOTAL-END+.1,whoosh(.4),.25)
# voices
def put(k,b,g=1.):
    x,q=sf.read(f'{'vb1' if k[0]=='n' or k[:2]=='h1' else 'vb3'}/{k}.wav'); x=resample(x,int(len(x)*SR/q)); e=np.minimum(1,np.minimum(np.arange(len(x)),np.arange(len(x))[::-1])/400); x=x*e; add(vo,b,x/np.sqrt(np.mean(x[np.abs(x)>.05]**2))*.16,g)
for i in range(6): put(f'n{i+1}',CUT[i]+.35)
for n,q in SAY.items():
    for l,a,b in q:
        if l in('h1','h2'): [put(f'{l}_{w}',at(n,a+j*.02),.55) for j,w in enumerate(('Munchkin','Giggleblossom','Chillybean','Splashyfin','Pebblepuff','Sparklebug'))]
        else: put(l,at(n,a),1.)
env=filt(np.abs(vo),4,"lowpass"); duck=1-.62*np.clip(env*9,0,1)
mus/=np.abs(mus).max(); fx=np.tanh(fx*1.1); mix=mus*.42*duck+fx*.5*(.4+.6*duck)+vo
mix=np.tanh(mix*1.05); mix[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR))
sos=mix/np.abs(mix).max()*.84
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar","48000","-ac","1","-i","-","-af","loudnorm=I=-16:TP=-1.5:LRA=11","-ar","48000","-ac","2","hf3/assets/mixe3.wav"],input=sos.astype("f4").tobytes(),check=True)
