"""Técnica 05 · Cardioversión sincronizada v1: planos fijos del paciente (6/12/2026).
Paciente en decúbito supino (MakeHuman CC0), parches anterolaterales, electrodos de ECG (código europeo) y mascarilla de oxígeno.
Uso: python3 cardioversion_v1.py -- RES_X SAMPLES plano[,plano...]"""
import bpy, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import humano
humano.TARGETS = [("caucasian-male-young.target", 1.0), ("universal-male-young-averagemuscle-averageweight.target", 1.0)]
humano.BREAST = 0.0
from humano import build, load_obj
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree

A = sys.argv[sys.argv.index("--")+1:]
RES, SPP, SHOTS = int(A[0]), int(A[1]), A[2].split(",")
OUT = os.environ.get("CVOUT", "/home/claude/v3d/cv"); os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene

def M(n, c, r=0.5, metal=0.0, e=0.0, a=1.0):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*c, 1); b.inputs["Roughness"].default_value = r
    b.inputs["Metallic"].default_value = metal; b.inputs["Alpha"].default_value = a
    if e: b.inputs["Emission Color"].default_value = (*c, 1); b.inputs["Emission Strength"].default_value = e
    return m

def skin():
    m = M("piel", (0.66, 0.42, 0.30), 0.48); nd = m.node_tree.nodes; ln = m.node_tree.links; b = nd["Principled BSDF"]
    tc = nd.new("ShaderNodeTexCoord")
    def noise(s, d):
        t = nd.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = s; t.inputs["Detail"].default_value = d
        ln.new(tc.outputs["Object"], t.inputs["Vector"]); return t
    r = nd.new("ShaderNodeValToRGB"); e = r.color_ramp.elements
    e[0].position, e[0].color = 0.30, (0.52, 0.30, 0.20, 1); e[1].position, e[1].color = 0.72, (0.72, 0.47, 0.34, 1)
    ln.new(noise(16, 5).outputs["Fac"], r.inputs["Fac"]); ln.new(r.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Subsurface Weight"].default_value = 0.28; b.inputs["Subsurface Radius"].default_value = (1.0, 0.36, 0.17)
    b.inputs["Subsurface Scale"].default_value = 0.006
    bp = nd.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.10; bp.inputs["Distance"].default_value = 0.0004
    ln.new(noise(900, 2).outputs["Fac"], bp.inputs["Height"]); ln.new(bp.outputs["Normal"], b.inputs["Normal"])
    return m

SKIN = skin()
CLOTH = M("pantalon", (0.015, 0.045, 0.085), 0.85)
SHEET = M("sabana", (0.020, 0.095, 0.17), 0.88)
MATT = M("camilla", (0.006, 0.006, 0.007), 0.6)
PADW = M("parche", (0.78, 0.79, 0.80), 0.55)
PADE = M("parche_borde", (1.0, 0.62, 0.0), 0.45, e=0.12)
PADC = M("parche_centro", (0.16, 0.17, 0.19), 0.5)
CABLE = M("cable", (0.012, 0.012, 0.014), 0.35)
ECGW = M("electrodo", (0.82, 0.83, 0.84), 0.5)
RED = M("rojo", (0.65, 0.01, 0.01), 0.35, e=0.15)
YEL = M("amar", (1.0, 0.70, 0.0), 0.35, e=0.15)
GRE = M("verde", (0.0, 0.35, 0.06), 0.35, e=0.15)
MASK = M("mascarilla", (0.75, 0.88, 0.92), 0.18, a=0.34)
O2T = M("tubo_o2", (0.05, 0.50, 0.28), 0.3)
SCLERA = M("esclera", (0.7, 0.66, 0.62), 0.25)

V, F = load_obj(); used = sorted({i for f in F for i in f})
pose = {"upperarm01.L": ("dir", (0.80, -0.02, -0.60)), "upperarm01.R": ("dir", (-0.80, -0.02, -0.60)),
        "lowerarm01.L": ("dir", (0.62, -0.10, -0.78)), "lowerarm01.R": ("dir", (-0.62, -0.10, -0.78))}
def group_center(g):
    idx = set(); cur = None
    for l in open(humano.D+"3dobjs/base.obj"):
        if l.startswith("g "): cur = l.split()[1]
        elif l.startswith("f ") and cur == g: idx |= {int(t.split("/")[0])-1 for t in l.split()[1:]}
    return V[sorted(idx)].mean(0)
EYES = []
for s in ("l", "r"):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.0114, location=group_center(f"joint-{s}-eye"), segments=24, ring_count=12)
    e = bpy.context.object; e.data.materials.append(SKIN); bpy.ops.object.shade_smooth(); EYES.append((e, "head"))   # ojos cerrados (sedado)
