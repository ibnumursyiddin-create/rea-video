"""One plan for picture, voice, effects and subtitles. Times inside a shot are seconds from its start."""
import soundfile as sf
from script3 import L
dur=lambda k:max(sf.info(f'vo3/{q}.wav').duration for q in ([k] if k!='h1' else [f'h1_{w}' for w in('Munchkin','Chillybean','Giggleblossom','Pebblepuff')]))
# shot, shortest length, [(line, start)]; a line start of None follows the one before
SHOTS=[('berry',6.2,[('a1',1.0)]),('sticky',4.6,[('a2',.7)]),('trot',6.4,[('a3',2.75)]),('warm',5.6,[('b1',.9)]),('rule',5.8,[('b2',1.1)]),('mind',4.6,[('b3',.7)]),
 ('drop',8.6,[('c1',.8),('c2',5.0)]),('idea',5.6,[('c3',.9)]),('pour',5.0,[]),('bath',7.4,[('d1',1.6)]),('swell',6.4,[('d2',1.9)]),
 ('snow',5.8,[('d3',1.3)]),('peak',7.6,[('d4',2.0)]),('lost',7.0,[('d5',1.2)]),('slide',6.6,[('e1',1.6)]),('ride',6.4,[('e2',1.4)]),('warn',4.8,[('e3',.8)]),('roll',5.6,[('e4',1.6)]),
 ('bonk',4.8,[]),('sorry',9.8,[('f1',.8),('f2',5.2)]),('clean',8.0,[('g1',.9)]),('again',7.4,[('g2',.8)]),('enough',6.6,[('g3',1.3)]),('bye',6.6,[('h1',1.2)])]
TOTAL=180; TITLE=3; CARD=3; END=4
INTRO=[round((max(3.2,.4+dur(f'n{i}')+.6))*24)/24 for i in range(1,7)]
CUT=[0]
for x in INTRO: CUT.append(CUT[-1]+x)
O=CUT[-1]+TITLE+CARD; room=TOTAL-END-O
need=[max(m,(q[-1][1]+dur(q[-1][0])+.7) if q else 0) for _,m,q in SHOTS]
k=(room-sum(need))/len(need)   # spare time is shared out evenly
fr=[round((x+k)*24) for x in need]; fr[-1]+=round(room*24)-sum(fr)
D=[f/24 for f in fr]; ST=[0]
for x in D: ST.append(round((ST[-1]+x)*24)/24)
S={n:O+ST[i] for i,(n,_,_) in enumerate(SHOTS)}; LEN={n:D[i] for i,(n,_,_) in enumerate(SHOTS)}
SAY={n:[(l,a,a+dur(l)) for l,a in q] for n,_,q in SHOTS}
if __name__=='__main__':
    print('intro',CUT,'story from',O,'spare per shot',round(k,2))
    for n in S: print(f'{S[n]:7.2f} {LEN[n]:5.2f} {n}',[(l,round(a,1),round(b,1)) for l,a,b in SAY[n]])
