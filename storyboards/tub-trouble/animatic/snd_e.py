"""Calm soundtrack for the gentle cut: music box, warm pad, soft effects and voice 2. No drums, nothing sudden."""
import numpy as np,soundfile as sf,subprocess
import sys,importlib; EP=sys.argv[1]; globals().update({k:v for k,v in vars(importlib.import_module('plan_s'+EP)).items() if k[0]!='_'}); from scipy.signal import butter,sosfilt,sosfiltfilt,resample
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
HAP,SOF,WAL,SAD=(['C','Am','F','G'],A_),(['F','C','Dm','G'],B_),(['C','F','C','G'],W_),(['Am','F','C','G'],Q_)
PL={'2':[(None,80,HAP),('baked',74,SOF),('sniff',78,WAL),('must',68,SOF),('ouch',62,SAD),('roll',78,WAL),('gone',72,SOF),('eat',78,HAP)],
'3':[(None,80,HAP),('proud',74,SOF),('tempt',70,WAL),('runy',78,HAP),('stuck',72,WAL),('bare',60,SAD),('gather',72,SOF),('wind',78,WAL),('knit',70,SOF),('warm',76,HAP)],
'4':[(None,80,HAP),('yawn',60,SOF),('hide',78,WAL),('idea',68,SOF),('find1',76,HAP),('wake',70,WAL),('sorry',62,SAD),('tiptoe',60,SOF),('fresh',78,HAP)]}[EP]
for (a,b,(c,d)),z in zip(PL,PL[1:]+[(0,)]): music(at(a) if a else 0,at(z[0]) if z[0] else TOTAL-2.6,b,c,d)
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
def sayt(n,k=0,e=2): return SAY[n][k][e]
def snore(n,x,g=.10): t=T(1.5); add(fx,at(n,x),filt(r.normal(size=len(t)),360,'lowpass')*(.6+.4*np.sin(6.2832*18*t))*np.sin(np.pi*t/1.5)**2*2.2,g)
def yawnv(n,x): t=T(1.6); f=300+110*np.sin(np.pi*t/1.6)-70*t; add(fx,at(n,x),filt(sum(np.sin(6.2832*np.cumsum(f*k)/SR)/k**2 for k in(1,2,3)),900,'lowpass')*np.sin(np.pi*t/1.6)**1.6,.10)
def soft(n,x,f=105,g=.26): t=T(.5); add(fx,at(n,x),np.sin(6.2832*(f-30*t)*t)*np.exp(-t*9)*np.minimum(1,t*150),g)
def rum(n,a,b): t=T(b-a); add(fx,at(n,a),filt(r.normal(size=len(t)),220,'lowpass')*np.minimum(1,t*1.5)*np.minimum(1,(t[-1]-t)*2),.42)
if EP=='2':
    spark(at('baked',.4),4); add(fx,at('fly',sayt('fly')),air(1.4),.14); spark(at('sniff',.6),3); pat('found',.2,6,.42); soft('must',.9,300,.06); spark(at('ask',.2),3); add(fx,at('ouch',.1),air(.9,400,1200),.12)
    t=T(2.2); add(fx,at('water',sayt('water')),filt(filt(r.normal(size=len(t)),500,'highpass'),2600,'lowpass')*np.sin(np.pi*t/2.2)**.8,.16); pops('water',sayt('water'),LEN['water']-.5,8); rum('roll',.1,LEN['roll']-.1); pops('play',.3,LEN['play']-.3,14); pat('play',.3,9,.42); spark(at('gone',1.2),5); pops('eat',.6,3,5); spark(at('eat',sayt('eat')),5); spark(at('lesson',sayt('lesson')),4); spark(at('bye',.5),4)
