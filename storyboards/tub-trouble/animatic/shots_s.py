def cubin(c,n,i,x,rimy,s,sx,sy,rot=0.): c.put(fr(n,i),x,rimy,s,src=(sx,sy),rot=rot)
def bott(c,x,y,s,rot=0.): c.put(prop('bottle'),x,y,s,src=(450,245 if rot<-.2 or rot>.2 else 440),rot=rot)
def bob(t,a=8,w=2.2,p=0): return a*math.sin(t*w+p)
def s1(t,d):
    if t<2.4: # trots in, wide
        z=1+.05*t/2.4; c=bg(z,640,370); u=t/2.4; x=130+330*u; c.shadow(870,640,250,24,.6); tubb(c,'tub0',870,655,.66); c.shadow(1145,648,40,8); bott(c,1145,654,.28)
        i=pl(t,0,59); c.shadow(x,612,115,16); im=fr('cubA',i); b=np.argwhere(im[...,3]>90); y1=sm('ty',b[:,0].max(),.06); xm=sm('tx',np.median(b[:,1]),.10); c.put(im,x,618,1.05,src=(xm,y1)); return c
    v=t-2.4; z=1.42+.05*v; c=bg(z,560,400,3); c.put(fr('cubB',pp(v+.1,38,79)),560,452,.84*(1+.02*v),src=(500,545)); tubb(c,'tub0',620,866,1.0*(1+.012*v)); bott(c,1100,660,.62); return c
def s2(t,d):
    z=1.22+.02*t; c=bg(z,650,410,2); c.put(fr('cubC',pp(t,0,34,.55)),420,372,.6,src=(490,548)); c.shadow(470,650,280,24,.6); tubb(c,'tub0',470,664,.70)
    talk=1.1<t<4.9; i=pp(t,3,22,.9) if talk else pp(t,0,4,.3); c.shadow(985,648,170,20); im=fr('pebble',i); hop=abs(math.sin((t-1.1)*5))*6*math.exp(-(t-1.1)*2) if t>1.1 else 0; c.put(im,985,664-hop,1.55,src=(290,262)); c.shadow(745,684,44,9); bott(c,745,690,.36); return c
def s3(t,d):
    z=1.6+.05*t; c=bg(z,600,390,5); c.put(fr('cubC',pl(t,40,122,.86)),560,560,1.0+.02*t,src=(500,560)); tubb(c,'tub0',620,1172,1.5); bott(c,1010,600,.98,.04*math.sin(t*3)); return c
def s4(t,d):
    p=ez((t-.6)/.9); f=ez((t-1.7)/2.6); c=bg(1.42+.03*t,600,395,3); c.put(fr('cubD',pp(t,0,26,.8)),470,452,.86,src=(500,545))
    tubb(c,'tub0',640,866,1.0)
    if f>0: # foam rises out of the tub
        k=C(c.im.copy()); tubb(k,'tub1' if f<.55 else 'tub2',640,866,1.0); w=(f/.55 if f<.55 else 1) ; prev=C(c.im.copy()); (tubb(prev,'tub1',640,866,1.0) if f>=.55 else None); w=min(1,w if f<.55 else (f-.55)/.45); c.im=grow(prev.im,k.im,w)
    bx,by=800+15*p,(560-330*p) if p<1 else 230+6*math.sin(t*5); r=-2.25*p
    if p>.95 and t<3.7: # soap stream
        nx,ny=bx-190*.8*.86,by+190*.63*.86; q=np.zeros((H,W),'f4'); y2=530
        for y in range(int(ny),y2,4): cv2.circle(q,(int(nx+5*math.sin(y*.05+t*14)),y),int(9+4*math.sin(y*.09-t*18)),1,-1,cv2.LINE_AA)
        q=cv2.GaussianBlur(q,(0,0),1.5)[...,None]; c.im=c.im*(1-q)+q*np.array([190,135,250],'f4')
    bott(c,bx,by,.86,r); c.bub(t,4,int(18*f),(350,250,1000,560),70); return c
def tubscene(c,n,x,y,s,cub,rot=0.):
    tubb(c,n,x,y,s,rot=rot); cub(); tubb(c,n,x,y,s,True,rot=rot)
def hat5(c,i,b):
    m=fr('cubB',i)[...,3]>150; y=sm('hy',np.argmax(m.any(1))); x=sm('hx',np.argwhere(m[int(y)+14]).mean()); c.put(prop('hat'),610+(x+175-430)*.78,478+b+(y+30-620)*.78,.2,src=(400,330))
