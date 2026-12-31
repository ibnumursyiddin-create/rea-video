# ren_s.py shot ... : each shot at 48 frames a second, with a tail for the dissolve into the next one
import sys; from smooth_e import *
X=.6; EX={'ep':(dict(zip('234',('baked','proud','yawn')))[EP],.4,3+X),'en':('bye',LEN['bye'],4)}; SG=f'segs{EP}'; os.makedirs(SG,exist_ok=True); GLIDE[0]=True
for q in sys.argv[1:]:
    n,o,d=EX.get(q,(q,0,None)); d=d or LEN[n]+X; F=round(d*48); STATE.clear(); SMV.clear()
    p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1280x720','-r','48','-i','-','-c:v','libx264','-preset','veryfast','-crf','10','-pix_fmt','yuv444p',f'{SG}/{q}_.mp4'],stdin=subprocess.PIPE)
    for k in range(F): p.stdin.write(shot(n,o+k/48).clip(0,255).astype('u1').tobytes())
    p.stdin.close(); p.wait(); os.replace(f'{SG}/{q}_.mp4',f'{SG}/{q}.mp4'); print('seg',q,F,flush=True)