if EP=='3':
    spark(at('proud',.3),4); pat('spot',.2,5,.40); spark(at('tempt',.3),3); add(fx,at('pull',1.3),air(2.4,300,900),.12); [soft('pull',1.5+k*.8,240,.07) for k in range(3)]; pops('long',.4,3.5,6,.03); pat('runy',.1,11,.40); add(fx,at('tickle',.2),air(4.,300,900),.10); pat('around',.1,13,.36)
    [soft('stuck',.4+k*.5,200,.07) for k in range(3)]; spark(at('follow',.2),4); add(fx,at('bare',.2),air(1.4),.13); add(fx,at('cold',.2),air(3.6,250,900),.20); spark(at('sorry',sayt('sorry',1)),3); rum('wind',.1,LEN['wind']-.1); pat('wind',.2,9,.42); spark(at('big',.4),4); [soft('knit',.7+k*.45,420,.04) for k in range(9)]; spark(at('knit',4.),5); spark(at('warm',.5),5); spark(at('ask',sayt('ask',1)),4); spark(at('bye',.5),4)
if EP=='4':
    yawnv('yawn',.5); snore('yawn',sayt('yawn')+.3); spark(at('hide',.2),3); [add(fx,at('count',sayt('count',0,1)+(sayt('count')-sayt('count',0,1))*(.5+.17*k)),box(79+4*k,1.2),.10) for k in range(3)]; pat('runh',.1,10,.40)
    t=T(1.); add(fx,at('tub',.95),filt(filt(r.normal(size=len(t)),400,'highpass'),2200,'lowpass')*np.exp(-t*5)*np.minimum(1,t*30),.20); pops('tub',1.2,4,9); add(fx,at('ballh',.1),air(2.),.13); add(fx,at('tree',.2),air(2.2,500,2200),.10); spark(at('tree',.8),5); pat('idea',.1,5,.40); snore('idea',2.8); snore('squeeze',.4); soft('squeeze',1.8,190,.10)
    [spark(at(n,.9),4) for n in('find1','find2','find3')]; soft('wake',1.1,120,.16); rum('rollp',.1,LEN['rollp']-.1); pat('rollp',.2,9,.40); add(fx,at('bubble',sayt('bubble')-.4),air(1.6,300,1200),.12); spark(at('bubble',sayt('bubble')+1.),4); [soft('tiptoe',.45+k*.87,230,.05) for k in range(5)]; snore('tiptoe',2.); add(fx,at('blanket',.5),air(1.4,250,900),.12); snore('blanket',2.6)
    [spark(at('dim',.8+k*.9),2,.03) for k in range(3)]; snore('dim',3.2); yawnv('sleepy',.5); snore('sleepy',3.6); spark(at('fresh',.4),5); spark(at('lesson',sayt('lesson')),4); spark(at('bye',.5),4)
def put(k,b,g=1.):
    x,q=sf.read(f"vs{1 if k[0]=='n' or k[:2]=='h1' else EP}/{k}.wav"); x=resample(x,int(len(x)*SR/q)); add(vo,b,x/np.sqrt(np.mean(x[np.abs(x)>.04]**2))*.13,g)
for i in range(6): put(f'n{i+1}',CUT[i]+.35)
for n,q in SAY.items():
    for l,a,b in q:
        if l in('h1','h2'): [put(f'{l}_{w}',at(n,a+j*.03),.50) for j,w in enumerate(('Munchkin','Giggleblossom','Chillybean','Splashyfin','Pebblepuff','Sparklebug'))]
        else: put(l,at(n,a))
mus,fx,vo=mus[:N],fx[:N],vo[:N]; env=sosfiltfilt(butter(1,1.2,'lowpass',fs=SR,output='sos'),np.abs(vo)); duck=1-.45*np.clip(env*16,0,1)   # the music bows slowly
mix=mus*.52*duck+fx*.55*duck+vo; mix[:SR]*=np.linspace(0,1,SR)**.7; mix[-int(1.6*SR):]*=np.linspace(1,0,int(1.6*SR)); mix=mix/np.abs(mix).max()*.8
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i','-','-af','loudnorm=I=-19:TP=-3:LRA=9','-ar','48000','-ac','2',f'hfs{EP}/assets/mix.wav'],input=mix.astype('f4').tobytes(),check=True)
