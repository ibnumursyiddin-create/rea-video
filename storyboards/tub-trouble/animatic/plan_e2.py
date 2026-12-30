"""Episode 2: one plan for picture, voice, effects and subtitles. Times inside a shot are seconds from its start."""
import soundfile as sf
from script_e2 import L
V=lambda q:f"{'vo3' if q[0]=='n' else 'vb1' if q[:2]=='h1' else 'vb2'}/{q}.wav"
dur=lambda k:max(sf.info(V(q)).duration for q in ([k] if k not in('h1','h2') else [f'{k}_{w}' for w in('Munchkin','Chillybean','Giggleblossom','Pebblepuff')]))
SHOTS=[('baked',6.0,[('a1',.8)]),('told',4.6,[('a2',1.0)]),('fly',4.6,[('a3',.6)]),('sniff',5.0,[('b1',1.6)]),('found',5.2,[('b2',2.4)]),('smell',6.0,[('b3',3.7)]),('want',3.6,[('b4',.9)]),
 ('must',5.2,[('c1',1.3)]),('ask',7.2,[('c2',1.0),('c3',3.6)]),('count',4.8,[('c4',1.2)]),('check',6.6,[('d1',1.2),('d2',3.6)]),('bit',4.6,[('d3',1.2)]),('reach',4.6,[]),
 ('ouch',4.0,[('e1',.55)]),('hurt',5.4,[('e2',1.6)]),('okay',4.6,[('e3',1.4)]),('water',5.6,[('e4',.8)]),('sorry',8.4,[('f1',.9),('f2',4.2)]),('roll',5.6,[('g1',1.4)]),('play',5.0,[]),
 ('gone',5.4,[('g2',2.0)]),('ready',4.8,[('g3',1.2)]),('eat',6.0,[('h2',2.2)]),('lesson',5.6,[('h3',1.1)]),('bye',6.4,[('h1',1.2)])]
TOTAL=180; TITLE=3; CARD=3; END=4
INTRO=[round((max(3.2,.4+dur(f'n{i}')+.6))*24)/24 for i in range(1,7)]
CUT=[0]
for x in INTRO: CUT.append(CUT[-1]+x)
O=CUT[-1]+TITLE+CARD; room=TOTAL-END-O
need=[max(m,(q[-1][1]+dur(q[-1][0])+.7) if q else 0) for _,m,q in SHOTS]
k=(room-sum(need))/len(need)
fr=[round((x+k)*24) for x in need]; fr[-1]+=round(room*24)-sum(fr)
D=[f/24 for f in fr]; ST=[0]
for x in D: ST.append(round((ST[-1]+x)*24)/24)
S={n:O+ST[i] for i,(n,_,_) in enumerate(SHOTS)}; LEN={n:D[i] for i,(n,_,_) in enumerate(SHOTS)}
SAY={n:[(l,a,a+dur(l)) for l,a in q] for n,_,q in SHOTS}
if __name__=='__main__':
    print('intro',CUT,'story from',O,'spare per shot',round(k,2))
    for n in S: print(f'{S[n]:7.2f} {LEN[n]:5.2f} {n}',[(l,round(a,1),round(b,1)) for l,a,b in SAY[n]])
