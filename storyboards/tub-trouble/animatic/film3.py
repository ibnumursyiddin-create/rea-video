import html
from plan3 import *
body=[]; tl=[]
WHO=lambda k:L[k][0]
for n in S:
    for k,a,b in SAY[n]:
        t=S[n]+a-.05; d=min(b-a+.55,LEN[n]-a-.05)
        body.append(f'<div id="sub_{k}" class="clip sub" data-start="{t:.3f}" data-duration="{d:.3f}" data-track-index="2"><p id="sub_{k}t"><b>{html.escape(L[k][1])}</b><span>{html.escape(L[k][2])}</span></p></div>')
        tl.append(f'tl.fromTo("#sub_{k}t",{{y:16,opacity:0}},{{y:0,opacity:1,duration:.18,ease:"power2.out"}},{t:.3f});')
T0=CUT[-1]; T1=T0+TITLE; T2=TOTAL-END
def vid(id,src,a,d,cls=""): return f'<video id="{id}" class="clip scene {cls}" muted playsinline src="assets/story3/{src}.mp4" data-start="{a}" data-duration="{d}" data-track-index="0"></video>'
body.append(vid("story","story",O,T2-O))
letters="".join(f'<i id="L{k}" style="color:{c or "#fff"}">{ch if c else "&nbsp;"}</i>' for k,(ch,c) in enumerate(zip("Oopsy Garden",("#F39A2B","#F2688F","#2FA3A6","#6FA23A","#B07BE0","","#6FA23A","#F39A2B","#F2688F","#4C86C6","#B07BE0","#2FA3A6"))))
for k in range(12): tl.append(f'tl.fromTo("#L{k}",{{y:-260,rotation:{(-1)**k*14}}},{{y:0,rotation:0,duration:.6,ease:"bounce.out"}},{T0+.05+k*.09:.3f});')
tl+=[f'tl.fromTo("#kk",{{scale:0}},{{scale:1,duration:.5,ease:"back.out(2)"}},{T0+1.6:.3f});',
 'tl.fromTo("#epc",{y:500,rotation:-6},{y:0,rotation:-2,duration:.55,ease:"back.out(1.4)"},%s);'%round(T1+.05,3),
 'tl.fromTo("#endc",{scale:0,rotation:-4},{scale:1,rotation:0,duration:.6,ease:"back.out(1.7)"},%s);'%round(T2+.1,3),'tl.to("#fade",{opacity:1,duration:.45,ease:"none"},%s);'%round(TOTAL-.5,3),'tl.set("#fade",{opacity:0},0);']
body.append(f'{vid("opv","op",T0,TITLE)}<div id="opening" class="clip scene" data-start="{T0}" data-duration="{TITLE}" data-track-index="1"><div class="title"><div class="big">{letters}</div><div id="kk" class="kk">Enam sahabat, satu taman</div></div></div>')
body.append(f'{vid("epv","ep",T1,CARD)}<div id="episode" class="clip scene" data-start="{T1}" data-duration="{CARD}" data-track-index="1"><div class="mid"><div id="epc" class="card"><small>Episode 1</small><strong>Satu Tetes Saja</strong><em>Just One Drop</em></div></div></div>')
body.append(f'{vid("env","en",T2,END)}<div id="ending" class="clip scene" data-start="{T2}" data-duration="{END}" data-track-index="1"><div class="mid"><div id="endc" class="card"><strong>Sampai jumpa!</strong><em>Episode 2: Pai Panas</em></div></div><div id="fade"></div></div>')
COL=[("munchkin","#B85F0E"),("chillybean","#C8342E"),("giggleblossom","#D0406B"),("splashyfin","#1F8285"),("pebblepuff","#5F7D2C"),("sparklebug","#9A690A")]
INTRO=[(k,k.capitalize(),c,CUT[i]+1.35,L[f"n{i+1}"][3],L[f"n{i+1}"][2]) for i,(k,c) in enumerate(COL)]
for i,(k,nm,c,at,tr,en) in enumerate(INTRO):
    a=CUT[i]; d=CUT[i+1]-a
    body.append(f'<video id="cl{i}" class="clip scene" muted playsinline src="assets/clips/{k}.mp4" data-start="{a}" data-duration="{d}" data-track-index="0"></video><div id="nm{i}" class="clip nm" data-start="{a}" data-duration="{d}" data-track-index="2"><p id="nm{i}t" style="background:{c}">{nm}</p><div id="tr{i}" class="tr"><b>{tr}</b><span>{en}</span></div></div>')
    tl.append(f'tl.fromTo("#nm{i}t",{{scale:0,rotation:{(-1)**i*8}}},{{scale:1,rotation:{(-1)**i*-2},duration:.35,ease:"back.out(2.2)"}},{a+.4:.2f});')
    tl.append(f'tl.fromTo("#tr{i}",{{y:40,opacity:0}},{{y:0,opacity:1,duration:.25,ease:"back.out(1.6)"}},{at:.2f});')
