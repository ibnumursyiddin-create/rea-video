import cv2,numpy as np,torch
torch.set_num_threads(4); m=torch.jit.load('mdl/lama.pt',map_location='cpu').eval()
def inp(im,mask):
    h,w=im.shape[:2]; H,W=(h+7)//8*8,(w+7)//8*8
    a=cv2.copyMakeBorder(im[:,:,::-1].copy(),0,H-h,0,W-w,cv2.BORDER_REFLECT).astype('f4')/255; k=cv2.copyMakeBorder(mask,0,H-h,0,W-w,cv2.BORDER_REFLECT)
    with torch.no_grad(): o=m(torch.tensor(a.transpose(2,0,1))[None],torch.tensor((k>0).astype('f4'))[None,None])[0].numpy().transpose(1,2,0)
    return (o[:h,:w,::-1]*255).clip(0,255).astype('u1')
import glob
c=cv2.VideoCapture(glob.glob('clips/*gemini*')[0])
def fr(t): c.set(1,int(t*24)); return c.read()[1]
S=720/169 # contact-sheet px to frame px
def poly(im,*ps):
    k=np.zeros(im.shape[:2],'u1')
    for p in ps: cv2.fillPoly(k,[np.array(p,int)],255)
    return k
w=fr(0); k=poly(w,[(0,425),(70,425),(80,345),(265,345),(290,590),(0,600)],[(470,520),(640,410),(660,330),(820,330),(840,420),(1010,470),(1090,560),(1080,640),(980,670),(480,610)])
cv2.imwrite('pl_wide.png',inp(w,k)); cv2.imwrite('t/kw.jpg',cv2.addWeighted(w,.6,cv2.merge([k*0,k*0,k]),.4,0))
