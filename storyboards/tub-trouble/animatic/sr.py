# Real-ESRGAN general v3 (small), 640x360 -> 1280x720
import torch,torch.nn as nn,cv2,glob,os,sys,time
class S(nn.Module):
    def __init__(s,n=64,c=32):
        super().__init__(); b=[nn.Conv2d(3,n,3,1,1),nn.PReLU(n)]
        for _ in range(c): b+=[nn.Conv2d(n,n,3,1,1),nn.PReLU(n)]
        s.body=nn.ModuleList(b+[nn.Conv2d(n,48,3,1,1)]); s.u=nn.PixelShuffle(4)
    def forward(s,x):
        o=x
        for l in s.body: o=l(o)
        return s.u(o)+nn.functional.interpolate(x,scale_factor=4,mode='nearest')
torch.set_num_threads(int(sys.argv[1])); m=S(); m.load_state_dict(torch.load('mdl/srv3.pth',map_location='cpu',weights_only=True)['params']); m.eval()
for k in sys.argv[2:]:
    nm,a,b=(k.split(':')+[0,999])[:3]; c=cv2.VideoCapture(glob.glob(f'clips/*{nm}*.mp4')[0]); os.makedirs(f'up/{nm}',exist_ok=True); i=0; t=time.time()
    while True:
        ok,f=c.read()
        if not ok or i>=int(b): break
        o=f'up/{nm}/{i:04d}.png'
        if i>=int(a) and not os.path.exists(o):
            with torch.no_grad(): y=m(torch.tensor(f[:,:,::-1].copy()).permute(2,0,1)[None].float()/255)[0].clamp(0,1).permute(1,2,0).numpy()[:,:,::-1]
            y=cv2.resize(y,(1280,720),interpolation=cv2.INTER_AREA)*255; l=cv2.resize(f,(1280,720),interpolation=cv2.INTER_CUBIC); cv2.imwrite(o,(y*.8+l*.2).clip(0,255).astype('u1'))
        i+=1
    print(nm,i,round(time.time()-t),flush=True)
