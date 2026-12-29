"""Composite film: the characters cut from the clips, on the village plate, with the rendered tub, foam and soap. 60 s, 24 fps."""
import cv2,numpy as np,sys,os,math,subprocess,glob
from functools import lru_cache
cv2.setNumThreads(1); W,H,FPS=1280,720,24; ST=[0,5,11,15,19,24,28,33,37,42,46,54,60]
def rd(f):
    im=cv2.imread(f,-1); im=(im/257).astype('u1') if im.dtype!='u1' else im
    im=im.astype('f4'); im[...,:3]*=im[...,3:]/255; return im   # premultiplied
CUT={'cubA':(0,150),'cubG':(0,240)}
# what to remove from a cutout: pie, table, neighbours (polygons in cutout pixels)
KILL={}
exec(open('kill.py').read()) if os.path.exists('kill.py') else None
UP={'chilly':('Chillybean',0),'chilly2':('Chillybean',48),'pebble2':('Pebblepuff',24),'giggle':('Giggleblossom',0),'splash':('Splashyfin',0),'pebble':('Pebblepuff',0),'sparkle':('Sparklebug',0)}
@lru_cache(60)
def fr(n,i):
    if n=='chilly2' and not os.path.exists('cut/chilly2/ok'): return fr('chilly',i+48)
    N=len(glob.glob(f'cut/{n}/0*.png'))
    if not N: return np.zeros((360,640,4),'f4')
    i=int(np.clip(i,0,N-1)); im=rdc(f'cut/{n}/{i:04d}.png')
    for a,b,p in KILL.get(n,[]):
        if a<=i<=b:
            k=np.full(im.shape[:2],1,'f4'); cv2.fillPoly(k,[np.array(p,int)],0); im*=cv2.GaussianBlur(k,(0,0),1.2)[...,None]
    u=UP.get(n); uf=f'up/{u[0]}/{i+u[1]:04d}.png' if u else ''
    if uf and os.path.exists(uf):
        a=cv2.resize(im[...,3],None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC).clip(0,255); im=np.dstack([cv2.imread(uf).astype('f4')*a[...,None]/255,a])
    if n in G:
        g=G[n]; im[...,:3]=np.clip(im[...,:3]*np.array(g,'f4'),0,im[...,3:])
    return im
# colour match to the village light (b,g,r)
G={'pebble2':(.95,1.0,1.04),'chilly':(.86,.98,1.10),'chilly2':(.86,.98,1.10),'giggle':(.95,1.0,1.03),'splash':(.95,1.0,1.03),'pebble':(.95,1.0,1.04),'sparkle':(1.0,1.12,1.15)}
@lru_cache(32)
def prop(n):
    im=rd(f'prop/{n}.png')
    if n in('hat','puff','trail') : im[...,0]=np.minimum(im[...,0]*1.16,im[...,3]); im[...,1]=np.minimum(im[...,1]*1.03,im[...,3])
    if n=='trail': w=np.minimum(1,np.minimum(np.arange(im.shape[1]),np.arange(im.shape[1])[::-1])/70.)[None,:,None]; im=im*w.astype('f4')
    if n in('hat','puff','trail'): return im
    elif n!='bottle': # whiten foam only
        b,g,r=im[...,0],im[...,1],im[...,2]; w=np.clip((b/np.maximum(r,1)-.62)/.12,0,1); im[...,0]=np.minimum(b*(1+.16*w),im[...,3]); im[...,1]=np.minimum(g*(1+.03*w),im[...,3])
    return im
