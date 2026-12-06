"""Técnica 03 · Toracocentesis v2 (6/12/2026). Sobre la v1: pantalón que cubre, almohada, modo rayos X con pulmones y derrame
con nivel horizontal, zona paravertebral, mano que agarra la sonda sin atravesarla, jeringa de anestesia y bolsa de drenaje.
v1 (25/11/2026): escenas externas con el paciente de alta calidad (paciente.py).
Paciente sin camiseta, sentado e inclinado hacia delante con los brazos sobre una mesa; costillas posteriores derechas
proyectadas desde su propia anatomía; marca justo por encima de una costilla (posterolateral, lejos de la columna);
sonda convexa de ecografía, jeringa con aguja que aspira líquido seroso y catéter con llave de tres pasos.
Uso: python3 toracocentesis_v1.py -- stills RES SAMPLES [planos]
     python3 toracocentesis_v1.py -- anim RES SAMPLES intro|eco|puncion|cateter F0 F1   (NFR = fotogramas totales)"""
import bpy, sys, os, math, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from mathutils import Vector, Matrix, Quaternion
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
A = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
OUT = os.environ.get("TOROUT", "/home/claude/v3d/tora2"); os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
import paciente, humano, mano
paciente.PANT_WAIST = 0.255
from humano import X
from paciente import mat
LEAN = {"spine05": (X, 16), "spine04": (X, 8), "spine03": (X, 6), "spine02": (X, 4), "spine01": (X, 3), "neck01": (X, 8), "neck02": (X, 5), "head": (X, 6),
        "upperleg01.L": ("dir", (0.02, -0.98, 0.12)), "upperleg01.R": ("dir", (-0.02, -0.98, 0.12)),
        "lowerleg01.L": ("dir", (0.0, 0.08, -1)), "lowerleg01.R": ("dir", (0.0, 0.08, -1)),
        "upperarm01.L": ("dir", (0.28, -0.88, -0.38)), "upperarm01.R": ("dir", (-0.28, -0.88, -0.38)),
        "lowerarm01.L": ("dir", (-0.88, -0.45, 0.02)), "lowerarm01.R": ("dir", (0.88, -0.45, 0.06))}
# ---------- reposo: costillas posteriores derechas y punto de punción
humano.TARGETS = paciente.TARGETS
V0, F0 = humano.load_obj(); used = sorted({i for f in F0 for i in f}); REST = V0[used]
remap = {o: k for k, o in enumerate(used)}
BVr = BVHTree.FromPolygons([tuple(p) for p in REST], [[remap[i] for i in f] for f in F0])
def back_hit(x, z):
    loc, nrm, i, d = BVr.ray_cast(Vector((x, 0.6, z)), Vector((0, -1, 0)))
    return (np.array(loc), np.array(nrm)) if loc else (None, None)
XS = -0.118; ZS = 0.392                       # punto: hemitórax derecho, posterolateral, unos 12 cm de la línea media
SLOPE = 0.045; SP = 0.028; RR = 0.0048        # caída de la costilla en 15 cm, distancia entre costillas, semialtura
def rib_z(k, x): return ZS-0.010+k*SP-SLOPE*((-x-0.02)/0.15)+SLOPE*((-XS-0.02)/0.15)
RIBS_REST = []
for k in range(-3, 4):
    pts = []
    for x in np.linspace(-0.018, -0.185, 28):
        p, n = back_hit(x, rib_z(k, x))
        if p is None: continue
        depth = 0.016+0.022*max(0.0, 1-(-x-0.035)/0.07)          # más profunda junto a la columna (musculatura)
        pts.append(p-n*depth)
    RIBS_REST.append(pts)
for k in range(-3, 4):
    pts = []
    for x in np.linspace(0.018, 0.185, 28):
        p, n = back_hit(x, rib_z(k, -x))
        if p is None: continue
        depth = 0.016+0.022*max(0.0, 1-(x-0.035)/0.07)
        pts.append(p-n*depth)
    RIBS_REST.append(pts)
MP, MN = back_hit(XS, rib_z(0, XS)+RR+0.0035)
SPINE_REST = []
for z in np.arange(0.24, 0.60, 0.028):
    p, n = back_hit(0.0, z)
    if p is not None: SPINE_REST.append(p-n*0.022)                  # justo por encima del borde superior de la costilla 0
# ---------- paciente posado
P = paciente.crear(LEAN, ropa=True, camiseta=False); ob = P["ob"]
zmin = min(v.co.z for v in ob.data.vertices)
OBJS = [ob, P["eyes"], P["bot"]]
for o in OBJS: o.matrix_world = Matrix.Translation((0, 0, -zmin))@o.matrix_world
bpy.context.view_layer.update()
VW = np.array([tuple(ob.matrix_world@v.co) for v in ob.data.vertices]); DISP = VW-REST
kd = KDTree(len(REST))
for i, p in enumerate(REST): kd.insert(p, i)
kd.balance()
def warp(p, k=8):
    near = kd.find_n(Vector(p), k); w = np.array([1/(d*d+1e-6) for _, _, d in near]); idx = [i for _, i, _ in near]
    return np.array(p)+(DISP[idx]*w[:, None]).sum(0)/w.sum()