def s5(t,d):
    c=bg(1.42+.03*t,640,395,3); c.shadow(640,690,430,30); i=pl(t,3,38,.9) if t<1.4 else pp(t-1.4,40,79,.8)
    b=bob(t,5); tubscene(c,'tub1',640,772,1.12,lambda:(c.put(fr('cubB',i),610,478+b,.78,src=(430,620)),hat5(c,i,b) if t>1.4 else None)); c.bub(t,5,26,(120,150,1180,640),55); return c
def notail(im): # the tail stays under the foam
    im=im.copy(); im[430:,:330]=0; return im
def s6(t,d):
    c=bg(1.5-.02*t,640,395,3); c.shadow(640,690,450,30); g=ez((t-1.6)/3.2); X,Y,s=640,772,1.12; q=pp(t,0,34,.7) if t<2.2 else pp(t-2.2,46,79,.7); b=bob(t,4,1.6)
    def cub(z):
        z.put(notail(fr('cubB',pp(t,40,79,.7))),615,478-92*g+b,.80-.10*g,src=(440,620))
    k=C(c.im.copy()); tubscene(c,'tub1',X,Y,s,lambda:cub(c))
    if g>0: tubscene(k,'tub2',X,Y,s,lambda:cub(k)); c.im=grow(c.im,k.im,g)
    c.bub(t,6,26,(120,150,1180,640),45); return c
def friends(c,t,dy=0):
    pass
def cloud(c,x,y,t):
    for k,(dx,dy,q) in enumerate(((-95,6,.24),(95,4,.25),(-48,16,.30),(50,18,.29),(0,24,.32))): c.put(prop('puff'),x+dx,y+dy,q,src=(300,168),rot=k*1.4)
def s7(t,d):
    u=ez((t-.9)/1.9); w=ez((t-.9)/1.7); c=bg(1.10-.05*ez(t/3),640,380,1); X,Y,S=640,645,.62
    c.put(fr('sparkle',pp(t,0,118,.8)),260+bob(t,12,1.6),200+bob(t,14,2.),1.05,src=(300,180)); c.shadow(1110,628,130,16); c.put(fr('pebble',pp(t,0,20,.5)),1110,640,1.12,src=(290,262))
    c.put(fr('splash',pp(t,6,48,.8)),95+bob(t,6),470+bob(t,9,1.8),.95,src=(370,290)); c.put(fr('giggle',lipg(t)),930,430+bob(t,9,1.7),.74,src=(310,360)); cloud(c,930,428+bob(t,9,1.7),t); c.shadow(X,Y-12,360,26)
    y=455-160*u+bob(t,5,1.7); cub=lambda z:z.put(notail(fr('cubB',pp(t,48,79,.7))),630,y-14,.56,src=(450,560))
    k=C(c.im.copy()); 
    if w<1: tubscene(c,'tub2',X,Y,S,lambda:cub(c))
    if w>0: s=S*(.80+.20*u); tubb(k,'tub3',X,Y,s); cub(k); tubb(k,'tub3',X,Y,s,True); c.im=grow(c.im,k.im,w) if w<1 else k.im
    for q in range(11): c.put(prop('puff'),X-290*w+58*w*q,640+(q*7%5)*4,.26*w+.01,src=(300,190),rot=q*1.3) if w>.05 else None
    c.shadow(250,640,95,12); c.put(fr('chilly',pp(t,0,32,.8)),250,652,1.12,src=(330,308)); c.bub(t,7,32,(60,40,1220,560),42,(8,30)); return c
LIPG=[None]
def lipg(t): return LIPG[0](t) if LIPG[0] else pp(t,20,75,.8)
def s8(t,d): # a slow glide, like a little boat
    v=170; dist=v*(max(0,t-.6)-.8*(1-math.exp(-max(0,t-.6)/.8))); c=pan(dist*.8,1.5,250,3); tr=prop('trail'); go=ez((t-.6)/1.4)
    for k in (-1,0,1): c.put(tr,-420-(dist%60)*0+k*0,742,1.05,src=(800,620),op=go*(1 if k==0 else 0))
    b=bob(t,5,2.0); rr=.022*math.sin(t*1.8); X=690; c.shadow(X,690,380,26)
    tubscene(c,'tub2',X,745+b,1.02,lambda:c.put(notail(fr('cubB',pp(t,46,79,.75))),X-14,408+b,.76,src=(440,615),rot=rr),rot=rr); g=np.random.default_rng(1)
    for k in range(9): q=(t*.45+k/9)%1; c.put(prop('puff'),X-330-q*430,690-150*math.sin(q*3.1)*g.uniform(.3,1),.14+.10*g.uniform(0,1),src=(300,168),rot=q*2,op=go*math.sin(q*3.14)**.6)
    c.bub(t,8,22,(40,160,1240,640),38); return c
