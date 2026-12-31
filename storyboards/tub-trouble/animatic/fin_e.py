# fin_s.py 1|2|3 : the joined film in one finish, with the text layer and sound on top
import sys; EP_=sys.argv[1]; k='2'; from concurrent.futures import ThreadPoolExecutor
if k=='3': from g3b import *; import subprocess; look=paint
else:
    from smooth_s import *; look=lambda m:finish(m,k).clip(0,255).astype('u1')
cv2.setNumThreads(1); out=f'ship/episode-{EP_}-hq.mp4'
p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1280x720','-r','48','-i','-','-i',f'hfs{EP_}/ov.mov','-i',f'hfs{EP_}/assets/mix.wav','-filter_complex','[0][1]overlay=format=auto,format=yuv420p[v]','-map','[v]','-map','2:a','-c:v','libx264','-preset','fast','-crf','19','-maxrate','3200k','-bufsize','9000k','-c:a','aac','-b:a','160k','-t','180','-movflags','+faststart',out.replace('.mp4','_.mp4')],stdin=subprocess.PIPE)
def frames():
    for q in 'abc':
        c=cv2.VideoCapture(f'mst{EP_}/{q}.mp4')
        while True:
            ok,m=c.read()
            if not ok: break
            yield m
n=0
with ThreadPoolExecutor(3) as ex:
    B=[]
    for m in frames():
        B.append(m)
        if len(B)==24: [p.stdin.write(o.tobytes()) for o in ex.map(look,B)]; n+=24; B=[]
    [p.stdin.write(o.tobytes()) for o in ex.map(look,B)]; n+=len(B)
p.stdin.close(); p.wait(); import os; assert n==8640 and p.returncode==0,('incomplete film',n); os.replace(out.replace('.mp4','_.mp4'),out); print('film',k,n,flush=True)
