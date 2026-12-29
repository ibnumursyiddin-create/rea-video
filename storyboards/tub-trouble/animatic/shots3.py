# The 3-minute cut: new shots, plus the first twelve stretched where the story needs it. Each takes (t, d, say) with say=[(line, from, to)].
from plan3 import SHOTS,D,ST as ST3,SAY,LEN
tk=lambda t,say,k=0:len(say)>k and say[k][1]<=t<=say[k][2]
def lips(t,say,k,a,b,rest=(0,4)): return pp(t,a,b,.9) if tk(t,say,k) else pp(t,*rest,.25)
def warp(t,d,old,keep=0.): # play an old shot of length `old` over d seconds
    return keep+(t-keep)*(old-keep)/(d-keep) if t>keep else t
def full(n,i,z,cx,cy): # original clip footage, sharpened
    im=cv2.imread(f'up/{n}/{int(np.clip(i,0,119)):04d}.png').astype('f4'); M=np.array([[z,0,W/2-cx*z],[0,z,H/2-cy*z]],'f4'); return C(cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE))
def berry(t,d,say): return full('Munchkin',28+t/d*91,1.03+.05*t/d,640,365)
def sticky(t,d,say):
    c=bg(1.5+.03*t,660,380,5); j=3*math.sin(t*9)*(1 if tk(t,say) else .3); c.put(fr('cubC',int(np.clip(44+t*17,44,122))),640+j,752,1.16,src=(480,610)); return c
def trot(t,d,say): return s1(t,d)
def warm(t,d,say):
    c=bg(1.22+.02*t,650,410,2); c.put(fr('cubB',pp(t,38,79,.7)),430,372,.6,src=(490,548)); c.shadow(480,650,280,24,.6); tubb(c,'tub0',480,664,.70)
    c.put(fr('splash',pp(t,6,48,1.) if tk(t,say) else pp(t,6,20,.5)),985+bob(t,8),560+bob(t,16,2.6),1.75,src=(340,300)); c.bub(t,31,16,(620,200,1240,640),55); return c
def rule(t,d,say):
    c=bg(1.22+.02*t,650,410,2); c.put(fr('cubI',pp(t,0,80,.8)),420,372,.72,src=(540,535)); c.shadow(470,650,280,24,.6); tubb(c,'tub0',470,664,.70)
    c.shadow(985,648,170,20); c.put(fr('pebble',lips(t,say,0,3,22)),985,664,1.55,src=(290,262)); c.shadow(745,684,44,9); bott(c,745,690,.36); return c
def mind(t,d,say):
    c=bg(1.55+.04*t,760,330,5); c.put(fr('giggle',pp(t,0,46,1.) if tk(t,say) else pp(t,30,46,.6)),640+bob(t,6),742,1.72+.02*t,src=(310,360)); c.bub(t,33,8,(80,120,1200,560),35); return c
def pourrig(c,t,bx,by,r): bott(c,bx,by,.86,r)
def drop(t,d,say):
    fall=say[0][2]-.35; p=ez((t-.5)/.6)*(1-ez((t-fall-.7)/.5)); c=bg(1.42+.012*t,600,395,3); sad=t>say[1][1]-.3
    c.put(fr('cubC',pp(t-say[1][1],60,118,.7)) if sad else fr('cubD',pp(t,0,26,.7)),470 if not sad else 500,452 if not sad else 470,.86 if not sad else .80,src=(500,545))
    tubb(c,'tub0',640,866,1.0); u=t-fall
    if 0<u<.42: y=350+u*u*1050; c.im=dot(c.im,662,y,11,(190,135,250))
    if u>=.42: # one little puff of foam
        g=back((u-.42)/.5); [c.put(prop('puff'),662+x*g,512+y,.17*q*g,src=(300,168),rot=k) for k,(x,y,q) in enumerate(((-34,6,.8),(30,4,.9),(0,-6,1.1)))]; c.bub(t,34,3,(600,300,730,520),45,(5,12))
    bott(c,815-15*(1-p)+150*(1-p),230+260*(1-p),.86,-2.25*p); return c
def dot(im,x,y,r,col):
    q=np.zeros((H,W),'f4'); cv2.circle(q,(int(x),int(y)),r,1,-1,cv2.LINE_AA); cv2.circle(q,(int(x),int(y-r*.9)),int(r*.6),1,-1,cv2.LINE_AA); q=cv2.GaussianBlur(q,(0,0),1)[...,None]; return im*(1-q)+q*np.array(col,'f4')
def idea(t,d,say): return s3(warp(t,d,4),4)
def pour(t,d,say): return s4(t if t<3.6 else 3.6+(t-3.6)*.4,4)
def bath(t,d,say): return s5(t,d)
def swell(t,d,say): return s6(t if t<1.5 else 1.5+(t-1.5)*2.5/(d-1.5),4)
def fall_(c,t,seed,n,box,s=(.05,.13),v=150):
    g=np.random.default_rng(seed)
    for _ in range(n):
        x,y0,q,sp,ph=g.uniform(box[0],box[2]),g.uniform(0,box[3]+80),g.uniform(*s),g.uniform(.7,1.3),g.uniform(0,6); c.put(prop('puff'),x+22*math.sin(t*1.7+ph),(y0+t*v*sp)%(box[3]+80)-40,q,src=(300,168),rot=ph+t*.6)