pw=cv2.imread('pl_wide.png'); 
@lru_cache(8)
def plate(blur): return cv2.GaussianBlur(pw,(0,0),blur).astype('f4') if blur else pw.astype('f4')
class C:
    def __init__(s,bg): s.im=bg
    def put(s,im,x,y,sc,ax=.5,ay=1.,rot=0,flip=False,op=1.,sy=1.,src=None):
        """anchor (ax,ay as pixels when src given) goes to x,y"""
        h,w=im.shape[:2]; a,b=src if src else (ax*w,ay*h)
        if src and (h,w)==(720,1280) and src[1]<=360: a,b,sc=a*2,b*2,sc/2 # sharpened character frame
        c,q=math.cos(rot),math.sin(rot); f=-1 if flip else 1
        M=np.array([[c*sc*f,-q*sc*sy,0],[q*sc*f,c*sc*sy,0]],'f4'); M[0,2]=x-(M[0,0]*a+M[0,1]*b); M[1,2]=y-(M[1,0]*a+M[1,1]*b)
        if sc<.6: k=.5/sc*.9; im=cv2.GaussianBlur(im,(0,0),k)
        o=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC if sc>1 else cv2.INTER_LINEAR); o=np.clip(o,0,255)*op; s.im=s.im*(1-o[...,3:]/255)+o[...,:3]
    def shadow(s,x,y,rx,ry,op=.45):
        k=np.zeros((H,W),'f4'); cv2.ellipse(k,(int(x),int(y)),(int(rx),int(ry)),0,0,360,1,-1); k=cv2.GaussianBlur(k,(0,0),max(ry*.6,1))[...,None]*op; s.im=s.im*(1-k)+s.im*k*np.array([.28,.38,.34],'f4')
    def bub(s,t,seed,n,box,vy=40,r=(6,26)):
        g=np.random.default_rng(seed); ov=np.zeros((H,W),'f4'); hi=np.zeros((H,W),'f4')
        for _ in range(n):
            x0,y0,p,v,R=g.uniform(box[0],box[2]),g.uniform(box[1],box[3]),g.uniform(0,6),g.uniform(.6,1.4),g.uniform(*r); y=y0-(t*vy*v)%(box[3]+60); x=x0+math.sin(t*1.6+p)*14
            c=(int(x*8),int(y*8)); cv2.circle(ov,c,int(R*8),.10,-1,cv2.LINE_AA,3); cv2.circle(ov,c,int(R*8),.55,max(1,int(R/12)),cv2.LINE_AA,3); cv2.ellipse(hi,(int(x-R*.38),int(y-R*.42)),(max(1,int(R*.2)),max(1,int(R*.12))),-40,0,360,.95,-1,cv2.LINE_AA)
        ov=cv2.GaussianBlur(ov,(0,0),.8)[...,None]; yy=np.linspace(0,1,H)[:,None,None]; col=np.array([255,235,215],'f4')*(1-yy)+np.array([235,205,255],'f4')*yy; s.im=s.im*(1-ov)+col*ov; hi=cv2.GaussianBlur(hi,(0,0),.7)[...,None]; s.im=s.im*(1-hi)+255*hi
def bg(z=1.,cx=640,cy=360,blur=0):
    M=np.array([[z,0,W/2-cx*z],[0,z,H/2-cy*z]],'f4'); return C(cv2.warpAffine(plate(blur),M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT))
ez=lambda u:(lambda v:v*v*(3-2*v))(min(1,max(0,u)))
back=lambda u:(lambda v:1+2.2*(v-1)**3+1.2*(v-1)**2)(min(1,max(0,u)))
def pp(t,a,b,sp=1.): # ping-pong frames a..b
    n=b-a; k=(t*FPS*sp)%(2*n); return int(a+(k if k<n else 2*n-k))
def pl(t,a,b,sp=1.): return int(min(b,a+t*FPS*sp))
TW=dict(cx=800,rim=497,base=862,half=335) # tub in its 1600x900 render: centre, front rim, bottom, half width
def tubb(c,n,x,y,s,front=False,rot=0.): c.put(prop(n+('f' if front else '')),x,y,s,src=(TW['cx'],TW['base']),rot=rot)
@lru_cache(1)
def nz():
    g=np.random.default_rng(6); yy,xx=np.mgrid[0:H,0:W].astype('f4'); o=np.full((H,W),9,'f4')
    for _ in range(170):
        x,y=g.uniform(150,1130),g.uniform(120,720); d=min(1,math.hypot((x-640)/560,(y-430)/420))*.62+g.uniform(0,.12); o=np.minimum(o,d+np.hypot(xx-x,yy-y)/330)
    return np.clip(o,0,1)
def grow(a,b,g): # b bubbles up over a, blob by blob
    w=np.clip((g*1.03-nz())/.012,0,1)[...,None]; return a*(1-w)+b*w
exec(open('shots.py').read()); exec(open('shots3.py').read()); os.makedirs('seg3',exist_ok=True); N3=[n for n,_,_ in SHOTS]
if __name__=='__main__':
    if sys.argv[1]=='still': # name:seconds ...
        R=[]
        for a in sys.argv[3:]:
            n,t=a.split(':'); i=N3.index(n); im=SH3[i](float(t),D[i],SAY[n]).im.clip(0,255).astype('u1'); cv2.putText(im,a,(10,40),0,1.2,(0,0,255),3); R.append(cv2.resize(im,(640,360),interpolation=cv2.INTER_AREA))
        while len(R)%4: R.append(R[-1]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(R[i:i+4]) for i in range(0,len(R),4)]))
    else:
        cv2.setNumThreads(1); EX={'op':('bye',1.2,3),'ep':('enough',1.0,3),'en':('bye',7.,4)}
        for q in sys.argv[2:]:
            n,o,d=EX[q] if q in EX else (q,0,LEN[q]); i=N3.index(n); f=round(d*24)
            p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1280x720','-r','24','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',f'seg3/{q}.mp4'],stdin=subprocess.PIPE)
            for k in range(f): p.stdin.write(SH3[i](o+k/24,D[i],SAY[n]).im.clip(0,255).astype('u1').tobytes())
            p.stdin.close(); p.wait(); print('seg',q,f,flush=True)
