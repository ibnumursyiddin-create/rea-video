# Episode 3, Benang Panjang. Characters from the clips; yarn, yarn ball and the knitted scarf are drawn here.
import json
exec(open('shots_se2.py').read().split('\ndef baked')[0].replace('from plan_s2 import','from plan_s3 import')); exec('def cloud2'+open('shots_se2.py').read().split('def cloud2')[1].split('\ndef told')[0])
UP['munch']=('Munchkin',0); G['munch']=(1.0,1.03,.97)
RED=(52,48,196); WHT=(224,232,240)
def curve(P,step=5.):
    P=np.array(P,'f4'); Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
    for a,b,c,d in zip(Q[:-3],Q[1:-2],Q[2:-1],Q[3:]):
        u=np.linspace(0,1,max(3,int(np.hypot(*(c-b))/step)),endpoint=False)[:,None]; o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    o=np.vstack(o+[P[-1:]]); s=np.r_[0,np.cumsum(np.hypot(*np.diff(o,axis=0).T))]; n=max(2,int(s[-1]/step)); t=np.linspace(0,s[-1],n); return np.stack([np.interp(t,s,o[:,0]),np.interp(t,s,o[:,1])],1),t
def lay(c,L,A,op=1.): a=A.astype('f4')[...,None]/255*op; c.im=c.im*(1-a)+L.astype('f4')*a
shd=lambda col,k:tuple(int(min(255,v*k)) for v in col)
def yarn(c,P,w=9,a=0.,b=1.,off=0.,stripe=70,sh=.25,layer=None):
    """a twisted two-colour yarn along P, from share a to share b of its length"""
    p,s=curve(P,max(2.5,w*.42)); T_=s[-1]; k=(s>=a*T_)&(s<=b*T_); p,s=p[k],s[k]
    if len(p)<2: return p[-1] if len(p) else np.array(P[0])
    L,A=layer or (np.zeros((H,W,3),'u1'),np.zeros((H,W),'u1')); q=(p*16).astype(int); F=lambda v:tuple(int(x) for x in v)
    if sh:
        S_=np.zeros((H,W),'u1'); cv2.polylines(S_,[q+np.array([0,int(w*9)])],False,255,int(w*1.1),cv2.LINE_AA,4); S_=cv2.GaussianBlur(S_,(0,0),w*.5).astype('f4')[...,None]/255*sh; c.im=c.im*(1-S_*.75)
    col=[RED if int((x+off)//stripe)%2==0 else WHT for x in s]
    cv2.polylines(A,[q],False,255,max(1,int(round(w))),cv2.LINE_AA,4)
    for i in range(len(q)-1): cv2.line(L,F(q[i]),F(q[i+1]),shd(col[i],.66),int(w)+3,cv2.LINE_8,4)
    up=np.array([0,-w*2.2]).astype(int)
    for i in range(len(q)-1): cv2.line(L,F(q[i]+up),F(q[i+1]+up),col[i],max(1,int(w*.62)),cv2.LINE_AA,4)
    d=np.gradient(p,axis=0); d/=np.maximum(np.hypot(*d.T),1e-3)[:,None]; m=np.stack([-d[:,1],d[:,0]],1)
    if w>=6:
        for i in range(0,len(p),2): e=(p[i]+(m[i]*.5+d[i]*.32)*w)*16; f=(p[i]-(m[i]*.5+d[i]*.32)*w)*16; cv2.line(L,F(e),F(f),shd(col[i],.74),max(1,int(w*.14)),cv2.LINE_AA,4)
    if layer is None: lay(c,L,A)
    return p[-1]
def knit(c,P,w=64,b=1.,stripe=46,fringe=True,flat=1.):
    """a knitted scarf along P"""
    p,s=curve(P,3.); k=s<=b*s[-1]; p,s=p[k],s[k]
    if len(p)<4: return p[-1]
    d=np.gradient(p,axis=0); d/=np.maximum(np.hypot(*d.T),1e-3)[:,None]; m=np.stack([-d[:,1],d[:,0]],1); L=np.zeros((H,W,3),'u1'); A=np.zeros((H,W),'u1'); X=lambda v:(v*16).astype(int); F=lambda v:tuple(int(x) for x in v*16)
    e1=p+m*w/2; e2=p-m*w/2; poly=np.vstack([e1,e2[::-1]]); S_=np.zeros((H,W),'u1'); cv2.fillPoly(S_,[X(poly+np.array([0,w*.16]))],255,cv2.LINE_AA,4); S_=cv2.GaussianBlur(S_,(0,0),w*.12).astype('f4')[...,None]/255*.35; c.im=c.im*(1-S_)
    for i in range(len(p)-1): col=RED if int(s[i]//stripe)%2==0 else WHT; cv2.fillPoly(L,[X(np.array([e1[i],e1[i+1]+d[i]*1.5,e2[i+1]+d[i]*1.5,e2[i]]))],col,cv2.LINE_8,4)
    n=max(5,int(w/8)); g=w/n # rows of little v stitches
    for i in range(0,len(p)-1,3):
        col=shd(RED if int(s[i]//stripe)%2==0 else WHT,.78)
        for j in range(n): y=-w/2+(j+.5)*g; o=p[i]+m[i]*y; cv2.line(L,F(o-m[i]*g*.42-d[i]*2.4),F(o+d[i]*2.4),col,1,cv2.LINE_AA,4); cv2.line(L,F(o+m[i]*g*.42-d[i]*2.4),F(o+d[i]*2.4),col,1,cv2.LINE_AA,4)
    cv2.fillPoly(A,[X(poly)],255,cv2.LINE_AA,4)
    k_=cv2.distanceTransform((A>128).astype('u1'),cv2.DIST_L2,3); L=(L*(.68+.32*np.clip(k_/(w*.2),0,1))[...,None]).astype('u1')
    if fringe:
        for j in range(7): o=p[-1]+m[-1]*(-w/2+(j+.5)*w/7); q=o+d[-1]*w*.34+m[-1]*2*math.sin(j*2); cv2.line(L,F(o),F(q),shd(RED,.92),int(w*.1)+2,cv2.LINE_8,4); cv2.line(A,F(o),F(q),255,int(w*.1),cv2.LINE_AA,4)
    lay(c,L,A); return p[-1]
@lru_cache(2)
def ballim(R=250):
    N=2*R+20; L=np.zeros((N,N,3),'u1'); L[:]=shd(RED,.6); g=np.random.default_rng(4); ctr=N/2
    for k in range(46): # bundles of five strands, wound on in every direction
        ax=g.normal(size=3); ax/=np.linalg.norm(ax); u=np.cross(ax,[0.3,.5,.8]); u/=np.linalg.norm(u); v=np.cross(ax,u); col=RED if k%2 else WHT; h0=g.uniform(-.55,.55)
        for j in range(5):
            h=h0+j*.058; q=math.sqrt(1-h*h); th=np.linspace(0,4*np.pi,280); z=ax*h+q*(np.cos(th)[:,None]*u+np.sin(th)[:,None]*v); f=z[:,2]>0; i0=np.where(f&~np.roll(f,1))[0]
            i0=i0[i0<140]; st=i0[0] if len(i0) else 0; en=st+1
            while en<280 and f[en] and en-st<141: en+=1
            P=(np.stack([ctr+z[st:en,0]*R*.99,ctr+z[st:en,1]*R*.99],1)*8).astype(int)
            if len(P)>2: cv2.polylines(L,[P],False,shd(col,.55),15,cv2.LINE_AA,3); cv2.polylines(L,[P-np.array([8,14])],False,col,8,cv2.LINE_AA,3)
    yy,xx=np.mgrid[0:N,0:N].astype('f4'); x,y=(xx-ctr)/R,(yy-ctr)/R; rr=np.hypot(x,y); al=np.clip((1-rr)*R+.5,0,1); return np.dstack([L.astype('f4')*al[...,None],al*255]),R
def ball(c,x,y,R,rot=0.):
    im,R0=ballim(); q=C(np.zeros((H,W,3),'f4')); w=im.copy(); c.shadow(x,y+R*.95,R*.95,R*.13); N=im.shape[0]; M=cv2.getRotationMatrix2D((N/2,N/2),-math.degrees(rot),1); w=cv2.warpAffine(im,M,(N,N)); yy,xx=np.mgrid[0:N,0:N].astype('f4'); a,b=(xx-N/2)/R0,(yy-N/2)/R0; z=np.sqrt(np.clip(1-a*a-b*b,0,1)); l=np.clip(.52+.62*(-.35*a-.55*b+.72*z),.4,1.16)[...,None]; w=np.dstack([np.minimum(w[...,:3]*l,w[...,3:]),w[...,3]]); c.put(w,x,y,R/R0,src=(N/2,N/2))
# Chillybean whose scarf can unravel: u=0 whole, u=1 gone
BM=json.load(open('cut/bare/meta.json')) if os.path.exists('cut/bare/meta.json') else {}
def gl(k,v): # lets a pose run to where it is wanted instead of jumping
    if not GLIDE[0]: return v
    o=SMV.get(k,v); d=v-o; m=1.6*24/FR+.06*abs(d); SMV[k]=o+float(np.clip(d,-m,m)); return SMV[k]
@lru_cache(4)
def chw(i): a,b=chl(i,1),chl(i+1,1); return flow(a,b),flow(b,a)
def chf(i,u):
    j=min(23,int(i)); w=round((i-j)*16)/16
    if w<=0: return chl(j,u)
    if w>=1: return chl(j+1,u)
    return between(chl(j,u),chl(j+1,u),*chw(j),w)
@lru_cache(8)
def chl(i,u):
    f=fr0('chilly',i)
    if u<=0: return f
    im=cv2.imread(f'cut/bare/{i:04d}.png',-1).astype('f4'); im[...,:3]=np.clip(im[...,:3]*np.array(G['chilly'],'f4'),0,255)*im[...,3:]/255
    if u>=1: return im
    k=cv2.imread(f'cut/bare/m{i:04d}.png',0); k=cv2.dilate(k,np.ones((25,25),'u1')); tx,y1,xa,xb,y0=BM[str(i)]; yy,xx=np.mgrid[0:720,0:1280].astype('f4'); y2=y0+74
    o=np.where(yy>y2,.4*np.clip((y1+8-yy)/(y1+8-y2),0,1),.4+.6*np.clip((xb+16-xx)/(xb-xa+32),0,1)); w=np.clip((o-u)*60+.5,0,1); w=cv2.GaussianBlur(w,(0,0),1.5)[...,None]; return f*w+im*(1-w)
def chill(c,i,u,x,y,s,rot=0,flip=False):
    """draws Chillybean and returns where the loose thread hangs"""
    i=gl('ch',float(np.clip(i,0,24))); c.put(chf(i,round(float(u),3)),x,y,s,src=(330,308),rot=rot,flip=flip); j=min(23,int(i)); tx,y1,xa,xb,y0=[a_*(1-i+j)+b_*(i-j) for a_,b_ in zip(BM[str(j)],BM[str(j+1)])]; y2=y0+74
    X,Y=(tx+12,y1+4-(y1-y2)*u/.4) if u<.4 else (xb+10-(xb-xa)*(u-.4)/.6,y0+48+(12 if u>.6 else 0)); dx,dy=(X-660)*s/2*(-1 if flip else 1),(Y-616)*s/2; return x+dx*math.cos(rot)-dy*math.sin(rot),y+dx*math.sin(rot)+dy*math.cos(rot)
def loose(c,p,t,l=70,w=6): x,y=p; yarn(c,[(x,y-4),(x+5+5*math.sin(t*2),y+l*.4),(x-6+8*math.sin(t*2-.6),y+l*.75),(x+9+10*math.sin(t*2-1.2),y+l)],w,sh=0,stripe=999)
def wrap(c,x,cy,rx,ry,t,ys,w=8,a=1.,seed=0): # yarn wound around a round body: front halves only, ending on its outline
    for k,dy in enumerate(ys):
        u=min(1,max(0,a*len(ys)-k)); e=(-1)**k*.09*rx; X=lambda v:rx*math.sqrt(max(.05,1-(v/ry)**2))
        if u>0: l,r_=X(dy-e),X(dy+e); y=cy+dy; b=ry*.13; yarn(c,[(x-l,y-e),(x-l*.6,y+b*.75-e*.6),(x,y+b),(x+r_*.6,y+b*.75+e*.6),(x+r_,y+e)],w,b=u,off=k*37+seed,sh=.3)
MTH=[(0,0)]
def cubw(c,i,x,y,s,flip=False): # the walking cub, standing on y
    im=walk(i); y1,xm=foot(im); b=np.argwhere(im[...,3]>90); y0=b[:,0].min(); x1=b[b[:,0]<y0+.5*(y1-y0)][:,1].max(); MTH[0]=(x+sm('mx',(x1-xm)*s-35*s,.12),y+sm('my',(y0-y1)*s+91*s,.12)); c.put(im,x,y,s,src=(xm,y1),flip=flip)
MS=(300,338)
def munch(c,i,x,y,s,flip=False): c.put(fr('munch',i),x,y,s,src=MS,flip=flip)
chp=lambda t,say,k:lips(t,say,k,4,24,(0,5),.9)
def coil(c,x,y,t,s=1.,n=5,seed=1): # loose yarn lying on the grass
    g=np.random.default_rng(seed); e=None
    for k in range(n): # a messy little heap of loops
        cx,cy,rx,a0=x+g.normal()*46*s,y+g.normal()*9*s,g.uniform(34,105)*s,g.uniform(0,6); ry=rx*g.uniform(.30,.55); v=g.uniform(0,6); e=yarn(c,[(cx+rx*(1+.16*math.sin(q*2.3+v))*math.cos(a0+q),cy+ry*math.sin(a0+q)-3*k*s) for q in np.linspace(0,5.6+g.uniform(0,1.6),12)],8*s,off=k*47,sh=.3)
    return e
def proud(t,d,say):
    c=bg(1.38+.02*t,640,390,3); hop=abs(math.sin((t-say[0][1])*3.2))*7*env(t,say); c.shadow(640,672,190,20); p=chill(c,chp(t,say,0),0,640,696-hop,2.1); loose(c,p,t); return c
def praise(t,d,say):
    c=bg(1.32+.015*t,640,395,3); y=570+bob(t,11,2.3); c.put(fr('giggle',lips(t,say,0,0,46,(30,46))),350,y,1.35,src=(310,360)); cloud2(c,350,y-4,t,1.35); c.shadow(920,670,170,18); p=chill(c,pp(t,0,6,.3),0,920,694-(abs(math.sin(t*5))*10 if t>say[0][2] else 0),1.85); loose(c,p,t,62); return c
def spot(t,d,say):
    c=bg(1.36+.015*t,640,395,3); c.shadow(900,672,180,19); p=chill(c,pp(t,0,6,.3),0,900,696,2.0); loose(c,p,t,74,7); x=-160+470*min(1,t/2.2); st_=not aft(t,2.2)
    c.shadow(x,676,190,20)
    if st_: cubw(c,t*15,x,690,1.72)
    else: munch(c,pp(t-2.2,34,50,.7),x+20,700,1.75)
    return c
def rule(t,d,say):
    c=bg(1.42+.015*t,640,390,4); c.shadow(930,674,215,23); c.put(fr('pebble',lips(t,say,0,3,22)),930,694,1.85,src=(290,262)); c.shadow(350,680,200,20); munch(c,pp(t,4,28,.6),350,702,1.75); return c
def scarfcorner(c,t,b=1.,pull=0.): # the end of the scarf, close up, hanging into frame
    P=[(1120,-60),(1105+4*math.sin(t*1.4),150),(1090-pull*30+7*math.sin(t*1.4-.5),330)]; return knit(c,P,150,b,stripe=78)
def tempt(t,d,say):
    c=bg(1.55+.02*t,660,380,6); c.put(fr('cubC',float(np.clip(44+t*6,44,74))),470,752,1.22,src=(480,610)); e=scarfcorner(c,t); yarn(c,[(e[0]-10,e[1]+20),(e[0]-22+8*math.sin(t*2),e[1]+90),(e[0]+6+10*math.sin(t*2-.7),e[1]+150),(e[0]-30+14*math.sin(t*2-1.3),e[1]+205)],13,stripe=9999,sh=0); return c
def pull(t,d,say): # one paw out, one tug; the yarn loop covers the berry the paw holds in the clip
    c=bg(1.5,650,382,5); g=ez((t-.8)/.8); tug=max(0,t-1.5); b=1-.16*ez(tug/2.2); X=455-75*ez(tug/2.5); k=pp(t,56,67,.8) if t<.85 else pp(t-.85,77,81,.35); hop=4*math.sin(3.14*min(1,max(0,(t-.8)/.25))); y=708-hop; s_=2.45
    c.shadow(X-20,696,340,26); f=fr('munch',k); c.put(f,X,y,s_,src=MS); e=scarfcorner(c,t,b,g)
    if t<.85: yarn(c,[(e[0]-10,e[1]+20),(e[0]-22+8*math.sin(t*2),e[1]+90),(e[0]+6,e[1]+150),(e[0]-30,e[1]+205)],13,stripe=9999,sh=0); return c
    al=f[...,3]; bl=(f[...,0]>f[...,2]*1.15)&(al>120); z_=f.shape[0]/360; q=np.argwhere(bl[int(190*z_):int(265*z_),int(440*z_):int(500*z_)]); by,bx=(q.mean(0)/z_+(190,440)) if len(q)>20 else (228,468); by,bx=sm('by',float(by),.15),sm('bx',float(bx),.15); hx,hy=X+(bx-300)*s_,y+(by-338)*s_
    sag=60*(1-ez((t-.9)/.5)); yarn(c,[(e[0]-10,e[1]+18),((e[0]+hx)/2,(e[1]+hy)/2+sag+5*math.sin(t*2.4)),(hx+8,hy-4)],13,off=tug*70,stripe=150,sh=0)
    yarn(c,[(hx+8,hy-6),(hx-14,hy+20),(hx-2,hy+90),(hx-24+8*math.sin(t*3),hy+150+30*min(1,tug)),(hx+30,hy+215),(hx-70*min(1,tug),hy+236)],13,off=tug*70,stripe=150,sh=.2)
    im,R0=ballim(); c.put(im,hx,hy,40/R0,src=(im.shape[1]/2,im.shape[0]/2),rot=.5+tug*.6)
    return c
def long_(t,d,say):
    c=bg(1.42+.015*t,640,390,4); c.shadow(560,682,280,26); munch(c,pp(t,2,30,.8),560,700,2.0); coil(c,610,668,t,1.15,3+int(min(7,t*2.4)),3); yarn(c,[(760,650),(900,600+8*math.sin(t*2)),(1080,520+14*math.sin(t*2.4)),(1320,430)],11,off=-t*120); return c
def mouth(c,x,y,q,t,far,w=11,off=0.): # the yarn runs from the far end to the cub's mouth
    X,Y=MTH[0]; yarn(c,far+[(X-190*q,Y+62*q+6*math.sin(t*2)),(X-80*q,Y+44*q),(X-14*q,Y+4*q)],w,off=off,sh=.2); yarn(c,[(X-14*q,Y+4*q),(X+6*q,Y+16*q),(X+4*q,Y+36*q+3*math.sin(t*2.4))],w,off=30,sh=.2)
def runy(t,d,say):
    c=run(100+t*290,1.45,235,21); y=690; c.shadow(760,682,220,20); cubw(c,t*15,760,y,2.2); mouth(c,760,y,2.2,t,[(-40,470+26*math.sin(t*1.6)),(160,560+28*math.sin(t*2+1)),(330,500+20*math.sin(t*2.3))],off=t*150); return c
def tickle(t,d,say):
    c=bg(1.45+.02*t,640,385,4); u=.05+.85*ez(t/(d*.95)); wig=.03*math.sin(t*3.2); c.shadow(700,680,200,20); p=chill(c,chp(t,say,0),u,700,704,2.25,wig); yarn(c,[p,(p[0]-60,p[1]+70),(360,590+14*math.sin(t*2.4)),(140,560),(-40,600)],10,off=t*130); return c
# the wide village with yarn going everywhere: (points) in plate pixels
WAY=[[(-20,610),(120,520),(250,440),(330,470),(560,430),(700,440)],[(560,404),(630,420),(700,402)],[(560,372),(630,388),(702,368)],[(700,440),(830,420),(960,360),(1050,250),(1160,236),(1300,300)],[(1300,430),(1150,470),(1000,440),(860,520),(640,560),(430,520),(250,560)],[(250,560),(120,470),(60,300),(160,196),(300,262),(420,380)],[(420,380),(640,300),(900,300),(1130,420),(1290,520)]]
def village(c,m,z,t,p,w=8): # p 0..1 how much is out
    n=len(WAY); e=None
    for k,P in enumerate(WAY):
        u=min(1,max(0,p*n-k))
        if u>0: e=yarn(c,[(lambda q:(q[0],q[1]+3*math.sin(t*2+j+k)))(m(*v)) for j,v in enumerate(P)],w*z,b=u,off=k*50,sh=.3)
    return e
pw1=cv2.resize(pw,(2560,1440),interpolation=cv2.INTER_CUBIC).astype('f4')
def vil(z,cx,cy,bl=0):
    im=cv2.warpAffine(pw1,np.array([[z/2,0,W/2-cx*z],[0,z/2,H/2-cy*z]],'f4'),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); return C(cv2.GaussianBlur(im,(0,0),bl) if bl else im),lambda x,y:(W/2+(x-cx)*z,H/2+(y-cy)*z)
def around(t,d,say):
    c,m=vil(1.04+.01*t,640,365); village(c,m,1.05,t,.12+.88*min(1,t/(d-.6))); x=-120+1560*t/d; c.shadow(x,664,70,8); y=668; cubw(c,t*20,x,y,1.05); mouth(c,x,y,1.05,t,[(x-1100,680),(x-780,640+12*math.sin(t*2)),(x-420,676)],7,t*110); return c
def stuck(t,d,say):
    c=bg(1.42+.015*t,640,390,4); sh_=5*math.sin(t*2.2); x,y=640+sh_,640+bob(t,8); yarn(c,[(-40,300),(200,390+6*math.sin(t*2.4)),(430,470)],11,sh=0); yarn(c,[(1320,250),(1100,360+6*math.sin(t*2.4+1)),(850,470)],11,sh=0); c.shadow(640,680,190,18); c.put(fr('splash',lips(t,say,0,6,48,(6,20),1.)),x,y,1.95,src=(340,300)); wrap(c,x,y-226,208,226,t,(74,108,142,172),11,min(1,.5+t*.3)); c.bub(t,61,8,(80,60,1200,560),50,(6,16)); return c
def who(t,d,say):
    c=bg(1.45+.015*t,640,385,4); y=610+bob(t,8,2.3); yarn(c,[(-40,520),(240,470+5*math.sin(t*6)),(480,540)],11,sh=0); yarn(c,[(1320,430),(1080,480+5*math.sin(t*6+2)),(800,550)],11,sh=0); c.put(fr('giggle',lips(t,say,0,0,46,(20,46),1.)),640,y,1.6,src=(310,360)); cloud2(c,640,y-4,t,1.6); wrap(c,640,y-110,150,200,t,(14,48,80),11,min(1,.4+t*.7),20); return c
def follow(t,d,say):
    c=run(900+t*170,1.45,170,13); P=[(x_,470+46*math.sin(x_*.008+t*1.5)) for x_ in range(-60,1400,120)]; yarn(c,P,11,off=t*120,sh=0); x=600+30*math.sin(t*1.3); y=470+46*math.sin(x*.008+t*1.5)-40; c.put(fr('sparkle',lips(t,say,0,0,118,(0,60),1.)),x,y-20,1.6,src=(300,180)); return c
def web(t,d,say):
    c,m=vil(1.12+.01*t,640,390,1.2); village(c,m,1.1,t,1.)
    y=360+bob(t,7,2.2); c.put(fr('giggle',pp(t,0,46,.8)),250,y,.85,src=(310,360)); cloud2(c,250,y-2,t,.85); wrap(c,250,y-58,80,110,t,(8,30),7); x=1050+4*math.sin(t*2); c.put(fr('splash',pp(t+.4,6,48)),x,505+bob(t,6),1.0,src=(340,300)); wrap(c,x,505+bob(t,6)-116,107,116,t,(38,58,78),7,1.,10)
    c.shadow(1090,684,120,13); c.put(fr('pebble',pp(t,0,4,.3)),1090,696,1.15,src=(290,262)); wrap(c,1090,696-98,92,98,t,(32,50,66),7,1.,30); c.shadow(560,690,230,22); c.put(fr('cubF',pl(t,8,60,.5)),560,706,.86,src=(430,700)); coil(c,600,682,t,1.0,9,5); yarn(c,[(720,680),(860,640),(980,560)],9); yarn(c,[(420,690),(240,640),(90,520),(-30,500)],9); return c
def bare(t,d,say):
    c=bg(1.5+.02*t,640,380,4); hop=16*math.sin(3.14*min(1,max(0,(t-.6)/.8))); u=.86+.14*ez(t/.9); c.shadow(640,684,210-hop*.6,20); p=chill(c,chp(t,say,0),u,640,708-hop,2.3)
    if t<1.8: q=t/1.8; yarn(c,[(p[0]-500*q*q,p[1]+60*q),(p[0]-140-600*q*q,p[1]+90),(220-600*q,600),(-60,620)],10,off=t*150,sh=0)
    return c
def cold(t,d,say):
    c=bg(1.55+.015*t,640,375,5); c.im=c.im*np.array([1.06,.97,.88],'f4'); x=640+2*math.sin(t*7); c.shadow(640,700,215,20); chill(c,chp(t,say,0),1,x,722,2.4,.012*math.sin(t*3)); c.im=c.im*np.array([1.03,1.,.95],'f4')
    for k in range(3): u=(t*.35+k/3)%1; c.put(prop('puff'),560-150*u,430-60*u,.10+.16*u,src=(300,168),op=.55*(1-u)*min(1,u*6),rot=k)
    g=np.random.default_rng(9); L=np.zeros((H,W),'u1')
    for _ in range(46): q=(g.uniform(0,1400)-t*g.uniform(40,80))%1360-40; yy=(g.uniform(0,760)+t*g.uniform(30,60))%760; cv2.circle(L,(int(q*16),int(yy*16)),int(g.uniform(32,90)),230,-1,cv2.LINE_AA,4)
    a=cv2.GaussianBlur(L,(0,0),1.2).astype('f4')[...,None]/255*.7; c.im=c.im*(1-a)+255*a; return c
def oh(t,d,say):
    c=bg(1.5+.02*t,630,385,5); c.shadow(640,690,290,26); c.put(fr('cubF',pl(t,0,70,.55)),640,712,1.06,src=(430,700)); hx,hy=852,468; yarn(c,[(hx-26,hy-20),(hx+34,hy+30+4*math.sin(t*2)),(hx+90,hy+150),(1010,650),(1160,600),(1330,640)],11); coil(c,300,672,t,1.0,9,7); return c
def sorry(t,d,say):
    c=bg(1.38+.012*t,640,400,3); c.shadow(390,682,260,25); c.put(fr('cubF',pl(t,30,100,.45)),390,702,.98,src=(430,700)); c.shadow(950,676,185,19); chill(c,chp(t,say,1) if t>say[1][1]-.2 else pp(t,0,4,.3),1,950,700,2.0); yarn(c,[(584,474),(616,540),(640,640),(720,692),(840,676),(1010,700),(1320,660)],10); return c
def gather(t,d,say):
    c=bg(1.4+.015*t,640,392,4); c.shadow(420,676,215,23); c.put(fr('pebble',lips(t,say,0,3,22)),420,696,1.9,src=(290,262)); u=ez((t-say[0][2])/1.2); R=46+34*u; yarn(c,[(1330,560),(1180,610+8*math.sin(t*2)),(1010,650),(840,690-R)],10,off=-t*110*u); ball(c,800,692-R,R,t*1.6*u); y=250+bob(t,14,2.8); c.put(fr('sparkle',pp(t,0,28)),980,y,1.15,src=(300,180)); return c
def wind(t,d,say): # Pebblepuff rolls and the yarn winds on
    c=run(150+t*280,1.5,250,23); r=t*3.6; g=min(1,t/(d-.8)); R=150; x,y=700,500-abs(math.sin(t*3))*7; c.shadow(700,664,190,20); yarn(c,[(1330,420),(1180,500+16*math.sin(t*2.4)),(1000,470),(x+R*.6,y-R*.75)],11,off=-t*240,sh=0); c.put(roll_ball(r),x,y,1.6,src=(150,150))
    if g>.03: # a belt of yarn that gets wider with every turn
        S_=c.im.copy(); ball(c,x,y,R+14,r); yy,xx=np.mgrid[0:H,0:W].astype('f4'); v=-(xx-x)*math.sin(r)+(yy-y)*math.cos(r); a=np.clip((g*1.12*(R+16)-np.abs(v))/1.5,0,1)[...,None]; c.im=S_*(1-a)+c.im*a
    c.shadow(330,690,230,16); cubw(c,t*15,300,700,1.7); c.put(fr('sparkle',pp(t,0,28)),820+34*math.sin(t*1.3),165+bob(t,14,3),1.05,src=(300,180)); return c
def light(t,d,say):
    c=run(700+t*300,1.42,190,13); P=[(x_,520+30*math.sin(x_*.007+t*2)) for x_ in range(-60,1400,120)]; yarn(c,P,11,off=-t*200,sh=0); c.put(fr('sparkle',lips(t,say,0,0,118,(0,60),1.)),850+20*math.sin(t*1.2),330+bob(t,16,2.8),1.6,src=(300,180)); L=np.exp(-((np.mgrid[0:H,0:W][1]-850)**2+(np.mgrid[0:H,0:W][0]-330)**2)/(2*230**2)).astype('f4')[...,None]*(.28+.06*math.sin(t*6)); c.im=c.im*(1-L)+L*np.array([150,225,255],'f4'); c.put(fr('splash',pp(t,6,48)),350+bob(t,9),540+bob(t,14,2.6),1.35,src=(340,300)); c.shadow(330,690,10,2,.0); return c
def big(t,d,say):
    c=bg(1.3+.015*t,640,400,2.5); R=188; ball(c,610,672-R,R,.25*math.sin(t*1.2)+.4); c.put(fr('splash',lips(t,say,0,6,48,(6,20),1.)),1010+bob(t,8),560+bob(t,14,2.6),1.5,src=(340,300)); c.shadow(200,680,130,14); chill(c,pp(t,0,8,.5),1,200,698,1.5); c.shadow(440,700,120,12); munch(c,pp(t,2,30,.7),380,716,1.05); return c
def knit_(t,d,say):
    c=bg(1.4+.012*t,640,392,4); R=92; ball(c,1120,676-R,R,-t*1.2); y=520+bob(t,9,2.4); c.put(fr('giggle',lips(t,say,0,0,46,(30,46),1.1)),650,y,1.6,src=(310,360)); cloud2(c,650,y-4,t,1.6); g=ez((t-.6)/(d-1.4)); hx,hy=700,y-70
    yarn(c,[(1120,676-2*R+16),(1000,430+14*math.sin(t*2.4)),(860,470),(hx+20,hy)],10,off=-t*150,sh=0); a=0
    for s_ in(1,-1): L=np.zeros((H,W),'u1'); p0=(int(hx*8+s_*80),int(hy*8+112)); q=(int(8*(hx+s_*(105+10*math.sin(t*3.6+s_)))),int(8*(hy-96+14*math.sin(t*3.6+s_*2)))); I=np.zeros((H,W,3),'u1'); cv2.line(I,p0,q,(120,190,232),13,cv2.LINE_8,3); cv2.circle(I,q,112,(150,120,240),-1,cv2.LINE_8,3); cv2.line(L,p0,q,255,11,cv2.LINE_AA,3); cv2.circle(L,q,104,255,-1,cv2.LINE_AA,3); lay(c,I,L)
    knit(c,[(hx,hy+6),(560,hy+66),(400,y+70),(250,y+96),(110,y+60)],74,max(.06,g),stripe=52)
    q=np.random.default_rng(3)
    for k in range(12): u=(t*.45+k/12)%1; spark(c,q.uniform(140,760),y+60-160*u+q.uniform(-30,30),9*(1-u)+3,1-u)
    return c
def spark(c,x,y,r,op):
    L=np.zeros((H,W),'u1'); x,y,q=int(x*8),int(y*8),int(r*12.8); cv2.line(L,(x-q,y),(x+q,y),255,2,cv2.LINE_AA,3); cv2.line(L,(x,y-q),(x,y+q),255,2,cv2.LINE_AA,3); cv2.circle(L,(x,y),max(8,int(r*3.6)),255,-1,cv2.LINE_AA,3); a=cv2.GaussianBlur(L,(0,0),1.3).astype('f4')[...,None]/255*op; c.im=c.im*(1-a)+a*np.array([190,240,255],'f4')
def warm(t,d,say):
    c=bg(1.42+.02*t,640,388,4); hop=abs(math.sin((t-.3)*3.0))*9; c.shadow(640,680,200,20); i=lips(t,say,0,8,40,(4,20),.9); c.put(fr('chilly',i),640,704-hop,2.2,src=(330,308)); q=np.random.default_rng(5)
    for k in range(14): u=(t*.4+k/14)%1; spark(c,q.uniform(330,950),620-330*u,11*(1-u)+3,1-u)
    return c
def ask(t,d,say):
    c=bg(1.38+.012*t,640,396,3); c.shadow(920,676,185,19); hop=abs(math.sin((t-say[1][1])*3.2))*6*env(t,say,1); chill(c,chp(t,say,1),0,920,698-hop,2.0); c.shadow(390,684,200,20); after=t>say[1][2]+.1; munch(c,min(66,34+(t-say[1][2])*16) if after else lips(t,say,0,2,30,(8,20),.9),390+(110*ez((t-say[1][2]-.1)/1.0) if after else 0),704,1.85); return c
def bye(t,d,say):
    c,m=vil(1.06-.006*t,640,372); h=lambda p:abs(math.sin(t*2.8+p))*5*env(t,say); y=385+bob(t,7,2.2); c.put(fr('giggle',pp(t,58,100,.8)),165,y,.92,src=(310,360)); cloud2(c,165,y-2,t,.92); sy=250+bob(t,9,2.8); c.put(fr('sparkle',pp(t+.4,0,118)),1130,sy,1.0,src=(300,180),flip=True)
    c.put(fr('splash',pp(t+.3,6,48)),1060+bob(t,4),620+bob(t,6,2.5),1.2,src=(340,300)); c.shadow(810,672,130,15); c.put(fr('pebble',pp(t,3,24,.8)),810,686-h(1),1.25,src=(290,262)); c.shadow(335,684,140,15); munch(c,pp(t,2,30,.8),335,700,1.3); c.shadow(580,686,140,15); chill(c,chp(t,say,0),1,580,704-h(2),1.6)
    w=3*math.sin(t*2); knit(c,[(70,250+w),(110,320),(160,390+w),(215,500),(335,588),(445,566+w),(505,540-h(2)),(580,552-h(2)),(655,540-h(2)),(722,604+w),(810,640-h(1)),(935,618+w),(1060,560+bob(t,6,2.5)),(1150,470-w),(1165,350),(1120,sy-24)],36,1.,stripe=36); return c
SH3=[globals()[{'long':'long_','knit':'knit_'}.get(n,n)] for n,_,_ in SHOTS]

SWT=dict(spot=2.2)