ob, J = build(pose, extras=EYES)
ob.data.materials.append(SKIN); ob.data.materials.append(CLOTH)
# borde de la ropa recto: se corta la malla por un plano a la altura de la cintura
import bmesh
zhip = J["spine05____head"][2] if "spine05____head" in J else 0.07
ZW = zhip+0.035
bm = bmesh.new(); bm.from_mesh(ob.data)
bmesh.ops.bisect_plane(bm, geom=bm.verts[:]+bm.edges[:]+bm.faces[:], plane_co=(0, 0, ZW), plane_no=(0, 0, 1))
bm.to_mesh(ob.data); bm.free()
for p in ob.data.polygons:
    c = sum((ob.data.vertices[i].co for i in p.vertices), Vector())/len(p.vertices)
    p.material_index = 1 if (c.z < ZW and abs(c.x) < 0.27) else 0
    p.use_smooth = True
# tumbar en decúbito supino: frente hacia +Z, cabeza hacia +Y
R = Matrix.Rotation(math.radians(-90), 4, 'X')
ALL = [ob]+[e for e, _ in EYES]
for o in ALL: o.matrix_world = R@o.matrix_world
bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get(); oe = ob.evaluated_get(dg); me = oe.to_mesh()
pts = [ob.matrix_world@v.co for v in me.vertices]
# BVH solo del tronco y la cabeza: los parches no deben saltar a los brazos
arm = {g.index for g in ob.vertex_groups if g.name.startswith(("upperarm", "lowerarm", "wrist", "finger", "metacarpal"))}
isarm = [sum(ge.weight for ge in v.groups if ge.group in arm) > 0.55 for v in me.vertices]
BV = BVHTree.FromPolygons(pts, [tuple(p.vertices) for p in me.polygons if not any(isarm[i] for i in p.vertices)])
zmin = min(p.z for p in pts)
def JW(k): return R@J[k]
KEYS = list(J.keys())
def find(*names):
    for n in names:
        if n in J: return JW(n)
    raise KeyError(names)
neck = find("neck01____head"); head = find("head____head")
shR = find("upperarm01.R____head"); shL = find("upperarm01.L____head")
hipz = (R@Vector((0, 0, zhip))).y
print("REF neck", tuple(round(x, 3) for x in neck), "shR", tuple(round(x, 3) for x in shR), "shL", tuple(round(x, 3) for x in shL), "hipY", round(hipz, 3), "head", tuple(round(x, 3) for x in head), flush=True)

def ray(p, d):
    d = Vector(d).normalized(); loc, nrm, i, dist = BV.ray_cast(Vector(p)+d*0.4, -d)
    return (loc, nrm.normalized()) if loc else (None, None)

def link(o):
    bpy.context.collection.objects.link(o); return o

def patch(name, centre, d, up, w, h, mat, lift, corner=0.30, n=26):
    """parche rectangular de esquinas redondeadas, adaptado a la piel. centre: punto de referencia; d: dirección de proyección"""
    d = Vector(d).normalized(); up = Vector(up); up = (up-d*up.dot(d)).normalized(); rt = up.cross(d).normalized()
    c0, _ = ray(centre, d)
    verts = []; faces = []; r = corner*min(w, h)
    for j in range(n+1):
        for i in range(n+1):
            x = (i/n-0.5)*w; y = (j/n-0.5)*h
            ax, ay = abs(x), abs(y); cx, cy = w/2-r, h/2-r
            if ax > cx and ay > cy:
                vx, vy = ax-cx, ay-cy; m = max(vx, vy); L = math.hypot(vx, vy)
                x = math.copysign(cx+vx*m/L, x); y = math.copysign(cy+vy*m/L, y)
            q = c0+rt*x+up*y; loc, nrm = ray(q, d)
            if loc is None or (loc-q).length > 0.09: loc, nrm, _, _ = BV.find_nearest(q)
            verts.append(loc+nrm.normalized()*lift)
    for j in range(n):
        for i in range(n):
            a = j*(n+1)+i; faces.append((a, a+1, a+n+2, a+n+1))
    m = bpy.data.meshes.new(name); m.from_pydata([tuple(v) for v in verts], [], faces); m.update()
    o = link(bpy.data.objects.new(name, m)); m.materials.append(mat)
    for p in m.polygons: p.use_smooth = True
    s = o.modifiers.new("g", "SOLIDIFY"); s.thickness = 0.0022; s.offset = 0
    return o, c0

def pad(name, centre, d, up):
    a, c = patch(name+"_borde", centre, d, up, 0.100, 0.135, PADE, 0.0040)
    b, _ = patch(name+"_cara", centre, d, up, 0.088, 0.123, PADW, 0.0066)
    e, _ = patch(name+"_centro", centre, d, up, 0.048, 0.072, PADC, 0.0092)
    return [a, b, e], c

