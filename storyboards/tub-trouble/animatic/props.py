"""Props for the composite film: tub, foam and bottle as transparent layers. 'front' layers hold only what stands in front of a character in the tub."""
import sys,numpy as np,bpy,bmesh,types
sys.path.insert(0,'..'); import build as B
MODE={'front':False}; S0=B.suds
def suds(P,par,seed=0,base=.09):
    if MODE['front'] and par is not None: P=[p for p in P if p[1]<-.18]
    if P: S0(P,par,seed,base)
B.suds=suds
def cut():
    for o in [o for o in bpy.data.objects if o.type=='CURVE']:
        dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); mw=o.matrix_world.copy(); mats=list(o.data.materials); bpy.data.objects.remove(o); q=bpy.data.objects.new('hoopm',me); bpy.context.scene.collection.objects.link(q); q.matrix_world=mw
    bpy.context.view_layer.update()
    for o in list(bpy.data.objects):
        if o.type=='MESH' and not o.name.startswith('foam'):
            m=bmesh.new(); m.from_mesh(o.data); mw=o.matrix_world
            if o.name.startswith('ball') or (o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('water')): bpy.data.objects.remove(o); m.free(); continue
            bmesh.ops.delete(m,geom=[f for f in m.faces if (mw@f.calc_center_median()).y>-.02],context='FACES'); m.to_mesh(o.data); m.free()
V=((0,-6.4,1.95),(0,0,.95),50,64,'#F4E6CC')
def go(n,view=V,w=1600,s=40): B.render(f'prop/{n}.png',view,types.SimpleNamespace(w=w,samples=s))
def T(n,foam,front): B.reset(); MODE['front']=front; B.tub((0,0,0),foam=foam); bpy.context.view_layer.update(); front and cut(); go(n); MODE['front']=False
A=dict(
 t0=lambda:T('tub0',0,0),f0=lambda:T('tub0f',0,1),t1=lambda:T('tub1',1,0),f1=lambda:T('tub1f',1,1),t2=lambda:T('tub2',2,0),f2=lambda:T('tub2f',2,1),t3=lambda:T('tub3',3,0),f3=lambda:T('tub3f',3,1),
 bottle=lambda:(B.reset(),B.bottle((0,0,0)),go('bottle',((0,-2.2,.55),(0,0,.28),60,64,'#F4E6CC'),900)),
 trail=lambda:(B.reset(),B.trail(-4.2,4.2),go('trail',((0,-9.5,1.6),(0,0,.3),42,64,'#F4E6CC'),1600)),
 hat=lambda:(B.reset(),B.suds([(0,0,0,.3),(.24,0,-.05,.2),(-.24,0,-.05,.2),(.02,0,.28,.2),(.05,0,.48,.11)],None,4),go('hat',((0,-3.2,.3),(0,0,.15),60,64,'#F4E6CC'),800)),
 puff=lambda:(B.reset(),B.suds([(0,0,0,.3),(.2,0,.1,.2)],None,9),go('puff',((0,-3.2,.2),(0,0,0),60,64,'#F4E6CC'),600)))
for k in sys.argv[1:]: A[k]()
