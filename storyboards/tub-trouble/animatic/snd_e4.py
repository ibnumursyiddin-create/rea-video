"""Temp soundtrack: synthesised music and effects, plus the voice takes. 3 minutes, 48 kHz."""
import numpy as np, subprocess, sys, soundfile as sf
from plan_e4 import *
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
lull=[76,0,0,0,72,0,0,0,74,0,0,0,67,0,0,0]
section(at('yawn'),at('hide'),76,["F","C"],lull,uke=.13,sh=0,bs=.14,ma=.17)
section(at('hide'),at('idea'),128,["C","F","G","C"],skip,ma=.18)
section(at('idea'),at('ready'),100,["Am","E"],[69,0,68,0,69,0,72,0,71,0,68,0,64,0,0,0],uke=0,sh=0,bs=.26,ma=.2)
section(at('ready'),at('cheer'),128,["F","G","C","Am"],skip,ma=.18)
section(at('cheer'),at('wake'),144,["C","G"],th,ma=.2)
section(at('rollp'),at('tired'),152,["Am","F","C","G"],th,ma=.2)
section(at('tired'),at('quiet'),84,["Am","F","C","G"],soft,sh=0,bs=.14,uke=.15)
section(at('quiet'),at('blanket'),92,["F","C"],[72,0,0,0,0,0,76,0,0,0,0,0,74,0,0,0],uke=.09,sh=.02,bs=.12,ma=.14)
section(at('blanket'),at('fresh'),70,["F","C","G","C"],lull,uke=.12,sh=0,bs=.12,ma=.16)
section(at('fresh'),at('bye'),124,["C","F","G","C"],skip,ma=.18)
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
def yawnv(g=.3): t=T(1.15); f=330+170*np.sin(np.pi*t/1.15)-120*t; x=sum(np.sin(6.2832*np.cumsum(f*k)/SR)/k**1.6 for k in (1,2,3,4)); return filt(x,1400,"lowpass")*np.sin(np.pi*t/1.15)**1.3*g
def snore(g=.2): # in, then a little whistle out
    t=T(.95); a=filt(r.normal(size=len(t)),420,"lowpass")*(.5+.5*np.sin(6.2832*24*t))*np.sin(np.pi*t/.95)**1.5*3; b=sweep(760,520,.7)*.22; return np.concatenate([a,np.zeros(int(.15*SR)),b])*g
def snores(n,x,y,g=.2):
    while x<y: add(fx,at(n,x),snore(g)); x+=3.3
