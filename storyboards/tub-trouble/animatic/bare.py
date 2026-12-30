"""Chillybean without the scarf (frames 0-24): finds the knitted scarf, paints the body behind it, and keeps an order map so it can unravel bit by bit."""
import cv2,numpy as np,sys,json,torch,os
torch.set_num_threads(3); net=torch.jit.load('mdl/lama.pt',map_location='cpu').eval(); os.makedirs('cut/bare',exist_ok=True)
def inp(im,k):
    a=im[:,:,::-1].copy().astype('f4')/255
    with torch.no_grad(): o=net(torch.tensor(a.transpose(2,0,1))[None],torch.tensor((k>0).astype('f4'))[None,None])[0].numpy().transpose(1,2,0)
    return (o[...,::-1]*255).clip(0,255)
def mask(i):
    im=cv2.imread(f'up/Chillybean/{i:04d}.png'); a=cv2.resize(cv2.imread(f'cut/chilly/{i:04d}.png',-1)[...,3],(1280,720),interpolation=cv2.INTER_CUBIC); h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); H,S,V=h[...,0].astype(int),h[...,1],h[...,2]
    r=(((H<7)|(H>168))&(S>115)&(V>60)&(a>60)).astype('u1'); r=cv2.morphologyEx(r,cv2.MORPH_OPEN,np.ones((3,3),'u1')); n,l,st,_=cv2.connectedComponentsWithStats(cv2.dilate(r,np.ones((9,9),'u1'))); big=np.argmax(st[1:,4])+1; cy=st[big,1]
    for j in range(1,n):
        if st[j,4]<260 or st[j,1]<cy-50 or st[j,1]>cy+150: r[l==j]=0
    m=cv2.morphologyEx(np.pad(r,60),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(47,47)))[60:-60,60:-60]; return im,a,r,m
meta={}
for i in [int(x) for x in sys.argv[1:]] or range(25):
    im,a,r,m=mask(i); k=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(27,27))); knot=m.copy(); knot[:,:int(np.where(m>0)[1].mean())+20]=0; k=np.maximum(k,cv2.dilate(knot,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,47)))); ys,xs=np.where(m>0); y0,y1=ys.min(),ys.max(); hv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); rr=(((hv[...,0]<9)|(hv[...,0]>160))&(hv[...,1]>75)&(a>10)).astype('u1'); rr[:y0-22]=0; rr[y1+20:]=0; rr[:,:xs.min()-22]=0; rr[:,xs.max()+22:]=0; k=np.maximum(k,cv2.dilate(cv2.morphologyEx(rr,cv2.MORPH_OPEN,np.ones((3,3),'u1')),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(21,21)))); al=(a/255.)[...,None]
    base=im*al+np.array([72,62,58])*(1-al); x0=int(np.where(a>60)[1].min()); X=max(0,min(1280-640,(xs.min()+xs.max())//2-320)); o=im.astype('f4'); o[40:680,X:X+640]=inp(base[40:680,X:X+640].astype('u1'),k[40:680,X:X+640])
    w=cv2.GaussianBlur(k.astype('f4'),(0,0),2)[...,None]; o=im*(1-w)+o*w
    # new outline: straight from the cheek to the shoulder where the scarf stuck out
    nk=[y for y in range(y0-8,y0+110)]; A=a.astype('f4').copy(); rows=lambda y:np.where(a[y]>128)[0]; t,b=y0-10,y0+92; LB,RB=rows(b)[0],rows(b)[-1]
    neck=xs[(ys<y0+90)]; L0,R0=rows(t)[0],rows(t)[-1]
    lm=[xs[(ys==y)].min() if (ys==y).any() else None for y in nk]
    for y in range(t,b):
        u=(y-t)/(b-t); q=rows(y)
        if len(q)<9: continue
        ks=np.where(k[y]>0)[0]
        if len(ks)==0: continue
        for side,(e0) in ((-1,L0),(1,R0)):
            edge=q[0] if side<0 else q[-1]
            if True: # the scarf is the outline here
                f=u**3.2; lim=e0*(1-f)+(LB if side<0 else RB)*f-side*9*np.sin(np.pi*min(1,u*1.3)); xx=np.arange(1280); A[y]*=np.clip(side*(lim-xx)+.5,0,1)
    A=cv2.GaussianBlur(A,(0,0),1.); tx=xs[ys>y1-14]; meta[i]=[int(tx.mean()),int(y1),int(xs.min()),int(xs.max()),int(y0)]
    cv2.imwrite(f'cut/bare/{i:04d}.png',np.dstack([o.clip(0,255),np.minimum(A,a).clip(0,255)]).astype('u1')); cv2.imwrite(f'cut/bare/m{i:04d}.png',m*255)
if len(sys.argv)<2: json.dump(meta,open('cut/bare/meta.json','w')); print('done')
else:
    R=[]
    for i in sys.argv[1:]:
        q=cv2.imread(f'cut/bare/{int(i):04d}.png',-1); al=q[...,3:]/255.; R.append((q[...,:3]*al+np.array([90,170,120])*(1-al))[60:700,330:960])
    cv2.imwrite('t/bare.jpg',np.hstack(R))