def s9(t,d):
    dist=t*200; c=pan(1500-dist*.8,1.45,230,3); tr=prop('trail'); q=dist%1500; c.put(fr('splash',pp(t,6,48,.8)),1060+bob(t,8,1.6),350+bob(t,14,2.0),1.05,src=(340,300))
    for k in (-1,0,1): c.put(tr,640+q+k*1500,650,1.0,src=(800,480))
    c.put(fr('chilly2',pp(t,0,70,.8)),560+40*math.sin(t*.8),672+bob(t,5,2.4),1.75,src=(330,296),rot=.02*math.sin(t*1.8))
    for k in (-1,0,1): c.put(tr,300+q+k*1500,765,1.15,src=(800,480))
    g=np.random.default_rng(4)
    for k in range(9): u=(t*.5+k/9)%1; c.put(prop('puff'),790+u*420,650-110*math.sin(u*3.1)*g.uniform(.3,1),.10+.08*g.uniform(0,1),src=(300,168),rot=u*2,op=math.sin(u*3.14)**.6)
    c.bub(t,9,24,(60,80,1220,620),40); return c
def s10(t,d): # a soft bump, like into a pillow
    hit=2.0; u=1-(1-min(1,t/hit))**2; X=-60+590*u-(18*math.sin(min(3.14,(t-hit)*2.4))*1 if t>hit else 0); e=math.exp(-(t-hit)*2.6) if t>hit else 0; c=bg(1.3,640,405,2); c.put(prop('trail'),X-1050,690,1.0,src=(800,480)); c.shadow(985,652,180,20)
    sq=1-.07*e*math.cos((t-hit)*8) if t>hit else 1; c.shadow(X,652,340,26); r=.05*e*math.sin((t-hit)*6) if t>hit else 0; y=668; w=ez((t-hit-.5)/.7)
    def cub():
        c.put(notail(fr('cubB',pp(t,48,79,.7))),X-8,352,.68,src=(440,560),rot=r)
    tubscene(c,'tub2',X,y,.92,cub,rot=r); c.put(fr('pebble',pp(t,0,20,.5)),985+(10*e*math.sin((t-hit)*5) if t>hit else 0),672,1.6,src=(290,262),sy=sq)
    if t>hit:
        g=np.random.default_rng(3); v=t-hit
        for k in range(12): a=g.uniform(-2.6,-.5); sp=g.uniform(120,300); m=1-math.exp(-v*1.6); c.put(prop('puff'),810+math.cos(a)*sp*m,430+math.sin(a)*sp*m+34*v*v,.10+.10*g.uniform(0,1),src=(300,168),rot=v*g.uniform(-.8,.8),op=max(0,min(1,v*5)*(1-v/3.2)))
    c.bub(t,10,20,(60,120,1220,620),40); return c
def s11(t,d):
    c=bg(1.38+.02*t,600,415,3); i=pl(t,4,100,.52) if t<7.6 else 100; c.shadow(430,668,260,26); c.put(fr('cubF',i),430,682,.98,src=(430,700))
    c.shadow(960,650,190,22); talk=4.75<t<7.4; pi=pp(t,3,22,.9) if talk else pp(t,0,3,.25); c.put(fr('pebble',pi),960,668,1.75,src=(290,262)); hb=bob(t,2,5) if talk else 0
    return hats(c,t,i,hb)
def hats(c,t,i,hb):
    im=fr('cubF',i); b=np.argwhere(im[200:300 if False else 260,:,3]>150); 
    row=im[...,3]>150; ys=sm('gy',np.argmax(row.any(1))); xs=sm('gx',np.argwhere(row[int(ys)+30]).mean()); x=430+(xs-430)*.98; y=682+(ys+14-700)*.98
    c.put(prop('hat'),x,y,.30,src=(400,330)); c.put(prop('hat'),955,668-(262-52)*1.75+10+hb,.36,src=(400,330)); c.bub(t,11,12,(60,120,1220,560),40,(6,18)); return c
