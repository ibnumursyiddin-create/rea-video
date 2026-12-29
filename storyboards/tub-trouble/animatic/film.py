import html
O=26; st=[0,5,11,15,19,24,28,33,37,42,46,54,60]
# shot: [(image, from second)], camera (scale0,x0,y0,scale1,x1,y1), subtitles (from,to,who,id,en)
S=[([("pose_1a",0),("panel_01",2.4)],(1.02,0,0,1.12,10,-6),[(2.5,4.8,"Munchkin","Wah, bak mandi!","Wow, a bathtub!")]),
([("pose_2a",0),("panel_02",1.05)],(1.04,0,0,1.07,0,0),[(1.2,4.8,"Pebblepuff","Sabunnya satu tetes saja.","Just one drop of soap.")]),
([("pose_3a",0),("panel_03",1.2)],(1.02,0,0,1.10,-14,10),[(.4,3.95,"Munchkin","Satu tetes... atau semuanya?","One drop... or all of it?")]),
([("pose_4a",0),("panel_04",1.3)],(1.03,0,0,1.09,16,0),[]),
([("pose_5a",0),("panel_05",1.3)],(1.02,0,0,1.10,0,-8),[(1.6,4.6,"Munchkin","Enak sekali!","This feels so good!")]),
([("pose_6a",0),("panel_06",1.5)],(1.10,0,-8,1.05,0,0),[(1.7,3.8,"Munchkin","Eh... eh?","Uh... uh?")]),
([("pose_7a",0),("panel_07",1.2)],(1.10,0,14,1.02,0,0),[(1.5,3.9,"Giggleblossom","Terlalu banyak!","Too much!")]),
([("pose_8a",0),("panel_08",1.2)],(1.12,50,0,1.12,-60,0),[(1.4,3.7,"Munchkin","Tolooong!","Heeelp!")]),
([("pose_9a",0),("panel_09",1.3)],(1.12,60,0,1.12,-50,0),[(1.4,3.6,"Chillybean","Lagi! Lagi!","Again! Again!")]),
([("pose_10a",0),("panel_10",.9),("pose_10c",2.5)],(1.06,30,0,1.04,0,0),[]),
([("pose_11a",0),("panel_11",2.1),("pose_11c",4.7)],(1.02,0,0,1.09,0,-6),[(.2,2.1,"Munchkin","Maaf, ya.","I'm sorry."),(2.1,4.75,"Munchkin","Sedikit saja sudah cukup.","A little is enough."),(4.8,7.6,"Pebblepuff","Topinya bagus.","Nice hat.")]),
([("panel_12",0),("pose_12b",.7),("panel_12",1.4),("pose_12b",2.1),("panel_12",2.8),("pose_12b",3.5),("panel_12",4.2),("pose_12b",4.9)],(1.12,0,0,1.0,0,0),[(.9,3.6,"Semua","Sampai jumpa lagi!","See you next time!")])]
body=[]; tl=[]
def img(id,src,cls=""): return f'<img id="{id}" class="fr {cls}" src="assets/img/{src}.jpg" alt="">'
for i,(ims,cam,subs) in enumerate(S):
    n=i+1; t0=O+st[i]; d=st[i+1]-st[i]
    body.append(f'<div id="shot{n}" class="clip scene" data-start="{t0}" data-duration="{d}" data-track-index="0"><div id="cam{n}" class="cam">'+"".join(img(f"s{n}p{k}",s) for k,(s,_) in enumerate(ims))+'</div></div>')
    a,b,c,e,f,g=cam; ease="power1.inOut" if n not in(8,9) else "none"
    tl.append(f'tl.fromTo("#cam{n}",{{scale:{a},x:{b},y:{c}}},{{scale:{e},x:{f},y:{g},duration:{d},ease:"{ease}"}},{t0});')
    for k,(s,at) in enumerate(ims):
        if k: # the new pose appears on top, with a small squash on the beat
            tl.append(f'tl.set("#s{n}p{k}",{{opacity:1}},{t0+at});')
            if n!=12: tl.append(f'tl.fromTo("#s{n}p{k}",{{scaleX:1.025,scaleY:.975}},{{scaleX:1,scaleY:1,duration:.42,ease:"elastic.out(1,.45)"}},{t0+at});')
        else: tl.append(f'tl.set("#s{n}p0",{{opacity:1}},0);')
    for k,(x,y,w,a1,b1) in enumerate(subs):
        q=f"sub{n}_{k}"; z=f'{html.escape(a1)}'
        body.append(f'<div id="{q}" class="clip sub" data-start="{t0+x:.2f}" data-duration="{y-x:.2f}" data-track-index="2"><p id="{q}t" class="w{w}"><b>{z}</b><span>{html.escape(b1)}</span></p></div>')
        tl.append(f'tl.fromTo("#{q}t",{{y:16,opacity:0}},{{y:0,opacity:1,duration:.18,ease:"power2.out"}},{t0+x:.2f});')
