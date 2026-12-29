# matte clips: BiRefNet on every 3rd frame, optical flow carries the alpha to the frames between
import cv2,numpy as np,sys,os,glob
from matte import sess,alpha
U='clips'
def src(k): return glob.glob(f'{U}/*{k}*.mp4')[0]
J={'cubA':('gemini',0,2.5,(0,150,760,570)),'cubB':('gemini',6.3,9.7,None),'cubC':('gemini',9.9,15.1,None),'cubD':('gemini',20.3,21.5,None),'cubE':('gemini',23.2,25.3,None),'cubF':('gemini',25.8,30.1,None),'cubG':('gemini',31.8,35.0,(0,240,520,480)),
 'chilly':('Chillybean',0,5,None),'munch':('Munchkin',0,5,None),'pebble2':('Pebblepuff',1.0,5,None),'cubH':('gemini',2.9,6.3,None),'cubI':('gemini',15.1,20.3,None),'cubJ':('gemini',30.0,31.0,None),'chilly2':('Chillybean',2,5,None),'giggle':('Giggleblossom',0,5,None),'splash':('Splashyfin',0,5,None),'pebble':('Pebblepuff',0,1.2,None),'sparkle':('Sparklebug',0,5,None)}
s=sess('biref',4)
for n in [q for q in sys.argv[1:] if not os.path.exists(f'cut/{q}/ok')]:
    k,t0,t1,box=J[n]; c=cv2.VideoCapture(src(k)); fps=24; a,b=int(t0*fps),int(t1*fps); c.set(1,a); F=[]
    for _ in range(b-a):
        ok,f=c.read()
        if not ok: break
        F.append(f)
    if box: x,y,w,h=box; F=[f[y:y+h,x:x+w] for f in F]
    os.makedirs(f'cut/{n}',exist_ok=True); keys=sorted(set(list(range(0,len(F),3))+[len(F)-1])); A={}
    D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); g=[cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for f in F]
    yy,xx=np.mgrid[0:F[0].shape[0],0:F[0].shape[1]].astype('f4')
    def carry(i,j): # alpha of key i moved to frame j
        fl=D.calc(g[j],g[i],None); return cv2.remap(A[i],xx+fl[...,0],yy+fl[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    def save(i,al): cv2.imwrite(f'cut/{n}/{i:04d}.png',np.dstack([F[i],(np.clip((al-.12)/.8,0,1)*255).astype('u1')]))
    prev=None
    for i in keys:
        A[i]=alpha(s,'biref',F[i]).astype('f4'); save(i,A[i])
        if prev is not None:
            for j in range(prev+1,i): w=(j-prev)/(i-prev); save(j,carry(prev,j)*(1-w)+carry(i,j)*w)
            A.pop(prev)
        prev=i
    open(f'cut/{n}/ok','w'); print('done',n,len(F),flush=True)