def s12(t,d):
    c=bg(1.14-.05*ez(t/3),640,385,1); y=640
    c.put(fr('sparkle',pp(t+.4,0,118)),1120+bob(t,10),225+bob(t,14,2.8),1.0,src=(300,180),flip=True)
    c.put(fr('giggle',pp(t,0,44,.9)),255,395+bob(t,10,2.2),.80,src=(310,360)); cloud(c,255,393+bob(t,10,2.2),t); c.shadow(640,y-6,300,24,.6)
    b=bob(t,4,1.8); k=pp(t+.3,50,79,.75)
    def cub(): c.put(fr('cubB',k),640,y-265+b,.60,src=(500,600))
    tubscene(c,'tub1',640,y+18,.80,cub)
    c.shadow(1010,y+4,140,16); c.put(fr('pebble',pp(t,3,24,.8)),1010,y+16,1.3,src=(290,262))
    c.shadow(350,y+34,105,13); c.put(fr('chilly',pp(t+.6,0,36)),350,y+48,1.3,src=(330,308)); c.put(fr('splash',pp(t+.3,6,48)),110+bob(t,6),y-120+bob(t,9,2.5),1.05,src=(370,290)); c.bub(t,12,34,(60,40,1220,560),50,(6,28)); return c
SH=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12]

# The 3-minute cut: new shots, plus the first twelve stretched where the story needs it. Each takes (t, d, say) with say=[(line, from, to)].
from plan_s1 import SHOTS,D,ST as ST3,SAY,LEN
tk=lambda t,say,k=0:len(say)>k and say[k][1]<=t<=say[k][2]
def lips(t,say,k,a,b,rest=(0,4)): return pp(t,a,b,.9) if tk(t,say,k) else pp(t,*rest,.25)
def warp(t,d,old,keep=0.): # play an old shot of length `old` over d seconds
    return keep+(t-keep)*(old-keep)/(d-keep) if t>keep else t
def full(n,i,z,cx,cy): # original clip footage, sharpened
    im=cv2.imread(f'up/{n}/{int(np.clip(i,0,119)):04d}.png').astype('f4'); M=np.array([[z,0,W/2-cx*z],[0,z,H/2-cy*z]],'f4'); return C(cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE))
def berry(t,d,say): return full('Munchkin',28+t/d*91,1.03+.05*t/d,640,365)
def sticky(t,d,say):
    c=bg(1.5+.03*t,660,380,5); j=2*math.sin(t*2.2); c.put(fr('cubC',float(np.clip(44+t*9,44,74))),640+j,752,1.16,src=(480,610)); return c
def trot(t,d,say):
    w=ez((t-2.0)/.8); a=s1(min(t,2.39),d) if w<1 else None; b=s1(max(t,2.4),d) if w>0 else None
    if a and b: a.im=a.im*(1-w)+b.im*w
    return a or b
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
def swell(t,d,say): return s6(t,d)
def fall_(c,t,seed,n,box,s=(.05,.13),v=150):
    g=np.random.default_rng(seed)
    for _ in range(n):
        x,y0,q,sp,ph=g.uniform(box[0],box[2]),g.uniform(0,box[3]+80),g.uniform(*s),g.uniform(.7,1.3),g.uniform(0,6); c.put(prop('puff'),x+22*math.sin(t*1.7+ph),(y0+t*v*sp)%(box[3]+80)-40,q,src=(300,168),rot=ph+t*.6)
def snow(t,d,say):
    c=bg(1.35+.03*t,520,410,3); c.put(prop('trail'),640,640,1.0,src=(800,480)); fall_(c,t,41,16,(40,0,1240,640),(.04,.09),60); c.shadow(640,662,170,20)
    c.put(fr('chilly',pp(t+.9,2,42,.95)),640,688,1.95,src=(330,308)); c.put(prop('trail'),560,772,1.15,src=(800,480)); fall_(c,t,42,12,(20,0,1260,700),(.09,.17),85); return c
def peak(t,d,say):
    LIPG[0]=lambda t:pp(t,0,46,.9) if tk(t,say) else pp(t,24,46,.4)
    return s7(t,d)