def tube(name, points, radius, mat):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = radius; cu.bevel_resolution = 6
    sp = cu.splines.new("BEZIER"); sp.bezier_points.add(len(points)-1)
    for bp_, p in zip(sp.bezier_points, points):
        bp_.co = p; bp_.handle_left_type = bp_.handle_right_type = "AUTO"
    cu.use_fill_caps = True
    o = link(bpy.data.objects.new(name, cu)); cu.materials.append(mat); return o

def disc(name, p, n, r, h, mat):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=p+n*h*0.55, vertices=40); o = bpy.context.object; o.name = name
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(n); o.data.materials.append(mat)
    bv = o.modifiers.new("b", "BEVEL"); bv.width = h*0.35; bv.segments = 3
    return o

# ---------- parches anterolaterales (derecha del paciente = -X)
ymid = (shR.y+shL.y)/2
sw = abs(shL.x-shR.x)
# esternal: bajo la clavícula derecha, a la derecha del esternón
c1 = Vector((-sw*0.23, ymid-0.095, 0.05))
PAD1, P1 = pad("esternal", c1, (0, 0, 1), (0.18, 1, 0))
# apical: línea axilar media izquierda, a la altura de V6
c2 = Vector((sw*0.37, ymid-0.212, 0.0))
d2 = (0.93, 0, 0.37)
PAD2, P2 = pad("apical", c2, d2, (0, 1, 0))
print("PADS", tuple(round(x, 3) for x in P1), tuple(round(x, 3) for x in P2), flush=True)
def cable_from(P, d, side):
    loc, n = ray(P, d); s = loc+n*0.012
    return tube("cable_pad", [s, s+n*0.018+Vector((side*0.035, -0.055, 0)), Vector((side*0.27, s.y-0.17, zmin+0.075)), Vector((side*0.34, s.y-0.33, zmin+0.02)), Vector((side*0.34, s.y-0.75, zmin+0.01))], 0.0042, CABLE)
CB1 = cable_from(P1+Vector((-0.012, -0.055, 0)), (0, 0, 1), -1)
CB2 = cable_from(P2+Vector((0, -0.055, 0)), d2, 1)

# ---------- electrodos de ECG (código europeo: R derecha, A izquierda, V pierna izquierda)
ECG = []
for key, pos, col, side in (("R", Vector((-sw*0.40, ymid-0.030, 0)), RED, -1), ("A", Vector((sw*0.40, ymid-0.030, 0)), YEL, 1), ("V", Vector((sw*0.25, ymid-0.43, 0)), GRE, 1)):
    loc, n = ray(pos, (0, 0, 1))
    ECG.append(disc("el_"+key, loc, n, 0.022, 0.004, ECGW))
    ECG.append(disc("clip_"+key, loc+n*0.004, n, 0.0115, 0.009, col))
    s = loc+n*0.011
    ECG.append(tube("cab_"+key, [s, s+n*0.02+Vector((side*0.025, -0.045, 0)), Vector((side*0.25, s.y-0.20, zmin+0.09)), Vector((side*0.31, s.y-0.45, zmin+0.015)), Vector((side*0.31, s.y-0.9, zmin+0.01))], 0.0024, col))
    print("ECG", key, tuple(round(x, 3) for x in loc), flush=True)

# ---------- mascarilla de oxígeno: sobre nariz y boca
face_y = head.y+0.035
best = None
for k in range(-12, 13):
    y = head.y+k*0.006; loc, n = ray((0, y, 0), (0, 0, 1))
    if loc and y > neck.y+0.04 and (best is None or loc.z > best.z): best = loc
nose = best
def ellipsoid(name, loc, scl, mat, cut):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=loc, segments=48, ring_count=24); o = bpy.context.object; o.name = name
    o.scale = scl; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    import bmesh
    bm = bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < cut], context='VERTS'); bm.to_mesh(o.data); bm.free()
    o.data.materials.append(mat); bpy.ops.object.shade_smooth()
    s = o.modifiers.new("g", "SOLIDIFY"); s.thickness = 0.0015
    return o
mc = nose+Vector((0, -0.014, -0.030))
MK = [ellipsoid("mask", mc, (0.043, 0.058, 0.050), MASK, -0.004)]
bpy.ops.mesh.primitive_cylinder_add(radius=0.013, depth=0.026, location=mc+Vector((0, -0.022, 0.050))); c = bpy.context.object; c.data.materials.append(O2T); MK.append(c)
MK.append(tube("o2", [mc+Vector((0, -0.022, 0.062)), mc+Vector((0.07, -0.06, 0.085)), Vector((0.22, neck.y-0.02, zmin+0.12)), Vector((0.40, neck.y-0.05, zmin+0.02)), Vector((0.55, neck.y+0.1, zmin+0.01))], 0.0048, O2T))
MK.append(tube("goma", [mc+Vector((-0.041, 0.005, 0.0)), mc+Vector((-0.080, 0.025, -0.035)), mc+Vector((-0.080, 0.035, -0.09))], 0.0016, O2T))
MK.append(tube("goma2", [mc+Vector((0.041, 0.005, 0.0)), mc+Vector((0.080, 0.025, -0.035)), mc+Vector((0.080, 0.035, -0.09))], 0.0016, O2T))