dg = bpy.context.evaluated_depsgraph_get(); me_e = ob.evaluated_get(dg).to_mesh()
BV = BVHTree.FromPolygons([ob.matrix_world@v.co for v in me_e.vertices], [tuple(p.vertices) for p in me_e.polygons])
def onskin(p, n):
    loc, nrm, i, d = BV.ray_cast(Vector(p)+Vector(n)*0.05, -Vector(n))
    return (loc, nrm.normalized()) if loc else (Vector(p), Vector(n))
iM = kd.find(Vector(MP))[1]
SITE, NRM = onskin(warp(MP), ob.matrix_world.to_3x3()@ob.data.vertices[iM].normal)
UPB = Vector(warp(MP+np.array([0, 0, 0.05])))-Vector(warp(MP)); UPB = (UPB-NRM*UPB.dot(NRM)).normalized()   # hacia craneal sobre la piel
LAT = NRM.cross(UPB).normalized()
# costillas (transparencia) y marca
BONE = mat("costilla", (0.90, 0.84, 0.70), 0.55, **{"Emission Color": (0.90, 0.84, 0.70, 1), "Emission Strength": 0.25})
RIBS = []
for pts in RIBS_REST:
    cu = bpy.data.curves.new("costilla", "CURVE"); cu.dimensions = '3D'; sp = cu.splines.new('NURBS'); W_ = [warp(p) for p in pts]
    sp.points.add(len(W_)-1)
    for q, w_ in zip(sp.points, W_): q.co = (*w_, 1)
    sp.use_endpoint_u = True; sp.order_u = 4; cu.bevel_depth = RR; cu.bevel_resolution = 4
    o = bpy.data.objects.new("costilla", cu); bpy.context.collection.objects.link(o); cu.materials.append(BONE); o.scale = (1, 1, 1); RIBS.append(o)
SPN = []
for p in SPINE_REST:
    bpy.ops.mesh.primitive_cube_add(size=1, location=tuple(warp(p))); o = bpy.context.object; o.scale = (0.010, 0.012, 0.016)
    bv = o.modifiers.new("b", "BEVEL"); bv.width = 0.004; bv.segments = 3; o.data.materials.append(BONE); SPN.append(o)
RIBS += SPN
# ---------- rayos X: pulmones, derrame derecho con nivel horizontal y zona paravertebral
def emis(n, c, s, a):
    """material de rayos X: emisión con transparencia y borde (fresnel) más opaco"""
    m = bpy.data.materials.new(n); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links
    for x in list(N): N.remove(x)
    o = N.new("ShaderNodeOutputMaterial"); em = N.new("ShaderNodeEmission"); em.inputs[0].default_value = (*c, 1); em.inputs[1].default_value = s
    tr = N.new("ShaderNodeBsdfTransparent"); mx = N.new("ShaderNodeMixShader"); lw = N.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value = 0.35
    mp = N.new("ShaderNodeMapRange"); mp.inputs[3].default_value = a; mp.inputs[4].default_value = min(1, a*3.2)
    L.new(lw.outputs["Facing"], mp.inputs[0]); L.new(mp.outputs[0], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2])
    L.new(mx.outputs[0], o.inputs[0]); return m
XSKIN = emis("piel_rx", (0.35, 0.62, 0.95), 1.6, 0.06)
XBONE = emis("hueso_rx", (0.95, 0.95, 0.92), 3.0, 0.55)
XLUNG = emis("pulmon_rx", (0.95, 0.38, 0.40), 1.8, 0.18)
XFLU = emis("derrame_rx", (1.0, 0.78, 0.15), 3.0, 0.55)
XNO = emis("paravertebral_rx", (0.95, 0.10, 0.10), 2.2, 0.30)
def rest_ellipsoid(name, c, r, taper=0.25):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=1); o = bpy.context.object; o.name = name
    for v in o.data.vertices:
        x, y, z = v.co; k = 1-taper*max(0.0, z)          # vértice superior más estrecho (ápex)
        v.co = Vector(warp(np.array([c[0]+x*r[0]*k, c[1]+y*r[1]*k, c[2]+z*r[2]])))
    bpy.ops.object.shade_smooth(); return o
LEVEL = Vector(warp(MP+np.array([0, 0, 0.060]))).z       # nivel del derrame (horizontal en el mundo), unos 6 cm por encima del punto
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, LEVEL-0.5)); CUT = bpy.context.object; CUT.scale = (2, 2, 1); CUT.hide_render = True; CUT.hide_viewport = True
def boolean(o, op):
    b = o.modifiers.new("bool", "BOOLEAN"); b.object = CUT; b.operation = op; b.solver = 'EXACT'
