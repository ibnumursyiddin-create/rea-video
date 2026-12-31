"""Calm soundtrack for the gentle cut: music box, warm pad, soft effects and voice 2. No drums, nothing sudden."""
import numpy as np,soundfile as sf,subprocess
from plan_s1 import *; from scipy.signal import butter,sosfilt,sosfiltfilt,resample
SR=48000; N=SR*TOTAL; mus=np.zeros(N+SR*8); fx=np.zeros(N+SR*8); vo=np.zeros(N+SR*8); r=np.random.default_rng(7); at=lambda n,x=0:S[n]+x
hz=lambda m:440*2**((m-69)/12); T=lambda d:np.arange(int(d*SR))/SR
def add(b,t,x,g=1.): i=int(t*SR); b[i:i+len(x)]+=x*g if i>=0 else 0
def filt(x,f,k): return sosfilt(butter(2,f,k,fs=SR,output='sos'),x)
def box(m,d=2.4): t=T(d); f=hz(m); return (np.sin(6.2832*f*t)+.16*np.sin(6.2832*3*f*t)*np.exp(-t*7))*np.exp(-t*2.5)*np.minimum(1,t*110)
def pad(c,d): t=T(d+1.4); e=np.minimum(1,t/1.1)*np.minimum(1,(d+1.4-t)/1.4); return sum(np.sin(6.2832*hz(m)*t+i)+.22*np.sin(12.566*hz(m)*t+2*i)+.5*np.sin(6.2832*hz(m)*1.003*t) for i,m in enumerate(c))*e
CH=dict(C=(48,60,64,67),Am=(45,57,60,64),F=(41,57,60,65),G=(43,55,59,62),Dm=(50,57,62,65),Em=(52,55,59,64))
def music(t0,t1,bpm,ch,mel,g=1.):
    b=60/bpm; k=0
    while t0+k*b/2<t1-.05:
        t=t0+k*b/2; c=CH[ch[(k//8)%len(ch)]]
        if k%8==0: add(mus,t,pad(c,min(4*b,t1-t)),.040*g)
        m=mel[k%len(mel)]
        if m: add(mus,t,box(m),.17*g)
        if k%2==0: add(mus,t,box(c[1+(k//2)%3]+12,1.6),.05*g)
        k+=1
A_=[76,0,79,0,72,0,74,0, 76,0,72,0,69,0,0,0, 77,0,76,0,72,0,69,0, 74,0,71,0,67,0,0,0]
B_=[72,0,0,74,76,0,0,0, 72,0,0,71,69,0,0,0, 69,0,0,72,77,0,0,0, 74,0,0,72,71,0,0,0]
Q_=[69,0,0,0,72,0,0,0, 65,0,0,0,69,0,0,0, 67,0,0,0,72,0,0,0, 67,0,0,0,62,0,0,0]
W_=[79,0,76,0,72,0,76,0, 77,0,74,0,69,0,74,0, 76,0,72,0,67,0,72,0, 74,0,71,0,67,0,71,0]
music(0,at('berry'),80,['C','Am','F','G'],A_); music(at('berry'),at('drop'),74,['C','Am','F','G'],B_); music(at('drop'),at('bath'),70,['F','C','Dm','G'],B_,.9)
music(at('bath'),at('swell'),76,['C','Am','F','G'],A_); music(at('swell'),at('lost'),72,['F','Em','Dm','G'],W_,.9); music(at('lost'),at('slide'),64,['F','C','Dm','C'],Q_)
music(at('slide'),at('sorry'),78,['C','F','C','G'],W_); music(at('sorry'),at('clean'),62,['Am','F','C','G'],Q_); music(at('clean'),TOTAL-2.6,76,['C','Am','F','G'],A_)
for i,m in enumerate((60,64,67,72)): add(mus,TOTAL-2.5+i*.14,box(m+12,2.3),.14)
# effects: round and quiet
def drop(f=700,g=1.): t=T(.16); return np.sin(6.2832*np.cumsum(f*(1+.9*t/.16))/SR)*np.exp(-t*24)*np.minimum(1,t*300)*g
def air(d,lo=300,hi=1500): t=T(d); return filt(filt(r.normal(size=len(t)),lo,'highpass'),hi,'lowpass')*np.sin(np.pi*t/d)**2
def spark(b,n=5,g=.055):
    for k in range(n): add(fx,b+k*.13,box((84,88,91,96,100)[k%5],1.2),g)
def pops(n,x,y,c,g=.05):
    for _ in range(c): add(fx,at(n,r.uniform(x,min(y,LEN[n]-.2))),drop(r.uniform(420,900)),g)
def pat(n,x,c,dt): 
    for k in range(c): t=T(.12); add(fx,at(n,x+k*dt),filt(r.normal(size=len(t)),500,'lowpass')*np.exp(-t*34),.30)
for c in CUT[:6]: spark(c+.3,3)
spark(CUT[-1]+.2,5,.07); spark(CUT[-1]+TITLE+.2,3)
pat('trot',.2,6,.40); pops('warm',.4,5,7);
f=SAY['drop'][0][2]-.35; add(fx,at('drop',f+.42),drop(1100),.22)
for k in range(3): add(fx,at('pour',1.5+k*.7),drop(330-k*25),.18)
pops('pour',2.6,4.8,7); pops('bath',.8,7,12); pops('swell',1.8,6,12); pops('peak',1.2,7,9); add(fx,at('peak',.9),air(2.0),.18); spark(at('lost',2.0),5); add(fx,at('lost',1.8),air(1.4),.14)
add(fx,at('slide',.6),air(5.,200,900),.22); add(fx,at('ride',.2),air(5.4,200,1000),.20);
g=SAY['roll'][0][2]-.1; t=T(max(.8,LEN['roll']-g)); add(fx,at('roll',g),filt(r.normal(size=len(t)),220,'lowpass')*np.minimum(1,t*1.5)*np.minimum(1,(t[-1]-t)*3),.55)
t=T(.5); add(fx,at('bonk',2.0),np.sin(6.2832*(105-30*t)*t)*np.exp(-t*9)*np.minimum(1,t*150),.30); pops('bonk',2.2,4.2,7); spark(at('sorry',LEN['sorry']-1.6),4); pops('clean',1.6,7,16); spark(at('clean',6),5)
f=SAY['again'][0][2]+.1; add(fx,at('again',f+.42),drop(1100),.22); pops('again',f+.9,f+2.6,6); spark(at('again',f+1.8),5); pops('enough',.4,6,8); pops('bye',.4,6,7)
def put(k,b,g=1.):
    x,q=sf.read(f'vs1/{k}.wav'); x=resample(x,int(len(x)*SR/q)); add(vo,b,x/np.sqrt(np.mean(x[np.abs(x)>.04]**2))*.13,g)
for i in range(6): put(f'n{i+1}',CUT[i]+.35)
for n,q in SAY.items():
    for l,a,b in q:
        if l=='h1': [put(f'h1_{w}',at(n,a+j*.03),.50) for j,w in enumerate(('Munchkin','Giggleblossom','Chillybean','Splashyfin','Pebblepuff','Sparklebug'))]
        else: put(l,at(n,a))
mus,fx,vo=mus[:N],fx[:N],vo[:N]; env=sosfiltfilt(butter(1,1.2,'lowpass',fs=SR,output='sos'),np.abs(vo)); duck=1-.45*np.clip(env*16,0,1)   # the music bows slowly
mix=mus*.52*duck+fx*.55*duck+vo; mix[:SR]*=np.linspace(0,1,SR)**.7; mix[-int(1.6*SR):]*=np.linspace(1,0,int(1.6*SR)); mix=mix/np.abs(mix).max()*.8
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i','-','-af','loudnorm=I=-19:TP=-3:LRA=9','-ar','48000','-ac','2','hfs/assets/mixs1.wav'],input=mix.astype('f4').tobytes(),check=True)