add(fx,at('yawn',.6),yawnv()); snores('yawn',4.3,5.,.2)
add(fx,at('hide',.15),pop(700),.25); add(fx,at('hide',3.5),pop(900),.2); add(fx,at('hide',3.7),pop(1100),.2)
q=SAY['count'][0]
for k in range(3): add(fx,at('count',q[1]+(q[2]-q[1])*(.50+.17*k)),mar(84+4*k,.5),.3)
steps('runh',.05,14,.31)
add(fx,at('tub',.35),sweep(900,300,.5),.2); add(fx,at('tub',.88),filt(filt(r.normal(size=int(.6*SR)),500,"highpass"),5000,"lowpass")*np.exp(-T(.6)*7),.8); pops('tub',1.1,4.4,12,.12)
add(fx,at('ballh',.05),whoosh(1.1,500,5000),.35); add(fx,at('ballh',1.2),bonk(),.2); add(fx,at('ballh',SAY['ballh'][0][2]+.1),pop(520),.25)
add(fx,at('tree',.1),whoosh(1.4,900,6000),.25); twinkle(at('tree',.5)); add(fx,at('tree',1.6),whoosh(.5,2500,8000),.35); twinkle(at('tree',3.),3)
steps('idea',.05,5,.24); snores('idea',.9,.95,.13); snores('idea',4.2,4.25,.1); snores('squeeze',.2,.3,.16)
for k in range(3): add(fx,at('squeeze',1.65+k*1.14),boing(230,.3),.16)
add(fx,at('stir',.35),boing(180,.4),.25); snores('stir',3.4,3.5,.18)
add(fx,at('ready',.1),whoosh(.9,900,6000),.25); twinkle(at('ready',.3),4)
for n,x,f in (('find1',.95,620),('find2',1.0,700),('find3',.5,800)): add(fx,at(n,x-.1),pop(f),.35); twinkle(at(n,SAY[n][0][2]+.15),4)
pops('find1',3.4,4.6,6,.1); add(fx,at('cheer',.9),sweep(500,1200,.35),.2); [add(fx,at('cheer',1.0+k*.45),bonk(),.22) for k in range(5)]
add(fx,at('wake',.2),boing(420,.6),.45); add(fx,at('wake',.25),sweep(400,1300,.3),.25); add(fx,at('wake',.85),bonk(),.5)
t=T(LEN['rollp']-.2); add(fx,at('rollp',.1),filt(r.normal(size=len(t)),380,"lowpass")*(.55+.45*np.sin(6.2832*1.43*t))*np.minimum(1,t*3)*np.minimum(1,(t[-1]-t)*3),.95); steps('rollp',.1,16,.29); add(fx,at('rollp',.2),whoosh(1.2,500,5000),.25)
h=SAY['bubble'][0][2]; add(fx,at('bubble',h-.2),sweep(300,900,.45),.25); add(fx,at('bubble',h-.5),rumble(.7,.9),.6); add(fx,at('bubble',h+.3),boing(260,.7),.4); twinkle(at('bubble',h+.7)); pops('bubble',h+.6,5.2,8,.1)
add(fx,at('tired',.1),yawnv(.24)); add(fx,at('sorry',.3),sweep(560,340,.7),.12)
add(fx,at('quiet',.3),filt(filt(r.normal(size=int(.9*SR)),3500,"highpass"),9000,"lowpass")*np.sin(np.pi*T(.9)/.9)**.8,.35)
for k in range(8): add(fx,at('tiptoe',.3+k*.59),mar((60,64,67,72)[k%4]+12,.25),.2)
snores('tiptoe',.6,4.,.14); add(fx,at('blanket',.5),whoosh(1.1,400,3000),.35); snores('blanket',3.9,4.,.12)
add(fx,at('dim',.8),sweep(900,380,2.2),.07); twinkle(at('dim',.2),4); snores('dim',3.2,3.3,.12)
t=T(LEN['dim']+LEN['sleepy']-1.2)
for f,a,g in ((4300,2.6,.035),(3900,3.7,.025)): add(fx,at('dim',1.2),np.sin(6.2832*f*t)*(np.sin(6.2832*a*t)>.3)*(np.sin(6.2832*38*t)>0)*np.minimum(1,t)*np.minimum(1,(t[-1]-t)*2),g) # crickets
add(fx,at('sleepy',.55),yawnv(.26)); snores('sleepy',4.3,4.4,.14)
add(fx,at('fresh',.1),mar(91,.8),.35); add(fx,at('fresh',.3),mar(96,.8),.3); [add(fx,at('fresh',.95+k*.63),boing(330,.3),.16) for k in range(6)]; twinkle(at('fresh',3.6))
twinkle(at('lesson',.2),4); pops('bye',.4,5.5,10,.1); add(fx,TOTAL-END+.1,whoosh(.4),.25)
# voices
def put(k,b,g=1.):
    x,q=sf.read(f'{'vb1' if k[0]=='n' or k[:2]=='h1' else 'vb4'}/{k}.wav'); x=resample(x,int(len(x)*SR/q)); e=np.minimum(1,np.minimum(np.arange(len(x)),np.arange(len(x))[::-1])/400); x=x*e; add(vo,b,x/np.sqrt(np.mean(x[np.abs(x)>.05]**2))*.16,g)
for i in range(6): put(f'n{i+1}',CUT[i]+.35)
for n,q in SAY.items():
    for l,a,b in q:
        if l in('h1','h2'): [put(f'{l}_{w}',at(n,a+j*.02),.55) for j,w in enumerate(('Munchkin','Giggleblossom','Chillybean','Splashyfin','Pebblepuff','Sparklebug'))]
        else: put(l,at(n,a),{'c4':1.25,'c6':1.2,'a2':1.1}.get(l,1.))
env=filt(np.abs(vo),4,"lowpass"); duck=1-.62*np.clip(env*9,0,1)
mus/=np.abs(mus).max(); fx=np.tanh(fx*1.1); mix=mus*.42*duck+fx*.5*(.4+.6*duck)+vo
mix=np.tanh(mix*1.05); mix[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR))
sos=mix/np.abs(mix).max()*.84
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar","48000","-ac","1","-i","-","-af","loudnorm=I=-16:TP=-1.5:LRA=11","-ar","48000","-ac","2","hf4/assets/mixe4.wav"],input=sos.astype("f4").tobytes(),check=True)