def lost(t,d,say):
    c=bg(1.4,640,380,5); rise=ez((t-1.9)/1.1) if t<d-.1 else 1; y=560-250*rise+bob(t,8,2.8); g=np.random.default_rng(8)
    yy,xx=np.mgrid[0:H,0:W].astype('f4'); P=[(g.uniform(-60,1340),g.uniform(330,470),g.uniform(.55,.95),g.uniform(0,6)) for _ in range(16)]; Q=[(g.uniform(-60,1340),g.uniform(520,760),g.uniform(.6,1.),g.uniform(0,6)) for _ in range(22)]
    for x,py,q,r in P: c.put(prop('puff'),x,py+bob(t,4,1.3,r),q,src=(300,168),rot=r)
    c.put(fr('sparkle',pp(t,0,118)),640+bob(t,12,1.7),y,1.75,src=(300,180))
    for x,py,q,r in sorted(Q,key=lambda a:a[1]): dx=(1 if x>640 else -1)*110*rise*math.exp(-abs(x-640)/260); c.put(prop('puff'),x+dx,py+bob(t,5,1.5,r)+40*rise*math.exp(-abs(x-640)/260),q,src=(300,168),rot=r)
    gl=np.exp(-((xx-640)**2+(yy-y-30)**2)/(2*(190+25*math.sin(t*5))**2))[...,None]*(.75-.45*rise); c.im=c.im*(1-gl)+gl*np.minimum(255,c.im*.5+np.array([70,190,255],'f4')*.62); c.bub(t,35,14,(60,40,1220,520),45); return c
def slide(t,d,say): return s8(t,d)
def ride(t,d,say): return s9(t,d)
def run(dist,z=1.45,y0=230,blur=17): return pan(dist,z,y0,3)
def warn(t,d,say):
    c=run(600+t*120,1.5,120); x=640+30*math.sin(t*.9); y=560+bob(t,13,1.8); c.put(fr('giggle',pp(t,0,46,.9) if tk(t,say) else pp(t,24,46,.4)),x,y,1.45,src=(310,360),rot=.02*math.sin(t*1.5))
    for k,(dx,dy,q) in enumerate(((-190,14,.46),(190,8,.48),(-96,34,.58),(100,38,.56),(0,50,.62))): c.put(prop('puff'),x+dx,y+dy,q,src=(300,168),rot=k*1.4)
    c.bub(t,36,16,(60,80,1220,620),36); return c
def roll(t,d,say):
    go=say[0][2]-.1
    if t<go: # stands, promises
        c=bg(1.4+.02*t,600,415,3); c.shadow(640,655,240,26); c.put(fr('pebble',lips(t,say,0,3,22)),640,676,2.1,src=(290,262)); return c
    v=t-go; s=max(0,v-.6*(1-math.exp(-v/.6))); a=ez(v/.7); c=run(300+s*300,1.5,250); hop=abs(math.sin(s*3.2))*9*a; c.shadow(640,655,200,22); r=s*3.6; w=ez(v/.45)
    if w<1: c.put(fr('pebble',pp(t,0,4,.25)),640,676,2.1,src=(290,262))
    if w>0: c.put(roll_ball(r),640,478-hop,1.75,src=(150,150),op=w)
    g=np.random.default_rng(6)
    for k in range(8): u=(v*.8+k/8)%1; c.put(prop('puff'),520-u*360,650-70*math.sin(u*3.1)*g.uniform(.2,1),.09*g.uniform(.6,1.3),src=(300,168),rot=u*2,op=math.sin(u*3.14)*a)
    return c
def roll_ball(r):
    q=(r/6.2832*len(RB))%len(RB); i=int(q); w=q-i
    def one(k):
        f=fr0('pebble2',RB[k%len(RB)]); z=np.argwhere(f[...,3]>120); y0,x0=z.min(0); y1,x1=z.max(0); k_=2*105/max(y1-y0,x1-x0); M=np.array([[k_,0,150-(x0+x1)/2*k_],[0,k_,150-(y0+y1)/2*k_]],'f4'); return cv2.warpAffine(f,M,(300,300),flags=cv2.INTER_AREA)
    A,B=ball1(i%len(RB),one),ball1((i+1)%len(RB),one)
    if i==len(RB)-1: return A*(1-w)+B*w
    return between(A,B,flow(A,B),flow(B,A),w) if w>.02 else A
_BC={}
def ball1(i,one):
    if i not in _BC: _BC[i]=one(i)
    return _BC[i]
RB=list(range(20,60))
def bonk(t,d,say): return s10(t,d)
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
    c.put(fr('splash',pp(t,6,48,1.) if tk(t,say) else pp(t,46,92,.8)),235+bob(t,8),470+bob(t,14,2.6),1.55,src=(340,300)); c.shadow(1095,652,150,18); c.put(fr('pebble',pp(t,3,24,.6)),1095,670+bob(t,3,6),1.4,src=(290,262))
    c.shadow(850,690,95,12); c.put(fr('chilly',pp(t,0,40,.8)),850,704,1.2,src=(330,308)); c.put(fr('sparkle',pp(t,0,118)),900+bob(t,16),215+bob(t,14,2.8),.95,src=(300,180)); c.bub(t,37,int(10+44*u),(40,60,1240,640),80,(8,34)); return c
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
