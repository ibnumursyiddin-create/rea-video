"""Temp soundtrack: synthesised music and effects, plus the voice takes. 3 minutes, 48 kHz."""
import numpy as np, subprocess, sys, soundfile as sf
from plan_e2 import *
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
section(at('baked'),at('sniff'),104,["F","G","C","C"],soft,uke=.15,bs=.18)
section(at('sniff'),at('found'),96,["C","F"],[76,0,0,0,79,0,0,0,84,0,0,0,81,0,0,0],uke=0,sh=0,bs=.12)
section(at('found'),at('must'),120,["C","F","G","C"],skip,ma=.2)
section(at('must'),at('check'),100,["Am","F","Dm","G"],[72,0,0,0,71,0,0,0,69,0,0,0,67,0,69,0],uke=0,sh=.03,bs=.28,ma=.2)
section(at('check'),at('bit'),124,["C","Am","F","G"],walk)
section(at('bit'),at('ouch'),96,["Am","E"],[69,0,68,0,69,0,72,0,71,0,68,0,64,0,0,0],uke=0,sh=0,bs=.3,ma=.22)
section(at('hurt'),at('water'),84,["Am","F"],soft,sh=0,bs=.14,uke=.15)
section(at('water'),at('sorry'),100,["F","G"],soft,uke=.15,bs=.18)
section(at('sorry'),at('roll'),88,["Am","F","C","G"],soft,sh=0,bs=.15,uke=.17)
section(at('roll'),at('gone'),144,["C","F","G","C"],th,ma=.2)
section(at('gone'),at('ready'),96,["F","G"],[84,0,0,0,88,0,0,0,86,0,0,0,91,0,0,0],uke=.1,sh=0,bs=.12)
section(at('ready'),at('eat'),124,["C","G"],walk)
section(at('eat'),TOTAL-2.3,132,["C","F","G","C"],th,ma=.24)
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
for n,g in (('baked',.05),('told',.05),('smell',.06),('check',.05),('reach',.08)): add(fx,at(n,.2),sizz(LEN[n]-.4),g)
twinkle(at('baked',.15)); add(fx,at('fly',SAY['fly'][0][2]+.1),whoosh(.9,600,5000),.45); add(fx,at('fly',SAY['fly'][0][2]+.15),sweep(500,1300,.5),.15)
add(fx,at('sniff',.35),whoosh(.35,1500,5000),.3); add(fx,at('sniff',.8),whoosh(.45,1500,5000),.35); twinkle(at('sniff',1.2),4)
steps('found',.2,6); add(fx,at('found',1.95),pop(700),.16); add(fx,at('smell',.7),whoosh(.6,1500,5000),.3); twinkle(at('smell',2.0)); add(fx,at('want',.5),squeak(),.16)
add(fx,at('must',.95),pop(520),.35); add(fx,at('must',.75),pop(760),.2)
add(fx,at('ask',.1),whoosh(.7,900,6000),.25); twinkle(at('ask',.4),4)
for k in range(9): add(fx,at('count',.2+k*.5),tick((1500,1150)[k%2]),.35)
for k in range(12): add(fx,at('ask',.3+k*.5),tick((1500,1150)[k%2]),.18)
steps('check',.1,3,.2); pops('check',3.4,6,8,.1)
add(fx,at('bit',.5),sweep(500,820,.2),.18); add(fx,at('reach',.3),sweep(300,900,LEN['reach']-.8),.12)
for k in range(6): add(fx,at('reach',.5+k*.6),tick(700+90*k),.3)
add(fx,at('ouch',.25),bonk(),.6); add(fx,at('ouch',.25),sweep(700,1700,.3),.35); add(fx,at('ouch',.3),sizz(1.1),.3)
add(fx,at('hurt',.4),sweep(620,360,.6),.14); steps('okay',.1,4,.22)
g=SAY['water'][0][2]-.2; t=T(LEN['water']-g-.6); q=filt(filt(r.normal(size=len(t)),700,"highpass"),4200,"lowpass")*np.minimum(1,t*6)*np.minimum(1,(t[-1]-t)*4); add(fx,at('water',g),q,.35); pops('water',g,LEN['water']-.7,16,.14,700,1500); twinkle(at('water',LEN['water']-.7),4)
t=T(LEN['roll']-.3); add(fx,at('roll',.1),filt(r.normal(size=len(t)),380,"lowpass")*(.55+.45*np.sin(6.2832*2.2*t))*np.minimum(1,t*3)*np.minimum(1,(t[-1]-t)*3),.9); add(fx,at('roll',.2),whoosh(1.2,500,5000),.3); add(fx,at('roll',3.),whoosh(1.4,500,5000),.25)
pops('play',.2,4.6,34,.13); add(fx,at('play',1.2),sweep(400,900,.5),.15); twinkle(at('play',2.6))
add(fx,at('gone',.4),whoosh(1.4,700,5000),.25); twinkle(at('gone',1.7)); add(fx,at('ready',.3),mar(91,.8),.35); add(fx,at('ready',.5),mar(96,.8),.3)
for k in range(5): add(fx,at('eat',.4+k*.42),filt(r.normal(size=2400),2500,"lowpass")*np.exp(-T(.05)*50),.3)
twinkle(at('lesson',.2)); pops('bye',.4,5.5,10,.1); add(fx,TOTAL-END+.1,whoosh(.4),.25)
# voices
def put(k,b,g=1.):
    x,q=sf.read(f'{'vb1' if k[0]=='n' or k[:2]=='h1' else 'vb2'}/{k}.wav'); x=resample(x,int(len(x)*SR/q)); e=np.minimum(1,np.minimum(np.arange(len(x)),np.arange(len(x))[::-1])/400); x=x*e; add(vo,b,x/np.sqrt(np.mean(x[np.abs(x)>.05]**2))*.16,g)
for i in range(6): put(f'n{i+1}',CUT[i]+.35)
for n,q in SAY.items():
    for l,a,b in q:
        if l in('h1','h2'): [put(f'{l}_{w}',at(n,a+j*.02),.55) for j,w in enumerate(('Munchkin','Giggleblossom','Chillybean','Splashyfin','Pebblepuff','Sparklebug'))]
        else: put(l,at(n,a),1.3 if l=='b2' else 1.1 if l=='e1' else 1.)
env=filt(np.abs(vo),4,"lowpass"); duck=1-.62*np.clip(env*9,0,1)
mus/=np.abs(mus).max(); fx=np.tanh(fx*1.1); mix=mus*.42*duck+fx*.5*(.4+.6*duck)+vo
mix=np.tanh(mix*1.05); mix[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR))
sos=mix/np.abs(mix).max()*.84
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar","48000","-ac","1","-i","-","-af","loudnorm=I=-16:TP=-1.5:LRA=11","-ar","48000","-ac","2","hf/assets/mixe2.wav"],input=sos.astype("f4").tobytes(),check=True)