def snow(t,d,say):
    c=bg(1.35+.03*t,520,410,3); c.put(prop('trail'),640,640,1.0,src=(800,480)); fall_(c,t,41,16,(40,0,1240,640),(.04,.09)); c.shadow(640,662,170,20)
    c.put(fr('chilly',pp(t+.9,2,42,.95)),640,688,1.95,src=(330,308)); c.put(prop('trail'),560,772,1.15,src=(800,480)); fall_(c,t,42,12,(20,0,1260,700),(.09,.17),190); return c
def peak(t,d,say):
    return s7(t*.72 if t<1.9 else 1.37+(t-1.9),5)
def lost(t,d,say):
    c=bg(1.4,640,380,5); rise=ez((t-1.9)/1.1) if t<d-.1 else 1; y=560-250*rise+bob(t,8,2.8); g=np.random.default_rng(8)
    yy,xx=np.mgrid[0:H,0:W].astype('f4'); P=[(g.uniform(-60,1340),g.uniform(330,470),g.uniform(.55,.95),g.uniform(0,6)) for _ in range(16)]; Q=[(g.uniform(-60,1340),g.uniform(520,760),g.uniform(.6,1.),g.uniform(0,6)) for _ in range(22)]
    for x,py,q,r in P: c.put(prop('puff'),x,py+bob(t,4,1.3,r),q,src=(300,168),rot=r)
    c.put(fr('sparkle',pp(t,0,118)),640+bob(t,12,1.7),y,1.75,src=(300,180))
    for x,py,q,r in sorted(Q,key=lambda a:a[1]): dx=(1 if x>640 else -1)*110*rise*math.exp(-abs(x-640)/260); c.put(prop('puff'),x+dx,py+bob(t,5,1.5,r)+40*rise*math.exp(-abs(x-640)/260),q,src=(300,168),rot=r)
    gl=np.exp(-((xx-640)**2+(yy-y-30)**2)/(2*(190+25*math.sin(t*5))**2))[...,None]*(.75-.45*rise); c.im=c.im*(1-gl)+gl*np.minimum(255,c.im*.5+np.array([70,190,255],'f4')*.62); c.bub(t,35,14,(60,40,1220,520),45); return c
def slide(t,d,say): return s8(t,4)
def ride(t,d,say): return s9(t,5)
def run(dist,z=1.45,y0=230,blur=17):
    p=plate(3); wide=np.hstack([p,p[:,::-1]]); wide=cv2.resize(wide,None,fx=z,fy=z); wide=np.hstack([wide,wide[:,:W]]); off=int(dist%(W*z*2)); c=C(wide[y0:y0+H,off:off+W].copy()); c.im=cv2.blur(c.im,(blur,1)); return c
def warn(t,d,say):
    c=run(600+t*330,1.5,120); x=640+40*math.sin(t*1.3); y=560+bob(t,16,3.1); c.put(fr('giggle',pp(t,0,46,1.2) if tk(t,say) else pp(t,20,46,.8)),x,y,1.45,src=(310,360),rot=.05*math.sin(t*3))
    for k,(dx,dy,q) in enumerate(((-190,14,.46),(190,8,.48),(-96,34,.58),(100,38,.56),(0,50,.62))): c.put(prop('puff'),x+dx,y+dy,q,src=(300,168),rot=k*1.4)
    g=np.random.default_rng(5)
    for k in range(9): u=(t*1.3+k/9)%1; c.put(prop('puff'),x-240-u*520,y+60-60*math.sin(u*3.1)*g.uniform(.3,1),.12*g.uniform(.6,1.2),src=(300,168),rot=u*4,op=1-u*.7)
    c.bub(t,36,14,(60,80,1220,620),50); return c
def roll(t,d,say):
    go=say[0][2]-.1
    if t<go: # stands, promises
        c=bg(1.4+.02*t,600,415,3); c.shadow(640,655,240,26); c.put(fr('pebble',lips(t,say,0,3,22)),640,676,2.1,src=(290,262)); return c
    v=t-go; a=ez(v/.35); c=run(300+v*620,1.5,250,int(1+30*a)); c.shadow(640+30*a,655,200,22); r=v*9.5*a; im=fr('pebble',0); hop=abs(math.sin(v*7))*16
    c.put(roll_ball(r),640+30*a,478-hop,1.75,src=(150,150)); g=np.random.default_rng(6)
    for k in range(12): u=(v*1.9+k/12)%1; c.put(prop('puff'),520-u*560,650-120*math.sin(u*3.1)*g.uniform(.2,1),.10*g.uniform(.6,1.3),src=(300,168),rot=u*5,op=(1-u)*a)
    return c
