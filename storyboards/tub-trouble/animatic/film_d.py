"""film_d.py 1|2|3|4 : the hyperframes page of an episode. Soft text without boxes, cream on a gentle shade that fades in with it."""
import html,sys
EP=sys.argv[1]
if EP=='1': from plan3 import *
elif EP=='2': from plan_e2 import *
elif EP=='3': from plan_e3 import *
else: from plan_e4 import *
SRC,MIX,ONE,TWO,NEXT={'1':('story3','mix3','Satu Tetes Saja','Just One Drop','Episode 2: Pai Panas'),'2':('storye2','mixe2','Pai Panas','The Hot Pie','Episode 3: Benang Panjang'),'3':('storye3','mixe3','Benang Panjang','The Long Thread','Episode 4: Pebblepuff Tidur'),'4':('storye4','mixe4','Pebblepuff Tidur','Pebblepuff Is Sleeping','Episode 5: Lampu Padam')}[EP]
body=[]; tl=[]
for n in S:
    for k,a,b in SAY[n]:
        t=S[n]+a-.05; d=min(b-a+.6,LEN[n]-a-.02); s=html.escape(L[k][3] or L[k][1])
        body.append(f'<div id="sub_{k}" class="clip sub" data-start="{t:.3f}" data-duration="{d:.3f}" data-track-index="2"><div id="sub_{k}t" class="in"><b>{s}</b><span>{html.escape(L[k][2])}</span></div></div>')
        tl.append(f'tl.fromTo("#sub_{k}t",{{opacity:0}},{{opacity:1,duration:.25,ease:"sine.out"}},{t:.3f});tl.to("#sub_{k}t",{{opacity:0,duration:.22,ease:"sine.in"}},{t+d-.24:.3f});')
T0=CUT[-1]; T1=T0+TITLE; T2=TOTAL-END
def vid(id,src,a,d): return f'<video id="{id}" class="clip scene" muted playsinline src="{src}" data-start="{a}" data-duration="{d}" data-track-index="0"></video>'
A=f'assets/{SRC}/'
body.append(vid("story",A+"story.mp4",O,T2-O))
COLS=("#E98A2B","#E8708C","#3A9DA0","#7BA246","#A583CF","#5A8FC4"); q=0; letters=''
for k,ch in enumerate("Dillydew Garden"):
    if ch==' ': letters+='<u></u>'; continue
    letters+=f'<i id="L{q}" style="color:{COLS[q%6]}">{ch}</i>'; tl.append(f'tl.fromTo("#L{q}",{{y:-46,opacity:0,rotation:0}},{{y:{(-3,4)[q%2]},opacity:1,rotation:{(-3,3)[q%2]},duration:.6,ease:"back.out(1.6)"}},{T0+.1+q*.06:.3f});'); q+=1
tl+=[f'tl.fromTo("#kk",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.5,ease:"sine.out"}},{T0+1.2:.3f});',f'tl.fromTo("#epc",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.6,ease:"sine.out"}},{T1+.1:.3f});',
 f'tl.fromTo("#endc",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.6,ease:"sine.out"}},{T2+.15:.3f});',f'tl.set("#fade",{{opacity:0}},0);tl.to("#fade",{{opacity:1,duration:.45,ease:"none"}},{TOTAL-.5:.3f});']
