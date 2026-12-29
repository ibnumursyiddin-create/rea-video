def cubin(c,n,i,x,rimy,s,sx,sy,rot=0.): c.put(fr(n,i),x,rimy,s,src=(sx,sy),rot=rot)
def bott(c,x,y,s,rot=0.): c.put(prop('bottle'),x,y,s,src=(450,245 if rot<-.2 or rot>.2 else 440),rot=rot)
def bob(t,a=8,w=2.2,p=0): return a*math.sin(t*w+p)
def s1(t,d):
    if t<2.4: # trots in, wide
        z=1+.05*t/2.4; c=bg(z,640,370); u=t/2.4; x=130+330*u; c.shadow(870,640,250,24,.6); tubb(c,'tub0',870,655,.66); c.shadow(1145,648,40,8); bott(c,1145,654,.28)
        i=pl(t,0,59); c.shadow(x,612,115,16); im=fr('cubA',i); b=np.argwhere(im[...,3]>90); y1=b[:,0].max(); xm=np.median(b[:,1]); c.put(im,x,618,1.05,src=(xm,y1)); return c
    v=t-2.4; z=1.42+.05*v; c=bg(z,560,400,3); c.put(fr('cubB',pp(v+.1,38,79)),560,452,.84*(1+.02*v),src=(500,545)); tubb(c,'tub0',620,866,1.0*(1+.012*v)); bott(c,1100,660,.62); return c
def s2(t,d):
    z=1.22+.02*t; c=bg(z,650,410,2); c.put(fr('cubC',pp(t,0,34,.55)),420,372,.6,src=(490,548)); c.shadow(470,650,280,24,.6); tubb(c,'tub0',470,664,.70)
    talk=1.1<t<4.9; i=pp(t,3,22,.9) if talk else pp(t,0,4,.3); c.shadow(985,648,170,20); im=fr('pebble',i); hop=abs(math.sin((t-1.1)*7))*10*math.exp(-(t-1.1)*2) if t>1.1 else 0; c.put(im,985,664-hop,1.55,src=(290,262)); c.shadow(745,684,44,9); bott(c,745,690,.36); return c
def s3(t,d):
    z=1.6+.05*t; c=bg(z,600,390,5); c.put(fr('cubC',pl(t,40,122,.86)),560,560,1.0+.02*t,src=(500,560)); tubb(c,'tub0',620,1172,1.5); bott(c,1010,600,.98,.04*math.sin(t*3)); return c
def s4(t,d):
    p=ez((t-.7)/.5); f=ez((t-1.6)/2.0); c=bg(1.42+.03*t,600,395,3); c.put(fr('cubD',pp(t,0,26,.8)),470,452,.86,src=(500,545))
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
    m=fr('cubB',i)[...,3]>150; y=np.argmax(m.any(1)); x=np.argwhere(m[y+4]).mean(); c.put(prop('hat'),610+(x+175-430)*.78,478+b+(y+30-620)*.78,.2,src=(400,330))
def s5(t,d):
    c=bg(1.42+.03*t,640,395,3); c.shadow(640,690,430,30); i=pl(t,3,38,.9) if t<1.4 else pp(t-1.4,40,79,.8)
    b=bob(t,5); tubscene(c,'tub1',640,772,1.12,lambda:(c.put(fr('cubB',i),610,478+b,.78,src=(430,620)),hat5(c,i,b) if t>1.4 else None)); c.bub(t,5,26,(120,150,1180,640),55); return c
def s6(t,d):
    c=bg(1.5-.05*t,640,395,3); c.shadow(640,690,450,30); g=ez((t-1.4)/1.6); i=pl(t,2,34,.9) if t<1.5 else pl(t-1.5,3,13,.4)
    n='cubC' if t<1.5 else 'cubE'; j=3*math.sin(t*50)*g; s=1.12
    def cub(): c.put(fr(n,i),610+j,480-34*g,.80,src=(420,620))
    base='tub1'; k=C(c.im.copy()); tubscene(c,'tub1',640+j,772,s,cub)
    if g>0: c2=c; c=k; tubscene(c,'tub2',640+j,772,s,cub); c.im=grow(c2.im,c.im,g)
    c.bub(t,6,28,(120,150,1180,640),75); return c
def friends(c,t,dy=0):
    pass
def cloud(c,x,y,t):
    for k,(dx,dy,q) in enumerate(((-95,6,.24),(95,4,.25),(-48,16,.30),(50,18,.29),(0,24,.32))): c.put(prop('puff'),x+dx,y+dy,q,src=(300,168),rot=k*1.4)
