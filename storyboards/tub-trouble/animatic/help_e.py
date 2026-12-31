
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
