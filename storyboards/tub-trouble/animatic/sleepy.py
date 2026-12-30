"""Pebblepuff's sleepy faces, made from frame 2 of the source clip: eyes and mouth are painted out, then closed lids, a yawn or half lids go on."""
import cv2,numpy as np,torch,os,math
torch.set_num_threads(2); net=torch.jit.load('mdl/lama.pt',map_location='cpu').eval(); os.makedirs('cut/nap',exist_ok=True)
def inp(im,k):
    a=im[:,:,::-1].copy().astype('f4')/255
    with torch.no_grad(): o=net(torch.tensor(a.transpose(2,0,1))[None],torch.tensor((k>0).astype('f4'))[None,None])[0].numpy().transpose(1,2,0)
    return (o[...,::-1]*255).clip(0,255)
im=cv2.imread('up/Pebblepuff/0002.png'); a=cv2.resize(cv2.imread('cut/pebble/0002.png',-1)[...,3],(1280,720),interpolation=cv2.INTER_CUBIC)
EY=[((557,285),39,43),((695,290),33,43)]; MO=((628,337),36,25)
def el(c,rx,ry,g=0): k=np.zeros((720,1280),'u1'); cv2.ellipse(k,c,(rx+g,ry+g),0,0,360,255,-1); return k
ke=np.maximum(el(*EY[0],2),el(*EY[1],2)); km=el(*MO,5); k=np.maximum(ke,km); X,Y=308,40; b=im.astype('f4'); b[Y:Y+512,X:X+640]=inp(im[Y:Y+512,X:X+640],k[Y:Y+512,X:X+640]); w=cv2.GaussianBlur(cv2.dilate(k,np.ones((5,5),'u1')).astype('f4')/255,(0,0),2.5)[...,None]; base=im*(1-w)+b*w
we=cv2.GaussianBlur(cv2.dilate(ke,np.ones((5,5),'u1')).astype('f4')/255,(0,0),2.5)[...,None]; noeyes=im*(1-we)+b*we
INK=np.array([34,27,30],'f4')
def arc(o,c,rx,ry,a0,a1,th,col=INK,op=1.): # tapered stroke
    S=4; L=np.zeros((720*S,1280*S),'u1')
    for q in np.linspace(a0,a1,70): t=(q-a0)/(a1-a0); r=th*(.35+.65*math.sin(math.pi*t)); cv2.circle(L,(int((c[0]+rx*math.cos(math.radians(q)))*S),int((c[1]+ry*math.sin(math.radians(q)))*S)),max(1,int(r*S)),255,-1)
    l=cv2.resize(L,(1280,720),interpolation=cv2.INTER_AREA).astype('f4')[...,None]/255*op; return o*(1-l)+col*l
def lids(o):
    for (x,y),rx,ry in EY:
        s=el((x,y-2),rx-4,ry-10).astype('f4'); s=cv2.GaussianBlur(s,(0,0),6)[...,None]/255*.10; o=o*(1-s)+o*np.array([.8,.86,.9])*s # a soft lid bump
        o=arc(o,(x,y+2),rx-4,17,8,172,3.4); o=arc(o,(x-rx+7 if x<620 else x+rx-7,y+3),7,6,200 if x<620 else 250,290 if x<620 else 340,2.)
    return o
def small(o,open_): 
    (x,y),_,_=MO; y-=6
    if open_: 
        o=o*(1-(m:=cv2.GaussianBlur(el((x,y+6),12,14).astype('f4'),(0,0),.8)[...,None]/255))+np.array([44,34,66])*m; t=cv2.GaussianBlur((el((x,y+14),9,6)&el((x,y+6),10,12)).astype('f4'),(0,0),.8)[...,None]/255; o=o*(1-t)+np.array([112,98,196])*t; return arc(o,(x,y+6),12,14,0,360,1.4)
    return arc(arc(o,(x-10,y),10,8,5,175,2.2),(x+10,y),10,8,5,175,2.2)
sleep=small(lids(base.copy()),0); snore=small(lids(base.copy()),1)
# yawn: the clip's own mouth, bigger, under closed eyes
(mx,my),_,_=MO; M=np.array([[1.35,0,mx*(1-1.35)],[0,1.75,(my-18)*(1-1.75)]],'f4'); kk=np.zeros((720,1280),'u1'); hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); kk[(el(*MO,4)>0)&((hsv[...,2]<118)|((hsv[...,1]>70)&((hsv[...,0]>165)|(hsv[...,0]<12))))]=255; kk=cv2.morphologyEx(kk,cv2.MORPH_CLOSE,np.ones((7,7),'u1')); mm=cv2.warpAffine(cv2.GaussianBlur(kk,(0,0),.8),M,(1280,720)).astype('f4')[...,None]/255; yawn=lids(base.copy())*(1-mm)+cv2.warpAffine(im,M,(1280,720),flags=cv2.INTER_CUBIC)*mm
# half lids
half=small(base.copy(),0)
for (x,y),rx,ry in EY:
    e=el((x,y),rx,ry-1,1).copy(); e[:y+1]=0; e=cv2.GaussianBlur(e.astype('f4'),(0,0),.8)[...,None]/255; half=half*(1-e)+im*e; half=arc(half,(x,y+9),rx,11,188,352,4.2)
wm=cv2.GaussianBlur(cv2.dilate(km,np.ones((5,5),'u1')).astype('f4')/255,(0,0),2.5)[...,None]; nomouth=im*(1-wm)+b*wm; shock=small(nomouth.copy(),1); calm=small(nomouth.copy(),0)
aa=np.clip(a.astype('f4'),0,255)
for n,o in dict(sleep=sleep,snore=snore,yawn=yawn,half=half,shock=shock,calm=calm).items(): cv2.imwrite(f'cut/nap/{n}.png',np.dstack([o.clip(0,255),aa]).astype('u1'))
cv2.imwrite('t/nap.jpg',np.vstack([np.hstack([(o*(aa[...,None]/255)+np.array([90,170,120])*(1-aa[...,None]/255))[120:400,480:800] for o in (sleep,snore)]),np.hstack([(o*(aa[...,None]/255)+np.array([90,170,120])*(1-aa[...,None]/255))[120:400,480:800] for o in (yawn,half)])]).repeat(2,0).repeat(2,1))