# sliding shake (8), bonk (10), rumble (6)
for n,a0,cnt,amp in ((8,1.2,16,7),(9,1.3,14,4),(10,.9,6,12),(6,1.8,14,3)):
    t0=O+st[n-1]+a0
    for k in range(cnt): tl.append(f'tl.set("#shot{n}",{{y:{amp*(1-k/cnt)*(-1)**k:.1f}}},{t0+k*.083:.3f});')
    tl.append(f'tl.set("#shot{n}",{{y:0}},{t0+cnt*.083:.3f});')
letters="".join(f'<i id="L{k}" style="color:{c or "#fff"}">{ch if c else "&nbsp;"}</i>' for k,(ch,c) in enumerate(zip("Oopsy Garden",("#F39A2B","#F2688F","#2FA3A6","#6FA23A","#B07BE0","","#6FA23A","#F39A2B","#F2688F","#4C86C6","#B07BE0","#2FA3A6"))))
for k in range(12): tl.append(f'tl.fromTo("#L{k}",{{y:-260,rotation:{(-1)**k*14}}},{{y:0,rotation:0,duration:.6,ease:"bounce.out"}},{21.05+k*.09:.2f});')
tl+=['tl.fromTo("#camO",{scale:1.16,y:20},{scale:1.04,y:0,duration:3,ease:"power1.out"},21);','tl.fromTo("#kk",{scale:0},{scale:1,duration:.5,ease:"back.out(2)"},22.6);',
 'tl.fromTo("#camE",{scale:1.06},{scale:1.12,duration:2,ease:"none"},24);','tl.fromTo("#epc",{y:500,rotation:-6},{y:0,rotation:-2,duration:.55,ease:"back.out(1.4)"},24.05);',
 'tl.fromTo("#camZ",{scale:1.0},{scale:1.05,duration:3,ease:"none"},86);','tl.fromTo("#endc",{scale:0,rotation:-4},{scale:1,rotation:0,duration:.6,ease:"back.out(1.7)"},86.1);','tl.to("#fade",{opacity:1,duration:.45,ease:"none"},88.5);','tl.set("#op0,#ep0,#en0",{opacity:1},0);']
body.append(f'<div id="opening" class="clip scene" data-start="21" data-duration="3" data-track-index="0"><div id="camO" class="cam">{img("op0","panel_12")}</div><div class="title"><div class="big">{letters}</div><div id="kk" class="kk">Enam sahabat, satu taman</div></div></div>')
body.append(f'<div id="episode" class="clip scene" data-start="24" data-duration="2" data-track-index="0"><div id="camE" class="cam">{img("ep0","panel_05")}</div><div class="mid"><div id="epc" class="card"><small>Episode 1</small><strong>Satu Tetes Saja</strong><em>Just One Drop</em></div></div></div>')
body.append(f'<div id="ending" class="clip scene" data-start="86" data-duration="3" data-track-index="0"><div id="camZ" class="cam">{img("en0","pose_12b")}</div><div class="mid"><div id="endc" class="card"><strong>Sampai jumpa!</strong><em>Episode 2: Pai Panas</em></div></div><div id="fade"></div></div>')
CUT=[0,3.25,6,9.875,13.25,17.375,21] # cut points follow the narrator, whose take starts at 0.15 s
INTRO=[("munchkin","Munchkin","#B85F0E",1.42,"Selalu lapar!","Always hungry!"),("chillybean","Chillybean","#C8342E",4.5,"Suka meluncur!","Loves to slide!"),
 ("giggleblossom","Giggleblossom","#D0406B",7.55,"Tawanya bikin bunga mekar!","Her giggle makes flowers bloom!"),("splashyfin","Splashyfin","#1F8285",11.35,"Jago bikin gelembung!","The best bubble maker!"),
 ("pebblepuff","Pebblepuff","#5F7D2C",14.6,"Tenang, tapi suka menggelinding!","Calm, but loves to roll!"),("sparklebug","Sparklebug","#9A690A",19.15,"Selalu bersinar!","Always glowing!")]
