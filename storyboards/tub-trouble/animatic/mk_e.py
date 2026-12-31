# builds plan_sN.py and shots_seN.py (N=2,3,4): the later episodes with calmer action, no shaking, no pose jumps
def rr(s,L):
    for x,y in L: assert x in s,x[:70]; s=s.replace(x,y)
    return s
# ---- plans
D={2:('want','smell','okay'),3:('praise','who','light'),4:('stir','ready','tired')}
import re
for e in(2,3,4):
    p=open(f'plan_e{e}.py').read(); p=rr(p,[(f'from script_e{e} import',f'from script_s{e} import'),(f"""{{'vo3' if q[0]=='n' else 'vb1' if q[:2]=='h1' else 'vb{e}'}}""",f"""{{'vs1' if q[0]=='n' or q[:2]=='h1' else 'vs{e}'}}"""),("max(3.2,.4+dur(f'n{i}')+.6)","max(3.2,.35+dur(f'n{i}')+.45)")])
    for n in D[e]: p,c=re.subn(r"\('%s',[\d.]+,\[(\([^)]*\),?)*\]\),?\s*"%n,'',p); assert c==1,(e,n)
    open(f'plan_s{e}.py','w').write(p)
# ---- shared helpers
e2=rr(open('shots_e2.py').read(),[('from plan_e2 import','from plan_s2 import'),
 ("def swing(t,a,b,sp): u=(t*sp)%(2*(b-a)); return a+(u if u<b-a else 2*(b-a)-u)","def swing(t,a,b,sp): return a+(b-a)*(.5-.5*math.cos(t*sp*2.6/(b-a)))"),
 ("""    im=cv2.imread(f'up/{n}/{int(np.clip(i,0,119)):04d}.png').astype('f4'); return""","""    im=fullf(n,int(round(np.clip(i,0,118)*16))); return"""),
 ("cv2.fillPoly(k,[np.array([m(*p) for p in TBL],int)],255)","cv2.fillPoly(k,[(np.array([m(*p) for p in TBL])*16).astype(int)],255,cv2.LINE_AA,4)"),
 ("cv2.ellipse(k,(int(p[0]),int(p[1])),(int(69*z),int(25*z)),0,0,360,255,-1)","cv2.ellipse(k,(int(p[0]*16),int(p[1]*16)),(int(69*z*16),int(25*z*16)),0,0,360,255,-1,cv2.LINE_AA,4)"),
 ("x=640+520*g**2.2-40*math.sin(min(1,g*2.5)*3.14)","x=640+260*g**2.2-24*math.sin(min(1,g*2.)*3.14)"),("rot=.16*min(1,g*1.5)","rot=.08*ez(g)"),("u=(t*1.2+k/9)%1","u=(t*.6+k/9)%1"),(".13*(1-u*.4),src=(300,168),rot=u*4,op=1-u)",".13*(1-u*.4),src=(300,168),rot=u*2,op=(1-u)*min(1,(g-.25)*2)*min(1,u*6))"),
 ("(int(x),int(y+bob(t,4))),(max(1,int(rx)),max(1,int(ry))),0,0,360,1,-1,cv2.LINE_AA)","(int(x*16),int((y+bob(t,4))*16)),(max(1,int(rx*16)),max(1,int(ry*16))),0,0,360,1,-1,cv2.LINE_AA,4)"),("u=back((t-.9)/.5) if t>.9 else 0","u=ez((t-.8)/.9)"),
 ("T=23.15+t if t<1.05 else 24.2+(t-1.05)*1.5/(d-1.05); s=9*math.exp(-abs(t-.75)*5)*math.sin(t*70); c=ref(T,1.04,640+s,360+s*.6); return c","return ref(25.7+1.1*t/d,1.0+.03*t/d,500,360)"),
 ("return ref(20.6+2.55*t/d","return ref(20.6+2.3*t/d"),("return ref(25.7+2.6*t/d,1.0+.05*t/d","return ref(26.8+1.6*t/d,1.03+.04*t/d"),
 ("*8.6; c.shadow(840,655","*3.6; c.shadow(840,655"),("run(200+t*560","run(200+t*280"),("abs(math.sin(t*7))*16","abs(math.sin(t*3))*8"),("cv2.circle(k,(int(q+5*math.sin(j*7)),int(w+6*math.cos(j*5))),int(6+5*((j*37)%10)/10),.7,-1,cv2.LINE_AA)","cv2.circle(k,(int((q+5*math.sin(j*7))*16),int((w+6*math.cos(j*5))*16)),int(96+80*((j*37)%10)/10),.7,-1,cv2.LINE_AA,4)"),("t*1.7)%1; q=a0","t*1.0)%1; q=a0"),("u=(t*1.8+j/26)%1","u=(t*1.0+j/26)%1"),
 ("i=pl(t,0,59,.62) if t<4 else pp(t-4,46,59,.5); im=fr('cubA',i); b=np.argwhere(im[...,3]>90); y1=b[:,0].max(); xm=np.median(b[:,1]); x=360+330*min(1,t/4)","im=walk(t*13); y1,xm=foot(im); x=300+90*t"),
 ("*6))*14*(1 if tk(t,say) else 0); c.shadow(285","*3.4))*8*env(t,say); c.shadow(285"),("abs(math.sin(t*5+p))*8*talk","abs(math.sin(t*2.8+p))*5*talk"),("tk(t,say))\ndef lesson","env(t,say))\ndef lesson"),("pp(t,28,64,.8),tk(t,say))","pp(t,28,64,.8),env(t,say))"),
 ("pp(t,0,46,.9) if talk else","pp(t,0,46,.9) if talk>.5 else"),("def eat(t,d,say): return party(t,1.38+.012*t,pp(t,0,18,.6)","def eat(t,d,say): return party(t,1.38+.012*t,pp(t,0,18,.5)"),
 ("exec(re.search(r\"def run\\(.*?\\n(?=def warn)\",open('shots3.py').read(),re.S).group(0)); exec(re.search(r\"def roll_ball\\(.*?\\nRB=.*?\\n\",open('shots3.py').read(),re.S).group(0))\n","")])
