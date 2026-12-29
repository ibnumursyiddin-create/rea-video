"""Cast, set and storyboard panels for the "Tub Trouble" pilot, modelled in Blender.

pip install bpy==5.3.1 scikit-image      (Python 3.13)
python build.py panel 1 2 3 --out panels [--w 1280 --samples 64]
python build.py cast --out panels        (line-up + one portrait per character)
python build.py blend --out .            (cast.blend, to open in Blender or drive with mcp-for-blender)
"""
import argparse, math, os, sys
import bpy, numpy as np
from mathutils import Vector, Euler
from mathutils.bvhtree import BVHTree
from skimage.measure import marching_cubes

HAZE = "#FFE9B8"
A = lambda *v: np.array(v, float)


def lin(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return np.array([x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c])


# ---------- soft modelling: smooth union of ellipsoids and capsules ----------
def ell(c, r, rot=(0, 0, 0)):
    M = np.array(Euler(rot).to_matrix()); c, r = A(*c), A(*r)
    def f(P):
        q = (P - c) @ M; k0 = np.linalg.norm(q / r, axis=-1); k1 = np.linalg.norm(q / r ** 2, axis=-1)
        return k0 * (k0 - 1) / np.maximum(k1, 1e-6)
    f.box = (c - r.max(), c + r.max()); return f


def cap(a, b, ra, rb=None):
    rb = ra if rb is None else rb; a, b = A(*a), A(*b); d = b - a
    def f(P):
        t = np.clip(((P - a) @ d) / max(d @ d, 1e-9), 0, 1)
        return np.linalg.norm(P - a - t[..., None] * d, axis=-1) - (ra + (rb - ra) * t)
    m = max(ra, rb); f.box = (np.minimum(a, b) - m, np.maximum(a, b) + m); return f


def smin(a, b, k):
    h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b + (a - b) * h - k * h * (1 - h)


def new_mesh(name, v, f, col=None, mat=None, parent=None, smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata(np.asarray(v).tolist(), [], np.asarray(f).tolist())
    if col is not None:
        at = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
        at.data.foreach_set("color", np.c_[col, np.ones(len(col))].astype("f").ravel())
    if smooth: me.polygons.foreach_set("use_smooth", np.ones(len(me.polygons), bool))
    ob = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(ob)
    if mat: me.materials.append(mat)
    if parent: ob.parent = parent
    return ob


def blob(name, parts, k, mat, paint=None, parent=None, h=.022, warp=None):
    lo = np.min([p.box[0] for p in parts], 0) - .12; hi = np.max([p.box[1] for p in parts], 0) + .12
    n = np.ceil((hi - lo) / h).astype(int) + 1
    G = np.stack(np.meshgrid(*[lo[i] + h * np.arange(n[i]) for i in range(3)], indexing="ij"), -1)
    d = parts[0](G)
    for p in parts[1:]: d = smin(d, p(G), k)
    if warp: d = d + warp(G)
    v, f, _, _ = marching_cubes(d, 0, spacing=(h,) * 3, gradient_direction="descent"); v += lo
    ob = new_mesh(name, v, f, paint(v) if paint else None, mat, parent)
    ob["n"] = len(v); ob_v[ob.name] = (v, f); return ob


ob_v = {}


def surf(ob):
    v, f = ob_v[ob.name]; t = BVHTree.FromPolygons(v.tolist(), f.tolist())
    def at(x, z, out=0.0):
        p, n, *_ = t.ray_cast(Vector((x, -5, z)), Vector((0, 1, 0)))
        return (p + n * out, n) if p else (Vector((x, 0, z)), Vector((0, -1, 0)))
    return at


def noise(P, s, seed=0):
    r = np.random.default_rng(seed); o = 0
    for i in range(7):
        w = r.normal(size=3); w /= np.linalg.norm(w); o = o + np.sin(P @ w * s * (1 + .35 * i) + r.uniform(0, 6.28))
    return o / 3.2


# ---------- materials ----------
def mat(name, color=None, rough=.6, sss=0., bump=0., bscale=60, sheen=0., emit=0., alpha=1., trans=0., haze=True, coat=0.):
    if name in bpy.data.materials: return bpy.data.materials[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes, nt.links
    b = N["Principled BSDF"]; out = N["Material Output"]; I = b.inputs
    if color is None:
        a = N.new("ShaderNodeAttribute"); a.attribute_name = "Col"; L.new(a.outputs["Color"], I["Base Color"])
        if emit: L.new(a.outputs["Color"], I["Emission Color"])
    else:
        I["Base Color"].default_value = (*lin(color), 1); I["Emission Color"].default_value = (*lin(color), 1)
    I["Roughness"].default_value = rough; I["Emission Strength"].default_value = emit; I["Alpha"].default_value = alpha
    I["Transmission Weight"].default_value = trans; I["Sheen Weight"].default_value = sheen; I["Coat Weight"].default_value = coat
    if sss:
        I["Subsurface Weight"].default_value = sss; I["Subsurface Radius"].default_value = (.12, .06, .03); I["Subsurface Scale"].default_value = .5
    if bump:
        n = N.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = bscale; n.inputs["Detail"].default_value = 3
        c = N.new("ShaderNodeTexCoord"); L.new(c.outputs["Object"], n.inputs["Vector"])
        u = N.new("ShaderNodeBump"); u.inputs["Strength"].default_value = bump; u.inputs["Distance"].default_value = .02
        L.new(n.outputs[0], u.inputs["Height"]); L.new(u.outputs[0], I["Normal"])
    if haze:
        cd = N.new("ShaderNodeCameraData"); r = N.new("ShaderNodeMapRange"); r.inputs[1].default_value = 9; r.inputs[2].default_value = 46
        r.inputs[4].default_value = .5; L.new(cd.outputs["View Distance"], r.inputs[0])
        e = N.new("ShaderNodeEmission"); e.inputs[0].default_value = (*lin(HAZE), 1); e.inputs[1].default_value = .95
        x = N.new("ShaderNodeMixShader"); L.new(r.outputs[0], x.inputs[0]); L.new(b.outputs[0], x.inputs[1]); L.new(e.outputs[0], x.inputs[2])
        L.new(x.outputs[0], out.inputs[0])
    return m


FUR = lambda: mat("fur", rough=.75, sss=.12, bump=.35, bscale=90, sheen=.35)
SKIN = lambda: mat("skin", rough=.5, sss=.2)
INK = lambda: mat("ink", "#3A1E14", rough=.45)
EYE = lambda: mat("eye", rough=.08, coat=1.)
GLINT = lambda: mat("glint", "#FFFFFF", emit=2.5)


def empty(loc=(0, 0, 0), rot=(0, 0, 0), s=1., parent=None):
    e = bpy.data.objects.new("rig", None); bpy.context.collection.objects.link(e)
    e.location, e.rotation_euler, e.scale = loc, rot, (s,) * 3; e.parent = parent; return e


def ball(c, r, m, parent=None, rot=(0, 0, 0), col=None, seg=32):
    u, w = np.meshgrid(np.linspace(0, 2 * np.pi, seg, endpoint=False), np.linspace(0, np.pi, seg // 2 + 1))
    v = np.stack([np.sin(w) * np.cos(u), np.sin(w) * np.sin(u), np.cos(w)], -1).reshape(-1, 3)
    i, j = np.meshgrid(np.arange(seg // 2), np.arange(seg), indexing="ij"); q = lambda a, b: (a * seg + b % seg).ravel()
    f = np.stack([q(i, j), q(i + 1, j), q(i + 1, j + 1), q(i, j + 1)], -1)
    r = A(*r) if np.ndim(r) else A(r, r, r)
    ob = new_mesh("ball", v * r, f, col(v) if col else None, m, parent); ob.location = c; ob.rotation_euler = rot; return ob


def tube(pts, r, m, parent=None, taper=None):
    cu = bpy.data.curves.new("tube", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = r; cu.bevel_resolution = 4; cu.use_fill_caps = True
    s = cu.splines.new("NURBS"); s.points.add(len(pts) - 1); s.use_endpoint_u = True; s.order_u = 3
    for i, p in enumerate(pts): s.points[i].co = (*p, 1); s.points[i].radius = taper[i] if taper else 1
    cu.materials.append(m); ob = bpy.data.objects.new("tube", cu); bpy.context.collection.objects.link(ob); ob.parent = parent; return ob


# ---------- faces ----------
def eye(at, x, z, r, par, look=(0, 0), state="open", iris="#6B3A17", lid=None):
    p, n = at(x, z)
    if state in ("shut", "sad"):
        s = 1 if state == "shut" else -1
        tube([at(x + r * t, z + s * r * .55 * (1 - t * t) - r * .1, .012)[0] for t in np.linspace(-1, 1, 7)], r * .13, INK(), par); return
    if state == "wide": r *= 1.18
    g = Vector((look[0], -1, look[1])).normalized()
    a, b = (.52, .33) if state == "wide" else (.86, .6)
    def col(v):
        d = np.arccos(np.clip(v @ A(*g), -1, 1)); c = np.tile(lin("#FFFDF8"), (len(v), 1))
        c[d < a] = lin(iris); c[(d < a) & (v[:, 2] < g[2] - .15)] = lin(iris) * 1.9; c[d < b] = lin("#1A0D08"); return c
    c = p - Vector((0, 1, 0)) * r * .12 + n * -r * .38
    ball(c, (r, r * .72, r * 1.12), EYE(), par, col=col, seg=96)
    rim = [c + Vector((r * 1.02 * math.cos(t), -r * .3, r * 1.14 * math.sin(t))) for t in np.linspace(.15, math.pi - .15, 9)]
    tube(rim, r * .085, INK(), par)
    h = c + Vector((g.x * r * .72 + r * .2, -r * .74, g.z * r + r * .3)); ball(h, r * .13, GLINT(), par, seg=16)


def brow(at, x, z, w, tilt, par, m=None, t=.02):
    tube([at(x + u * w, z + (-tilt * u * (1 if x > 0 else -1) + .35 * (1 - u * u)) * w, .012)[0] for u in (-1, -.4, .2, 1)], t, m or INK(), par, taper=[.5, 1, 1, .5])


def mouth(at, x, z, w, kind, par):
    if kind in ("smile", "frown", "flat"):
        s = {"smile": 1, "frown": -1, "flat": .1}[kind]
        tube([at(x + w * t, z + s * w * .45 * (t * t - 1) + (0 if s > 0 else -w * .1), .006)[0] for t in np.linspace(-1, 1, 9)], w * .09, INK(), par)
    else:
        ry = w * (.95 if kind == "O" else .62); rx = w * (.6 if kind == "O" else .95); p, _ = at(x, z - ry * .35)
        ball(p, (rx, w * .22, ry), mat("maw", "#5A1A1A", rough=.5), par)
        ball(p + Vector((0, -w * .1, -ry * .42)), (rx * .62, w * .17, ry * .38), mat("tongue", "#E87A7E", rough=.4), par)


def blush(at, x, z, r, par, c="#F08A78"):
    p, n = at(x, z); ball(p - n * r * .02, (r * 1.25, r * .1, r * .8), mat("blush" + c, c, rough=.7, sss=.2, alpha=.6), par, rot=n.to_track_quat("Y", "Z").to_euler())


def suds(points, par, seed=0, base=.09):
    """Foam: a smooth union of many little spheres around the given points (x, y, z, radius)."""
    r = np.random.default_rng(seed); parts = []
    for x, y, z, R in points:
        n = int(10 + 26 * min(R, 1.2)); d = r.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]
        parts.append(ell((x, y, z), (R * .9,) * 3))
        for u in d:
            s = R * r.uniform(.2, .42); parts.append(ell(A(x, y, z) + u * R * .82, (s,) * 3))
    size = max(p.box[1].max() for p in parts) - min(p.box[0].min() for p in parts)
    return blob("foam", parts, .025, mat("foam", "#FBFDFF", rough=.35, sss=.25, bump=.5, bscale=45, sheen=.2), parent=par, h=max(.018, size / 150))


def bubbles(n, lo, hi, seed=1, r=(.03, .13)):
    g = np.random.default_rng(seed); m = bpy.data.materials.get("bubble")
    if not m:
        m = bpy.data.materials.new("bubble"); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links
        lw = N.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value = .32
        rp = N.new("ShaderNodeValToRGB"); e = rp.color_ramp.elements
        for i, (p, c) in enumerate(((0, "#FFFFFF"), (.35, "#9FE3F5"), (.6, "#F7A8D8"), (1, "#FFF3B0"))):
            q = e[i] if i < 2 else e.new(p); q.position = p; q.color = (*lin(c), 1)
        gl = N.new("ShaderNodeEmission"); gl.inputs[1].default_value = 1.1; tr = N.new("ShaderNodeBsdfTransparent"); mx = N.new("ShaderNodeMixShader")
        pw = N.new("ShaderNodeMath"); pw.operation = "MULTIPLY"; pw.inputs[1].default_value = .75
        L.new(lw.outputs["Facing"], rp.inputs[0]); L.new(rp.outputs[0], gl.inputs[0]); L.new(lw.outputs["Facing"], pw.inputs[0])
        L.new(pw.outputs[0], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(gl.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], N["Material Output"].inputs[0])
    for _ in range(n):
        c, s = g.uniform(lo, hi), g.uniform(*r); ball(c, s, m, seg=48); ball(c + A(-.35, -.75, .45) * s, s * .13, GLINT(), seg=12)


# ---------- cast: every character faces -Y, feet on z = 0 ----------
def tutul(loc, turn=0., tilt=0., head=(0, 0, 0), L=(.5, -.1, .55), R=(-.5, -.1, .55), eyes="open", look=(0, 0), brows=0., mth="smile", ears=0., mud=0., beard=False, wave=None, s=1., lean=0.):
    """Leopard cub."""
    g = empty(loc, (lean, tilt, turn), s); O, C, D, B = map(lin, ("#EDA03A", "#F8E6BC", "#4A2A1A", "#7A4B28"))
    rng = np.random.default_rng(4)
    def muddy(v, c, sc):
        if mud:
            q = noise(v, 7, 9) + (sc - v[:, 2]) * 1.3; c[q > 1.05 - mud] = B
        return c
    def pb(v):
        c = np.tile(O, (len(v), 1)); arm = np.min([cap(A(sx * .22, -.02, .82), h, .13)(v) for sx, h in ((1, L), (-1, R))], 0); belly = (arm > .03) & ((v[:, 0] / .235) ** 2 + ((v[:, 2] - .56) / .32) ** 2 < 1) & (v[:, 1] < -.1); c[belly] = C
        done = []
        for i in rng.permutation(len(v))[:5000]:
            p = v[i]
            if ((p[0] / .29) ** 2 + ((p[2] - .56) / .38) ** 2 < 1 and p[1] < -.05) or p[2] < .12 or any(np.linalg.norm(p - q) < .155 for q in done): continue
            done.append(p); r = rng.uniform(.028, .05); d = np.linalg.norm((v - p) * rng.uniform(.8, 1.2, 3), axis=1); c[d < r] = D
        for h in (L, R): c[np.linalg.norm(v - (A(*h) + A(0, -.03, -.1)), axis=1) < .035] = D
        return muddy(v, c, .45)
    parts = [ell((0, 0, .55), (.33, .28, .4)), ell((0, 0, .8), (.24, .21, .2))]
    for sx in (1, -1): parts += [cap((sx * .17, 0, .32), (sx * .19, -.02, .12), .15, .14), ell((sx * .2, -.08, .08), (.14, .19, .09))]
    for sx, h in ((1, L), (-1, R)):
        a, h = A(sx * .22, -.02, .82), A(*h); m = (a + h) / 2 + A(sx * .07, .03, -.05)
        parts += [cap(a, m, .105, .1), cap(m, h, .1, .105), ell(h, (.125, .12, .115))]
    blob("tutul_body", parts, .07, FUR(), pb, g, h=.018)
    T = [A(.1, .22, .3), A(.35, .42, .22), A(.62, .45, .35), A(.72, .42, .6), A(.66, .4, .78)]
    def pt(v):
        d = np.min([np.linalg.norm(v - t, axis=1) + 0 for t in T], 0); q = v[:, 2] * 1 + v[:, 0] * .8
        c = np.tile(O, (len(v), 1)); c[(np.sin(q * 26) > .35) & (v[:, 0] > .25)] = D; c[v[:, 2] > .72] = D; return c
    blob("tutul_tail", [cap(T[i], T[i + 1], .075, .075) for i in range(4)], .04, FUR(), pt, g, h=.016)
    for sx, h in ((1, L), (-1, R)):
        for t in (-1, 0, 1): ball(A(*h) + A(t * .055, -.108, -.045), (.014, .022, .02), INK(), g, seg=12)
        if wave == sx:
            ball(A(*h) + A(0, -.105, -.01), (.05, .025, .04), mat("pad", "#8A5638", rough=.6), g)
            for t in (-1, 0, 1): ball(A(*h) + A(t * .055, -.1, .065), (.02, .018, .024), mat("pad", "#8A5638"), g, seg=16)
    H = empty((0, -.03, 1.27), head, 1, g)
    hp = [ell((0, 0, 0), (.49, .42, .43)), ell((0, -.1, -.14), (.43, .33, .27)), ell((0, -.36, -.15), (.18, .14, .13))]
    E = []
    for sx in (1, -1):
        c = A(sx * (.37 + .08 * ears), .05, .37 - .13 * ears); E.append((sx, c)); hp.append(ell(c, (.16, .08, .16), (0, sx * (.3 + 1.0 * ears), 0)))
    spots = [(0, .4, .05), (.13, .34, .04), (-.13, .34, .045), (.24, .27, .035), (-.25, .27, .035), (.03, .27, .028), (.41, .13, .045), (-.41, .13, .045), (.44, -.02, .035), (-.44, -.02, .038), (.36, -.24, .035), (-.36, -.24, .035), (-.08, .22, .022), (.1, .2, .022)]
    def ph(v):
        c = np.tile(O, (len(v), 1)); c[((v[:, 0] / .185) ** 2 + ((v[:, 2] + .165) / .135) ** 2 < 1) & (v[:, 1] < -.3)] = C
        for sx, e in E:
            q = v - e; near = np.linalg.norm(q, axis=1); c[(near < .19) & (v[:, 1] > .02)] = D; c[(near < .19) & (near > .135) & (v[:, 2] > e[2])] = D
            c[(near < .1) & (v[:, 1] < .03)] = lin("#F3C98E")
        for x, z, r in spots: c[(np.hypot(v[:, 0] - x, (v[:, 2] - z) * .85) < r) & (v[:, 1] < .15)] = D
        for i in range(14):
            a = rng.uniform(.2, 2.9); p = A(.49 * math.cos(a), .42 * math.sin(a), rng.uniform(-.2, .35)); c[np.linalg.norm(v - p, axis=1) < .06] = D
        return muddy(v, c, -.15)
    at = surf(blob("tutul_head", hp, .07, FUR(), ph, H, h=.013))
    for sx in (1, -1):
        eye(at, sx * .19, .035, .108, H, look, eyes); brow(at, sx * .19, .215 + (.03 if eyes == "wide" else 0), .06, brows + .4, H, t=.018); blush(at, sx * .32, -.13, .05, H)
    ball(at(0, -.085)[0] + Vector((0, -.005, 0)), (.062, .04, .042), mat("nose", "#5B2E20", rough=.25), H)
    mouth(at, 0, -.2, .085, mth, H)
    tube([(0, 0, .41), (.02, -.05, .5), (.07, -.07, .52)], .03, FUR_TUFT(), H, taper=[1, .8, .2]); tube([(-.03, .02, .4), (-.05, 0, .49), (-.1, -.02, .5)], .028, FUR_TUFT(), H, taper=[1, .8, .2])
    if beard:
        suds([(0, -.4, -.33, .14), (.15, -.32, -.27, .11), (-.15, -.32, -.27, .11), (0, -.36, -.47, .09)], H, 3); suds([(0, -.02, .47, .17), (.13, -.02, .42, .1), (-.14, 0, .42, .11), (.03, -.02, .64, .09)], H, 5)
    return g


FUR_TUFT = lambda: mat("tuft", "#4A2A1A", rough=.7)


def melati(loc, turn=0., L=(.34, -.08, .62), R=(-.34, -.08, .62), eyes="open", look=(0, 0), brows=0., mth="smile", head=(0, 0, 0), s=1., tilt=0.):
    """Flower fairy; hovers, so loc z is usually above the grass."""
    g = empty(loc, (0, tilt, turn), s); sk = mat("fskin", "#FBCDB4", rough=.5, sss=.25); pk = mat("petal", rough=.55, sss=.25, sheen=.3)
    P1, P2 = lin("#F48FB0"), lin("#FCD3DC"); shade = lambda lo, hi: lambda v: P2 + (P1 - P2) * np.clip((v[:, 2] - lo) / (hi - lo), 0, 1)[:, None]
    for sx in (1, -1):
        tube([(sx * .08, 0, .5), (sx * .085, -.01, .3), (sx * .085, .02, .13)], .045, sk, g); green = mat("leaf", "#7FB24A", rough=.55, sss=.15)
        ball((sx * .085, -.04, .09), (.06, .1, .06), green, g); tube([(sx * .085, .04, .1), (sx * .085, .08, .2)], .03, green, g, taper=[1, .1])
    for ring, n, z, r, l in ((0, 9, .55, .17, .2), (1, 7, .62, .11, .2)):
        for i in range(n):
            a = 2 * math.pi * (i + ring * .5) / n
            blob("skirt", [ell((0, 0, 0), (.105, .035, l), (0, 0, 0))], .01, pk, lambda v: P1 + (P2 - P1) * np.clip(.5 - v[:, 2] / (2 * l), 0, 1)[:, None], g, h=.02).matrix_local = (Euler((0, 0, a + math.pi / 2)).to_matrix().to_4x4()) @ __import__("mathutils").Matrix.Translation((0, -r, z)) @ Euler((-.38, 0, 0)).to_matrix().to_4x4()
    blob("bodice", [ell((0, 0, .8), (.13, .1, .15)), ell((0, 0, .66), (.12, .1, .1))], .05, pk, lambda v: np.tile(P1, (len(v), 1)), g, h=.015)
    for i in range(7):
        a = 2 * math.pi * i / 7; ball((.1 * math.cos(a), .085 * math.sin(a), .93), (.035, .07, .02), mat("leaf", "#7FB24A"), g, rot=(-.7, 0, a - math.pi / 2), seg=16)
    for sx, h in ((1, L), (-1, R)):
        a, h = A(sx * .11, 0, .87), A(*h); m = (a + h) / 2 + A(sx * .03, .03, -.02); tube([a, m, h], .036, sk, g); ball(h, (.048, .04, .052), sk, g)
    w = mat("wing", "#FFB9D2", rough=.25, emit=.18, alpha=.55, sheen=.5)
    for sx in (1, -1): ball((sx * .36, .16, .98), (.3, .012, .17), w, g, rot=(0, sx * -.5, sx * .35)); ball((sx * .3, .16, .7), (.2, .012, .12), w, g, rot=(0, sx * .45, sx * .35))
    H = empty((0, -.02, 1.23), head, 1, g)
    at = surf(blob("fairy_head", [ell((0, 0, 0), (.31, .28, .29)), ell((0, -.05, -.12), (.24, .2, .16))], .06, sk, None, H, h=.014))
    for sx in (1, -1): blob("fear", [cap((sx * .28, .02, -.03), (sx * .46, .06, .08), .06, .012)], .02, sk, None, H, h=.012)
    hp = [ell((0, .07, .07), (.36, .31, .31))]
    for a, y in ((-1.0, -.17), (-.35, -.23), (.35, -.23), (1.0, -.17)): hp.append(ell((.27 * math.sin(a), y, .2), (.135, .07, .15), (.35, a * .5, 0)))
    for sx in (1, -1): hp.append(ell((sx * .29, -.06, -.02), (.06, .1, .2), (0, sx * .1, 0)))
    blob("fhair", hp, .02, pk, shade(-.25, .3), H, h=.014)
    for i in range(6): a = i * 1.047; ball((.08 * math.cos(a), .03 + .08 * math.sin(a), .385), (.035, .085, .014), mat("leaf", "#7FB24A"), H, rot=(-.35, 0, a - 1.57), seg=16)
    for sx in (1, -1):
        tube([(0, .03, .38), (sx * .05, 0, .6), (sx * .2, -.03, .68), (sx * .26, -.03, .56)], .011, mat("leaf", "#7FB24A"), H)
        blob("bell", [ell((sx * .27, -.03, .5), (.058, .058, .075))], .01, mat("bell", "#FFF0B0", emit=1.1), None, H, h=.012)
        eye(at, sx * .125, -.01, .068, H, look, eyes, "#A2476B"); brow(at, sx * .125, .105, .04, brows, H, mat("fbrow", "#C75B80"), .009); blush(at, sx * .2, -.105, .034, H, "#F58CA0")
    ball(at(0, -.07)[0], (.02, .018, .016), sk, H, seg=16); mouth(at, 0, -.13, .05, mth, H); return g


def salju(loc, turn=0., tilt=0., lean=0., eyes="open", look=(0, 0), brows=0., beak=0., L=(.45, -.05, .4), R=(-.45, -.05, .4), s=1.):
    """Penguin with the striped scarf."""
    g = empty(loc, (lean, tilt, turn), s); N, W = lin("#3E5F95"), lin("#FBF8F0"); m = mat("feather", rough=.6, sss=.1, bump=.25, bscale=80, sheen=.3)
    def p(v):
        c = np.tile(N, (len(v), 1)); x = np.abs(v[:, 0]); f = v[:, 1] < -.02
        c[f & ((v[:, 0] / .28) ** 2 + ((v[:, 2] - .36) / .33) ** 2 < 1)] = W
        for sx in (1, -1): c[f & (((v[:, 0] - sx * .105) / .15) ** 2 + ((v[:, 2] - .83) / .165) ** 2 < 1)] = W
        return c
    at = surf(blob("salju", [ell((0, 0, .4), (.36, .31, .38)), ell((0, -.01, .83), (.29, .265, .25))], .1, m, p, g, h=.013))
    for sx, h in ((1, L), (-1, R)): blob("flip", [cap((sx * .27, 0, .6), h, .075, .045)], .02, m, lambda v: np.tile(N, (len(v), 1)), g, h=.018)
    o = mat("beak", "#F2A23A", rough=.4, sss=.1)
    for sx in (1, -1):
        blob("foot", [ell((sx * .14, -.12, .04), (.11, .16, .045))], .02, o, None, g, h=.018)
        eye(at, sx * .105, .85, .058, g, look, eyes, "#3A2A20"); brow(at, sx * .105, .955, .035, brows, g, t=.009); blush(at, sx * .19, .77, .03, g)
    c = at(0, .775)[0]; ball(c, (.075, .1, .03), o, g, rot=(-.12 - beak * .25, 0, 0))
    if beak: ball(c + Vector((0, .01, -.045 * beak)), (.058, .075, .022), mat("beak2", "#D9772E"), g, rot=(.35 * beak, 0, 0))
    for a, x in ((0, 0), (.5, .04), (-.5, -.04)): tube([(x, 0, 1.05), (x * 1.6, .01, 1.13), (x * 3, .03, 1.18)], .025, mat("navy", "#3E5F95"), g, taper=[1, .8, .1])
    def sc(v):
        a = np.arctan2(v[:, 1], v[:, 0]); q = np.where(v[:, 2] < .52, v[:, 2] * 5, a * 2.4); k = (np.floor(q * 1.6) % 2).astype(bool); return np.where(k[:, None], lin("#D8453E"), lin("#FFF1E2"))
    rg = [A(.31 * math.cos(a), .29 * math.sin(a), .62) for a in np.linspace(0, 2 * math.pi, 19)]
    blob("scarf", [cap(rg[i], rg[i + 1], .068) for i in range(18)] + [cap((.14, -.33, .58), (.17, -.38, .3), .06, .065)], .02, mat("wool", rough=.9, bump=.8, bscale=70, sheen=.4), sc, g, h=.014); return g


def batu(loc, turn=0., L=(.66, -.1, .5), R=(-.66, -.1, .5), eyes="open", look=(0, 0), brows=0., mth="smile", foam=False, s=1., tilt=0.):
    """Mossy rock."""
    g = empty(loc, (0, tilt, turn), s); m = mat("rock", rough=.9, bump=.9, bscale=22)
    def p(v):
        n = noise(v, 6, 3); c = lin("#8E9187") * (1 + .16 * noise(v, 14, 5))[:, None]
        k = (n + (v[:, 2] - .78) * 2.6 + np.where(v[:, 1] < -.2, -.35, .3) > .55) | ((n > .75) & (v[:, 2] < .42)); c[k] = lin("#86A544") * (1 + .25 * noise(v[k], 40, 6))[:, None]; return np.clip(c, 0, 1)
    parts = [ell((0, 0, .55), (.5, .42, .46)), ell((0, .02, .86), (.36, .33, .26))]
    for sx, h in ((1, L), (-1, R)): parts += [cap((sx * .42, 0, .62), h, .11, .12), ell(h, (.14, .12, .15)), cap((sx * .22, 0, .2), (sx * .23, -.02, .07), .16, .15)]
    at = surf(blob("batu", parts, .06, m, p, g, h=.017, warp=lambda P: .018 * noise(P, 9, 2) + .008 * noise(P, 24, 8)))
    for sx in (1, -1): eye(at, sx * .15, .77, .066, g, look, eyes, "#5B4326"); brow(at, sx * .15, .885, .065, brows, g, mat("mossbrow", "#6F8C36", rough=1), .026)
    mouth(at, 0, .6, .1, mth, g)
    tube([(.12, 0, 1.08), (.13, -.01, 1.2), (.17, -.02, 1.28)], .012, mat("leaf", "#7FB24A"), g); ball((.2, -.03, 1.3), (.06, .015, .03), mat("leaf", "#7FB24A"), g, rot=(0, -.5, 0), seg=16); ball((.11, -.03, 1.25), (.05, .015, .025), mat("leaf", "#7FB24A"), g, rot=(0, .7, 0), seg=16)
    if foam: suds([(0, -.02, 1.12, .2), (.2, 0, 1.05, .14), (-.2, 0, 1.05, .15), (.02, 0, 1.33, .11)], g, 11)
    return g


# ---------- props ----------
def tub(loc=(0, 0, 0), tilt=0., turn=0., pitch=0., foam=1):
    """Wooden tub, 1.9 wide. foam: 0 water, 1 a layer, 2 over the rim, 3 a mountain."""
    g = empty(loc, (pitch, tilt, turn)); n = 144; a = np.linspace(0, 2 * np.pi, n, endpoint=False)
    prof = [(.0, .06), (.78, .06), (.8, .0), (.86, .0), (.97, .8), (.96, .84), (.89, .84), (.88, .8), (.79, .16), (0, .16)]
    v, c = [], []; W = [lin(h) for h in ("#B77A45", "#A66A39", "#C48A52", "#AD7340")]
    for r, z in prof:
        for i, t in enumerate(a):
            e = i % 9 == 0; q = r - (.014 if e and r > .7 else 0); v.append((q * math.cos(t), q * math.sin(t), z)); c.append(W[(i // 9 * 7) % 4] * (.35 if e else 1))
    f = [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for k in range(len(prof) - 1) for i in range(n)]
    new_mesh("tub", v, f, np.array(c), mat("wood", rough=.55, bump=.5, bscale=18), g)
    for z in (.2, .62):
        r = .872 + .11 * z / .8 * 1.0; tube([(r * math.cos(t), r * math.sin(t), z) for t in np.linspace(0, 2 * math.pi, 60)], .028, mat("hoop", "#D9A441", rough=.3, coat=.5), g)
    ball((0, 0, .6), (.87, .87, .02), mat("water", "#8FD6E8", rough=.05, coat=1.), g, seg=64); r = np.random.default_rng(2)
    if foam:
        k = {1: (9, .17, .68), 2: (13, .27, .82), 3: (16, .36, .9)}[foam]; P = [(q * math.cos(t), q * math.sin(t), k[2] + r.uniform(-.05, .06), k[1] * r.uniform(.8, 1.15)) for t, q in ((2 * math.pi * i / k[0], .62 if foam == 1 else .74) for i in range(k[0]))]
        P += [(.35 * math.cos(t), .35 * math.sin(t), k[2] + .02, k[1]) for t in np.linspace(0, 5.2, 5)]
        if foam >= 2: P += [(1.0 * math.cos(t), 1.0 * math.sin(t), r.uniform(.45, .7), r.uniform(.17, .25)) for t in (-2.5, -1.9, -1.2, -.6, .1)]
        if foam == 3: P += [(.55 * math.cos(t), .55 * math.sin(t), 1.35, .4) for t in np.linspace(0, 6.28, 7)] + [(1.15 * math.cos(t), 1.15 * math.sin(t) , .25, .32) for t in np.linspace(-3.0, .1, 8)] + [(.2, .35, 1.7, .4), (-.35, .35, 1.75, .33)]
        suds(P, g, 7)
    return g


def bottle(loc, rot=(0, 0, 0), s=1., pour=False):
    g = empty(loc, rot, s); b = mat("bottle", "#58B7C9", rough=.15, coat=1., sss=.1)
    blob("bottle", [cap((0, 0, .13), (0, 0, .34), .13, .12), cap((0, 0, .4), (0, 0, .5), .05)], .06, b, None, g, h=.012); ball((0, 0, .54), (.06, .06, .035), mat("cap", "#F4699B", rough=.3), g)
    ball((0, -.115, .24), (.075, .02, .075), mat("label", "#FFF6DF"), g); ball((0, -.13, .24), (.04, .016, .04), mat("cap", "#F4699B"), g)
    return g


def leafmesh(name, C, col, size, m, rng, up=.3):
    n = len(C); d = rng.normal(size=(n, 3)); d[:, 2] = d[:, 2] * up; d /= np.linalg.norm(d, axis=1)[:, None]; e = np.cross(d, rng.normal(size=(n, 3))); e /= np.linalg.norm(e, axis=1)[:, None]
    s = size * rng.uniform(.7, 1.3, (n, 1)); nn = np.cross(d, e) * s * .12
    V = np.stack([C - d * s, C + e * s * .45 + nn, C + d * s, C - e * s * .45 + nn], 1).reshape(-1, 3); i = np.arange(n)[:, None] * 4; return new_mesh(name, V, np.concatenate([i + [0, 1, 2], i + [0, 2, 3]]), np.repeat(col, 4, 0), m, smooth=False)


def cottage(loc, turn, s, door):
    g = empty(loc, (0, 0, turn), s); w = mat("plaster", "#F6E3BF", rough=.9, bump=.4, bscale=8); th = mat("thatch", rough=.95, bump=1., bscale=26); br = mat("beam", "#8A5A34", rough=.8)
    blob("wall", [ell((0, 0, .9), (1.75, 1.35, 1.5))], .1, w, None, g, h=.09, warp=lambda P: np.maximum(0, np.abs(P[..., 0]) - 1.35) * 1.5)
    rr = np.random.default_rng(1)
    def roof(v): return lin("#D9A354") * (1 + .22 * np.sin(v[:, 2] * 24))[:, None] * (1 + .1 * noise(v, 9, 2))[:, None]
    P = [cap((-1.7, 0, 2.75), (1.7, 0, 2.75), .2)] + [cap((x, y * t, 2.75 - 1.25 * t), (x + .3, y * t, 2.75 - 1.25 * t), .2) for y in (1.7, -1.7) for t in (.16, .33, .5, .67, .84, 1) for x in (-1.9, -1.3, -.7, -.1, .5, 1.1, 1.6)]
    blob("roof", P, .42, th, roof, g, h=.07); blob("chim", [cap((1.1, .3, 2.6), (1.1, .3, 3.5), .22)], .05, mat("stone", "#B9A78E", rough=.9, bump=.8, bscale=6), None, g, h=.06)
    ball((-.35, -1.3, .55), (.45, .12, .85), br, g); ball((-.35, -1.36, .53), (.36, .12, .75), mat("door" + door, door, rough=.6), g); ball((-.12, -1.5, .5), .045, mat("hoop", "#D9A441"), g, seg=12)
    ball((.75, -1.22, .95), (.36, .12, .4), br, g); ball((.75, -1.28, .95), (.28, .12, .32), mat("pane", "#FFE9A8", rough=.2, emit=.35), g)
    tube([(.75, -1.42, .62), (.75, -1.42, 1.28)], .02, br, g); tube([(.46, -1.42, .95), (1.04, -1.42, .95)], .02, br, g)


def garden(seed=0, clear=()):
    r = np.random.default_rng(seed); sc = bpy.context.scene
    xs = np.linspace(-45, 45, 90); X, Y = np.meshgrid(xs, np.linspace(-14, 60, 75)); Z = -.02 + .06 * np.sin(X * .3) * np.cos(Y * .27) + np.maximum(0, Y - 24) * .06
    v = np.stack([X, Y, Z], -1).reshape(-1, 3); q = lambda i, j: i * 90 + j; I, J = np.meshgrid(np.arange(74), np.arange(89), indexing="ij"); f = np.stack([q(I, J), q(I, J + 1), q(I + 1, J + 1), q(I + 1, J)], -1).reshape(-1, 4)
    new_mesh("ground", v, f, None, mat("soil", "#7FA83E", rough=1., bump=.6, bscale=3))
    n = 150000; y = -7 + 27 * r.random(n) ** 1.5; x = r.uniform(-1, 1, n) * (6 + (y + 7) * .75); C = np.stack([x, y, np.zeros(n)], -1); C[:, 2] = -.02 + .06 * np.sin(x * .3) * np.cos(y * .27)
    h = r.uniform(.05, .14, n)[:, None]; a = r.uniform(0, 6.28, n); e = np.stack([np.cos(a), np.sin(a), a * 0], -1) * .011; t = r.normal(size=(n, 3)) * .035; t[:, 2] = 0
    V = np.stack([C - e, C + e, C + t + h * A(0, 0, 1)], 1).reshape(-1, 3); g1, g2 = lin("#6E9E34"), lin("#B9CF5E"); k = r.random((n, 1)); base = g1 + (g2 - g1) * k; new_mesh("grass", V, np.arange(3 * n).reshape(-1, 3), np.stack([base * .6, base * .6, base * 1.1], 1).reshape(-1, 3), mat("blade", rough=.7, sss=.0), smooth=False)
    # the Rainbow Tree
    bark = mat("bark", "#9B6E48", rough=.95, bump=1., bscale=5); T = [cap((.8, 13, -.3), (.8, 13, 2.9), 1.15, .8)]
    for a in np.linspace(0, 6.28, 8)[:-1]: T.append(cap((.8 + 2.1 * math.cos(a), 13 + 1.6 * math.sin(a), -.15), (.8, 13, 1.3), .25, .6))
    for x, z in ((-3.8, 4.6), (-1.6, 5.6), (1.9, 5.8), (5.4, 4.5), (3.6, 4.1)): T.append(cap((.8, 13, 2.6), (x, 12.6, z), .5, .2))
    blob("trunk", T, .35, bark, None, None, h=.1); pal = [lin(c) for c in ("#B58AC9", "#7FA6CF", "#8FBF5A", "#E8C85A", "#F0A884")]
    cl, co = [], []
    for i in range(46):
        a, q = r.uniform(0, 6.28), r.random() ** .5; c = A(.8 + 6.8 * q * math.cos(a), 12.8 + 3.2 * q * math.sin(a), 5.5 + 2.2 * (1 - q) + r.uniform(-.8, .8)); R = r.uniform(1.0, 1.7); d = r.normal(size=(1100, 3)); d /= np.linalg.norm(d, axis=1)[:, None]
        p = c + d * R * r.uniform(.8, 1.05, (1100, 1)) * A(1, 1, .75); u = np.clip((p[:, 0] + 5.6) / 12.8 * 4 + r.normal(size=1100) * .3, 0, 3.999); k = u.astype(int); w = (u - k)[:, None]; P = np.array(pal); cc = P[k] * (1 - w) + P[np.minimum(k + 1, 4)] * w; cc = cc * (.62 + .5 * np.clip(d[:, 2:3] + .4, 0, 1)); cl.append(p); co.append(cc)
    lm = mat("leaves", rough=.6, emit=.55); leafmesh("canopy", np.concatenate(cl), np.concatenate(co), .19, lm, r)
    cl, co = [], []
    for x, y, z, R in [(-7.5, 7.5, .3, 1.1), (7.6, 7, .3, 1.1), (-5.4, 9.5, .25, .8), (5.8, 9.6, .25, .8), (-12, 20, 3.4, 3), (12, 21, 3.4, 3), (-5, 25, 3.5, 3.2), (7, 26, 3.6, 3.4), (-17, 24, 4, 3.6), (18, 25, 4, 3.6), (1, 29, 3.6, 3.6)]:
        n = int(2600 * min(R, 1.6)); d = r.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; p = A(x, y, z) + d * R * r.uniform(.82, 1.05, (n, 1)); cl.append(p); co.append(lin("#7FA845") * (.6 + .6 * np.clip(d[:, 2:3] + .3, 0, 1)) * r.uniform(.85, 1.15, (n, 1)))
    L1 = np.concatenate(cl); leafmesh("bush", L1, np.concatenate(co), .17, lm, r)
    for a in (((-9.6, 11, 0), .5, 1.25, "#A9713F"), ((9.9, 10.6, 0), -.5, 1.25, "#79B8AC"), ((-5.6, 18, 0), .2, 1.05, "#79B8AC"), ((6.6, 18.5, 0), -.2, 1.05, "#A9713F"), ((-15, 16, 0), .7, 1.2, "#A9713F")): cottage(*a)
    for i in range(130):
        y = r.uniform(-2.6, 8); x = r.uniform(-1, 1) * (4.5 + (y + 3) * .6)
        if any(math.hypot(x - c[0], y - c[1]) < c[2] for c in clear) or (abs(x) < 2.3 and y < 1.5): continue
        flower((x, y), r.choice(["#F9B08A", "#F7A6C4", "#8DB9EE", "#FFF3E0"]), r.uniform(.7, 1.3), r)
    for x, y, s in ((-3.6, 2.6, .4), (3.9, 3.2, .45), (-4.6, 5, .5), (2.7, 5.6, .3)): ball((x, y, .02), (s, s * .7, s * .45), mat("stone", "#B9A78E", bump=.8, bscale=6))


def flower(p, c, s, r):
    x, y = p; h = .22 * s; tube([(x, y, 0), (x + .01, y, h)], .009, mat("leaf", "#7FB24A")); m = mat("fl" + c, c, rough=.6, sss=.2); t = r.uniform(0, 6)
    for i in range(5): a = t + i * 1.2566; ball((x + .05 * s * math.cos(a), y - .02 + .035 * s * math.sin(a), h + .02 * s * math.sin(a) + .01), (.045 * s, .032 * s, .014 * s), m, rot=(.6, 0, a), seg=12)
    ball((x, y - .03, h + .02), .022 * s, mat("pollen", "#F9CF4C"), seg=12)


def stage(cam, tgt, lens=40, fstop=2.8, w=1280, samples=64, bg=None):
    sc = bpy.context.scene; W = sc.world or bpy.data.worlds.new("w"); sc.world = W; W.use_nodes = True; N, L = W.node_tree.nodes, W.node_tree.links; N.clear()
    o = N.new("ShaderNodeOutputWorld"); b = N.new("ShaderNodeBackground"); L.new(b.outputs[0], o.inputs[0]); tc = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); rp = N.new("ShaderNodeValToRGB")
    L.new(tc.outputs["Generated"], sp.inputs[0]); L.new(sp.outputs[2], rp.inputs[0]); L.new(rp.outputs[0], b.inputs[0]); e = rp.color_ramp.elements; e[0].position, e[1].position = .0, .55; e[0].color, e[1].color = (*lin(bg or "#F3EFDC"), 1), (*lin(bg or "#4FB0EE"), 1); b.inputs[1].default_value = 1.0
    def light(kind, loc, e, c, size, to=(0, 0, .8)):
        l = bpy.data.lights.new(kind, kind); l.energy = e; l.color = lin(c); ob = bpy.data.objects.new(kind, l); sc.collection.objects.link(ob); ob.location = loc; ob.rotation_euler = (Vector(to) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        if kind == "SUN": l.angle = size
        else: l.size = size
    light("SUN", (7, 3, 9), 4.2, "#FFE2AE", .12); t = Vector(tgt); light("AREA", t + Vector((-3.5, -5, 3.5)), 190 if bg else 430, "#FFF1DC", 4, tgt)
    cd = bpy.data.cameras.new("cam"); co = bpy.data.objects.new("cam", cd); sc.collection.objects.link(co); co.location = cam; co.rotation_euler = (t - Vector(cam)).to_track_quat("-Z", "Y").to_euler(); cd.lens = lens
    cd.dof.use_dof = True; cd.dof.focus_distance = (t - Vector(cam)).length - .3; cd.dof.aperture_fstop = fstop; sc.camera = co
    R = sc.render; R.engine = "CYCLES"; R.resolution_x = w; R.resolution_y = w * 9 // 16; R.resolution_percentage = 100; y = sc.cycles; y.samples = samples; y.use_denoising = True; y.max_bounces = 5; y.transparent_max_bounces = 16; y.use_adaptive_sampling = True; y.adaptive_threshold = .03
    sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"; sc.view_settings.exposure = -.2 if bg else .12; R.film_transparent = bool(bg); R.image_settings.file_format = "PNG"


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); ob_v.clear()


# ---------- the twelve panels ----------
def trail(x0, x1, y=0.):
    r = np.random.default_rng(5); suds([(x, y + r.uniform(-.35, .35), .0, r.uniform(.2, .33)) for x in np.linspace(x0, x1, int(4 * (x1 - x0)))], None, 13)


def panel(n):
    if n == 1:
        garden(1); tub((1.1, .6, 0), foam=0); tutul((-1.7, 0, .02), turn=.75, mud=.75, eyes="wide", look=(.25, 0), mth="open", L=(.5, -.42, .82), R=(-.42, -.3, .62), lean=.12); bottle((2.35, .1, 0)); return (0, -7.2, 1.6), (.1, 0, 1.12), 42, 4
    if n == 2:
        garden(2); tub((0, .5, 0), foam=0); batu((1.55, -.35, 0), turn=-.55, R=(-.62, -.42, 1.12), L=(.62, -.15, .42), brows=-.3, look=(-.35, .1), mth="open"); tutul((-1.5, -.3, 0), turn=.7, mud=.7, look=(.3, 0), L=(.45, -.3, .7)); bottle((.55, -.85, 0)); return (0, -6.6, 1.55), (.05, 0, .98), 42, 3.2
    if n == 3:
        garden(3); tub((1.5, .9, 0), foam=0); tutul((0, 0, 0), turn=.18, mud=.55, eyes="open", look=(.6, -.05), brows=-.9, mth="smile", L=(.17, -.52, .74), R=(-.17, -.52, .74), head=(.05, .1, .1)); bottle((.09, -.6, .5), (.1, 0, .1), .95); batu((-2.6, 3.2, 0), turn=3.0); return (.1, -3.7, 1.35), (.1, 0, 1.12), 45, 2.2
    if n == 4:
        garden(4); tub((0, 0, 0), foam=1); tutul((-1.55, .25, 0), turn=1.05, mud=.55, eyes="open", look=(.2, -.45), mth="open", brows=.2, L=(.42, -.62, 1.02), R=(-.18, -.72, 1.0), lean=.1)
        bottle((-.62, -.12, 1.42), (0, 2.35, 0), 1.35); s = mat("soap", "#F584B4", rough=.08, coat=1., sss=.3); tube([(-.05, -.12, .88 + .02), (-.08, -.12, .78), (-.02, -.12, .7), (0, -.12, .55)], .075, s, taper=[.9, .7, .8, 1.5]); ball((0, -.12, .74), (.24, .2, .07), s); bubbles(14, (-.5, -.6, .9), (1.2, .4, 1.9), 3); return (.75, -4.1, 1.75), (-.45, 0, 1.0), 44, 2.6
    if n == 5:
        garden(5); tub((0, 0, 0), foam=1); tutul((0, .1, .22), turn=.1, eyes="shut", mth="open", L=(.62, -.35, 1.18), R=(-.62, -.35, 1.18), head=(-.1, .12, 0)); suds([(0, -.02, 1.98, .15), (.11, 0, 1.92, .1)], None, 2); bubbles(26, (-1.8, -.8, .9), (1.8, .8, 2.7), 5); return (0, -5.1, 1.55), (0, 0, 1.12), 42, 2.8
    if n == 6:
        garden(6); tub((0, 0, 0), foam=2); tutul((0, .1, .26), turn=-.05, eyes="wide", look=(.05, -.45), brows=.7, mth="O", ears=.5, L=(.55, -.35, 1.12), R=(-.55, -.35, 1.12)); bubbles(24, (-1.9, -.9, .5), (1.9, .8, 2.6), 6); return (.5, -4.8, 1.85), (0, 0, 1.08), 42, 2.8
    if n == 7:
        garden(7); tub((0, .4, 0), foam=3); tutul((0, .1, .92), eyes="wide", look=(-.5, 0), brows=.8, mth="O", ears=.8, L=(.5, .1, .6), R=(-.5, .1, .6)); salju((-2.35, -.2, 0), turn=.85, eyes="wide", look=(.2, .3), beak=1, L=(.45, -.3, .75), R=(-.42, -.25, .8)); melati((2.0, .0, .75), turn=-.7, eyes="wide", look=(-.2, 0), mth="O", brows=.6, L=(.17, -.24, 1.0), R=(-.17, -.24, 1.0)); batu((3.1, 1.0, 0), turn=-.8, brows=-.2, mth="flat", look=(-.2, .1)); bubbles(34, (-3, -1, .6), (3, 1, 3.6), 7, (.04, .16)); return (.2, -8.4, 1.8), (.25, 0, 1.4), 40, 4
    if n == 8:
        garden(8); tub((.3, 0, .16), tilt=.2, foam=2); tutul((.25, .1, .42), tilt=.2, turn=.55, eyes="wide", look=(.2, 0), brows=.9, mth="O", ears=1., L=(.72, -.35, .9), R=(-.55, -.3, 1.45)); trail(-4.2, -.7); bubbles(20, (-3.6, -.8, .4), (0, .8, 2.4), 8); return (.2, -6.6, 1.25), (.05, 0, 1.12), 38, 3.2
    if n == 9:
        garden(9); trail(-4.2, 4, .1); salju((-.7, -.45, .38), turn=.7, lean=-.42, eyes="wide", look=(.2, .1), beak=1, brows=.2, L=(.6, -.1, .95), R=(-.6, -.1, .95), s=1.12); suds([(-.9, -.4, .16, .3), (-.2, -.45, .14, .28), (.4, -.4, .12, .24)], None, 21); melati((1.35, .3, .72), turn=-.45, tilt=-.15, look=(-.4, -.3), mth="open", brows=.6, R=(-.42, -.3, .95), L=(.4, -.1, 1.05)); bubbles(24, (-3, -.7, .5), (2.4, .8, 2.7), 9); return (.1, -5.6, 1.4), (.1, 0, 1.18), 38, 2.8
    if n == 10:
        garden(10); batu((1.55, 0, 0), turn=-.75, look=(-.2, 0), mth="flat", brows=-.1, L=(.62, -.15, .42), R=(-.68, -.35, .62)); tub((-.15, .1, .1), tilt=.12, foam=2); tutul((-.3, .1, .4), tilt=.3, turn=.5, eyes="shut", brows=.9, mth="O", ears=1., L=(.7, -.3, 1.1), R=(-.6, -.2, 1.45)); trail(-4.2, -1.1)
        r = np.random.default_rng(3); [suds([(*p, s)], None, i) for i, (p, s) in enumerate(((( .75, -.3, 1.75), .16), ((1.25, -.2, 2.05), .12), ((.35, -.5, 2.2), .1), ((2.2, -.2, 1.9), .13), ((1.75, -.5, 1.55), .1), ((-1.1, -.4, 2.1), .11)))]; bubbles(18, (-2, -.8, .8), (3, .6, 2.9), 10); return (.4, -6.2, 1.5), (.35, 0, 1.12), 40, 3.2
    if n == 11:
        garden(11); batu((1.0, .15, 0), turn=-.5, foam=True, look=(-.35, .15), brows=.2, R=(-.72, -.2, .78), L=(.62, -.15, .42)); tutul((-.55, -.1, 0), turn=.4, beard=True, look=(.35, -.1), brows=.9, mth="flat", ears=.6, L=(.16, -.44, .72), R=(-.16, -.44, .72)); bubbles(12, (-2, -.5, .7), (2, .8, 2.4), 11, (.03, .09)); return (.1, -4.7, 1.35), (.15, 0, 1.08), 42, 2.6
    garden(12); tub((2.75, 1.9, 0), turn=.3, foam=1); lineup(True); bubbles(30, (-3, -.9, .8), (3, 1, 3), 12); return (.1, -7.4, 1.45), (.1, 0, 1.2), 40, 4


def lineup(wave):
    u = 1.32; tutul((-1.75, 0, 0), turn=.12, wave=-1 if wave else None, eyes="open", mth="open", R=(-.56, -.22, 1.12) if wave else (-.5, -.1, .55)); melati((-.55, .1, .5), turn=.05, eyes="shut" if wave else "open", mth="open", R=(-.36, -.14, 1.1) if wave else (-.34, -.08, .62)); salju((.55, -.05, 0), turn=-.05, beak=1 if wave else 0, L=(.5, -.12, .82) if wave else (.45, -.05, .4)); batu((1.75, .05, 0), turn=-.12, L=(.68, -.16, 1.1) if wave else (.66, -.1, .5))


def render(path, view, a):
    stage(*view[:2], lens=view[2], fstop=view[3], w=a.w, samples=a.samples, bg=view[4] if len(view) > 4 else None); bpy.context.scene.render.filepath = os.path.abspath(path); bpy.ops.render.render(write_still=True); print("wrote", path, flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("what"); p.add_argument("n", nargs="*", type=int); p.add_argument("--out", default="."); p.add_argument("--w", type=int, default=1280); p.add_argument("--samples", type=int, default=64); a = p.parse_args(); os.makedirs(a.out, exist_ok=True)
    if a.what == "panel":
        for n in a.n or range(1, 13): reset(); render(f"{a.out}/panel_{n:02d}.png", panel(n), a)
    elif a.what == "cast":
        for name, f, z in (("tutul", tutul, .95), ("melati", melati, .95), ("salju", salju, .62), ("batu", batu, .68)):
            reset(); f((0, 0, 0), turn=.22); d = 5.3 if z > .8 else 4.0; render(f"{a.out}/{name}.png", ((0, -d, z + .15), (0, 0, z), 50, 16, "#EDE8E0"), a)
    elif a.what == "blend":
        reset(); lineup(False); stage((.1, -7.4, 1.45), (.1, 0, 1.0)); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f"{a.out}/cast.blend"), compress=True)
