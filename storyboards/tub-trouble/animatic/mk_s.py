# builds shots_s.py: the Episode 1 shots with calmer action
a=open('shots.py').read(); b=open('shots3.py').read()
def r(s,x,y,c=1): assert s.count(x)>=1,x; return s.replace(x,y)
# trot: steady feet
a=r(a,"y1=b[:,0].max(); xm=np.median(b[:,1]);","y1=sm('ty',b[:,0].max(),.06); xm=sm('tx',np.median(b[:,1]),.10);")
a=r(a,"y=np.argmax(m.any(1)); x=np.argwhere(m[y+4]).mean();","y=sm('hy',np.argmax(m.any(1))); x=sm('hx',np.argwhere(m[int(y)+4]).mean());")
a=r(a,"ys=np.argmax(row.any(1)); xs=np.argwhere(row[ys+30]).mean();","ys=sm('gy',np.argmax(row.any(1))); xs=sm('gx',np.argwhere(row[int(ys)+30]).mean());")
a=r(a,"hop=abs(math.sin((t-1.1)*7))*10","hop=abs(math.sin((t-1.1)*5))*6")
a=r(a,"p=ez((t-.7)/.5); f=ez((t-1.6)/2.0)","p=ez((t-.6)/.9); f=ez((t-1.7)/2.6)")
# swell: curious, then delighted. No fright, no shaking
i=a.index("def s6("); j=a.index("def friends("); a=a[:i]+'''def notail(im): # the tail stays under the foam
    im=im.copy(); im[430:,:330]=0; return im
def s6(t,d):
    c=bg(1.5-.02*t,640,395,3); c.shadow(640,690,450,30); g=ez((t-1.6)/3.2); X,Y,s=640,772,1.12; q=pp(t,0,34,.7) if t<2.2 else pp(t-2.2,46,79,.7); b=bob(t,4,1.6)
    def cub(z):
        z.put(notail(fr('cubB',pp(t,40,79,.7))),615,478-92*g+b,.80-.10*g,src=(440,620))
    k=C(c.im.copy()); tubscene(c,'tub1',X,Y,s,lambda:cub(c))
    if g>0: tubscene(k,'tub2',X,Y,s,lambda:cub(k)); c.im=grow(c.im,k.im,g)
    c.bub(t,6,26,(120,150,1180,640),45); return c
'''+a[j:]
# foam mountain: Munchkin rises slowly, beaming
i=a.index("def s7("); j=a.index("def s8("); a=a[:i]+'''def s7(t,d):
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
'''+a[a.index("def s11("):]
a=r(a,"b=bob(t,5,5); k=pp(t+.3,50,79,.9)","b=bob(t,4,1.8); k=pp(t+.3,50,79,.75)")
# new shots
b=r(b,"int(np.clip(44+t*17,44,122))","float(np.clip(44+t*9,44,74))"); b=r(b,"j=3*math.sin(t*9)*(1 if tk(t,say) else .3)","j=2*math.sin(t*2.2)")
b=r(b,"def pour(t,d,say): return s4(t if t<3.6 else 3.6+(t-3.6)*.4,4)","def pour(t,d,say): return s4(t if t<3.6 else 3.6+(t-3.6)*.4,4)")
b=r(b,"def swell(t,d,say): return s6(t if t<1.5 else 1.5+(t-1.5)*2.5/(d-1.5),4)","def swell(t,d,say): return s6(t,d)")
b=r(b,"    return s7(t*.72 if t<1.9 else 1.37+(t-1.9),5)","    LIPG[0]=lambda t:pp(t,0,46,.9) if tk(t,say) else pp(t,24,46,.4)\n    return s7(t,d)")
b=r(b,"(20,0,1260,700),(.09,.17),190)","(20,0,1260,700),(.09,.17),85)"); b=r(b,"(40,0,1240,640),(.04,.09))","(40,0,1240,640),(.04,.09),60)")
b=r(b,"def slide(t,d,say): return s8(t,4)","def slide(t,d,say): return s8(t,d)"); b=r(b,"def ride(t,d,say): return s9(t,5)","def ride(t,d,say): return s9(t,d)"); b=r(b,"def bonk(t,d,say): return s10(t,4)","def bonk(t,d,say): return s10(t,d)")
i=b.index("def run("); j=b.index("def roll("); b=b[:i]+'''def run(dist,z=1.45,y0=230,blur=17): return pan(dist,z,y0,3)
def warn(t,d,say):
    c=run(600+t*120,1.5,120); x=640+30*math.sin(t*.9); y=560+bob(t,13,1.8); c.put(fr('giggle',pp(t,0,46,.9) if tk(t,say) else pp(t,24,46,.4)),x,y,1.45,src=(310,360),rot=.02*math.sin(t*1.5))
    for k,(dx,dy,q) in enumerate(((-190,14,.46),(190,8,.48),(-96,34,.58),(100,38,.56),(0,50,.62))): c.put(prop('puff'),x+dx,y+dy,q,src=(300,168),rot=k*1.4)
    c.bub(t,36,16,(60,80,1220,620),36); return c
'''+b[j:]
i=b.index("    v=t-go; a=ez(v/.35)"); j=b.index("def roll_ball("); b=b[:i]+'''    v=t-go; s=max(0,v-.6*(1-math.exp(-v/.6))); a=ez(v/.7); c=run(300+s*300,1.5,250); hop=abs(math.sin(s*3.2))*9*a; c.shadow(640,655,200,22); r=s*3.6; w=ez(v/.45)
    if w<1: c.put(fr('pebble',pp(t,0,4,.25)),640,676,2.1,src=(290,262))
    if w>0: c.put(roll_ball(r),640,478-hop,1.75,src=(150,150),op=w)
    g=np.random.default_rng(6)
    for k in range(8): u=(v*.8+k/8)%1; c.put(prop('puff'),520-u*360,650-70*math.sin(u*3.1)*g.uniform(.2,1),.09*g.uniform(.6,1.3),src=(300,168),rot=u*2,op=math.sin(u*3.14)*a)
    return c
'''+b[j:]
i=b.index("    fs=RB; i=int("); j=b.index("RB=list("); b=b[:i]+'''    q=(r/6.2832*len(RB))%len(RB); i=int(q); w=q-i
    def one(k):
        f=fr0('pebble2',RB[k%len(RB)]); z=np.argwhere(f[...,3]>120); y0,x0=z.min(0); y1,x1=z.max(0); k_=2*105/max(y1-y0,x1-x0); M=np.array([[k_,0,150-(x0+x1)/2*k_],[0,k_,150-(y0+y1)/2*k_]],'f4'); return cv2.warpAffine(f,M,(300,300),flags=cv2.INTER_AREA)
    A,B=ball1(i%len(RB),one),ball1((i+1)%len(RB),one)
    if i==len(RB)-1: return A*(1-w)+B*w
    return between(A,B,flow(A,B),flow(B,A),w) if w>.02 else A
_BC={}
def ball1(i,one):
    if i not in _BC: _BC[i]=one(i)
    return _BC[i]
'''+b[j:]
b=b.replace("from plan3 import","from plan_s1 import")
open('shots_s.py','w').write(a+'\n'+b)