def s7(t,d):
    u=back((t-1.0)/.55); w=ez((t-1.0)/.35); c=bg(1.10-.05*ez(t/2),640,380,1); X,Y,S=640,645,.62
    c.put(fr('sparkle',pp(t,0,118)),260+bob(t,14),200+bob(t,16,2.9),1.05,src=(300,180)); 
    c.shadow(1110,628,130,16); c.put(fr('pebble',pp(t,0,3,.3)),1110,640,1.12,src=(290,262))
    c.put(fr('splash',pp(t,0,50)),95+bob(t,6),470+bob(t,9,2.4),.95,src=(370,290)); c.put(fr('giggle',pp(t,20,75)),930,430+bob(t,10,2.2),.74,src=(310,360)); cloud(c,930,428+bob(t,10,2.2),t) 
    c.shadow(X,Y-12,360,26)
    def cub(): 
        if t<1.0: c.put(fr('cubE',pp(t,6,12,.4)),620,455,.5,src=(420,600))
        else: c.put(fr('cubE',pp(t-1,31,47,.5)),640,470-175*u+bob(t,6,9),.5,src=(400,560))
    if w<1: k=C(c.im.copy()); tubscene(c,'tub2',X,Y,S,cub)
    if w>0:
        a=c if w>=1 else k; tubb(a,'tub3',X,Y,S*(.75+.25*u)); cub_=cub(); 
        if w<1 and False: pass
        im=a.im
        if w>=1: c.put(fr('cubE',pp(t-1,31,47,.5)),640,470-175*u+bob(t,6,9),.5,src=(400,560))
        else: a.put(fr('cubE',31),640,470-175*u,.5,src=(400,560))
        tubb(a,'tub3',X,Y,S*(.75+.25*u),True); c.im=grow(c.im,a.im,w) if w<1 else a.im
    for k in range(11): c.put(prop('puff'),X-290*w+58*w*k,640+(k*7%5)*4,.26*w+.01,src=(300,190),rot=k*1.3) if w>.05 else None
    c.shadow(250,640,95,12); c.put(fr('chilly',pp(t,0,32)),250,652,1.12,src=(330,308)); c.bub(t,7,36,(60,40,1220,560),60,(8,34)); return c
def s8(t,d):
    go=ez((t-.7)/.6); dist=max(0,t-.9)*620; c=bg(1.55,640,430,3); M=np.float32([[1,0,0],[0,1,0]]); # background streams past
    p=plate(3); z=1.5; off=(dist*.55)%(W*z*2); wide=np.hstack([p,p[:,::-1]]); wide=cv2.resize(wide,None,fx=z,fy=z) if z!=1 else wide; wide=np.hstack([wide,wide[:,:W]]); y0=int(250); c=C(wide[y0:y0+H,int(off):int(off)+W].copy())
    if go>.5: c.im=cv2.blur(c.im,(int(1+34*go),1))
    tr=prop('trail'); 
    if t>.9: c.put(tr,640-60-900+0,735,1.0+.0,src=(800,620)); c.put(tr,-200-(dist%700)+300,742,1.05,src=(800,620))
    j=9*math.sin(t*38)*go; r=-.10*go+.03*math.sin(t*21)*go; X=700; c.shadow(X,690,380,26); i=pp(t,6,12,.4) if t<.8 else pp(t-.8,30,48,.6)
    tubscene(c,'tub2',X,745+j,1.02,lambda:c.put(fr('cubE',i),X-10,470+j,.88,src=(410,590),rot=r),rot=r); 
    g=np.random.default_rng(1)
    if t>1: 
        for k in range(12): q=(t*1.6+k/12)%1; c.put(prop('puff'),X-330-q*560,700-240*math.sin(q*3.1)*g.uniform(.3,1),.16+.12*g.uniform(0,1),src=(300,168),rot=q*4,op=1-q*.6)
    c.bub(t,8,20,(40,200,700,640),40); return c
def s9(t,d):
    # Chillybean's own belly slide, now on the foam trail
    dist=t*430; p=plate(3); z=1.45; wide=np.hstack([p,p[:,::-1]]); wide=cv2.resize(wide,None,fx=z,fy=z); wide=np.hstack([wide,wide[:,:W]]); off=int((3000-dist*.5)%(W*z*2)); c=C(wide[230:230+H,off:off+W].copy()); c.im=cv2.blur(c.im,(17,1))
    tr=prop('trail'); q=(dist)%1500
    c.put(fr('splash',pp(t,46,92,.9)),1080+bob(t,8),360+bob(t,16,5),1.05,src=(370,200))
    for k in (-1,0,1): c.put(tr,640+q+k*1500,650,1.0,src=(800,480))
    c.put(fr('chilly2',pp(t,0,70)),560+60*math.sin(t*.9),672+bob(t,7,6),1.75,src=(330,296),rot=.03*math.sin(t*4))
    for k in (-1,0,1): c.put(tr,300+q+k*1500,765,1.15,src=(800,480))
    g=np.random.default_rng(4)
    for k in range(12): u=(t*1.4+k/12)%1; c.put(prop('puff'),800+u*480,650-150*math.sin(u*3.1)*g.uniform(.3,1),.10+.09*g.uniform(0,1),src=(300,168),rot=u*4,op=1-u*.6)
    c.bub(t,9,26,(60,80,1220,620),60); return c