# ---------- camilla, almohada y sábana
def rbox(loc, scl, mat, bev):
    bpy.ops.mesh.primitive_cube_add(location=loc); o = bpy.context.object; o.scale = scl
    bpy.ops.object.transform_apply(scale=True); b = o.modifiers.new("b", "BEVEL"); b.width = bev; b.segments = 5
    o.data.materials.append(mat); bpy.ops.object.shade_smooth(); return o
rbox((0, 0.05, zmin-0.052), (0.46, 1.05, 0.055), SHEET, 0.04)
rbox((0, 0.05, zmin-0.17), (0.49, 1.08, 0.06), MATT, 0.04)
rbox((0, head.y+0.05, zmin+0.0), (0.22, 0.14, 0.030), SHEET, 0.028)

# ---------- luces
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = (0.004, 0.005, 0.007, 1)
def area(loc, tgt, e, col, sx, sy):
    d = bpy.data.lights.new("a", "AREA"); d.energy = e; d.color = col; d.shape = 'RECTANGLE'; d.size = sx; d.size_y = sy
    o = link(bpy.data.objects.new("a", d)); o.location = loc
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (Vector(tgt)-Vector(loc)).to_track_quat('-Z', 'Y'); return o
CH = Vector((0, ymid-0.12, 0.05))
area((-1.15, ymid+0.55, 1.35), CH, 38, (1.0, 0.80, 0.62), 0.9, 0.7)
area((1.30, ymid-0.35, 0.80), CH, 22, (0.78, 0.87, 1.0), 0.7, 1.1)
area((0.15, ymid-1.20, 1.25), CH, 9, (1.0, 0.92, 0.85), 1.0, 0.6)

# ---------- cámara
cam = bpy.data.cameras.new("c"); co = link(bpy.data.objects.new("c", cam)); sc.camera = co
def aim(pos, tgt, lens, up=(0, 1, 0)):
    pos = Vector(pos); tgt = Vector(tgt); f = (tgt-pos).normalized(); r = f.cross(Vector(up)).normalized(); u = r.cross(f)
    co.matrix_world = Matrix.Translation(pos)@Matrix((r, u, -f)).transposed().to_4x4(); cam.lens = lens
TG = Vector((0.015, ymid-0.12, 0.06))
CAMS = {
    "top": ((0.02, ymid-0.52, 1.62), TG, 52),
    "izq": ((1.12, ymid-0.48, 0.92), TG+Vector((0.03, -0.01, 0)), 50),
    "ecg": ((0.0, ymid-0.78, 1.80), TG+Vector((0, -0.07, 0)), 45),
    "cara": ((0.55, neck.y-0.42, 0.78), nose+Vector((0, -0.07, -0.05)), 58),
    "general": ((1.15, ymid-1.20, 1.45), Vector((0.0, ymid-0.02, 0.03)), 42),
}
r = sc.render; r.resolution_x = RES; r.resolution_y = RES*16//9
r.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SPP
sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = 0.025; sc.cycles.use_denoising = True
sc.cycles.max_bounces = 6; sc.cycles.transparent_max_bounces = 12
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 95

PADS = {0: [], 1: PAD1+[CB1], 2: PAD1+[CB1]+PAD2+[CB2]}
ALLPADS = PADS[2]
def show(objs, v):
    for o in objs: o.hide_render = not v
# plano: cámara, nº de parches, ECG visible, mascarilla visible
PL = {
    "ecg": ("ecg", 0, True, True), "via": ("cara", 0, True, True),
    "p0": ("top", 0, True, False), "p1": ("top", 1, True, False), "p2": ("top", 2, True, False),
    "p2izq": ("izq", 2, True, False), "p1izq": ("izq", 1, True, False), "o2si": ("general", 2, True, True), "o2no": ("general", 2, True, False),
}
for name in SHOTS:
    camn, npad, ecg, mk = PL[name]
    p, t, l = CAMS[camn]; aim(p, t, l)
    show(ALLPADS, False); show(PADS[npad], True); show(ECG, ecg); show(MK, mk)
    r.filepath = f"{OUT}/{name}.jpg"; bpy.ops.render.render(write_still=True); print("OK", name, flush=True)