i=e2.index("def roll("); j=e2.index("def play("); e2=e2[:i]+e2[i:j].replace("pp(t,0,70)","pp(t,0,70,.8)")+e2[j:]
HELP='''
def env(t,say,k=0): # 0..1, eased in and out with the line
    if len(say)<=k: return 0.
    _,a,b=say[k]; return ez((t-a+.15)/.35)*(1-ez((t-b-.05)/.4))
SIDE=[None]
def aft(t,T): return t>=T if SIDE[0] is None else bool(SIDE[0])
@lru_cache(6)
def _fu(n,i): return cv2.imread(f'up/{n}/{i:04d}.png').astype('f4')
@lru_cache(4)
def _fl(n,i): g=[np.dstack([_fu(n,k),np.full((H,W),255,'f4')]) for k in(i,i+1)]; return g[0],g[1],flow(*g),flow(g[1],g[0])
def fullf(n,q):
    i,r=divmod(q,16)
    if not r: return _fu(n,i)
    a,b,f,g=_fl(n,i); u=r/16; x,y=np.meshgrid(np.arange(W,dtype='f4'),np.arange(H,dtype='f4')); m=lambda p,k,v:cv2.remap(p[...,:3],x-k*v[...,0],y-k*v[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); return m(a,u,f)*(1-u)+m(b,1-u,g)*u
WA,WB=WALK # one full stride of the walking clip: the last picture flows back into the first
@lru_cache(1)
def _wrap(): a,b=_wk(WB),_wk(WA); return a,b,flow(a,b),flow(b,a)
def foot(im): b=np.argwhere(im[...,3]>90); return sm('fy',float(b[:,0].max()),.10),sm('fx',float(np.median(b[:,1])),.12)
def al_(im): # stand every picture on the same spot
    b=np.argwhere(im[...,3]>90); bw=int(700*im.shape[0]/720); w=2*bw; h=int(im.shape[0]*1.1); return cv2.warpAffine(im,np.array([[1,0,w/2-np.median(b[:,1])],[0,1,h*.94-b[:,0].max()]],'f4'),(w,h))
@lru_cache(8)
def _wk(i): # the cutout itself, without stray scraps of table
    im=rdc(f'cut/cubA/{i:04d}.png'); n,l,st,_=cv2.connectedComponentsWithStats((im[...,3]>60).astype('u1')); k=1+int(np.argmax(st[1:,4])); m=cv2.dilate((l==k).astype('u1'),np.ones((5,5),'u1')); return al_(im*m[...,None])
@lru_cache(4)
def _wf(i): return flow(_wk(i),_wk(i+1)),flow(_wk(i+1),_wk(i))
def walk(q):
    q=max(0,q)%(WB-WA+1); i=int(q); u=round((q-i)*16)/16
    if i==WB-WA: a,b,f,g=_wrap(); return between(a,b,f,g,u)
    return between(_wk(WA+i),_wk(WA+i+1),*_wf(WA+i),u) if u else _wk(WA+i)
_bob=bob
def bob(t,a,w=2.2): return _bob(t,a,min(w,2.4)*.8)
'''
# ---- episode 3
e3=open('shots_e3.py').read()
e3=rr(e3,[("exec(open('shots_e2.py').read().split('\\ndef baked')[0].replace('from plan_e2 import','from plan_e3 import')); exec('def cloud2'+open('shots_e2.py').read().split('def cloud2')[1].split('\\ndef told')[0])","exec(open('shots_se2.py').read().split('\\ndef baked')[0].replace('from plan_s2 import','from plan_s3 import')); exec('def cloud2'+open('shots_se2.py').read().split('def cloud2')[1].split('\\ndef told')[0])"),
 ("exec(re.search(r\"def run\\(.*?\\n(?=def warn)\",open('shots3.py').read(),re.S).group(0)); exec(re.search(r\"def roll_ball\\(.*?\\nRB=.*?\\n\",open('shots3.py').read(),re.S).group(0))\n",""),
 ("    im=fr('cubA',i); b=np.argwhere(im[...,3]>90); y1=b[:,0].max(); xm=np.median(b[:,1]); c.put(","    im=walk(i); y1,xm=foot(im); b=np.argwhere(im[...,3]>90); y0=b[:,0].min(); x1=b[b[:,0]<y0+.5*(y1-y0)][:,1].max(); MTH[0]=(x+sm('mx',(x1-xm)*s-35*s,.12),y+sm('my',(y0-y1)*s+91*s,.12)); c.put("),
 ("def cubw(","MTH=[(0,0)]\ndef cubw("),
 ("    yarn(c,far+[(x-120*q,y-62*q+6*math.sin(t*8)),(x-20*q,y-40*q),(x+45*q,y-56*q)],w,off=off,sh=.2); yarn(c,[(x+45*q,y-56*q),(x+57*q,y-38*q),(x+52*q,y-20*q+3*math.sin(t*9))],w,off=30,sh=.2)","    X,Y=MTH[0]; yarn(c,far+[(X-190*q,Y+62*q+6*math.sin(t*2)),(X-80*q,Y+44*q),(X-14*q,Y+4*q)],w,off=off,sh=.2); yarn(c,[(X-14*q,Y+4*q),(X+6*q,Y+16*q),(X+4*q,Y+36*q+3*math.sin(t*2.4))],w,off=30,sh=.2)"),
 ("x,690,1.95)\n    else: munch(c,pp(t-1.7","x,690,1.72)\n    else: munch(c,pp(t-1.7"),
 # Chillybean without a scarf: any fraction of a frame, gliding between poses
 ("    i=int(np.clip(i,0,24)); c.put(chl(i,round(float(u),2)),x,y,s,src=(330,308),rot=rot,flip=flip); tx,y1,xa,xb,y0=BM[str(i)]","    i=gl('ch',float(np.clip(i,0,24))); c.put(chf(i,round(float(u),3)),x,y,s,src=(330,308),rot=rot,flip=flip); j=min(23,int(i)); tx,y1,xa,xb,y0=[a_*(1-i+j)+b_*(i-j) for a_,b_ in zip(BM[str(j)],BM[str(j+1)])]"),
 ("@lru_cache(60)\ndef chl(i,u):","""def gl(k,v): # lets a pose run to where it is wanted instead of jumping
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
def chl(i,u):"""),("    f=fr('chilly',i)\n    if u<=0: return f","    f=fr0('chilly',i)\n    if u<=0: return f"),
 ("*5))*12*(1 if tk(t,say) else 0); c.shadow(640,672","*3.2))*7*env(t,say); c.shadow(640,672"),
 ("x=-160+470*ez(t/1.7); st_=t<1.7","x=-160+470*min(1,t/2.2); st_=not aft(t,2.2)"),("pp(t-1.7,34,50,.8),x+20","pp(t-2.2,34,50,.7),x+20"),("25+int(t*20)%34","t*15"),
 ("int(np.clip(44+t*7,44,74))","float(np.clip(44+t*6,44,74))"),
 ("-.02*abs(math.sin(tug*6))*(tug>0)",""),("+(3*math.sin(t*22) if 1.4<t<2.0 else 0)",""),("g=ez((t-.9)/.4)","g=ez((t-.8)/.8)"),("hop=10*","hop=4*"),("4*math.sin(t*25)*(tug>0)","5*math.sin(t*2.4)"),("by,bx=(q.mean(0)/z_+(190,440)) if len(q)>20 else (228,468)","by,bx=(q.mean(0)/z_+(190,440)) if len(q)>20 else (228,468); by,bx=sm('by',float(by),.15),sm('bx',float(bx),.15)"),("tug*120","tug*70"),
 ("8*math.sin(t*5)),(1080,520+14*math.sin(t*6)","8*math.sin(t*2)),(1080,520+14*math.sin(t*2.4)"),("off=-t*230","off=-t*120"),
 ("run(100+t*600","run(100+t*290"),("y=690-abs(math.sin(t*8))*8; c.shadow(760","y=690; c.shadow(760"),("25+int(t*26)%34,760","t*15,760"),("30*math.sin(t*3)),(160,560+34*math.sin(t*4+1)),(330,500+26*math.sin(t*4.6))],off=t*300","26*math.sin(t*1.6)),(160,560+28*math.sin(t*2+1)),(330,500+20*math.sin(t*2.3))],off=t*150"),
 ("wig=.045*math.sin(t*9)","wig=.03*math.sin(t*3.2)"),("16*math.sin(t*7)","14*math.sin(t*2.4)"),("off=t*260","off=t*130"),
 ("u=(t/d*1.5)%1; x=-120+1500*u","x=-120+1560*t/d"),("y=668-abs(math.sin(t*9))*6; cubw(c,25+int(t*26)%34","y=668; cubw(c,t*20"),("12*math.sin(t*4)),(x-420","12*math.sin(t*2)),(x-420"),("7,t*200)","7,t*110)"),
 ("6*math.sin(t*13)*(1 if t>.5 else 0)","5*math.sin(t*2.2)"),("math.sin(t*9)),(430","math.sin(t*2.4)),(430"),("math.sin(t*9+1)","math.sin(t*2.4+1)"),("min(1,.5+t*.6)","min(1,.5+t*.3)"),
 ("run(900+t*300","run(900+t*170"),("x_*.008+t*2.5","x_*.008+t*1.5"),("x*.008+t*2.5","x*.008+t*1.5"),("off=t*240","off=t*120"),("x=1050+4*math.sin(t*12)","x=1050+4*math.sin(t*2)"),
 ("j=back((t-.5)/.35) if t>.5 else 0; hop=60*math.sin(3.14*min(1,max(0,(t-.5)/.45))); u=.93 if t<.5 else 1.","hop=16*math.sin(3.14*min(1,max(0,(t-.6)/.8))); u=.86+.14*ez(t/.9)"),("3 if t<.5 else chp(t,say,0),u,640+(5*math.sin(t*16) if tk(t,say) else 0)","chp(t,say,0),u,640"),("if t<.9: q=t/.9","if t<1.8: q=t/1.8"),("off=t*300,sh=0)\n    return c\ndef cold","off=t*150,sh=0)\n    return c\ndef cold"),
 ("x=640+4*math.sin(t*38)","x=640+2*math.sin(t*7)"),(".012*math.sin(t*30)",".012*math.sin(t*3)"),("cv2.circle(L,(int(q),int(yy)),int(g.uniform(2,6)),230,-1,cv2.LINE_AA)","cv2.circle(L,(int(q*16),int(yy*16)),int(g.uniform(32,90)),230,-1,cv2.LINE_AA,4)"),("t*g.uniform(120,240)","t*g.uniform(40,80)"),("t*g.uniform(30,70)","t*g.uniform(30,60)"),("u=(t*.6+k/3)%1","u=(t*.35+k/3)%1"),(".10+.16*u,src=(300,168),op=.55*(1-u)",".10+.16*u,src=(300,168),op=.55*(1-u)*min(1,u*6)"),
 ("950+(2.5*math.sin(t*34) if t<say[1][1] else 0)","950"),("8*math.sin(t*5)),(1010","8*math.sin(t*2)),(1010"),("t*3*u);","t*1.6*u);"),("off=-t*200*(u>0)","off=-t*110*u"),
 ("run(150+t*560,1.5,250,23); r=t*8.","run(150+t*280,1.5,250,23); r=t*3.6"),("abs(math.sin(t*7))*14","abs(math.sin(t*3))*7"),("20*math.sin(t*9)),(1000","16*math.sin(t*2.4)),(1000"),("off=-t*500","off=-t*240"),("25+int(t*24)%34,300,700-abs(math.sin(t*8))*8","t*15,300,700"),
 ("-t*2.2); y=520","-t*1.2); y=520"),("20*math.sin(t*8)),(860","14*math.sin(t*2.4)),(860"),("a=.35*math.sin(t*11)","a=0"),("math.sin(t*11+s_)","math.sin(t*3.6+s_)"),("math.sin(t*11+s_*2)","math.sin(t*3.6+s_*2)"),("off=-t*300,sh=0); a","off=-t*150,sh=0); a"),
 ("p0=(int(hx+s_*10),int(hy+14)); q=(int(hx+s_*(105+10*","p0=(int(hx*8+s_*80),int(hy*8+112)); q=(int(8*(hx+s_*(105+10*"),(")))),int(hy-96+14*math.sin(t*3.6+s_*2)))" if 0 else "))),int(hy-96+14*math.sin(t*3.6+s_*2)))",")))),int(8*(hy-96+14*math.sin(t*3.6+s_*2))))"),
 ("cv2.line(I,p0,q,(120,190,232),13); cv2.circle(I,q,14,(150,120,240),-1); cv2.line(L,p0,q,255,11,cv2.LINE_AA); cv2.circle(L,q,13,255,-1,cv2.LINE_AA)","cv2.line(I,p0,q,(120,190,232),13,cv2.LINE_8,3); cv2.circle(I,q,112,(150,120,240),-1,cv2.LINE_8,3); cv2.line(L,p0,q,255,11,cv2.LINE_AA,3); cv2.circle(L,q,104,255,-1,cv2.LINE_AA,3)"),
 ("*5.2))*22","*3.0))*9"),("(t*.7+k/14)%1","(t*.4+k/14)%1"),("(t*.8+k/12)%1","(t*.45+k/12)%1"),("hop=abs(math.sin((t-say[1][1])*6))*12*(1 if tk(t,say,1) else 0)","hop=abs(math.sin((t-say[1][1])*3.2))*6*env(t,say,1)"),("int(min(66,34+(t-say[1][2])*26))","min(66,34+(t-say[1][2])*16)"),
 ("abs(math.sin(t*5+p))*7*tk(t,say)","abs(math.sin(t*2.8+p))*5*env(t,say)"),
 ("x,y=int(x),int(y); cv2.line(L,(x-int(r*1.6),y),(x+int(r*1.6),y),255,2,cv2.LINE_AA); cv2.line(L,(x,y-int(r*1.6)),(x,y+int(r*1.6)),255,2,cv2.LINE_AA); cv2.circle(L,(x,y),max(1,int(r*.45)),255,-1,cv2.LINE_AA)","x,y,q=int(x*8),int(y*8),int(r*12.8); cv2.line(L,(x-q,y),(x+q,y),255,2,cv2.LINE_AA,3); cv2.line(L,(x,y-q),(x,y+q),255,2,cv2.LINE_AA,3); cv2.circle(L,(x,y),max(8,int(r*3.6)),255,-1,cv2.LINE_AA,3)")])
