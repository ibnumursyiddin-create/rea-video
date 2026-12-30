import cv2
from plan_e4 import S,O,LEN
P='/home/user/rea-video/storyboards/tub-trouble/panels/'
T=dict(yawn=1.3,hide=2,count=3.4,runh=2,tub=1.8,ballh=2.5,tree=1,idea=3,squeeze=2.2,stir=2,ready=2,find1=2.5,find2=2.5,find3=2.5,cheer=2.2,wake=.6,rollp=2,bubble=5,tired=1,sorry=3,quiet=.9,tiptoe=3,blanket=3,dim=3.6,sleepy=3,fresh=2,lesson=2,bye=2.6)
c=cv2.VideoCapture('hf4/assets/storye4/story.mp4')
for k,n in enumerate(S,1): c.set(1,int(round((S[n]-O+T[n])*24))); cv2.imwrite(f'{P}e4_{k:02d}.jpg',c.read()[1],[1,84])