LUNGS = []
for sx in (-1, 1):
    lu = rest_ellipsoid("pulmon", (0.074*sx, 0.030, 0.475), (0.060, 0.070, 0.165)); lu.data.materials.append(XLUNG); LUNGS.append(lu)
    if sx < 0: boolean(lu, 'DIFFERENCE')                  # el pulmón derecho flota por encima del líquido
FLU = rest_ellipsoid("derrame", (-0.076, 0.034, 0.462), (0.068, 0.080, 0.180)); FLU.data.materials.append(XFLU); boolean(FLU, 'INTERSECT')
pv = []
for z in np.linspace(0.30, 0.62, 18):
    row = []
    for x in np.linspace(0.0, -0.065, 8):
        p, n = back_hit(x, z)
        row.append(warp(p+n*0.003) if p is not None else None)
    pv.append(row)
vs = []; fs = []
for i, row in enumerate(pv):
    for j, p in enumerate(row): vs.append(tuple(p) if p is not None else (0, 0, 0))
for i in range(len(pv)-1):
    for j in range(7): fs.append((i*8+j, i*8+j+1, (i+1)*8+j+1, (i+1)*8+j))
mpv = bpy.data.meshes.new("paravertebral"); mpv.from_pydata(vs, [], fs); mpv.update(); PV = bpy.data.objects.new("paravertebral", mpv)
bpy.context.collection.objects.link(PV); mpv.materials.append(XNO)
XRAY = LUNGS+[FLU, PV]
RED =mat("rojo", (0.50, 0.0, 0.006), 0.4, **{"Emission Color": (0.5, 0, 0.006, 1), "Emission Strength": 0.1})
bpy.ops.mesh.primitive_cylinder_add(radius=0.0040, depth=0.0010, location=SITE+NRM*0.0007, vertices=32); MARK = bpy.context.object
MARK.rotation_mode = 'QUATERNION'; MARK.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(NRM); MARK.data.materials.append(RED)
# ---------- mesa negra bajo los antebrazos
fore = [VW[i] for i, d in enumerate(P["dom"]) if d.startswith("lowerarm")]
tz = min(p[2] for p in fore)-0.004; tc = np.mean(fore, 0)
TABLE = mat("mesa", (0.006, 0.006, 0.007), 0.5)
bpy.ops.mesh.primitive_cube_add(location=(tc[0], tc[1]-0.05, tz-0.053)); tb = bpy.context.object; tb.scale = (0.45, 0.25, 0.018)
b_ = tb.modifiers.new("b", "BEVEL"); b_.width = 0.008; b_.segments = 3; tb.data.materials.append(TABLE)
bpy.ops.mesh.primitive_cylinder_add(radius=0.02, depth=tz-0.075, location=(tc[0], tc[1]-0.05, (tz-0.075)/2)); bpy.context.object.data.materials.append(TABLE)
STOOL = mat("taburete", (0.008, 0.008, 0.009), 0.5)
seat_z = min(VW[i][2] for i in range(len(VW)) if P["dom"][i] in ("pelvis.L", "pelvis.R") and abs(VW[i][0]) < 0.15)
bpy.ops.mesh.primitive_cylinder_add(radius=0.23, depth=0.08, location=(0, 0.07, seat_z-0.045), vertices=64); st = bpy.context.object
b_ = st.modifiers.new("b", "BEVEL"); b_.width = 0.012; b_.segments = 4; st.data.materials.append(STOOL); bpy.ops.object.shade_smooth()
BOTO = P["bot"]; bm_ = BOTO.data; ec = {}
for p in bm_.polygons:
    for e in p.edge_keys: ec[e] = ec.get(e, 0)+1
