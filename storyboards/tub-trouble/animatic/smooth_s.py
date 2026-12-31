"""Smoother picture: 48 frames a second, in-between character frames from optical flow, eased turns, and three finishes."""
_s=open('comp3.py').read(); exec(_s.split("exec(open('shots.py')")[0]); FR=48; fr0=fr
_dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); GX,GY=None,None
def grey(im): return (im[...,:3].mean(-1)+(255-im[...,3])*.35).clip(0,255).astype('u1')
def flow(a,b):
    h,w=a.shape[:2]; k=min(1,640/w); q=lambda m:cv2.resize(m,None,fx=k,fy=k,interpolation=cv2.INTER_AREA) if k<1 else m
    f=_dis.calc(q(grey(a)),q(grey(b)),None); f=cv2.GaussianBlur(f,(0,0),1.5); return cv2.resize(f,(w,h))/k
@lru_cache(24)
def flows(n,i): a,b=fr0(n,i),fr0(n,i+1); return flow(a,b),flow(b,a)
def between(a,b,f,g,u):
    h,w=a.shape[:2]; x,y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4'))
    A=cv2.remap(a,x-u*f[...,0],y-u*f[...,1],cv2.INTER_LINEAR); B=cv2.remap(b,x-(1-u)*g[...,0],y-(1-u)*g[...,1],cv2.INTER_LINEAR); return A*(1-u)+B*u
@lru_cache(40)
def frq(n,q):
    i,r=divmod(q,16); a=fr0(n,i)
    if not r: return a
    b=fr0(n,i+1); return a if a.shape!=b.shape else between(a,b,*flows(n,i),r/16)
STATE={}; CNT={}; GLIDE=[False]
def newframe(): CNT.clear()
def fr(n,i): # any fraction of a frame; when a pose changes the clip runs there quickly instead of jumping
    i=float(max(0,i)); k=CNT.get(n,0); CNT[n]=k+1
    if GLIDE[0]:
        o=STATE.get((n,k),STATE.get((n,0),i) if k else i); d=i-o; v=1.6*24/FR+.06*abs(d); i=o+float(np.clip(d,-v,v)); STATE[n,k]=i
    return frq(n,int(round(i*16)))
def pp(t,a,b,sp=1.): # there and back, easing at both ends
    n=b-a; u=(max(0,t)*24*sp/n)%2; u=u if u<1 else 2-u; k=.12; m=lambda u:u*u/(2*k)+k/2 if u<k else u; v=m(u) if u<.5 else 1-m(1-u); return a+n*(v-k/2)/(1-k)
def pl(t,a,b,sp=1.): return min(b,a+max(0,t)*24*sp)
def _shadow(s,x,y,rx,ry,op=.45):
    k=np.zeros((H,W),'f4'); cv2.ellipse(k,(int(x*16),int(y*16)),(int(max(1,rx)*16),int(max(1,ry)*16)),0,0,360,1,-1,cv2.LINE_8,4); k=cv2.GaussianBlur(k,(0,0),max(ry*.8,1))[...,None]*op; s.im=s.im*(1-k)+s.im*k*np.array([.28,.38,.34],'f4')
C.shadow=_shadow
SMV={}
def sm(k,v,a=.25): # steadies a measured position from frame to frame
    if v!=v: v=SMV.get(k,0)
    if GLIDE[0]: v=SMV[k]=SMV.get(k,v)+a*(v-SMV.get(k,v))
    return v
@lru_cache(4)
def widep(z,bl): p=plate(bl); w=np.hstack([p,p[:,::-1]]); w=cv2.resize(w,None,fx=z,fy=z); return np.hstack([w,w[:,:W+4]])
def pan(dist,z,y0,bl): # slides along the village without pixel steps
    w=widep(z,bl); o=dist%(W*z*2); i=int(o); f=o-i; a=w[y0:y0+H,i:i+W+1]; return C(a[:,:-1]*(1-f)+a[:,1:]*f)
exec(open('shots_s.py').read())
_yy=np.linspace(-1,1,H)[:,None]; _xx=np.linspace(-1,1,W)[None]; VIG=(np.clip(1-(_xx**2*.55+_yy**2*.5)*.28,0,1)[...,None]).astype('f4')
def finish(im,k):
    im=im.clip(0,255).astype('f4')
    if k=='1': return im
    if k=='2': # warm and dreamy: soft light, pastel, lifted shadows
        g=cv2.resize(cv2.GaussianBlur(cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),7),(W,H)); s=255-(255-im)*(255-g*.42)/255; im=im*.42+s*.58
        im=18+im*(237/255); m=im.mean(-1,keepdims=True); im=m+(im-m)*.98; im=im*np.array([.97,1.0,1.03],'f4'); glow=np.exp(-((_xx+.1)**2+(_yy+1.1)**2)/.7)[...,None]*.16; return im*(1-glow)+glow*np.array([205,240,255],'f4')
    if k=='3': # storybook: soft paint, broad colour, paper
        u=im.clip(0,255).astype('u1'); 
        for _ in range(3): u=cv2.bilateralFilter(u,7,32,7)
        a=u.astype('f4'); e=cv2.GaussianBlur(a,(0,0),2.2); a=a+(a-e)*.35; a=14+a*(241/255); return a*PAPER
PAPER=(1+cv2.GaussianBlur(np.random.default_rng(2).normal(size=(H,W)).astype('f4'),(0,0),1.1)*.035)[...,None]
def shot(n,t,say=None): newframe(); return SH3[N3.index(n)](t,LEN[n],SAY[n]).im
N3=[n for n,_,_ in SHOTS]