for i,(k,nm,c,at,tr,en) in enumerate(INTRO):
    a=CUT[i]; d=CUT[i+1]-a
    body.append(f'<video id="cl{i}" class="clip scene" muted playsinline src="assets/clips/{k}.mp4" data-start="{a}" data-duration="{d}" data-track-index="0"></video><div id="nm{i}" class="clip nm" data-start="{a}" data-duration="{d}" data-track-index="2"><p id="nm{i}t" style="background:{c}">{nm}</p><div id="tr{i}" class="tr"><b>{tr}</b><span>{en}</span></div></div>')
    tl.append(f'tl.fromTo("#nm{i}t",{{scale:0,rotation:{(-1)**i*8}}},{{scale:1,rotation:{(-1)**i*-2},duration:.35,ease:"back.out(2.2)"}},{a+.4:.2f});')
    tl.append(f'tl.fromTo("#tr{i}",{{y:40,opacity:0}},{{y:0,opacity:1,duration:.25,ease:"back.out(1.6)"}},{at:.2f});')
open("hf/index.html","w").write(f'''<!DOCTYPE html><html lang="id"><head><meta charset="utf-8"><title>Oopsy Garden, episode 1 animatic</title><script src="assets/gsap.min.js"></script><style>
@font-face{{font-family:Baloo;font-weight:600;src:url(assets/fonts/baloo-2-latin-600-normal.woff2)}}@font-face{{font-family:Baloo;font-weight:800;src:url(assets/fonts/baloo-2-latin-800-normal.woff2)}}
*{{margin:0;box-sizing:border-box}}html,body{{width:1280px;height:720px;overflow:hidden;background:#000}}#root{{position:relative;width:1280px;height:720px;overflow:hidden;font-family:Baloo}}
.scene,.cam,.fr{{position:absolute;inset:0;width:1280px;height:720px}}.scene{{overflow:visible}}.fr{{inset:-14px -25px;width:1330px;height:748px;opacity:0;transform-origin:50% 80%}}
.sub{{position:absolute;left:0;right:0;bottom:44px;text-align:center;z-index:5}}.sub p{{display:inline-block;background:#3A1E14E0;color:#fff;border-radius:22px;padding:8px 28px 10px;line-height:1.1}}.sub b{{display:block;font-size:40px;font-weight:800}}.sub span{{font-size:23px;font-weight:600;color:#FFE9B8}}
.title{{position:absolute;left:0;right:0;top:26px;height:694px;text-align:center;z-index:3}}.big i{{display:inline-block;font:800 176px/1 Baloo;-webkit-text-stroke:26px #fff;paint-order:stroke fill;margin:0 -3px}}.kk{{position:absolute;left:290px;width:700px;bottom:44px;background:#3A1E14;color:#fff;font:800 52px/1 Baloo;padding:16px 30px 10px;border-radius:50px;margin-top:10px}}
video.scene{{object-fit:cover}}.tr{{width:max-content;margin:12px auto 0;background:#FFFDF6;color:#3A1E14;border-radius:26px;padding:9px 34px 8px;line-height:1.1}}.tr b{{display:block;font-size:42px;font-weight:800}}.tr span{{font-size:25px;font-weight:600;color:#5d4438}}.nm{{position:absolute;left:0;right:0;bottom:34px;text-align:center;z-index:4}}.nm p{{display:inline-block;color:#fff;font:800 80px/1 Baloo;padding:18px 50px 10px;border-radius:60px;border:9px solid #fff;-webkit-text-stroke:10px #3A1E1455;paint-order:stroke fill}}.mid{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;z-index:3}}.card{{background:#FFFDF6;color:#3A1E14;border-radius:44px;padding:34px 74px 30px;text-align:center;border:12px solid #F6C667}}.card small{{display:block;font:800 40px/1 Baloo;color:#B4572A}}.card strong{{display:block;font:800 104px/1.08 Baloo}}.card em{{display:block;font:600 40px/1.1 Baloo;color:#5d4438}}
#fade{{position:absolute;inset:0;background:#000;opacity:0;z-index:9}}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="89" data-width="1280" data-height="720" data-fps="24">{"".join(body)}<audio id="mix" src="assets/mix.wav" data-start="0" data-duration="89" data-track-index="5" data-volume="1"></audio></div>
<script>window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});{chr(10).join(tl)}window.__timelines["main"]=tl;</script></body></html>''')
