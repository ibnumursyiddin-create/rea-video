"""Episode 4: one plan for picture, voice, effects and subtitles. Times inside a shot are seconds from its start."""
import soundfile as sf
from script_e4 import L
V=lambda q:f"{'vo3' if q[0]=='n' else 'vb1' if q[:2]=='h1' else 'vb4'}/{q}.wav"
dur=lambda k:max(sf.info(V(q)).duration for q in ([k] if k not in('h1','h2') else [f'{k}_{w}' for w in('Munchkin','Chillybean','Giggleblossom','Pebblepuff')]))
SHOTS=[('yawn',5.4,[('a1',1.9)]),('hide',5.0,[('a2',1.2)]),('count',5.0,[('a3',.8)]),('runh',4.8,[('b1',1.0)]),('tub',4.8,[('b2',1.6)]),('ballh',4.8,[('b3',1.5)]),('tree',4.4,[]),('idea',4.8,[('b4',1.2)]),
 ('squeeze',4.8,[('c1',1.6)]),('stir',5.0,[('c2',1.1)]),('ready',4.6,[('c3',.9)]),('find1',4.8,[('c4',1.3)]),('find2',4.8,[('c5',1.6)]),('find3',5.0,[('c6',1.6)]),('cheer',4.8,[('d1',1.0)]),('wake',4.6,[('d2',1.0)]),
 ('rollp',5.0,[]),('bubble',5.4,[('d3',.7)]),('tired',4.8,[('e1',1.2)]),('sorry',5.8,[('e2',1.1)]),('quiet',5.0,[('e3',1.5)]),('tiptoe',5.0,[]),('blanket',5.0,[('f1',1.8)]),('dim',5.0,[('f2',.9)]),('sleepy',5.4,[('f3',1.9)]),
 ('fresh',5.0,[('g1',1.1)]),('lesson',5.4,[('g2',.9)]),('bye',6.4,[('h1',1.4)])]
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
