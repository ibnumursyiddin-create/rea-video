PIE=[(0,999,[(690,475),(790,425),(1280,425),(1280,720),(630,720),(655,585)])]
KILL={k:PIE for k in('cubB','cubC','cubD','cubE')}
def solid(im,big):
    "close pin-holes and see-through patches inside a cutout, drop loose crumbs"
    a=im[...,3]; m=(a>70).astype('u1'); n,l,st,_=cv2.connectedComponentsWithStats(m)
    if n>1:
        lim=(4000 if big else 700)
        for j in range(1,n):
            if st[j,4]<lim: a[l==j]=0; m[l==j]=0
    n,l,st,_=cv2.connectedComponentsWithStats(1-m)
    for j in range(1,n):
        if st[j,4]<(4200 if big else 350): m[l==j]=1; a[l==j]=255
    e=cv2.erode(m,np.ones((3,3),'u1'),iterations=5 if big else 3); e=cv2.GaussianBlur(e.astype('f4'),(0,0),1.2); im[...,3]=np.maximum(a,e*255).astype('u1')
    return im
def rdc(f):
    im=cv2.imread(f,-1); im=solid(im,im.shape[1]>700).astype('f4'); im[...,:3]*=im[...,3:]/255; return im
KILL['cubA']=[(0,20,[(330,0),(1280,0),(1280,720),(330,720)])]
KILL['cubC']=PIE+[(38,999,[(628,430),(1280,430),(1280,720),(628,720)])]
KILL['cubE']=PIE+[(33,38,[(0,0),(180,0),(166,85),(172,130),(185,160),(0,160)])]
KILL['cubD']=PIE+[(0,999,[(684,380),(1280,380),(1280,720),(684,720)])]
KILL['cubI']=PIE+[(0,999,[(655,400),(1280,400),(1280,720),(600,720),(655,560)])]