bnd = {i for e, c in ec.items() if c == 1 for i in e}
WV = [BOTO.matrix_world@bm_.vertices[i].co for i in bnd]
cz = max(v.z for v in WV); top = [v for v in WV if v.z > cz-0.16]
cen = sum(top, Vector())/len(top)
NB_ = 72; ring = []
for k in range(NB_):
    a0 = -math.pi+2*math.pi*k/NB_
    sel = [v for v in top if abs(((math.atan2((v-cen).y, (v-cen).x)-a0+math.pi) % (2*math.pi))-math.pi) < 2*math.pi/NB_*1.6]
    if sel:
        hi = sorted(sel, key=lambda v: -v.z)[:max(1, len(sel)//2)]; ring.append(sum(hi, Vector())/len(hi))   # la mitad más alta del borde
for it in range(40): ring = [(ring[k-1]+ring[k]*2+ring[(k+1) % len(ring)])/4 for k in range(len(ring))]
ring = [cen+(v-cen)*1.03 for v in ring]
cu = bpy.data.curves.new("cinturon", "CURVE"); cu.dimensions = '3D'; sp = cu.splines.new('NURBS'); sp.points.add(len(ring)-1)
for q, v in zip(sp.points, ring): q.co = (*v, 1)
sp.use_cyclic_u = True; sp.order_u = 4; cu.bevel_depth = 0.019; cu.bevel_resolution = 3
cu.materials.append(mat("cinturilla", (0.02, 0.02, 0.022), 0.7)); BELT = bpy.data.objects.new("cinturon", cu); bpy.context.collection.objects.link(BELT)
# almohada sobre la mesa, bajo los antebrazos y la frente
PILLOW = mat("almohada", (0.55, 0.62, 0.70), 0.9, **{"Sheen Weight": 0.5})
bpy.ops.mesh.primitive_cube_add(size=1, location=(tc[0], tc[1]-0.02, tz-0.012)); pw = bpy.context.object; pw.scale = (0.42, 0.26, 0.05)
for m_, a_ in (("SUBSURF", None), ("SUBSURF", None)):
    sm_ = pw.modifiers.new("s", m_); sm_.levels = 2; sm_.render_levels = 3
pw.data.materials.append(PILLOW); bpy.ops.object.shade_smooth()
# ---------- luz cálida de estudio
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)
def area(loc, tgt, e, col, sx, sy=None):
    d = bpy.data.lights.new("a", "AREA"); d.energy = e; d.color = col; d.shape = 'RECTANGLE'; d.size = sx; d.size_y = sy or sx
    o = bpy.data.objects.new("a", d); o.location = loc; bpy.context.collection.objects.link(o)
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (Vector(tgt)-Vector(loc)).to_track_quat('-Z', 'Y'); return o
area(SITE+Vector((-1.0, 0.9, 0.9)), SITE, 42, (1.0, 0.76, 0.54), 1.2, 0.9)        # principal (derecha y detrás)
area(SITE+Vector((1.0, 0.8, 0.6)), SITE, 35, (1.0, 0.85, 0.68), 1.0, 0.5)         # contraluz
area(SITE+Vector((-0.3, 1.5, -0.1)), SITE, 7, (0.95, 0.92, 0.9), 1.4)            # relleno
# ---------- mano enguantada, sonda, jeringa, catéter
GLOVE = mat("guante", (0.50, 0.51, 0.52), 0.68, **{"Subsurface Weight": 0.04, "Specular IOR Level": 0.25})
SLEEVE = mat("manga", (0.02, 0.09, 0.17), 0.85)
def glove_hand(gap=0.004, curl=1.0):
    h = mano.build_hand(GLOVE, gap, curl); hm = h.data; hm.materials.append(SLEEVE)
    gw = h.vertex_groups["wrist.R"]; wr = [v.co for v in hm.vertices if any(g.group == gw.index and g.weight > 0.5 for g in v.groups)]
    wc = sum(wr, Vector())/len(wr); g3 = h.vertex_groups["finger3-3.R"]
    tp = [v.co for v in hm.vertices if any(g.group == g3.index and g.weight > 0.5 for g in v.groups)]; fd = (wc-sum(tp, Vector())/len(tp)).normalized()
    for p in hm.polygons:
        c = sum((hm.vertices[i].co for i in p.vertices), Vector())/len(p.vertices)
        if (c-wc).dot(fd) > 0.035: p.material_index = 1
    def gp(n):
        g = h.vertex_groups[n]; return [h.matrix_world@v.co for v in hm.vertices if any(ge.group == g.index and ge.weight > 0.5 for ge in v.groups)]
    w0 = sum(gp("wrist.R"), Vector())/len(gp("wrist.R")); ti = max(gp("finger2-3.R"), key=lambda p: (p-w0).length); tt = max(gp("finger1-3.R"), key=lambda p: (p-w0).length)
    pinch = (ti+tt)/2; fh = (pinch-w0).normalized(); ah = ti-tt; ah = (ah-fh*ah.dot(fh)).normalized()
    return h, pinch, Matrix((fh, ah, fh.cross(ah))).transposed()
def place(h, pinch, src, at, fingers_dir, across):
    ft = fingers_dir.normalized(); a2 = (across-ft*across.dot(ft)).normalized()
    dst = Matrix((ft, a2, ft.cross(a2))).transposed(); h.matrix_world = Matrix.Translation(at)@(dst@src.inverted()).to_4x4()@Matrix.Translation(-pinch)
HAND, HP, HS = glove_hand(0.024, 0.75)            # jeringa (cuerpo de 20 mm)
HANDP, HPP, HSP = glove_hand(0.025, 0.75)         # sonda (mango de 19 mm de grosor)
AWAY = Vector((0, 0, -9))
def group(name):
    e = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(e); e.rotation_mode = 'QUATERNION'; return e
def part(op, m, parent, smooth=True, **kw):
    op(**kw); o = bpy.context.object; o.data.materials.append(m); o.parent = parent
    if smooth: bpy.ops.object.shade_smooth()
    return o
# sonda convexa (local: cara de contacto en el origen, el cuerpo hacia +Z, la huella a lo largo de Y)
PLAS = mat("sonda", (0.07, 0.075, 0.085), 0.30, **{"Coat Weight": 0.3}); GEL = mat("gel", (0.85, 0.9, 0.95), 0.05, **{"Transmission Weight": 0.9})
PROBE = group("sonda")
_R = 0.062; _ys = np.linspace(-0.035, 0.035, 40); _prof = [(y, _R-math.sqrt(_R*_R-y*y)) for y in _ys]+[(0.035, 0.016), (-0.035, 0.016)]
_v = [(x, y, z) for x in (-0.0125, 0.0125) for y, z in _prof]; _n = len(_prof)
_f = [tuple(range(_n))[::-1], tuple(range(_n, 2*_n))]+[(i, (i+1) % _n, _n+(i+1) % _n, _n+i) for i in range(_n)]
_me = bpy.data.meshes.new("cabeza_sonda"); _me.from_pydata(_v, [], _f); _me.update()
ph_ = bpy.data.objects.new("cabeza_sonda", _me); bpy.context.collection.objects.link(ph_); _me.materials.append(PLAS); ph_.parent = PROBE
_bv = ph_.modifiers.new("b", "BEVEL"); _bv.width = 0.002; _bv.segments = 3
def _rr(w, t, z, r, n=10):
    """anillo de rectángulo redondeado (w: ancho en Y, t: grosor en X) a la altura z"""
    pts = []
    for cx, cy, a0 in ((t/2-r, w/2-r, 0), (-t/2+r, w/2-r, 90), (-t/2+r, -w/2+r, 180), (t/2-r, -w/2+r, 270)):
        for k in range(n): a = math.radians(a0+90*k/(n-1)); pts.append((cx+r*math.cos(a), cy+r*math.sin(a), z))
    return pts
_rings = [_rr(0.068, 0.026, 0.014, 0.008), _rr(0.068, 0.026, 0.040, 0.009), _rr(0.050, 0.024, 0.075, 0.009), _rr(0.036, 0.022, 0.100, 0.009)]
_m = len(_rings[0]); _v = [p for r_ in _rings for p in r_]
_f = [tuple(range(_m))[::-1]]+[(i*_m+j, i*_m+(j+1) % _m, (i+1)*_m+(j+1) % _m, (i+1)*_m+j) for i in range(len(_rings)-1) for j in range(_m)]+[tuple(range((len(_rings)-1)*_m, len(_rings)*_m))]
_me = bpy.data.meshes.new("cuerpo_sonda"); _me.from_pydata(_v, [], _f); _me.update()
cl = bpy.data.objects.new("cuerpo_sonda", _me); bpy.context.collection.objects.link(cl); _me.materials.append(PLAS); cl.parent = PROBE
for p in _me.polygons: p.use_smooth = True
ph = part(bpy.ops.mesh.primitive_cube_add, PLAS, PROBE, size=1, location=(0, 0, 0.150)); ph.scale = (0.022, 0.036, 0.100)
bv = ph.modifiers.new("b", "BEVEL"); bv.width = 0.007; bv.segments = 6
part(bpy.ops.mesh.primitive_cone_add, PLAS, PROBE, radius1=0.008, radius2=0.004, depth=0.040, location=(0, 0, 0.205))
part(bpy.ops.mesh.primitive_cylinder_add, PLAS, PROBE, radius=0.0035, depth=0.30, location=(0, 0, 0.37))
DOT = mat("marca_sonda", (0.1, 0.8, 0.3), 0.3, **{"Emission Color": (0.1, 0.8, 0.3, 1), "Emission Strength": 2.0})
part(bpy.ops.mesh.primitive_uv_sphere_add, DOT, PROBE, radius=0.0025, location=(0, 0.034, 0.090))
part(bpy.ops.mesh.primitive_cube_add, GEL, PROBE, size=1, location=(0, 0, 0.0)).scale = (0.020, 0.050, 0.003)
PROBE.location = AWAY
# jeringa de 20 ml con aguja (local: punta de la aguja en el origen, jeringa hacia +Z)
CLEAR = mat("plastico", (0.95, 0.96, 0.97), 0.06, **{"Transmission Weight": 1.0, "IOR": 1.45})
STEEL = mat("acero", (0.92, 0.92, 0.95), 0.15, Metallic=1.0)
FLUID = mat("liquido_pleural", (0.98, 0.80, 0.30), 0.03, **{"Transmission Weight": 0.85, "IOR": 1.34})
RUBBER = mat("embolo", (0.08, 0.08, 0.09), 0.5); WHITE = mat("blanco", (0.92, 0.92, 0.90), 0.4)
SYR = group("jeringa")
part(bpy.ops.mesh.primitive_cylinder_add, STEEL, SYR, radius=0.0004, depth=0.040, location=(0, 0, 0.020), vertices=12)
CONE_V = mat("cono_verde", (0.10, 0.55, 0.20), 0.4); CONE_N = mat("cono_naranja", (0.95, 0.42, 0.05), 0.4)
CONE = part(bpy.ops.mesh.primitive_cone_add, CONE_V, SYR, radius1=0.0028, radius2=0.0016, depth=0.012, location=(0, 0, 0.044))
part(bpy.ops.mesh.primitive_cylinder_add, CLEAR, SYR, radius=0.0100, depth=0.080, location=(0, 0, 0.092), end_fill_type='NOTHING')
LIQ = part(bpy.ops.mesh.primitive_cylinder_add, FLUID, SYR, radius=0.0094, depth=1.0, location=(0, 0, 0.053))
PLUN = group("embolo_g"); PLUN.parent = SYR
part(bpy.ops.mesh.primitive_cylinder_add, RUBBER, PLUN, radius=0.0094, depth=0.006, location=(0, 0, 0.0))
part(bpy.ops.mesh.primitive_cube_add, WHITE, PLUN, smooth=False, size=1, location=(0, 0, 0.045)).scale = (0.010, 0.0015, 0.085)
part(bpy.ops.mesh.primitive_cylinder_add, WHITE, PLUN, radius=0.012, depth=0.002, location=(0, 0, 0.088))
SYR.location = AWAY
def syringe(depth, fill):
    """depth: profundidad de la punta (m); fill: ml de líquido aspirado (0-20)"""
    q = Vector((0, 0, 1)).rotation_difference(NRM); SYR.rotation_quaternion = q; SYR.location = SITE-NRM*depth
    h = 0.002+0.0032*fill; PLUN.location = (0, 0, 0.056+h); LIQ.scale = (1, 1, max(1e-4, h)); LIQ.location = (0, 0, 0.053+h/2)
    LIQ.hide_render = fill < 0.05
# catéter con llave de tres pasos y alargadera
BLUE = mat("llave", (0.10, 0.35, 0.80), 0.35)
CAT = group("cateter")
part(bpy.ops.mesh.primitive_cylinder_add, WHITE, CAT, radius=0.0012, depth=0.045, location=(0, 0, 0.0225), vertices=16)
part(bpy.ops.mesh.primitive_cylinder_add, CLEAR, CAT, radius=0.0035, depth=0.018, location=(0, 0, 0.054))
part(bpy.ops.mesh.primitive_cylinder_add, BLUE, CAT, radius=0.0042, depth=0.016, location=(0, 0, 0.071))
part(bpy.ops.mesh.primitive_cylinder_add, BLUE, CAT, radius=0.0030, depth=0.030, location=(0, 0, 0.071), rotation=(0, math.pi/2, 0))
part(bpy.ops.mesh.primitive_cube_add, WHITE, CAT, smooth=False, size=1, location=(0, 0, 0.081)).scale = (0.003, 0.014, 0.004)
TUBE = bpy.data.curves.new("alargadera", "CURVE"); TUBE.dimensions = '3D'; TUBE.bevel_depth = 0.0032; TUBE.bevel_resolution = 4
TUBO = bpy.data.objects.new("alargadera", TUBE); bpy.context.collection.objects.link(TUBO); TUBE.materials.append(FLUID); TUBO.location = AWAY
CAT.location = AWAY
BAGM = mat("bolsa", (0.92, 0.94, 0.95), 0.12, **{"Transmission Weight": 0.85, "IOR": 1.4})
BAG = group("bolsa")
bb = part(bpy.ops.mesh.primitive_cube_add, BAGM, BAG, size=1, location=(0, 0, 0.11)); bb.scale = (0.16, 0.025, 0.22)
bv = bb.modifiers.new("b", "BEVEL"); bv.width = 0.02; bv.segments = 6
bl = part(bpy.ops.mesh.primitive_cube_add, FLUID, BAG, size=1, location=(0, 0, 0.06)); bl.scale = (0.145, 0.018, 0.10)
bv = bl.modifiers.new("b", "BEVEL"); bv.width = 0.015; bv.segments = 4
BAG.location = AWAY
def catheter(end=None):
    CAT.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(NRM); CAT.location = SITE-NRM*0.020; bpy.context.view_layer.update()
    side = CAT.matrix_world@Vector((0.015, 0, 0.071)); TUBE.splines.clear(); sp = TUBE.splines.new('BEZIER'); sp.bezier_points.add(2)
    pts = [side, side+LAT*0.06-UPB*0.05+NRM*0.04, end if end is not None else side+LAT*0.10-Vector((0, 0, 0.45))]
    for b_, p in zip(sp.bezier_points, pts): b_.co = p; b_.handle_left_type = b_.handle_right_type = 'AUTO'
    TUBO.location = (0, 0, 0)
def hide_tools():
    for o in (PROBE, SYR, CAT, TUBO, BAG): o.location = AWAY
    HAND.matrix_world = Matrix.Translation(AWAY); HANDP.matrix_world = Matrix.Translation(AWAY)
# ---------- cámara y render
cam = bpy.data.cameras.new("c"); co = bpy.data.objects.new("c", cam); bpy.context.collection.objects.link(co); sc.camera = co
def aim(pos, tgt, lens, up=Vector((0, 0, 1)), focus=None):
    pos = Vector(pos); tgt = Vector(tgt); f = (tgt-pos).normalized(); r = f.cross(up).normalized(); u = r.cross(f)
    co.matrix_world = Matrix.Translation(pos)@Matrix((r, u, -f)).transposed().to_4x4(); cam.lens = lens
    cam.dof.use_dof = focus is not None
    if focus is not None: cam.dof.focus_distance = (Vector(focus)-pos).length; cam.dof.aperture_fstop = 4.0
r = sc.render; r.resolution_x = int(A[1]) if len(A) > 1 else 360; r.resolution_y = r.resolution_x*16//9
r.engine = 'CYCLES'; sc.cycles.samples = int(A[2]) if len(A) > 2 else 16; sc.cycles.use_denoising = True
sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = 0.03
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 93
BACKC = Vector(tuple(np.mean([VW[i] for i, d in enumerate(P["dom"]) if d in ("spine02", "spine01")], 0)))
FRONT = (BACKC-SITE); FRONT.z = 0; FRONT.normalize()          # hacia la cara del paciente (horizontal)
OUTB = -FRONT                                                    # detrás del paciente
SIDE = Vector((0, 0, 1)).cross(OUTB).normalized()
def orbit_pos(ang, dist, h):
    d = (OUTB*math.cos(ang)+SIDE*math.sin(ang)); return BACKC+d*dist+Vector((0, 0, h))
SH = {"general": (SITE+NRM*0.95+Vector((-0.45, 0, 0.30)), BACKC+Vector((0, 0, 0.05)), 30, Vector((0, 0, 1)), None),
      "lateral": (orbit_pos(math.radians(-80), 2.3, 0.25), BACKC+Vector((0, 0, -0.10)), 34, Vector((0, 0, 1)), None),
      "rayos": (BACKC+NRM*1.25+Vector((0, 0, 0.10)), BACKC+Vector((0, 0, -0.02)), 42, Vector((0, 0, 1)), None),
      "espalda": (BACKC+NRM*1.25+Vector((0, 0, 0.10)), BACKC+Vector((0, 0, -0.02)), 42, Vector((0, 0, 1)), None),
      "rayos_cerca": (SITE+NRM*0.55+LAT*0.05+UPB*0.03, SITE+LAT*0.05+UPB*0.03, 40, UPB, None),
      "marca": (SITE+NRM*0.24+UPB*0.03-LAT*0.02, SITE, 55, UPB, SITE),
      "eco": (SITE+NRM*0.36+LAT*0.26+UPB*0.07, SITE+NRM*0.07, 40, Vector((0, 0, 1)), SITE+NRM*0.05),
      "anestesia": (SITE+NRM*0.26+LAT*0.20+UPB*0.06, SITE+NRM*0.05, 45, Vector((0, 0, 1)), SITE+NRM*0.04),
      "puncion": (SITE+NRM*0.26+LAT*0.20+UPB*0.06, SITE+NRM*0.05, 45, Vector((0, 0, 1)), SITE+NRM*0.04),
      "cateter": (SITE+NRM*0.38+LAT*0.26+UPB*0.06, SITE+NRM*0.05-Vector((0, 0, 0.07)), 40, Vector((0, 0, 1)), SITE+NRM*0.04)}
SKIN = ob.data.materials[0]
BODY = [o for o in (ob, P.get("top"), P.get("bot")) if o]
ORIG = {o.name: [m for m in o.data.materials] for o in BODY+RIBS}
HAIR = [o for o in bpy.data.objects if o.type == 'CURVES' or o.name.startswith(("pelo", "ceja"))]
def xray(on):
    for o in BODY:
        for k in range(len(o.data.materials)): o.data.materials[k] = XSKIN if on else ORIG[o.name][k]
    for o in RIBS: o.data.materials[0] = XBONE if on else ORIG[o.name][0]
    for o in RIBS+XRAY: o.hide_render = not on
    P["eyes"].hide_render = on; BELT.hide_render = on; pw.hide_render = on
    for o in HAIR: o.hide_render = on
    for ps in ob.modifiers:
        if ps.type == 'PARTICLE_SYSTEM': ps.show_render = not on
def setshot(n):
    xray(n.startswith("rayos"))
    MARK.hide_render = n in ("general", "intro0", "lateral", "rayos", "espalda")
    p, t, l, u, f = SH[n]; aim(p, t, l, u, f)
def save(path): r.filepath = path; bpy.ops.render.render(write_still=True)
ease = lambda x: x*x*(3-2*x)
def probe_at(slide, tilt=0.0):
    """sonda longitudinal sobre el punto; la mano la coge por el mango con pulgar e índice a ambos lados del grosor"""
    PROBE.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(NRM)
    yax = PROBE.rotation_quaternion@Vector((0, 1, 0)); PROBE.rotation_quaternion = (yax.rotation_difference(UPB))@PROBE.rotation_quaternion
    if tilt: PROBE.rotation_quaternion = Quaternion(UPB, tilt)@PROBE.rotation_quaternion
    PROBE.location = SITE+UPB*(0.005+slide)+NRM*0.002; bpy.context.view_layer.update()
    M = PROBE.matrix_world.to_3x3(); xa = (M@Vector((1, 0, 0))).normalized(); za = (M@Vector((0, 0, 1))).normalized()
    place(HANDP, HPP, HSP, PROBE.matrix_world@Vector((0, 0, 0.115)), -za*0.75+(M@Vector((0, -1, 0))).normalized()*0.65, xa)
def syringe_hand():
    bpy.context.view_layer.update(); M = SYR.matrix_world.to_3x3(); za = (M@Vector((0, 0, 1))).normalized()
    place(HAND, HP, HS, SYR.matrix_world@Vector((0, 0, 0.100)), -za*0.25+LAT*0.9+UPB*0.2, UPB)
def frame(kind, u):
    hide_tools()
    if kind == "orbit":                     # vuelta de 110° alrededor del paciente, del lateral a la espalda
        setshot("general"); k = ease(u); a = math.radians(-95+85*k); aim(orbit_pos(a, 1.75-0.25*k, 0.30+0.05*k), BACKC+Vector((0, 0, -0.20)), 30)
    elif kind == "rayos":                   # acercamiento lento en rayos X
        setshot("rayos"); (p0, t0, l0, _, _), (p1, t1, l1, _, _) = SH["rayos"], SH["rayos_cerca"]; k = ease(u)*0.0
        aim(p0, t0, l0+8*ease(u))
    elif kind == "eco":                     # barrido: la sonda bascula y se desliza sobre el espacio intercostal
        setshot("eco"); MARK.hide_render = True; probe_at(0.012*math.sin(u*math.pi*2), 0.10*math.sin(u*math.pi*2+0.6))
    elif kind in ("puncion", "anestesia"):  # entra perpendicular por encima de la costilla, aspirando; aparece líquido
        setshot(kind); k = ease(min(1, u/0.55)); depth = -0.03+(0.060 if kind == "puncion" else 0.040)*k
        fill = 0 if (depth < 0.024 or kind == "anestesia") else 12*ease(min(1, (u-0.55)/0.40))
        SYR.scale = (0.62, 0.62, 0.62) if kind == "anestesia" else (1, 1, 1); CONE.data.materials[0] = CONE_N if kind == "anestesia" else CONE_V
        syringe(depth, fill); syringe_hand()
    elif kind == "cateter":
        setshot("cateter"); BAG.location = SITE+LAT*0.12+NRM*0.22; BAG.location.z = 0.0
        BAG.rotation_quaternion = Vector((0, 1, 0)).rotation_difference(Vector((NRM.x, NRM.y, 0)).normalized())
        catheter(BAG.location+Vector((0, 0, 0.34)))
if A and A[0] == "stills":
    for n in (A[3:] or SH):
        hide_tools(); setshot(n)
        if n == "eco": probe_at(0.0)
        if n == "puncion": frame("puncion", 1.0)
        if n == "anestesia": frame("anestesia", 1.0)
        if n == "cateter": frame("cateter", 1.0)
        t = time.time(); save(f"{OUT}/s_{n}.jpg"); print(n, round(time.time()-t, 1), flush=True)
if A and A[0] == "anim":
    kind, a0, a1 = A[3], int(A[4]), int(A[5]); N = int(os.environ.get("NFR", "30")); od = f"{OUT}/f_{kind}"; os.makedirs(od, exist_ok=True)
    for fr in range(a0, a1):
        frame(kind, fr/(N-1)); save(f"{od}/{fr:03d}.jpg"); print(kind, fr, flush=True)
if A and A[0] == "proyecta":            # coordenadas en imagen (1080 × 1920) de la marca y de la zona paravertebral, para los rótulos
    from bpy_extras.object_utils import world_to_camera_view as w2c
    pvc = sum((PV.matrix_world@v.co for v in PV.data.vertices), Vector())/len(PV.data.vertices)
    for n, u in (("rayos", 9/59), ("rayos", 0.0), ("rayos_cerca", None)):
        if u is None: setshot(n)
        else: frame(n, u)
        bpy.context.view_layer.update()
        for nm, p in (("marca", SITE), ("paravertebral", pvc)):
            c = w2c(sc, co, p); print("PROY", n, u, nm, round(c.x*1080), round((1-c.y)*1920))