body.append(vid("opv",A+"op.mp4",T0,TITLE)+f'<div id="opening" class="clip scene" data-start="{T0}" data-duration="{TITLE}" data-track-index="1"><div class="big">{letters}</div><div class="low"><div id="kk">Enam sahabat, satu taman</div></div></div>')
body.append(vid("epv",A+"ep.mp4",T1,CARD)+f'<div id="episode" class="clip scene" data-start="{T1}" data-duration="{CARD}" data-track-index="1"><div id="epc" class="card"><small>Episode {EP}</small><strong>{ONE}</strong><em>{TWO}</em></div></div>')
body.append(vid("env",A+"en.mp4",T2,END)+f'<div id="ending" class="clip scene" data-start="{T2}" data-duration="{END}" data-track-index="1"><div id="endc" class="card"><strong>Sampai jumpa!</strong><em>{NEXT}</em></div><div id="fade"></div></div>')
for i,k in enumerate(("munchkin","chillybean","giggleblossom","splashyfin","pebblepuff","sparklebug")):
    a=CUT[i]; d=CUT[i+1]-a; r=L[f"n{i+1}"]
    body.append(vid(f"cl{i}",f"assets/clips/{k}.mp4",a,d)+f'<div id="nm{i}" class="clip nm" data-start="{a}" data-duration="{d}" data-track-index="2"><div id="nm{i}s" class="in"><b id="nm{i}t">{k.capitalize()}</b><p id="tr{i}">{r[3]}<span>{r[2]}</span></p></div></div>')
    tl.append(f'tl.fromTo("#nm{i}s",{{opacity:0}},{{opacity:1,duration:.4,ease:"sine.out"}},{a+.25:.3f});tl.fromTo("#nm{i}t",{{y:22}},{{y:0,duration:.6,ease:"back.out(1.5)"}},{a+.25:.3f});tl.fromTo("#tr{i}",{{opacity:0,y:12}},{{opacity:1,y:0,duration:.35,ease:"sine.out"}},{a+1.3:.3f});')
SH='text-shadow:0 2px 3px #3a1e0aa6,0 0 20px #3a1e0acc,0 0 46px #3a1e0a80'
open({'1':'hf','2':'hf2','3':'hf3','4':'hf4'}[EP]+'/index.html','w').write(f'''<!DOCTYPE html><html lang="id"><head><meta charset="utf-8"><title>Dillydew Garden, episode {EP}</title><script src="assets/gsap.min.js"></script><style>
@font-face{{font-family:Baloo;font-weight:600;src:url(assets/fonts/baloo-2-latin-600-normal.woff2)}}@font-face{{font-family:Baloo;font-weight:800;src:url(assets/fonts/baloo-2-latin-800-normal.woff2)}}
*{{margin:0;box-sizing:border-box}}html,body{{width:1280px;height:720px;overflow:hidden;background:#000}}#root{{position:relative;width:1280px;height:720px;overflow:hidden;font-family:Baloo;color:#FFF6DF}}
.scene{{position:absolute;inset:0;width:1280px;height:720px}}video.scene{{object-fit:cover}}
.sub,.nm{{position:absolute;inset:0;z-index:5}}.in,.low{{position:absolute;left:0;right:0;bottom:0;text-align:center;line-height:1.1;{SH}}}
.in{{padding:130px 60px 34px;background:linear-gradient(#2b1c0a00,#2b1c0a4d 45%,#2b1c0a99)}}.sub b{{display:block;font-size:44px;font-weight:800}}.sub span,.nm span{{display:block;font-size:25px;font-weight:600;color:#FFE7B0}}
.nm b{{display:block;font-size:92px;line-height:1;font-weight:800}}.nm p{{font-size:40px;font-weight:600}}
.big{{position:absolute;left:0;right:0;top:20px;text-align:center;z-index:3;white-space:nowrap;filter:drop-shadow(0 7px 8px #3a1e0a55)}}.big i{{display:inline-block;font:800 140px/1 Baloo;-webkit-text-stroke:20px #FFFBEE;paint-order:stroke fill;margin:0 -1px}}.big u{{display:inline-block;width:34px}}
.low{{padding:110px 0 30px;background:linear-gradient(#2b1c0a00,#2b1c0a8c);font-size:46px;font-weight:800;z-index:3}}
.card{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;padding-bottom:40px;text-align:center;z-index:3;background:linear-gradient(#2b1c0a00 42%,#2b1c0a73 66%,#2b1c0ab3);{SH}}}.card small{{font:800 46px/1 Baloo;color:#FFE7B0}}.card strong{{font:800 116px/1.08 Baloo}}.card em{{font:600 44px/1.1 Baloo;color:#FFE7B0}}
#fade{{position:absolute;inset:0;background:#000;opacity:0;z-index:9}}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1280" data-height="720" data-fps="24">{"".join(body)}<audio id="mix" src="assets/{MIX}.wav" data-start="0" data-duration="{TOTAL}" data-track-index="5" data-volume="1"></audio></div>
<script>window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});{chr(10).join(tl)}window.__timelines["main"]=tl;</script></body></html>''')
