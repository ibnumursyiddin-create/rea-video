# Episode 4, Pebblepuff Tidur. Hide and seek around a friend who is fast asleep. Tub from episode 1, yarn ball and scarf from episode 3.
_3=open('shots_e3.py').read(); exec(_3.split('\ndef proud')[0].replace('from plan_e3 import','from plan_e4 import')); exec(re.search(r"def spark\(.*?\n(?=def warm)",_3,re.S).group(0)); exec(re.search(r"def vil\(.*?\n(?=def around)",_3,re.S).group(0) if False else _3[_3.index('pw1=cv2.resize'):_3.index('def around(')])
from PIL import Image,ImageDraw,ImageFont; TTF='baloo.ttf'
@lru_cache(8)
def nap(n):
    im=cv2.imread(f'cut/nap/{n}.png',-1).astype('f4'); im[...,:3]=np.clip(im[...,:3]*np.array(G['pebble'],'f4'),0,255)*im[...,3:]/255; return im
PS=(290,262)
def peb(c,x,y,s,t,face=None,rot=0,sh=True): # Pebblepuff breathing; asleep unless a face is given
    q=math.sin(t*1.9); f=face or ('snore' if q>.25 else 'sleep')
    if sh: c.shadow(x,y-18,112*s,12*s)
    c.put(nap(f),x,y,s,src=PS,sy=1+.022*q,rot=rot)
def pebf(c,i,x,y,s,rot=0,sy=1.,sh=True):
    if sh: c.shadow(x,y-18,112*s,12*s)
    c.put(fr('pebble',i),x,y,s,src=PS,rot=rot,sy=sy)
