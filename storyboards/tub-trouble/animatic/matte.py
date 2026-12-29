import cv2,numpy as np,onnxruntime as ort,sys,time,os
M={'isnet':('mdl/isnet-gen.onnx',(.5,)*3,(1.,)*3),'biref':('mdl/birefnet-lite.onnx',(.485,.456,.406),(.229,.224,.225))}
def sess(m,th=4):
    o=ort.SessionOptions(); o.intra_op_num_threads=th; o.enable_cpu_mem_arena=False; o.enable_mem_pattern=False; return ort.InferenceSession(M[m][0],o,providers=['CPUExecutionProvider'])
def alpha(s,m,bgr):
    h,w=bgr.shape[:2]; x=cv2.resize(bgr[:,:,::-1],(1024,1024),interpolation=cv2.INTER_AREA if h>1024 else cv2.INTER_CUBIC).astype('f4')/255
    x=((x-np.array(M[m][1],'f4'))/np.array(M[m][2],'f4')).transpose(2,0,1)[None]
    y=s.run(None,{s.get_inputs()[0].name:x})[0][0,0]
    y=1/(1+np.exp(-y)) if m=='biref' else (y-y.min())/(y.max()-y.min()+1e-6)
    return cv2.resize(y,(w,h),interpolation=cv2.INTER_LINEAR)
if __name__=='__main__':
    m=sys.argv[1]; s=sess(m,2)
    for f in sys.argv[2:]:
        im=cv2.imread(f); t=time.time(); a=alpha(s,m,im); print(m,f,round(time.time()-t,1),flush=True)
        o=im*a[...,None]+np.array([200,60,200])*(1-a[...,None]); cv2.imwrite(f'mt/{m}_{os.path.basename(f)}.jpg',cv2.resize(o,(640,360)))