def s10(t,d):
    hit=.9; u=min(1,t/hit); X=-330+870*u if t<hit else 540-26*math.sin(min(1,(t-hit)*3)*3.14); sh=14*math.exp(-(t-hit)*6)*math.sin((t-hit)*60) if t>hit else 0; c=bg(1.3,640+sh,405+sh*.6,2)
    c.put(prop('trail'),X-1050,690,1.0,src=(800,480)); c.shadow(985,652,180,20); sq=1-.12*math.exp(-(t-hit)*7)*math.cos((t-hit)*22) if t>hit else 1
    c.shadow(X,652,340,26); r=.09*u if t<hit else .09*math.exp(-(t-hit)*4)*math.cos((t-hit)*12); y=668
    i=pp(t,30,48,.7) if t<1.9 else pl(t-1.9,20,60,.6); n='cubE' if t<1.9 else 'cubF'
    tubscene(c,'tub2',X,y,.92,lambda:c.put(fr(n,i),X-5,330 if n=='cubE' else 300,.74,src=(410,460) if n=='cubE' else (490,450),rot=r),rot=r)
    c.put(fr('pebble',0 if t<hit else pp(t-hit,0,4,.2)),985+(18*math.exp(-(t-hit)*5) if t>hit else 0),672,1.6,src=(290,262),sy=sq)
    if t>hit:
        g=np.random.default_rng(3); v=t-hit
        for k in range(16): a=g.uniform(-2.8,-.3); sp=g.uniform(420,900); c.put(prop('puff'),810+math.cos(a)*sp*v,420+math.sin(a)*sp*v+900*v*v,.14+.16*g.uniform(0,1),src=(300,168),rot=v*g.uniform(-5,5))
    c.bub(t,10,22,(60,120,1220,620),60); return c
def s11(t,d):
    c=bg(1.38+.02*t,600,415,3); i=pl(t,4,100,.52) if t<7.6 else 100; c.shadow(430,668,260,26); c.put(fr('cubF',i),430,682,.98,src=(430,700))
    c.shadow(960,650,190,22); talk=4.75<t<7.4; pi=pp(t,3,22,.9) if talk else pp(t,0,3,.25); c.put(fr('pebble',pi),960,668,1.75,src=(290,262)); hb=bob(t,2,5) if talk else 0
    return hats(c,t,i,hb)
def hats(c,t,i,hb):
    im=fr('cubF',i); b=np.argwhere(im[200:300 if False else 260,:,3]>150); 
    row=im[...,3]>150; ys=np.argmax(row.any(1)); xs=np.argwhere(row[ys+30]).mean(); x=430+(xs-430)*.98; y=682+(ys+14-700)*.98
    c.put(prop('hat'),x,y,.30,src=(400,330)); c.put(prop('hat'),955,668-(262-52)*1.75+10+hb,.36,src=(400,330)); c.bub(t,11,12,(60,120,1220,560),40,(6,18)); return c
def s12(t,d):
    c=bg(1.14-.05*ez(t/3),640,385,1); y=640
    c.put(fr('sparkle',pp(t+.4,0,118)),1120+bob(t,10),225+bob(t,14,2.8),1.0,src=(300,180),flip=True)
    c.put(fr('giggle',pp(t,0,44,.9)),255,395+bob(t,10,2.2),.80,src=(310,360)); cloud(c,255,393+bob(t,10,2.2),t); c.shadow(640,y-6,300,24,.6)
    b=bob(t,5,5); k=pp(t+.3,50,79,.9)
    def cub(): c.put(fr('cubB',k),640,y-265+b,.60,src=(500,600))
    tubscene(c,'tub1',640,y+18,.80,cub)
    c.shadow(1010,y+4,140,16); c.put(fr('pebble',pp(t,3,24,.8)),1010,y+16,1.3,src=(290,262))
    c.shadow(350,y+34,105,13); c.put(fr('chilly',pp(t+.6,0,36)),350,y+48,1.3,src=(330,308)); c.put(fr('splash',pp(t+.3,6,48)),110+bob(t,6),y-120+bob(t,9,2.5),1.05,src=(370,290)); c.bub(t,12,34,(60,40,1220,560),50,(6,28)); return c
SH=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12]
