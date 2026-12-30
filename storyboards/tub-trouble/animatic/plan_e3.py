"""Episode 3: one plan for picture, voice, effects and subtitles. Times inside a shot are seconds from its start."""
import soundfile as sf
from script_e3 import L
V=lambda q:f"{'vo3' if q[0]=='n' else 'vb1' if q[:2]=='h1' else 'vb3'}/{q}.wav"
dur=lambda k:max(sf.info(V(q)).duration for q in ([k] if k not in('h1','h2') else [f'{k}_{w}' for w in('Munchkin','Chillybean','Giggleblossom','Pebblepuff')]))
SHOTS=[('proud',5.0,[('a1',1.2)]),('praise',4.8,[('a2',.9)]),('spot',5.0,[('a3',2.0)]),('rule',5.0,[('a4',1.0)]),('tempt',4.8,[('b1',1.3)]),('pull',4.6,[]),('long',5.0,[('b2',1.3)]),('runy',5.4,[('b3',1.1)]),
 ('tickle',5.4,[('b4',1.8)]),('around',6.0,[]),('stuck',4.6,[('c1',.9)]),('who',4.6,[('c2',.9)]),('follow',4.8,[('c3',1.0)]),('web',6.2,[('c4',2.4)]),('bare',4.8,[('d1',1.2)]),('cold',4.2,[('d2',1.2)]),
 ('oh',5.2,[('d3',1.5)]),('sorry',8.2,[('e1',.9),('e2',4.9)]),('gather',5.0,[('e3',1.0)]),('wind',5.4,[]),('light',4.8,[('f1',1.0)]),('big',5.0,[('f2',1.3)]),('knit',6.4,[('f3',.9)]),('warm',5.4,[('g1',1.0)]),
 ('ask',8.4,[('g2',.9),('g3',4.2)]),('bye',6.4,[('h1',1.4)])]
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
