# Episode 2, Pai Panas. Munchkin at the table is the original clip itself, slowed a little; the friends are layered into it or share the table and pie cut from it.
from plan_e2 import SHOTS,D,ST as STE,SAY,LEN
tk=lambda t,say,k=0:len(say)>k and say[k][1]<=t<=say[k][2]
def lips(t,say,k,a,b,rest=(0,4),sp=.8): return pp(t,a,b,sp) if tk(t,say,k) else pp(t,*rest,.25)
@lru_cache(16)
def prp(n): return rd(f'prop/{n}.png')
@lru_cache(4)
def rfr(i): return cv2.imread(f'rf2/{int(np.clip(i,1,712)):04d}.png')
_dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST)
def ref(T,z=1.,cx=640,cy=360):
    x=T*24+1; i=int(x); w=x-i; a=rfr(i); im=a.astype('f4')
    if w>.04: # a true in-between picture, so slowed footage stays smooth
        b=rfr(i+1); g=[cv2.cvtColor(q,cv2.COLOR_BGR2GRAY) for q in(a,b)]; f=_dis.calc(g[0],g[1],None); yy,xx=np.mgrid[0:H,0:W].astype('f4')
        A=cv2.remap(a,xx-w*f[...,0],yy-w*f[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype('f4'); B=cv2.remap(b,xx+(1-w)*f[...,0],yy+(1-w)*f[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype('f4'); im=A*(1-w)+B*w
    if z!=1: cx=np.clip(cx,W/2/z,W-W/2/z); cy=np.clip(cy,H/2/z,H-H/2/z); im=cv2.warpAffine(im,np.array([[z,0,W/2-cx*z],[0,z,H/2-cy*z]],'f4'),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    return C(im)
def swing(t,a,b,sp): u=(t*sp)%(2*(b-a)); return a+(u if u<b-a else 2*(b-a)-u)
def smoke(c,pts,op): # pts: x,y,radius,strength
    k=np.zeros((H//2,W//2),'f4')
    for x,y,r,a in pts:
        q=np.zeros_like(k); 
        x0,x1,y0,y1=[int(v) for v in((x-r)/2-2,(x+r)/2+3,(y-r)/2-2,(y+r)/2+3)]; x0,y0=max(0,x0),max(0,y0); x1,y1=min(W//2,x1),min(H//2,y1)
        if x1>x0 and y1>y0: yy,xx=np.mgrid[y0:y1,x0:x1]; k[y0:y1,x0:x1]=np.maximum(k[y0:y1,x0:x1],a*np.clip(1-np.hypot(xx-x/2,yy-y/2)/(r/2),0,1)**.6)
    k=cv2.resize(cv2.GaussianBlur(k,(0,0),2.2),(W,H))[...,None]*op; c.im=c.im*(1-k)+k*np.array([238,248,252],'f4')
def steam(c,x,y,s,t,op=.62):
    P=[]
    for j in range(3):
        for u in np.linspace(0,1,54): P.append((x+s*((j-1)*70*(1-.45*u)+62*u**.8*math.sin(6.28*(u*1.25-t*.32)+j*2.1)),y-s*360*u,s*(13+20*u),(1-u)**1.1*min(1,u*7)*(.75+.25*math.sin(u*19-t*3+j))))
    smoke(c,P,op)
def tabl(c,t,s=.95,hot=1.):
    c.put(prp('table'),1290,726,s,src=(1280,720)); c.put(prp('pie'),1290,726,s,src=(1280,720))
    if hot>0: steam(c,1290-(1280-905)*s,726-(720-478)*s,s*.95,t,.62*hot)
pw2=cv2.imread('pl2_wide_2x.png').astype('f4')
def wide(z,cx,cy): return C(cv2.warpAffine(pw2,np.array([[z/2,0,W/2-cx*z],[0,z/2,H/2-cy*z]],'f4'),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)),lambda x,y:(W/2+(x-cx)*z,H/2+(y-cy)*z)
TBL=[(555,476),(1010,476),(1012,497),(962,506),(1046,538),(1046,556),(992,562),(992,616),(870,652),(828,650),(838,590),(604,592),(600,628),(566,622),(578,586),(487,576),(487,545),(600,534),(610,502),(555,494)]
def over(c,base,m): # the table comes back in front of whoever stands behind it
    k=np.zeros((H,W),'u1'); cv2.fillPoly(k,[np.array([m(*p) for p in TBL],int)],255); p=m(731,452); z=m(1,0)[0]-m(0,0)[0]; cv2.ellipse(k,(int(p[0]),int(p[1])),(int(69*z),int(25*z)),0,0,360,255,-1); a=cv2.GaussianBlur(k,(0,0),1.1).astype('f4')[...,None]/255; c.im=c.im*(1-a)+base*a
def baked(t,d,say):
    z=1.22+.02*t; c,m=wide(z,700,410); steam(c,*m(731,428),.42*z,t); c.shadow(1130,650,130,15); c.put(fr('pebble',pp(t,0,4,.3)),1130,664,1.25,src=(290,262))
    y=500+bob(t,11,2.3); c.put(fr('giggle',lips(t,say,0,0,46,(30,46))),290,y,1.25,src=(310,360)); cloud2(c,290,y-4,t,1.25); return c
def cloud2(c,x,y,t,s):
    for k,(dx,dy,q) in enumerate(((-95,6,.24),(95,4,.25),(-48,16,.30),(50,18,.29),(0,24,.32))): c.put(prop('puff'),x+dx*s,y+dy*s,q*s,src=(300,168),rot=k*1.4+.1*math.sin(t+k))
def told(t,d,say):
    c=bg(1.45+.02*t,640,390,4); tabl(c,t,.95); c.shadow(285,676,235,24); c.put(fr('pebble',lips(t,say,0,3,22)),285,696,2.05,src=(290,262)); return c
def fly(t,d,say):
    g=max(0,t-say[0][2]-.15); c=bg(1.4+.02*t,600,350,4); x=640+520*g**2.2-40*math.sin(min(1,g*2.5)*3.14); y=640+bob(t,12,2.4)-60*g; q=1.6-.12*g
    for k in range(9):
        u=(t*1.2+k/9)%1
        if g>.25: c.put(prop('puff'),x-200-u*380,y+20-50*math.sin(u*3),.13*(1-u*.4),src=(300,168),rot=u*4,op=1-u)
    c.put(fr('giggle',lips(t,say,0,0,46,(20,46),1.)),x,y,q,src=(310,360),rot=.16*min(1,g*1.5)); cloud2(c,x,y-4,t,q); c.bub(t,51,10,(60,60,1220,640),35,(5,14)); return c
def sniff(t,d,say):
    c=full('Munchkin',swing(t*24,0,34,.55),1.05+.03*t/d,640,365); P=[]; L_=ez(t/1.6)
    for j in range(2):
        for u in np.linspace(0,1,80):
            if u<L_: P.append((1300-u*560,300+j*46-60*u+38*math.sin(u*9-t*2.2+j*1.6),16+10*(1-u),.8*min(1,(1.02-u)*5)))
    smoke(c,P,.6); return c
def found(t,d,say): return ref(3.4*t/d)
def smell(t,d,say): return ref(3.4+4.7*t/d,1+.04*t/d,560,330)
def want(t,d,say): return ref(8.1+2.3*t/d,1.06,560,340)
def must(t,d,say):
    c=ref(10.6+2.9*t/d); u=back((t-.9)/.5) if t>.9 else 0
    if u>0:
        k=np.zeros((H,W),'f4')
        for x,y,rx,ry in((1040,175,165*u,108*u),(930,185,90*u,75*u),(1150,185,90*u,75*u),(1000,120,85*u,62*u),(1090,120,85*u,62*u),(845,280,24*u,18*u),(785,318,14*u,11*u)): cv2.ellipse(k,(int(x),int(y+bob(t,4))),(max(1,int(rx)),max(1,int(ry))),0,0,360,1,-1,cv2.LINE_AA)
        a=cv2.GaussianBlur(k,(0,0),1.5)[...,None]*.93; c.im=c.im*(1-a)+a*np.array([236,248,255],'f4'); c.put(fr('pebble',pp(t,3,22,.8)),1040,262+bob(t,4),.82*u,src=(290,262))
    return c
def ask(t,d,say):
    c=ref(swing(t,13.9,16.3,.55)); u=ez(t/.9); c.put(fr('sparkle',lips(t,say,0,0,28,(0,28))),-180+350*u,205+bob(t,14,2.8),1.0,src=(300,180)); return c
def count(t,d,say): return ref(17.0+2.4*t/d,1.10+.03*t/d,520,330)
def check(t,d,say):
    c=bg(1.45+.015*t,640,390,4); c.put(fr('splash',lips(t,say,1,6,48,(6,20),1.)),590+bob(t,7),470+bob(t,12,2.6),1.35,src=(340,300)); tabl(c,t,.95); c.shadow(235,690,150,18)
    c.put(fr('chilly',lips(t,say,0,2,42,(0,6),.9)),235,712,2.0,src=(330,308)); return c
def bit(t,d,say): return ref(swing(t,19.3,20.6,.33),1.12+.06*t/d,560,330)
def reach(t,d,say): return ref(20.6+2.55*t/d,1.0+.2*ez(t/d),720,350)
def ouch(t,d,say):
    T=23.15+t if t<1.05 else 24.2+(t-1.05)*1.5/(d-1.05); s=9*math.exp(-abs(t-.75)*5)*math.sin(t*70); c=ref(T,1.04,640+s,360+s*.6); return c
def hurt(t,d,say): return ref(25.7+2.6*t/d,1.0+.05*t/d,500,360)
def okay(t,d,say):
    c=ref(swing(t,27.3,29.5,.5)); u=ez(t/.9); c.shadow(-150+300*u,694,120,15); c.put(fr('chilly',lips(t,say,0,2,42,(0,6),.9)),-150+300*u,714-abs(math.sin(t*9))*12*(1-u),1.75,src=(330,308)); return c
def water(t,d,say):
    c=bg(1.38+.015*t,600,415,3); c.shadow(400,674,250,24); c.put(fr('cubF',pl(t,20,100,.45)),400,690,.98,src=(430,700)); on=ez((t-say[0][2]+.2)/.4)*(1-ez((t-d+.7)/.5)); x=930+bob(t,7); y=590+bob(t,12,2.6)
    c.put(fr('splash',pp(t,6,48,1.) if t<say[0][2] else pp(t,48,54,.4)),x,y,1.6,src=(340,300))
    if on>0:
        k=np.zeros((H,W),'f4'); a0,a1=(x-94,y-160),(612,442)
        for j in range(120): u=(j/120+t*1.7)%1; q=a0[0]+(a1[0]-a0[0])*u; w=a0[1]+(a1[1]-a0[1])*u-34*math.sin(3.14*u); cv2.circle(k,(int(q+5*math.sin(j*7)),int(w+6*math.cos(j*5))),int(6+5*((j*37)%10)/10),.7,-1,cv2.LINE_AA)
        g=np.random.default_rng(3)
        for j in range(26): u=(t*1.8+j/26)%1; an=g.uniform(-2.9,-.2); cv2.circle(k,(int(a1[0]+math.cos(an)*90*u),int(a1[1]+math.sin(an)*80*u+110*u*u)),int(5*(1-u)+2),.75*(1-u),-1,cv2.LINE_AA)
        k=cv2.GaussianBlur(k,(0,0),1.3)[...,None]*on; c.im=c.im*(1-k)+k*np.array([255,236,196],'f4')
    c.bub(t,52,12,(500,120,1220,600),45,(5,16)); return c
def sorry(t,d,say):
    c=bg(1.38+.012*t,600,415,3); c.shadow(430,668,260,26); c.put(fr('cubF',pl(t,4,100,.45)),430,682,.98,src=(430,700)); c.shadow(960,650,190,22); c.put(fr('pebble',lips(t,say,1,3,22,(0,3))),960,668,1.75,src=(290,262)); return c
def roll(t,d,say):
    c=run(200+t*560,1.5,250,23); g=np.random.default_rng(6); r=t*8.6; c.shadow(840,655,180,20); c.put(roll_ball(r),840,490-abs(math.sin(t*7))*16,1.6,src=(150,150)); c.shadow(330,690,230,16); c.put(fr('chilly2',pp(t,0,70)),330+40*math.sin(t*1.1),706+bob(t,6,7),1.45,src=(330,296))
    c.put(fr('sparkle',lips(t,say,0,0,28,(0,28))),600+50*math.sin(t*1.2),225+bob(t,18,3),1.15,src=(300,180))
    return c
def play(t,d,say):
    c=bg(1.15+.015*t,640,395,1); c.put(fr('splash',pp(t,46,92,.8)),1040+bob(t,8),500+bob(t,14,2.6),1.45,src=(340,300)); y=420+bob(t,11,2.3); c.put(fr('giggle',pp(t,58,100,.9)),230,y,1.0,src=(310,360)); cloud2(c,230,y-4,t,1.0); c.bub(t,53,46,(60,30,1230,640),75,(10,44))
    i=pl(t,0,59,.62) if t<4 else pp(t-4,46,59,.5); im=fr('cubA',i); b=np.argwhere(im[...,3]>90); y1=b[:,0].max(); xm=np.median(b[:,1]); x=360+330*min(1,t/4); c.shadow(x,672,150,18); c.put(im,x,682,1.35,src=(xm,y1)); c.bub(t,54,9,(200,200,1000,640),90,(14,30)); return c
def gone(t,d,say):
    c=bg(1.5+.02*t,640,390,5); c.put(fr('giggle',lips(t,say,0,0,46,(30,46),1.)),250,752+bob(t,7,2.3),1.65,src=(310,360)); tabl(c,t,1.18,1-ez((t-.5)/1.6)); return c
def ready(t,d,say):
    c=bg(1.45+.02*t,640,390,4); c.put(fr('sparkle',pp(t,0,28)),585+bob(t,14),250+bob(t,16,3),1.0,src=(300,180)); tabl(c,t,.95,0); hop=abs(math.sin((t-say[0][1])*6))*14*(1 if tk(t,say) else 0); c.shadow(285,676,235,24); c.put(fr('pebble',lips(t,say,0,3,22)),285,696-hop,2.05,src=(290,262)); return c
def party(t,z,cub,talk):
    c,m=wide(z,740,455); base=c.im.copy(); y=m(0,476)[1]; h=lambda p:abs(math.sin(t*5+p))*8*talk
    c.put(fr('sparkle',pp(t+.4,0,28)),720+bob(t,14),165+bob(t,14,2.8),.95,src=(300,180)); c.put(fr('giggle',pp(t,0,46,.9) if talk else pp(t,58,90,.7)),470,y+16+bob(t,4,2.2),1.05,src=(310,360)); c.put(fr('splash',pp(t+.3,6,48)),870,y+70+bob(t,6,2.5),1.12,src=(340,300)); over(c,base,m)
    for x,s in((610,.30),(960,.30)): p=m(x,489); c.put(prp('slice'),p[0],p[1],s*z/1.35,src=(290,215))
    c.shadow(1165,652,135,16); c.put(fr('pebble',pp(t,3,24,.8)),1165,664-h(1),1.3,src=(290,262)); c.shadow(905,690,120,14); c.put(fr('chilly',pp(t+.6,0,38)),905,706-h(2),1.45,src=(330,308)); c.shadow(185,688,150,17); c.put(fr('cubG',cub),185,702,1.18,src=(365,434)); return c
def eat(t,d,say): return party(t,1.38+.012*t,pp(t,0,18,.6),tk(t,say))
def lesson(t,d,say):
    c=bg(1.42+.015*t,620,405,4); c.shadow(930,672,190,20); c.put(fr('pebble',pp(t,3,22,.5)),950,690,1.6,src=(290,262)); c.shadow(440,694,215,22); c.put(fr('cubG',pp(t,26,64,.7) if t>say[0][1]-.3 else pl(t,2,24,.8)),440,712,1.52,src=(365,434)); return c
def bye(t,d,say): return party(t,1.30-.008*t,pp(t,28,64,.8),tk(t,say))
def fullok(): pass
def full(n,i,z,cx,cy):
    im=cv2.imread(f'up/{n}/{int(np.clip(i,0,119)):04d}.png').astype('f4'); return C(cv2.warpAffine(im,np.array([[z,0,W/2-cx*z],[0,z,H/2-cy*z]],'f4'),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE))
exec(re.search(r"def run\(.*?\n(?=def warn)",open('shots3.py').read(),re.S).group(0)); exec(re.search(r"def roll_ball\(.*?\nRB=.*?\n",open('shots3.py').read(),re.S).group(0))
def group(t,d=3,say=(),k=.80): # all six under the title, nobody hidden by it
    c=bg(1.02,640,365,1); X=lambda x:640+(x-640)*k*1.12; Y=lambda y:700+(y-700)*k; y=640
    c.put(fr('sparkle',pp(t+.4,0,118)),X(1120)+bob(t,8),Y(270)+bob(t,12,2.8),1.0*k,src=(300,180),flip=True); g=Y(425)+bob(t,9,2.2); c.put(fr('giggle',pp(t,0,44,.9)),X(255),g,.86*k,src=(310,360)); cloud2(c,X(255),g-2,t,.86*k)
    c.shadow(640,Y(634),300*k,22,.6); b=bob(t,4,5); tubscene(c,'tub1',640,Y(658),.80*k,lambda:c.put(fr('cubB',pp(t+.3,50,79,.9)),640,Y(375)+b,.60*k,src=(500,600)))
    c.shadow(X(1010),Y(644),140*k,15); c.put(fr('pebble',pp(t,3,24,.8)),X(1010),Y(656),1.35*k,src=(290,262)); c.shadow(X(350),Y(674),105*k,12); c.put(fr('chilly',pp(t+.6,0,36)),X(350),Y(688),1.35*k,src=(330,308)); c.put(fr('splash',pp(t+.3,6,48)),X(110)+bob(t,6),Y(540)+bob(t,9,2.5),1.05*k,src=(370,290)); c.bub(t,12,30,(60,60,1220,620),50,(6,26)); return c
SH3=[globals()[n] for n,_,_ in SHOTS]