@lru_cache(40)
def glyph(ch,size,col):
    f=ImageFont.truetype(TTF,size); wd=size*(1+len(ch)); im=Image.new('L',(wd,size*2)); ImageDraw.Draw(im).text((wd//2,size),ch,font=f,fill=255,anchor='mm',stroke_width=0); a=np.array(im,'f4'); o=Image.new('L',(wd,size*2)); ImageDraw.Draw(o).text((wd//2,size),ch,font=f,fill=255,anchor='mm',stroke_width=max(2,size//11)); b=np.array(o,'f4')
    rgb=np.array(col,'f4')*(a[...,None]/255)+np.array((60,40,70),'f4')*(1-a[...,None]/255); return np.dstack([rgb*b[...,None]/255,b])
def word(c,ch,x,y,size,col=(214,244,255),rot=0,op=1.,sc=1.): g=glyph(ch,int(size),col); c.put(g,x,y,sc,src=(g.shape[1]/2,g.shape[0]/2),rot=rot,op=op)
def zz(c,x,y,t,s=1.):
    for k in range(3): u=(t*.33+k/3)%1; word(c,'z' if k!=2 else 'Z',x+70*s*u+16*math.sin(u*7+k),y-150*s*u,64,rot=.25*math.sin(u*6),op=min(1,u*5)*min(1,(1-u)*3),sc=(.45+.75*u)*s)
def dusk(c,u): # evening light
    if u>0: g=np.linspace(0,1,H)[:,None,None]; k=np.array([1.02,.74,.66],'f4')*(1-g*.12); c.im=c.im*(1-u+u*k)
def glow(c,x,y,r,op):
    yy,xx=np.mgrid[0:H,0:W].astype('f4'); L=np.exp(-((xx-x)**2+(yy-y)**2)/(2*r*r))[...,None]*op; c.im=c.im*(1-L)+L*np.array([150,225,255],'f4')
def bigb(c,x,y,R,t):
    yy,xx=np.mgrid[0:H,0:W].astype('f4'); d=np.hypot(xx-x,yy-y)/R; a=np.clip((1-d)*R/1.5,0,1); th=np.arctan2(yy-y,xx-x); rim=a*(np.clip(d,0,1)**7)*.75+a*.07
    col=np.stack([200+55*np.sin(th*2+t),205+50*np.sin(th*2+2.1+t),215+40*np.sin(th*2+4.2+t)],-1); c.im=c.im*(1-rim[...,None])+col*rim[...,None]
    L=np.zeros((H,W),'u1'); cv2.ellipse(L,(int(x-R*.45),int(y-R*.5)),(int(R*.2),int(R*.09)),-42,0,360,235,-1,cv2.LINE_AA); cv2.circle(L,(int(x+R*.5),int(y+R*.55)),int(R*.05),200,-1,cv2.LINE_AA); l=cv2.GaussianBlur(L,(0,0),1.5).astype('f4')[...,None]/255; c.im=c.im*(1-l)+255*l
def gig(c,i,x,y,s,t): c.put(fr('giggle',i),x,y,s,src=(310,360)); cloud2(c,x,y-4,t,s)
def rays(c,x,y,t,r0,r1,n=11): # a loud noise
    L=np.zeros((H,W),'u1')
    for k in range(n): a=-math.pi*(.08+.84*k/(n-1)); q=r0+(r1-r0)*(.5+.5*math.sin(t*20+k*1.7))*.35; cv2.line(L,(int(x+q*math.cos(a)),int(y+q*math.sin(a))),(int(x+(q+(r1-r0)*.5)*math.cos(a)),int(y+(q+(r1-r0)*.5)*math.sin(a))),255,11,cv2.LINE_AA)
    l=L.astype('f4')[...,None]/255*.9; c.im=c.im*(1-l)+np.array([150,226,255],'f4')*l
def shake(c,k,t):
    if k>.3: c.im=cv2.warpAffine(c.im,np.array([[1,0,k*math.sin(t*61)],[0,1,k*math.cos(t*53)]],'f4'),(W,H),borderMode=cv2.BORDER_REPLICATE)
def scr(t,say,k=0): return tk(t,say,k)
# ---- shots
def yawn(t,d,say):
    c=bg(1.4+.02*t,640,392,3.5); y=702; f='half' if t<.55 or say[0][1]-.15<t<say[0][2]-.1 and int(t*7)%3 else 'yawn' if t<1.8 else None
    if say[0][1]<=t<say[0][2] and f is None: f='half'
    s=2.35*(1+.03*math.sin(3.14*min(1,max(0,(t-.55)/1.2)))); peb(c,640,y,s,t if t>say[0][2] else 0,f,rot=.02*math.sin(t*1.4)); 
    if t>say[0][2]+.1: zz(c,830,330,t)
    return c
def hide(t,d,say):
    c=bg(1.34+.015*t,640,396,3); gig(c,pp(t,0,46,.8),230,505+bob(t,10,2.3),1.12,t); h=lambda p:abs(math.sin(t*6+p))*12*(1 if t>say[0][2] else 0); c.shadow(1010,680,160,17); c.put(fr('chilly',pp(t,2,38,.9)),1010,698-h(1),1.75,src=(330,308)); c.shadow(610,686,200,20); munch(c,lips(t,say,0,2,30,(8,20),.9),610,704-h(0),1.85); return c
def count(t,d,say):
    c=bg(1.5+.015*t,640,385,4); gig(c,pp(t,64,94,.7),640,640+bob(t,9,2.3),1.65,t); a,b=say[0][1],say[0][2]
    for k,(n,x,q) in enumerate((('1',250,(120,150,250)),('2',1040,(150,215,120)),('3',250,(110,205,250)))):
        w=a+(b-a)*(.50+.17*k); u=t-w
        if u>0: word(c,n,(210,1075,1075)[k],(210,210,470)[k],190,q,rot=.1*math.sin(t*3+k),sc=back(u/.35))
    return c
def runh(t,d,say):
    c=run(400+t*520,1.45,235,20); y=690-abs(math.sin(t*8))*8; c.shadow(640,682,220,20); cubw(c,25+int(t*24)%34,640,y,2.3); return c
def tub(t,d,say):
    c=bg(1.36+.015*t,640,396,3); j=ez((t-.35)/.55); y=250+(560-250)*j*j if t<.9 else 560+10*math.exp(-(t-.9)*4)*math.sin((t-.9)*18)+40*ez((t-say[0][2]-.1)/.5)
    c.shadow(640,682,330,28); tubscene(c,'tub0',640,770,1.0,lambda:c.put(fr('splash',lips(t,say,0,6,48,(6,20),1.)),640,y,1.45,src=(340,300)))
    if .85<t<1.6:
        u=(t-.85)/.75; g=np.random.default_rng(3); L=np.zeros((H,W),'u1')
        for k in range(26): a=g.uniform(-2.7,-.44); v=g.uniform(260,560); cv2.circle(L,(int(640+g.uniform(-150,150)+math.cos(a)*v*u),int(440+math.sin(a)*v*u+620*u*u)),int(g.uniform(4,11)*(1-u*.5)),230,-1,cv2.LINE_AA)
        l=L.astype('f4')[...,None]/255*.8*(1-u); c.im=c.im*(1-l)+np.array([250,235,205],'f4')*l
    return c
def ballh(t,d,say):
    c=bg(1.36+.015*t,640,396,3); x=1250-560*ez(t/1.2); dn=ez((t-say[0][2]-.05)/.5); X=900-120*dn if t>say[0][2] else None; i=int(np.clip(20+t*20,20,60)); R=190
    if t<1.25: c.shadow(x+60,690,150,15); c.put(fr('chilly2',i),x+80,690,1.9,src=(330,296)); 
    else: c.shadow(850-190*dn,686,150,15); c.put(fr('chilly',chp(t,say,0)),850-190*dn,700+26*dn,1.85,src=(330,308))
    ball(c,520,676-R,R,.4+.03*math.sin(t*2)); return c
def tree(t,d,say):
    c=bg(1.95+.02*t,640,170,2.5); u=ez(t/1.7); x=1190-330*u+16*math.sin(t*1.7); y=560-285*u+bob(t,12,2.8); g=.35+.1*math.sin(t*5); glow(c,x,y-60,190,g); c.put(fr('sparkle',pp(t,0,60,1.)),x,y,1.35-.25*u,src=(300,180),flip=True)
    if t>1.5: # leaves close in front
        k=ez((t-1.5)/.7); z=1.95+.02*t; im=bg(z,640,170,0).im; yy,xx=np.mgrid[0:H,0:W].astype('f4'); n=18*np.sin(xx*.07)+14*np.sin(yy*.09+1); m=np.clip((yy-(y+20-70*k)+n)/6,0,1)*np.clip((250-np.hypot(xx-x,(yy-y))+n)/25,0,1)*k; c.im=c.im*(1-m[...,None])+im*m[...,None]; glow(c,x,y-40,150,.22+.08*math.sin(t*5))
    return c
def idea(t,d,say):
    c=bg(1.36+.015*t,640,396,3); peb(c,960,700,1.85,t); zz(c,1110,400,t,.8); x=-160+490*ez(t/1.1)
    if t<1.1: c.shadow(x,676,190,18); cubw(c,25+int(t*22)%34,x,690,1.95)
    else: c.shadow(350,678,200,19); munch(c,pp(t-1.1,34,50,.8),350,702,1.8)
    return c
def squeeze(t,d,say): # behind him, and pushing
    c=bg(1.4+.015*t,640,392,3.5); p=max(0,math.sin((t-1.4)*5.5))*(1 if 1.4<t<say[0][2]+.5 else 0); munch(c,pp(t,2,30,.9),820-14*p,640,1.8); peb(c,560-30*p,704,2.1,t,rot=-.10*p); zz(c,350,330,t,.8); return c
def stir(t,d,say):
    c=bg(1.5+.02*t,630,385,4); a,b=say[0][1],say[0][2]; dn=ez((t-.5)/.3)-ez((t-b-1.0)/.4); munch(c,pp(t,2,30,.6),850,640+190*dn,1.9); f='half' if a-.5<t<b+.5 else None; peb(c,590,712,2.4,t,f,rot=.05*math.sin((t-a)*5)*(1 if a<t<b else 0))
    if f is None and (t<a-.5 or t>b+.7): zz(c,350,330,t,.8)
    if t<.4: rays(c,590,300,t,190,260,5) if False else None
    return c
def ready(t,d,say):
    c=run(700+t*260,1.4,170,10); y=520+bob(t,14,2.4); gig(c,lips(t,say,0,0,46,(20,46),1.),640,y+60,1.6,t); return c
def find1(t,d,say):
    c=bg(1.36+.015*t,640,396,3); pop=back((t-.95)/.35) if t>.95 else 0; gx=250+80*ez(t/.9); c.shadow(760,682,320,28); tubscene(c,'tub0',760,770,.95,lambda:c.put(fr('splash',pp(t,6,48)),760,640-90*pop,1.4,src=(340,300))); gig(c,lips(t,say,0,0,46,(20,46),1.),gx,470+bob(t,10,2.4),1.15,t); return c
def find2(t,d,say):
    c=bg(1.36+.015*t,640,396,3); o=back((t-1.0)/.4) if t>1. else 0; gig(c,pp(t,58,98,.8) if t>1.1 else 30,1080,430+bob(t,10,2.4),1.0,t); x=560+180*o; c.shadow(x,686,150,15); c.put(fr('chilly',chp(t,say,0)),x,700,1.85,src=(330,308)); ball(c,400,676-190,190,.4); return c
def find3(t,d,say):
    c=bg(1.95+.02*t,640,170,2.5); x,y=850+10*math.sin(t*1.7),300+bob(t,10,2.8); glow(c,x,y-50,210,.42+.12*math.sin(t*6)); c.put(fr('sparkle',lips(t,say,0,0,118,(0,60),1.)),x,y,1.45,src=(300,180),flip=True); gig(c,pp(t,58,98,.8),330,600+bob(t,10,2.4),1.1,t); return c
def cheer(t,d,say):
    c=bg(1.44+.015*t,640,390,4); on=tk(t,say); a,b=say[0][1],say[0][2]; j=abs(math.sin((t-a)*7))*70*(1 if a-.1<t<b+.3 else 0); 
    if a<t<b+.1: rays(c,800,330-j*.6,t,270,390)
    munch(c,lips(t,say,0,0,14,(20,30),1.4),800,640-j,2.0); peb(c,540,708,2.2,t,'half' if t>a+.7 else None,rot=.03*math.sin(t*40) if t>a else 0); shake(c,5 if a<t<b else 0,t); return c
def wake(t,d,say):
    c=bg(1.5+.02*t,640,385,4); a=say[0][1]; h=170*max(0,math.sin(3.14*min(1,max(0,(t-.25)/.6)))); r=.12*math.sin(t*26)*(1 if t<a+.2 else .25); c.shadow(640,690,260-h*.6,26); c.put(nap('shock' if t<a or tk(t,say) and int(t*8)%2 else 'calm' if t<say[0][2] else 'half'),640,712-h,2.45,src=PS,rot=r)
    if .2<t<1.: rays(c,640,440-h,t,290,390,9)
    return c
def rollp(t,d,say):
    v=150+t*620; c=run(v,1.5,250,24); y=510-abs(math.sin(t*5.2))*70; c.shadow(850,664,150,16); c.put(roll_ball(t*9),850,y+10,1.5,src=(150,150)); c.shadow(370,690,210,17); cubw(c,25+int(t*28)%34,350,698-abs(math.sin(t*8))*10,1.75); gig(c,pp(t,0,46,1.),1110+20*math.sin(t*2),300+bob(t,12,3),.72,t)
    g=np.random.default_rng(6)
    for k in range(9): u=(t*1.5+k/9)%1; c.put(prop('puff'),760-420*u,650-70*u*g.uniform(.4,1),.08+.12*u,src=(300,168),rot=k+u*3,op=.5*(1-u))
    return c
def bubble(t,d,say):
    c=bg(1.36+.015*t,640,396,3); b=say[0][2]; hit=b+.25; i=lips(t,say,0,6,48,(6,20),1.); c.put(fr('splash',i),300,640+bob(t,9,2.5),1.7,src=(340,300)); R=205; g=ez((t-b+.2)/.45); 
    if t<hit+.35: x=1420-560*ez((t-hit+.75)/1.0); y=520-90*abs(math.sin(max(0,t-hit+.75)*5)); r=-t*9; rr=1
    else: rr=0
    fl=ez((t-hit-.2)/1.6); bx,by=560+300*g,470-110*fl+bob(t,8,2.)
    if rr:
        if t>hit-.75: c.shadow(x,672,140,14); c.put(roll_ball(r),x,y,1.35,src=(150,150))
        if g>0: bigb(c,bx,by,max(4,R*g),t)
    else: c.shadow(bx,674,150,13,.3); c.put(nap('half'),bx,by+165,1.62,src=PS,rot=.1*math.sin(t*2.2)); bigb(c,bx,by,R,t)
    return c
def tired(t,d,say):
    c=bg(1.55+.02*t,640,380,5); a,b=say[0][1],say[0][2]; f='yawn' if .1<t<a-.15 else 'snore' if a<=t<b and int(t*8)%2 else 'half'; peb(c,640,718,2.6,t*.8,f,rot=.02*math.sin(t*1.3)); return c
def sorry(t,d,say):
    c=bg(1.38+.012*t,640,400,3); c.shadow(400,682,260,25); c.put(fr('cubF',pl(t,30,100,.5)),400,702,1.0,src=(430,700)); peb(c,930,702,1.95,t*.8,'half'); return c
def quiet(t,d,say):
    c=bg(1.45+.015*t,640,388,4); gig(c,lips(t,say,0,0,46,(30,46),.8),600,625+bob(t,8,2.),1.6,t); c.put(fr('sparkle',pp(t,0,28)),1040,300+bob(t,12,2.6),1.1,src=(300,180))
    if .3<t<say[0][1]+.1: word(c,'Ssst!',1010,520,110,(214,244,255),rot=-.08,sc=back((t-.3)/.3)*.9,op=min(1,(say[0][1]+.1-t)*5))
    return c
def tiptoe(t,d,say):
    c=bg(1.3+.01*t,640,400,2.5); peb(c,920,640,1.6,t); zz(c,1050,380,t,.75); st_=t*1.7; hp=lambda p:abs(math.sin(st_*3.14+p))*26; x=-60+130*(math.floor(st_)+ez((st_%1)/.6)); x2=x-330
    c.shadow(x,694,170,15); cubw(c,25+int(st_*9)%34,x,706-hp(0),1.65); c.shadow(x2,694,120,12); c.put(fr('chilly',2),x2,712-hp(.5),1.4,src=(330,308),rot=.08*math.sin(st_*3.14)); gig(c,pp(t,0,46,.6),215,212+bob(t,5,2.),.58,t); return c
def cover(c,x,y,s,t,u=1.): # the striped scarf, wide as a blanket, tucked around him from the tummy down
    q=1+.022*math.sin(t*1.9); dy=-620*(1-u); P=[(x+a*s,y-(30+.0011*a*a)*s*q+dy) for a in (-125,-85,-42,0,42,85,125)]; W_,B_=C(np.full((H,W,3),255,'f4')),C(np.zeros((H,W,3),'f4'))
    for k in (W_,B_): knit(k,P,90*s,1.,stripe=27*s,fringe=False)
    m=C(np.zeros((H,W,3),'f4')); f=np.zeros_like(nap('sleep')); f[...]=nap('sleep')[...,3:]; m.put(f,x,y+3*s+dy,s*1.035,src=PS,sy=q); m=(m.im[...,0]>120).astype('u1'); pt=cv2.findNonZero(m); m=m*0; (cv2.fillConvexPoly(m,cv2.convexHull(pt),1) if pt is not None else None)
    al=np.clip(1-(W_.im-B_.im).mean(-1)/255,0,1)*m; al=cv2.GaussianBlur((al>.75).astype('f4'),(0,0),1.); d=cv2.distanceTransform((al>.5).astype('u1'),cv2.DIST_L2,5); sh=(.62+.38*np.clip(d/(20*s),0,1)**.6)[...,None]
    sd=cv2.GaussianBlur(al,(0,0),9)[...,None]*.35; sd=np.roll(sd,-6,0); c.im=c.im*(1-sd*(1-al[...,None])); c.im=c.im*(1-al[...,None])+B_.im*1.06*sh*al[...,None]
def blanket(t,d,say):
    c=bg(1.42+.015*t,640,390,4); dusk(c,.25*ez(t/d)); peb(c,760,706,2.2,t); cover(c,760,706,2.2,t,ez((t-.5)/1.1)); zz(c,960,350,t,.85); c.shadow(300,684,150,15); chill(c,chp(t,say,0),1,300,700,1.85); return c
def dim(t,d,say):
    c=bg(1.42+.015*t,640,390,4); u=ez((t-.8)/2.4); x,y=360,330+bob(t,12,2.4); peb(c,850,706,2.1,t); cover(c,850,706,2.1,t); S=C(np.zeros((H,W,3),'f4')); dusk(c,.25+.6*u); glow(c,x,y-20,230,.5-.36*u); im=fr('sparkle',lips(t,say,0,0,118,(0,60),1.)).copy(); im[...,:3]*=1-.34*u; c.put(im,x,y,1.7,src=(300,180)); zz(c,1030,370,t,.8); return c
def sleepy(t,d,say):
    c=bg(1.55+.015*t,640,380,5); peb(c,985,712,2.0,t); cover(c,985,712,2.0,t); i=pp(t,46,56,.6) if t<.5 else int(np.clip(11+(t-.5)*8,11,34)) if t<2.6 or t>say[0][2] else pp(t,14,34,.8); c.put(fr('cubB',i),470,764+bob(t,4,1.6),1.18,src=(480,610)); dusk(c,.8); glow(c,150,170,170,.16+.03*math.sin(t*2)); zz(c,1130,370,t,.8)
    return c
def fresh(t,d,say):
    c=bg(1.42+.02*t,640,390,3.5); h=abs(math.sin((t-.3)*5))*46*(1 if t>.5 else 0); c.im=c.im*np.array([.94,1.03,1.07],'f4'); c.shadow(640,690,240-h,24); pebf(c,lips(t,say,0,3,24,(10,24),1.1),640,708-h,2.4,rot=.05*math.sin(t*5),sy=1+.04*math.sin((t-.3)*10),sh=False); q=np.random.default_rng(5)
    for k in range(14): u=(t*.7+k/14)%1; spark(c,q.uniform(330,950),620-330*u,11*(1-u)+3,1-u)
    return c
def lesson(t,d,say):
    c=bg(1.38+.012*t,640,396,3); pebf(c,pp(t,3,24,.7),930,700,1.9); c.shadow(400,684,205,20); munch(c,lips(t,say,0,2,30,(8,20),.9),400,704,1.9); return c
def bye(t,d,say):
    c,m=vil(1.06-.006*t,640,372); h=lambda p:abs(math.sin(t*5+p))*8*tk(t,say); gig(c,pp(t,58,100,.8),235,405+bob(t,8,2.2),.95,t); c.put(fr('sparkle',pp(t+.4,0,118)),1060,240+bob(t,12,2.8),1.05,src=(300,180),flip=True)
    c.put(fr('splash',pp(t+.3,6,48)),1075+bob(t,5),610+bob(t,7,2.5),1.3,src=(340,300)); c.shadow(330,680,150,16); munch(c,pp(t,2,30,.8),330,698,1.45); c.shadow(838,680,130,14); c.put(fr('chilly',pp(t+.5,0,38)),838,698-h(2),1.5,src=(330,308)); pebf(c,pp(t,3,24,.8),600,706-h(1),1.55); return c
SH3=[globals()[n] for n,_,_ in SHOTS]
