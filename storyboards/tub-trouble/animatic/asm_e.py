# asm_s.py part a b : joins opening clips and shots with soft dissolves at 48 fps (frames a..b) into mst/<part>.mp4
import sys; from smooth_e import *; from smooth_e import _dis
_XY=np.meshgrid(np.arange(1280,dtype='f4'),np.arange(720,dtype='f4'))
def between(a,b,f,g,u): # whole pictures: carry the edge outwards instead of black
    x,y=_XY; r=lambda m,k,v:cv2.remap(m,x-k*v[...,0],y-k*v[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); return r(a,u,f)*(1-u)+r(b,1-u,g)*u
X=.6; A,B=int(sys.argv[2]),int(sys.argv[3]); os.makedirs(f'mst{EP}',exist_ok=True)
class Clip: # any clip, stretched to fit, with in-between frames
    def __init__(s,f,need): s.c=cv2.VideoCapture(f); s.n=int(s.c.get(7)); s.v=min(1,(s.n-1.01)/(need*24)); s.i=-1; s.f=[None,None]; s.fl=None
    def at(s,t):
        q=min(t*24*s.v,s.n-1.01); i=int(q); u=q-i
        while s.i<i+1:
            ok,m=s.c.read(); s.i+=1; s.f=[s.f[1],m.astype('f4') if ok else s.f[1]]; s.fl=None
        a,b=s.f
        if u<.03: return a
        if s.fl is None:
            g=lambda m:cv2.resize(cv2.cvtColor(m.astype('u1'),cv2.COLOR_BGR2GRAY),(640,360),interpolation=cv2.INTER_AREA); z=lambda p,q_:cv2.resize(cv2.GaussianBlur(_dis.calc(g(p),g(q_),None),(0,0),1.5),(W,H))*2; s.fl=(z(a,b),z(b,a))
        return between(a,b,*s.fl,u)
class Seg:
    def __init__(s,f): s.c=cv2.VideoCapture(f); s.i=-1; s.m=None
    def at(s,t):
        k=int(round(t*48))
        while s.i<k:
            ok,m=s.c.read(); s.i+=1; s.m=m if ok else s.m
        return s.m.astype('f4')
E=[]; NM=('munchkin','chillybean','giggleblossom','splashyfin','pebblepuff','sparklebug')
for i,k in enumerate(NM): E.append((CUT_[i],lambda k=k,i=i:Clip(f'hf/assets/clips/{k}.mp4',CUT_[i+1]-CUT_[i]+X))) if 0 else None
import importlib; _p=importlib.import_module('plan_s'+EP); CUT,TITLE,CARD,S,TOTAL,END,O=[getattr(_p,k) for k in ('CUT','TITLE','CARD','S','TOTAL','END','O')]
for i,k in enumerate(NM): E.append((CUT[i],lambda k=k,i=i:Clip(f'hf/assets/clips/{k}.mp4',CUT[i+1]-CUT[i]+X)))
E.append((CUT[-1],lambda:Clip('hf/assets/story3/op.mp4',TITLE+X))); E.append((CUT[-1]+TITLE,lambda:Seg(f'segs{EP}/ep.mp4')))
for n in S: E.append((S[n],lambda n=n:Seg(f'segs{EP}/{n}.mp4')))
E.append((TOTAL-END,lambda:Seg(f'segs{EP}/en.mp4'))); live={}
p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1280x720','-r','48','-i','-','-c:v','libx264','-preset','veryfast','-crf','10','-pix_fmt','yuv444p',f'mst{EP}/{sys.argv[1]}.mp4'],stdin=subprocess.PIPE)
for f in range(A,B):
    t=f/48; j=max(i for i,e in enumerate(E) if e[0]<=t+1e-6)
    def get(i):
        if i not in live: live[i]=E[i][1]()
        return live[i].at(t-E[i][0])
    im=get(j); u=(t-E[j][0])/X
    if j and u<1: w=ez(u); im=get(j-1)*(1-w)+im*w
    for q in [q for q in live if q<j-1 or (q==j-1 and u>=1)]: del live[q]
    im=im*min(1,f/36)*min(1,(TOTAL*48-1-f)/60); p.stdin.write(im.clip(0,255).astype('u1').tobytes())
p.stdin.close(); p.wait(); print('part',sys.argv[1],A,B,flush=True)