open("hf/index.html","w").write(f'''<!DOCTYPE html><html lang="id"><head><meta charset="utf-8"><title>Oopsy Garden, episode 1</title><script src="assets/gsap.min.js"></script><style>
@font-face{{font-family:Baloo;font-weight:600;src:url(assets/fonts/baloo-2-latin-600-normal.woff2)}}@font-face{{font-family:Baloo;font-weight:800;src:url(assets/fonts/baloo-2-latin-800-normal.woff2)}}
*{{margin:0;box-sizing:border-box}}html,body{{width:1280px;height:720px;overflow:hidden;background:#000}}#root{{position:relative;width:1280px;height:720px;overflow:hidden;font-family:Baloo}}
.scene,.cam,.fr{{position:absolute;inset:0;width:1280px;height:720px}}.scene{{overflow:visible}}.fr{{inset:-14px -25px;width:1330px;height:748px;opacity:0;transform-origin:50% 80%}}
.sub{{position:absolute;left:0;right:0;bottom:44px;text-align:center;z-index:5}}.sub p{{display:inline-block;background:#3A1E14E0;color:#fff;border-radius:22px;padding:8px 28px 10px;line-height:1.1}}.sub b{{display:block;font-size:40px;font-weight:800}}.sub span{{font-size:23px;font-weight:600;color:#FFE9B8}}
.title{{position:absolute;left:0;right:0;top:26px;height:694px;text-align:center;z-index:3}}.big i{{display:inline-block;font:800 176px/1 Baloo;-webkit-text-stroke:26px #fff;paint-order:stroke fill;margin:0 -3px}}.kk{{position:absolute;left:290px;width:700px;bottom:44px;background:#3A1E14;color:#fff;font:800 52px/1 Baloo;padding:16px 30px 10px;border-radius:50px;margin-top:10px}}
video.scene{{object-fit:cover}}.tr{{width:max-content;margin:12px auto 0;background:#FFFDF6;color:#3A1E14;border-radius:26px;padding:9px 34px 8px;line-height:1.1}}.tr b{{display:block;font-size:42px;font-weight:800}}.tr span{{font-size:25px;font-weight:600;color:#5d4438}}.nm{{position:absolute;left:0;right:0;bottom:34px;text-align:center;z-index:4}}.nm p{{display:inline-block;color:#fff;font:800 80px/1 Baloo;padding:18px 50px 10px;border-radius:60px;border:9px solid #fff;-webkit-text-stroke:10px #3A1E1455;paint-order:stroke fill}}.mid{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;z-index:3}}.card{{background:#FFFDF6;color:#3A1E14;border-radius:44px;padding:34px 74px 30px;text-align:center;border:12px solid #F6C667}}.card small{{display:block;font:800 40px/1 Baloo;color:#B4572A}}.card strong{{display:block;font:800 104px/1.08 Baloo}}.card em{{display:block;font:600 40px/1.1 Baloo;color:#5d4438}}
#fade{{position:absolute;inset:0;background:#000;opacity:0;z-index:9}}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1280" data-height="720" data-fps="24">{"".join(body)}<audio id="mix" src="assets/mix3.wav" data-start="0" data-duration="{TOTAL}" data-track-index="5" data-volume="1"></audio></div>
<script>window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});{chr(10).join(tl)}window.__timelines["main"]=tl;</script></body></html>''')