def roll_ball(r):
    fs=RB; i=int(r/6.2832*len(fs))%len(fs); f=fr('pebble2',fs[i]); h,w=f.shape[:2]; s=w/640; b=np.argwhere(f[...,3]>120); y0,x0=b.min(0); y1,x1=b.max(0); k=2*105/max(y1-y0,x1-x0); M=np.array([[k,0,150-(x0+x1)/2*k],[0,k,150-(y0+y1)/2*k]],'f4'); return cv2.warpAffine(f,M,(300,300),flags=cv2.INTER_AREA)
RB=list(range(20,60))
def bonk(t,d,say): return s10(t,4)
def sorry(t,d,say):
    c=bg(1.38+.015*t,600,415,3); c.shadow(430,668,260,26); i=pl(t,4,100,.42); c.put(fr('cubF',i),430,682,.98,src=(430,700)); c.shadow(960,650,190,22)
    c.put(fr('pebble',lips(t,say,1,3,22,(0,3))),960,668,1.75,src=(290,262)); return hats(c,t,i,bob(t,2,5) if tk(t,say,1) else 0)
def clean(t,d,say):
    u=ez((t-1.6)/(d-3.0)); c=bg(1.18,640,390,1); c.shadow(640,640,300,24,.6); X,Y=640,655
    def tb(n):
        q=C(c.im.copy()); tubscene(q,n,X,Y,.74,lambda:q.put(fr('cubB',pp(t,40,79,.8)),X,Y-248,.55,src=(500,600)) if False else c_put(q,t,X,Y)); return q.im
    w=ez((u-.25)/.5); a=tb('tub2') if w<1 else None; b=tb('tub1') if w>0 else None; c.im=a if b is None else b if a is None else grow(b,a,1-w)
    g=np.random.default_rng(12)
    for k in range(20): # foam on the grass shrinks and floats off as bubbles
        x=g.uniform(30,1250); y=g.uniform(600,705); s=g.uniform(.2,.36)*(1-ez((u*1.35-g.uniform(0,.35))/.6)); s>.02 and c.put(prop('puff'),x,y,s,src=(300,190),rot=k)
    c.put(fr('splash',pp(t,6,48,1.) if tk(t,say) else pp(t,46,92,.8)),235+bob(t,8),470+bob(t,14,2.6),1.55,src=(340,300)); c.shadow(1060,652,150,18); c.put(fr('pebble',pp(t,3,24,.6)),1060,670+bob(t,3,6),1.4,src=(290,262))
    c.shadow(905,690,95,12); c.put(fr('chilly',pp(t,0,40,.9)),905,704,1.2,src=(330,308)); c.put(fr('sparkle',pp(t,0,118)),900+bob(t,16),215+bob(t,14,2.8),.95,src=(300,180)); c.bub(t,37,int(10+44*u),(40,60,1240,640),80,(8,34)); return c
def c_put(q,t,X,Y): q.put(fr('cubB',pp(t,40,79,.8)),X,Y-248,.55,src=(500,600))
def again(t,d,say):
    fall=say[0][2]+.1; p=ez((t-.4)/.6)*(1-ez((t-fall-.6)/.5)); c=bg(1.42+.012*t,600,395,3); u=t-fall; happy=u>1.0
    c.put(fr('cubB',pp(u,40,79,.8)) if happy else fr('cubD',pp(t,0,26,.6)),560 if happy else 470,458 if happy else 452,.82 if happy else .86,src=(500,545)); tubb(c,'tub0',640,866,1.0)
    if 0<u<.42: y=350+u*u*1050; c.im=dot(c.im,662,y,11,(190,135,250))
    if u>.42: k=C(c.im.copy()); tubb(k,'tub1',640,866,1.0); c.im=grow(c.im,k.im,ez((u-.42)/1.6)); c.bub(t,38,int(3+14*ez((u-.6)/1.5)),(330,200,960,560),55)
    bott(c,815+135*(1-p),230+260*(1-p),.86,-2.25*p); return c
def enough(t,d,say):
    c=bg(1.38+.02*t,640,395,3); c.put(fr('giggle',pp(t,0,46,.9)),175,500+bob(t,9,2.3),1.05,src=(310,360)); cloud(c,175,498+bob(t,9,2.3),t); c.shadow(1110,668,150,18); c.put(fr('pebble',pp(t,3,24,.5)),1110,690,1.6,src=(290,262))
    b=bob(t,5); tubscene(c,'tub1',640,772,1.0,lambda:c.put(fr('cubH',pp(t,40,80,.8)) if CH else fr('cubB',pp(t,40,79,.8)),640,505+b,.76,src=(500,600))); c.bub(t,39,24,(100,120,1180,640),50); return c
CH=False
def bye(t,d,say): return s12(t,6)
SH3=[globals()[n] for n,_,_ in SHOTS]