e3+="\nSWT=dict(spot=2.2)\n"
# ---- episode 4
e4=open('shots_e4.py').read()
e4=rr(e4,[("open('shots_e3.py')","open('shots_se3.py')"),("'from plan_e3 import','from plan_e4 import'","'from plan_s3 import','from plan_s4 import'"),
 ("def peb(c,x,y,s,t,face=None,rot=0,sh=True):","""def napm(f): # one face melts into the next
    im=nap(f)
    if GLIDE[0]: o=SMV.get('nap'); im=im if o is None else o+(im-o)*.13; SMV['nap']=im
    return im
def peb(c,x,y,s,t,face=None,rot=0,sh=True):"""),("c.put(nap(f),x,y,s,src=PS,sy=1+.022*q","c.put(napm(f),x,y,s,src=PS,sy=1+.022*q"),
 ("and int(t*7)%3 else 'yawn'","and int(t*4)%3 else 'yawn'"),("abs(math.sin(t*6+p))*12*(1 if t>say[0][2] else 0)","abs(math.sin(t*3.2+p))*7*ez((t-say[0][2])/.6)"),("sc=back(u/.35)","sc=ez(u/.5)"),
 ("run(400+t*520","run(400+t*260"),("y=690-abs(math.sin(t*8))*8; c.shadow(640","y=690; c.shadow(640"),("25+int(t*24)%34,640","t*15,640"),
 ("math.exp(-(t-.9)*4)*math.sin((t-.9)*18)","math.exp(-(t-.9)*3)*math.sin((t-.9)*7)"),("v=g.uniform(260,560)","v=g.uniform(120,300)"),("cv2.circle(L,(int(640+g.uniform(-150,150)+math.cos(a)*v*u),int(440+math.sin(a)*v*u+620*u*u)),int(g.uniform(4,11)*(1-u*.5)),230,-1,cv2.LINE_AA)","cv2.circle(L,(int(16*(640+g.uniform(-150,150)+math.cos(a)*v*u)),int(16*(440+math.sin(a)*v*u+330*u*u))),int(16*g.uniform(4,11)*(1-u*.5)),230,-1,cv2.LINE_AA,4)"),
 ("if .85<t<1.6:\n        u=(t-.85)/.75","if .85<t<2.05:\n        u=(t-.85)/1.2"),("j=ez((t-.35)/.55)","j=ez((t-.2)/.9)"),("if t<.9 else 560+","if t<1.1 else 560+"),("-(t-.9)*3)*math.sin((t-.9)*7)","-(t-1.1)*3)*math.sin((t-1.1)*7)"),
 ("x=1250-560*ez(t/1.2)","x=1250-480*ez(t/2.0)"),("m=(m.im[...,0]>120).astype('u1'); pt=cv2.findNonZero(m); m=m*0; (cv2.fillConvexPoly(m,cv2.convexHull(pt),1) if pt is not None else None)","m=np.zeros((H,W),'u1'); th=np.linspace(0,6.2832,90); sg=lambda v:np.sign(v)*np.abs(v)**.6; px=x+s*sg(np.cos(th))*(103+9*np.sin(th)); py=y+dy-s*q*88+s*q*93*sg(np.sin(th)); cv2.fillPoly(m,[(np.stack([px,py],1)*16).astype(int)],1,cv2.LINE_8,4)"),("int(np.clip(20+t*20,20,60))","float(np.clip(20+t*14,20,60))"),("if t<1.25: c.shadow","if not aft(t,1.9): c.shadow"),
 ("g=.35+.1*math.sin(t*5)","g=.35+.08*math.sin(t*2)"),(".22+.08*math.sin(t*5)",".22+.06*math.sin(t*2)"),
 ("x=-160+490*ez(t/1.1)\n    if t<1.1:","x=-160+490*min(1,t/2.0)\n    if not aft(t,2.0):"),("25+int(t*22)%34,x,690,1.95","t*15,x,690,1.72"),("pp(t-1.1,34,50,.8)","pp(t-2.0,34,50,.7)"),
 ("p=max(0,math.sin((t-1.4)*5.5))*(1 if 1.4<t<say[0][2]+.5 else 0)","p=(.5-.5*math.cos((t-1.2)*2.6))*env(t,[(0,1.2,say[0][2]+.4)])*.7"),
 ("pop=back((t-.95)/.35) if t>.95 else 0","pop=ez((t-.8)/.8)"),("o=back((t-1.0)/.4) if t>1. else 0","o=ez((t-.8)/.8)"),(".42+.12*math.sin(t*6)",".42+.08*math.sin(t*2)"),
 ("j=abs(math.sin((t-a)*7))*70*(1 if a-.1<t<b+.3 else 0)","j=abs(math.sin((t-a)*3.4))*24*env(t,say)"),("    if a<t<b+.1: rays(c,800,330-j*.6,t,270,390)\n",""),("rot=.03*math.sin(t*40) if t>a else 0); shake(c,5 if a<t<b else 0,t); return c","rot=.02*math.sin(t*2)); return c"),
 ("h=170*max(0,math.sin(3.14*min(1,max(0,(t-.25)/.6)))); r=.12*math.sin(t*26)*(1 if t<a+.2 else .25)","h=34*math.sin(3.14*min(1,max(0,(t-.3)/.9))); r=.03*math.sin(t*2.6)"),("c.put(nap('shock' if t<a or tk(t,say) and int(t*8)%2 else 'calm' if t<say[0][2] else 'half')","c.put(napm('half' if t<.5 else 'shock' if t<a+.1 or tk(t,say) and int(t*5)%2 else 'calm' if t<say[0][2] else 'half')"),("    if .2<t<1.: rays(c,640,440-h,t,290,390,9)\n",""),
 ("v=150+t*620","v=150+t*270"),("abs(math.sin(t*5.2))*70","abs(math.sin(t*2.6))*22"),("roll_ball(t*9)","roll_ball(t*3.6)"),("25+int(t*28)%34,350,698-abs(math.sin(t*8))*10","t*15,350,698"),("u=(t*1.5+k/9)%1","u=(t*.7+k/9)%1"),("op=.5*(1-u))\n    return c\ndef bubble","op=.5*(1-u)*min(1,u*6))\n    return c\ndef bubble"),
 ("g=ez((t-b+.2)/.45)","g=ez((t-b+.5)/.9)"),("hit=b+.25","hit=b+.75"),("x=1420-560*ez((t-hit+.75)/1.0); y=520-90*abs(math.sin(max(0,t-hit+.75)*5)); r=-t*9; rr=1","x=1420-560*ez((t-hit+1.5)/1.8); y=520-22*abs(math.sin(max(0,t-hit+1.5)*2.6)); r=-t*3.6; rr=1"),("if t<hit+.35:","if not aft(t,hit+.35):"),("if t>hit-.75:","if t>hit-1.5:"),
 ("sc=back((t-.3)/.3)*.9","sc=ez((t-.3)/.5)*.9"),("st_=t*1.7","st_=t*1.15"),("*26; x=-60","*14; x=-60"),("25+int(st_*9)%34","st_*9"),
 ("i=pp(t,46,56,.6) if t<.5 else int(np.clip(11+(t-.5)*8,11,34))","i=pp(t,46,56,.6) if t<.5 else float(np.clip(11+(t-.5)*8,11,34))"),
 ("h=abs(math.sin((t-.3)*5))*46*(1 if t>.5 else 0)","h=abs(math.sin(t*2.8))*16*ez(t/.8)"),("rot=.05*math.sin(t*5),sy=1+.04*math.sin((t-.3)*10)","rot=.03*math.sin(t*2.8),sy=1+.015*math.sin(t*5.6)"),("(t*.7+k/14)%1","(t*.4+k/14)%1"),
 ("abs(math.sin(t*5+p))*8*tk(t,say)","abs(math.sin(t*2.8+p))*5*env(t,say)")])
e4+="\nSWT=dict(ballh=1.9,idea=2.0,bubble=SAY['bubble'][0][2]+1.1)\n"
e4="import re\n"+e4
for n,s in((2,e2),(3,e3),(4,e4)): open(f'shots_se{n}.py','w').write(s)
open('help_e.py','w').write(HELP)
