# post_s.py N : storyboard pictures of an episode, from the joined film with the warm finish, without text
import sys; from smooth_s import *; import importlib; e=int(sys.argv[1]); p=importlib.import_module(f'plan_s{e}'); P='/home/user/rea-video/storyboards/tub-trouble/panels/'
T={1:dict(berry=3.6,sticky=2,trot=5,warm=2,rule=2,drop=2.6,idea=2,pour=3.2,bath=3.5,swell=5,snow=2.4,peak=5,lost=4.2,slide=4,ride=3,roll=5.2,bonk=2.6,sorry=6,clean=3,again=5.5,enough=2.4,bye=2.4),
2:dict(must=3,ouch=3,hurt=3.5,water=3.4,play=2.5,gone=1.6,eat=3.3,lesson=3),3:dict(spot=4,pull=3.5,long=4,tickle=3,around=5,web=3,wind=4,gather=4,knit=4,ask=6),
4:dict(yawn=1.4,count=4.2,tub=3,ballh=3,tree=2.2,idea=3.5,cheer=2.2,wake=1.,bubble=5.6,quiet=1.1,blanket=3.5,dim=4,sleepy=3)}[e]
seg=[('a1',0),('a2',960),('a3',1920),('b',2880),('c',5760)] if e==1 else [('a',0),('b',2880),('c',5760)]; d='mst' if e==1 else f'mst{e}'
for k,n in enumerate(p.S,1):
    f=int(round((p.S[n]+min(T.get(n,2.4),p.LEN[n]-.3))*48)); s,o=[q for q in seg if q[1]<=f][-1]; c=cv2.VideoCapture(f'{d}/{s}.mp4'); c.set(1,f-o); ok,m=c.read(); assert ok,(n,f)
    cv2.imwrite(f'{P}e{e}_{k:02d}.jpg',finish(m,'2').clip(0,255).astype('u1'),[1,84])
print(e,k)
