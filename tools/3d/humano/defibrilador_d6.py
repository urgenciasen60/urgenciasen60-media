"""Desfibrilador/monitor para el vídeo de la Técnica 05 (v5, 8/12/2026), modelado a partir de la foto del equipo de Urgencias
(BeneHeart D6) sin logotipo ni nombre de marca. Coordenadas de diseño en «px de la foto ampliada» (zx, zy):
ancho de carcasa 765 px = 3,4 unidades; zy crece hacia abajo; base de la carcasa en zy = 900.
Render en perspectiva a 2160×3840 (el montaje recorta y reduce a 1080×1920, lo que permite planos cortos sin perder nitidez).
Uso:
  python3 defibrilador_d6.py -- base SALIDA.png MUESTRAS ESCALA        → fondo completo + puntos proyectados (SALIDA.json)
  python3 defibrilador_d6.py -- sprites DIR MUESTRAS ESCALA            → recortes de estados (mando, botones) en DIR
ESCALA: 1.0 = 2160×3840; 0.5 = 1080×1920 (pruebas)."""
import bpy, bmesh, math, sys, json, os
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

argv = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
MODE = argv[0] if argv else "base"; OUT = argv[1] if len(argv) > 1 else "/tmp/d6.png"
SAMP = int(argv[2]) if len(argv) > 2 else 64; SCL = float(argv[3]) if len(argv) > 3 else 1.0
FONT = "/usr/share/fonts/opentype/inter/Inter-%s.otf"

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = SAMP; sc.cycles.use_denoising = True
sc.cycles.seed = 7; sc.cycles.max_bounces = 6; sc.cycles.glossy_bounces = 3; sc.cycles.transparent_max_bounces = 4
RX, RY = int(2160*SCL), int(3840*SCL)
sc.render.resolution_x, sc.render.resolution_y = RX, RY; sc.render.resolution_percentage = 100
try: sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
except Exception: sc.view_settings.view_transform = "Filmic"
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"

S = 3.4/765.0
def X(zx): return (zx-407.5)*S
def Z(zy): return (900-zy)*S
def L(zpx): return zpx*S
F = 0.0                                                          # plano frontal de la carcasa (y)

def mat(name, col, rough=0.5, metal=0.0, emit=None, coat=0.0, spec=0.5, sss=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*[(c/255.0)**2.2 for c in col], 1)
    b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    for k in ("Specular IOR Level", "Specular"):
        if k in b.inputs: b.inputs[k].default_value = spec
    for k in ("Coat Weight", "Clearcoat"):
        if k in b.inputs: b.inputs[k].default_value = coat
    if "Coat Roughness" in b.inputs: b.inputs["Coat Roughness"].default_value = 0.12
    if emit:
        b.inputs["Emission Color"].default_value = (*[(c/255.0)**2.2 for c in emit[0]], 1); b.inputs["Emission Strength"].default_value = emit[1]
    return m

def plastic_noise(m, scale=900.0, amt=0.06):
    """microtextura del plástico (rugosidad irregular)"""
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = scale; n.inputs["Detail"].default_value = 6
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = b.inputs["Roughness"].default_value-amt
    mr.inputs["To Max"].default_value = b.inputs["Roughness"].default_value+amt
    nt.links.new(n.outputs["Fac"], mr.inputs["Value"]); nt.links.new(mr.outputs["Result"], b.inputs["Roughness"])
    bm = nt.nodes.new("ShaderNodeBump"); bm.inputs["Strength"].default_value = 0.04
    nt.links.new(n.outputs["Fac"], bm.inputs["Height"]); nt.links.new(bm.outputs["Normal"], b.inputs["Normal"])
    return m

def link(ob):
    if ob.name not in sc.collection.objects: sc.collection.objects.link(ob)
    return ob

def finish(ob, m, bevel=0.0, seg=3, smooth=True):
    if m: ob.data.materials.append(m)
    if bevel:
        bv = ob.modifiers.new("b", "BEVEL"); bv.width = bevel; bv.segments = seg; bv.limit_method = "ANGLE"; bv.angle_limit = math.radians(40)
        bv.harden_normals = False
    if smooth and hasattr(ob.data, "polygons"):
        for p in ob.data.polygons: p.use_smooth = True
    return ob

def outline(zx0, zy0, zx1, zy1, r, n=10):
    pts = []
    for cx, cy, a0 in ((zx1-r, zy0+r, -90), (zx1-r, zy1-r, 0), (zx0+r, zy1-r, 90), (zx0+r, zy0+r, 180)):
        for i in range(n+1):
            a = math.radians(a0+90*i/n); pts.append((cx+r*math.cos(a), cy+r*math.sin(a)))
    return pts

def prism(name, pts, y0, depth, m, bevel=0.0, seg=3):
    """polígono (en px de diseño) extruido desde y0 hacia la cámara (y0 - depth)"""
    me = bpy.data.meshes.new(name); ob = link(bpy.data.objects.new(name, me))
    bm = bmesh.new(); vs = [bm.verts.new((X(px), y0, Z(py))) for px, py in pts]
    f = bm.faces.new(vs); bm.normal_update()
    res = bmesh.ops.extrude_face_region(bm, geom=[f]); mv = [e for e in res["geom"] if isinstance(e, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, vec=(0, -depth, 0), verts=mv); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.to_mesh(me); bm.free()
    return finish(ob, m, bevel, seg)

def rrect(name, zx0, zy0, zx1, zy1, r, y0, depth, m, bevel=0.0, seg=3):
    return prism(name, outline(zx0, zy0, zx1, zy1, r), y0, depth, m, bevel, seg)

def cyl(name, zx, zy, rpx, y0, depth, m, bevel=0.0, seg=3, verts=96, sx=1.0):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=L(rpx), depth=depth, location=(X(zx), y0-depth/2, Z(zy)), rotation=(math.pi/2, 0, 0))
    ob = bpy.context.object; ob.name = name; ob.scale = (sx, 1, 1)
    bpy.ops.object.transform_apply(scale=True)
    return finish(ob, m, bevel, seg)

def text(name, s, zx, zy, size_px, m, weight="Bold", align="CENTER", y=None, depth=0.0008, rot=0.0):
    cu = bpy.data.curves.new(name, "FONT"); cu.body = s
    cu.font = bpy.data.fonts.load(FONT % weight, check_existing=True); cu.size = L(size_px); cu.extrude = depth
    cu.align_x = align; cu.align_y = "CENTER"
    ob = link(bpy.data.objects.new(name, cu)); ob.data.materials.append(m)
    ob.location = (X(zx), (F if y is None else y)-0.0015, Z(zy)); ob.rotation_euler = (math.pi/2, rot, 0)
    return ob

def curve_tube(name, pts, radius, m, closed=False, res=12):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = radius; cu.bevel_resolution = 6
    sp = cu.splines.new("NURBS"); sp.points.add(len(pts)-1)
    for i, p in enumerate(pts): sp.points[i].co = (*p, 1)
    sp.order_u = 4; sp.use_endpoint_u = True; sp.resolution_u = res
    ob = link(bpy.data.objects.new(name, cu)); ob.data.materials.append(m)
    for p in []: pass
    return ob

def bar(name, zx, zy, wpx, hpx, ang, yfront, depth, m):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(X(zx), yfront+depth/2, Z(zy))); o = bpy.context.object; o.name = name
    o.scale = (L(wpx), depth, L(hpx)); o.rotation_euler = (0, ang, 0); o.data.materials.append(m); return o

# ---------------------------------------------------------------- materiales
M_BODY = plastic_noise(mat("carcasa", (232, 233, 230), 0.42, coat=0.15, spec=0.45))
M_BODY2 = plastic_noise(mat("carcasa2", (214, 216, 214), 0.45, coat=0.1, spec=0.45))
M_SEAM = mat("junta", (120, 124, 128), 0.6)
M_BEZ = mat("bisel", (58, 64, 80), 0.35, coat=0.3, spec=0.5)
M_GLS = mat("cristal", (2, 3, 4), 0.1, coat=0.25, spec=0.22)
M_NAVY = mat("panel_azul", (52, 60, 80), 0.4, coat=0.2, spec=0.45)
M_PANEL = plastic_noise(mat("panel", (226, 228, 230), 0.38, coat=0.25))
M_KNOB = plastic_noise(mat("mando", (240, 242, 245), 0.3, coat=0.4), 700, 0.05)
M_GRIP = mat("asidero_mando", (188, 206, 228), 0.3, coat=0.4)
M_PTR = mat("indicador", (40, 46, 60), 0.4)
M_BLUE = mat("tecla_azul", (176, 200, 226), 0.32, coat=0.35)
M_GREYK = mat("tecla_gris", (196, 196, 198), 0.35, coat=0.3)
M_YEL = mat("carga", (246, 224, 20), 0.3, coat=0.4)
M_ORG = mat("descarga", (238, 112, 24), 0.3, coat=0.4)
M_ORG_LIT = mat("descarga_luz", (255, 140, 40), 0.25, coat=0.4, emit=((255, 120, 20), 3.2))
M_BOLT = mat("rayo", (170, 30, 12), 0.4)
M_WHITE = mat("rotulo_blanco", (245, 246, 248), 0.5)
M_INK = mat("rotulo", (60, 66, 76), 0.6)
M_RED = mat("rotulo_rojo", (200, 30, 30), 0.6)
M_DARK = mat("oscuro", (30, 32, 36), 0.6)
M_SLOT = mat("ranura", (18, 19, 21), 0.7)
M_HAND = plastic_noise(mat("asa", (104, 109, 116), 0.5, coat=0.1), 500, 0.08)
M_PAD = plastic_noise(mat("pala", (92, 97, 104), 0.45, coat=0.15), 500, 0.08)
M_PAD2 = mat("pala_claro", (140, 145, 152), 0.4, coat=0.15)
M_CABLE = mat("cable", (196, 198, 200), 0.45, coat=0.2)
M_COIL = mat("espiral", (58, 61, 66), 0.4, coat=0.25)
M_NAVK = mat("mando_nav", (128, 152, 184), 0.3, coat=0.4)
M_LEDG = mat("led_verde", (40, 220, 90), 0.3, emit=((40, 255, 100), 4.0))
M_CART = mat("carro", (150, 156, 162), 0.28, metal=0.7)
M_WALL = mat("pared", (52, 62, 72), 0.85)
M_RUB = mat("goma", (28, 30, 32), 0.85)

# ---------------------------------------------------------------- carcasa
D = 2.6                                                                     # fondo de la carcasa
rrect("carcasa", 25, 200, 790, 900, 34, F+D, D, M_BODY, L(10), 4)
rrect("frente", 32, 207, 783, 893, 30, F+0.02, 0.026, M_BODY, L(4), 3)             # placa frontal con junta perimetral
rrect("junta", 30, 205, 785, 895, 31, F+0.0, 0.002, M_SEAM)
for zx in (70, 745):                                                         # patas
    rrect("pata%d" % zx, zx-28, 896, zx+28, 912, 6, F+0.6, 0.35, M_RUB, L(3))
    rrect("patab%d" % zx, zx-28, 896, zx+28, 912, 6, F+D-0.2, 0.35, M_RUB, L(3))
# franja lateral izquierda (indicadores de alimentación)
rrect("franja", 40, 470, 66, 572, 8, F+0.0, 0.014, M_BODY2, L(2))
for i, zy in enumerate((488, 520, 552)):
    rrect("ico%d" % i, 46, zy-5, 60, zy+5, 2, F-0.014, 0.002, M_INK)
cyl("led_red", 53, 474, 3.2, F-0.014, 0.004, M_LEDG, verts=24)

# ---------------------------------------------------------------- pantalla
rrect("marco_p", 84, 228, 621, 612, 26, F+0.01, 0.04, M_BODY2, L(3), 3)            # reborde
rrect("bisel", 90, 234, 615, 606, 22, F-0.02, 0.014, M_BEZ, L(2), 2)
rrect("cristal", 128, 252, 587, 592, 6, F-0.03, 0.0055, M_GLS, L(1), 2)
# líneas impresas que unen las pestañas de pantalla con las teclas programables
for zx in (403, 468, 535):
    rrect("linea%d" % zx, zx-1.2, 612, zx+1.2, 630, 0.5, F-0.006, 0.001, M_INK)

# ---------------------------------------------------------------- panel derecho
rrect("panel", 622, 230, 772, 612, 16, F+0.01, 0.055, M_PANEL, L(3), 3)
KX, KY = 697, 316                                                             # centro del mando de modo
blk1 = [(628, 320), (KX-62, 320)] + [(KX+64*math.cos(math.radians(a)), KY+64*math.sin(math.radians(a))) for a in range(165, 15, -5)] + [(766, 336), (766, 456), (628, 456)]
prism("bloque1", blk1, F-0.045, 0.004, M_NAVY, 0)
rrect("bloque2", 628, 464, 766, 530, 10, F-0.045, 0.004, M_NAVY)
rrect("bloque3", 628, 538, 766, 606, 10, F-0.045, 0.004, M_NAVY)
# mando de modo
cyl("aro_mando", KX, KY, 60, F-0.045, 0.012, M_PANEL, L(1.5))
KNOB = []
k = cyl("mando", KX, KY, 50, F-0.05, 0.16, M_KNOB, L(6), 4, 128); KNOB.append(k)
for i in range(40):                                                          # estrías perimetrales
    a = 2*math.pi*i/40
    bpy.ops.mesh.primitive_cube_add(size=1, location=(X(KX+49.5*math.cos(a)), F-0.12, Z(KY+49.5*math.sin(a))))
    o = bpy.context.object; o.scale = (L(3), 0.13, L(6)); o.rotation_euler = (0, a+math.pi/2, 0)
    bpy.ops.object.transform_apply(scale=True, rotation=True); finish(o, M_KNOB, L(1), 2); KNOB.append(o)
g = rrect("asidero", KX-12, KY-48, KX+12, KY+48, 10, F-0.2, 0.09, M_GRIP, L(4), 4); KNOB.append(g)
p = rrect("puntero", KX-3, KY-46, KX+3, KY-22, 2, F-0.292, 0.003, M_PTR); KNOB.append(p)
piv = bpy.data.objects.new("pivote", None); link(piv); piv.location = (X(KX), F, Z(KY)); bpy.context.view_layer.update()
for o in KNOB:
    mw = o.matrix_world.copy(); o.parent = piv; o.matrix_parent_inverse = piv.matrix_world.inverted()
# rótulos del mando (ángulo 0 = arriba, sentido horario)
KLAB = [("Monitor", -48), ("Desfib.\nmanual", 0), ("DEA", 48)]
for s, a in KLAB:
    r = 76 if a else 80; ra = math.radians(a)
    zx, zy = KX+r*math.sin(ra), KY-r*math.cos(ra)
    zx = min(max(zx, 650), 746)
    m = M_RED if "Desfib" in s else (M_WHITE if abs(a) > 90 else M_INK)
    text("k_"+s, s, zx, zy - (6 if "\n" in s else 0), 11.5 if "\n" not in s else 11, m, "Bold", y=F-0.045 if abs(a) < 90 else F-0.049)
    bar("tick"+s[:3], KX+64*math.sin(ra), KY-64*math.cos(ra), 2.4, 10, ra, F-0.047, 0.002, M_RED if "Desfib" in s else M_INK)
# 1 · selección de energía (balancín)
text("n1", "1", 646, 384, 40, M_WHITE, "Medium", y=F-0.049)
text("t1a", "Selec.", 635, 418, 10, M_WHITE, "SemiBold", "LEFT", y=F-0.049); text("t1b", "energía", 635, 432, 10, M_WHITE, "SemiBold", "LEFT", y=F-0.049)
rrect("b1_aro", 679, 403, 763, 445, 21, F-0.046, 0.01, M_WHITE, L(1.5))
B1 = rrect("b1", 683, 407, 759, 441, 17, F-0.05, 0.05, M_BLUE, L(4), 4)
rrect("b1_sep", 720, 411, 722, 437, 1, F-0.1, 0.002, M_INK)
rrect("b1_menos", 693, 422.5, 707, 425.5, 1, F-0.1, 0.002, M_INK)
rrect("b1_mas_h", 735, 422.5, 749, 425.5, 1, F-0.1, 0.002, M_INK); rrect("b1_mas_v", 740.5, 417, 743.5, 431, 1, F-0.1, 0.002, M_INK)
# 2 · carga
text("n2", "2", 646, 492, 40, M_WHITE, "Medium", y=F-0.049); text("t2", "Carga", 640, 520, 11, M_WHITE, "SemiBold", "LEFT", y=F-0.049)
rrect("b2_aro", 682, 463, 748, 529, 12, F-0.046, 0.01, M_WHITE, L(1.5))
B2 = rrect("b2", 687, 468, 743, 524, 9, F-0.05, 0.05, M_YEL, L(4), 4)
# 3 · descarga
text("n3", "3", 646, 566, 40, M_WHITE, "Medium", y=F-0.049); text("t3", "Descarga", 640, 595, 11, M_WHITE, "SemiBold", "LEFT", y=F-0.049)
cyl("b3_aro", 716, 572, 37, F-0.046, 0.01, M_WHITE, L(1.5))
B3 = cyl("b3", 716, 572, 31, F-0.05, 0.05, M_ORG, L(5), 4)
bolt = [(720, 552), (706, 575), (715, 575), (710, 593), (727, 566), (718, 566), (724, 552)]
BOLT = prism("rayo", bolt, F-0.1, 0.002, M_BOLT)

# ---------------------------------------------------------------- teclas programables y botonera
SOFTK = []; SKCH = {}
for zx in (403, 468, 535):
    cyl("sk_aro%d" % zx, zx, 652, 21, F+0.01, 0.037, M_BODY2, L(1))
    o = cyl("sk%d" % zx, zx, 652, 17.5, F+0.0, 0.065, M_BLUE, L(4), 4); SOFTK.append(o)
    for sg in (-1, 1):                                                        # chevrón impreso
        c = bar("chev%d%d" % (zx, sg), zx+sg*4.3, 650, 11, 2.2, sg*math.radians(35), F-0.067, 0.002, M_INK); SKCH.setdefault(zx, []).append(c)
for row, zy in enumerate((722, 778)):
    for zx in (405, 468, 533):
        grey = (row == 0 and zx == 468)
        rrect("bt%d_%d" % (zx, zy), zx-30, zy-15, zx+30, zy+15, 15, F+0.0, 0.055, M_GREYK if grey else M_BLUE, L(4), 4)
        rrect("bt_ic%d_%d" % (zx, zy), zx-5, zy-29, zx+5, zy-25, 2, F-0.006, 0.001, M_INK)
# mando de navegación en su cubeta
cyl("cubeta", 672, 752, 64, F+0.0, 0.012, M_BODY2, L(3), sx=1.12)
cyl("cubeta_in", 672, 752, 56, F+0.0, 0.0135, mat("cubeta_c", (205, 208, 210), 0.45), 0, sx=1.12)
cyl("nav", 672, 756, 36, F-0.0, 0.17, M_NAVK, L(7), 5)
cyl("nav_t", 672, 756, 26, F-0.17, 0.012, M_BLUE, L(3))

# ---------------------------------------------------------------- impresora y altavoz
rrect("imp", 80, 638, 362, 868, 10, F+0.01, 0.045, M_BODY, L(3), 3)
rrect("imp_franja", 118, 652, 330, 700, 6, F-0.03, 0.01, M_BODY2, L(1))
cyl("imp_boton", 160, 676, 9, F-0.04, 0.008, M_PANEL, L(1))
rrect("imp_ranura", 112, 700, 314, 709, 3, F-0.03, 0.008, M_SLOT)
rrect("imp_tapa", 112, 712, 314, 860, 8, F-0.03, 0.016, M_BODY, L(3), 3)
rrect("imp_cierre", 290, 718, 306, 752, 3, F-0.046, 0.01, M_BODY2, L(1))
for i in range(12):
    zx = 422+i*8
    rrect("alt%d" % i, zx-1.5, 852, zx+1.5, 872, 1.4, F-0.006, 0.002, M_SLOT)

# ---------------------------------------------------------------- asa y palas
YH = 1.05
hp = [(233, 200), (233, 120), (233, 66), (275, 52), (420, 52), (575, 52), (617, 66), (617, 120), (617, 200)]
curve_tube("asa", [(X(a), YH, Z(b)) for a, b in hp], L(24), M_HAND)
for zx in (233, 617):
    rrect("asa_base%d" % zx, zx-34, 190, zx+34, 206, 6, YH+0.4, 0.8, M_HAND, L(3))
for side, (x0, x1) in (("i", (118, 408)), ("d", (472, 770))):
    rrect("soporte_"+side, x0, 178, x1, 203, 8, F+1.95, 1.75, M_PAD, L(5), 3)            # bandeja portapalas
    hx0, hx1 = (x1-82, x1) if side == "i" else (x0, x0+82)                            # cabeza de la pala (electrodo abajo)
    rrect("pala_cab_"+side, hx0, 118, hx1, 186, 14, F+1.8, 1.5, M_PAD, L(9), 4)
    gx0, gx1 = (x0+4, hx0+10) if side == "i" else (hx1-10, x1-4)                     # mango
    rrect("pala_mango_"+side, gx0, 126, gx1, 168, 20, F+1.55, 1.0, M_PAD2, L(14), 5)
    bx = gx0+30 if side == "i" else gx1-30                                             # botón de carga de la pala
    rrect("pala_bt_"+side, bx-14, 124, bx+14, 134, 4, F+1.2, 0.3, M_YEL if side == "i" else M_ORG, L(3))
# cables de las palas
curve_tube("cable_i", [(X(118), 0.9, Z(140)), (X(60), 0.9, Z(140)), (X(0), 0.8, Z(150)), (X(-40), 0.6, Z(260)), (X(-20), 0.5, Z(340)), (X(10), 0.6, Z(400))], L(7), M_CABLE)
curve_tube("cable_d", [(X(770), 0.9, Z(140)), (X(830), 0.9, Z(140)), (X(870), 0.8, Z(180)), (X(878), 0.6, Z(250))], L(7), M_CABLE)
# cable en espiral por el lado derecho
pts = []; N = 330
for i in range(N+1):
    t = i/N; zy = 255+t*535; cx = 846-8*t; a = t*2*math.pi*27
    pts.append((X(cx+30*math.sin(a)), 0.55+L(30)*math.cos(a), Z(zy)))
curve_tube("espiral", pts, L(7.5), M_COIL, res=4)
rrect("conector", 788, 398, 812, 476, 6, F+0.9, 0.7, M_DARK, L(3))

# ---------------------------------------------------------------- entorno: carro y pared
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 2.5, Z(912)))
top = bpy.context.object; top.scale = (24, 11, 1); top.data.materials.append(M_CART)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -3.0, Z(912)-0.09)); ed = bpy.context.object
ed.scale = (24, 0.18, 0.18); finish(ed, M_CART, 0.04, 3)
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 7.5, 4), rotation=(math.pi/2, 0, 0))
wall = bpy.context.object; wall.scale = (40, 30, 1); wall.data.materials.append(M_WALL)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 7.3, 2.2)); rail = bpy.context.object
rail.scale = (40, 0.2, 0.22); finish(rail, mat("riel", (120, 128, 136), 0.4, metal=0.5), 0.03)

# ---------------------------------------------------------------- luces y cámara
def area(loc, rot, energy, size, col=(1, 1, 1)):
    bpy.ops.object.light_add(type="AREA", location=loc); l = bpy.context.object
    l.data.energy = energy; l.data.size = size; l.data.color = col; l.rotation_euler = rot; return l
def aim(ob, target):
    d = Vector(target)-ob.location; ob.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
l1 = area((-6, -9, 9), (0, 0, 0), 2600, 6, (1.0, 0.98, 0.95)); aim(l1, (0, 0, 1.6))
l2 = area((8, -7, 3), (0, 0, 0), 900, 8, (0.92, 0.96, 1.0)); aim(l2, (0, 0, 1.5))
l3 = area((2, 5, 9), (0, 0, 0), 1400, 4, (0.9, 0.95, 1.0)); aim(l3, (0, 0.5, 3.0))
l4 = area((0, 6.5, 0.5), (0, 0, 0), 500, 10, (0.6, 0.75, 1.0)); aim(l4, (0, 7.5, 4))
w = bpy.data.worlds.new("w"); w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.03, 0.035, 0.045, 1)
w.node_tree.nodes["Background"].inputs["Strength"].default_value = 1.0; sc.world = w
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam
cam.data.lens = 73; cam.data.sensor_fit = "HORIZONTAL"; cam.data.sensor_width = 36
cam.location = (2.1, -8.6, 4.2); aim(cam, (0.34, 0.55, 1.62))
cam.data.dof.use_dof = True; cam.data.dof.focus_distance = (Vector((0.2, 0, 1.6))-cam.location).length; cam.data.dof.aperture_fstop = 4.0
bpy.context.view_layer.update()

def proj(zx, zy, y=F-0.06):
    p = world_to_camera_view(sc, cam, Vector((X(zx), y, Z(zy))))
    return [p.x*RX, (1-p.y)*RY]
def bbox_px(objs, pad=24):
    xs, ys = [], []
    deps = bpy.context.evaluated_depsgraph_get()
    for o in objs:
        oe = o.evaluated_get(deps)
        for c in oe.bound_box:
            p = world_to_camera_view(sc, cam, oe.matrix_world @ Vector(c)); xs.append(p.x*RX); ys.append((1-p.y)*RY)
    return [max(0, int(min(xs))-pad), max(0, int(min(ys))-pad), min(RX, int(max(xs))+pad), min(RY, int(max(ys))+pad)]

def render(path, box=None):
    r = sc.render
    if box:
        x0, y0, x1, y1 = box
        r.use_border = True; r.use_crop_to_border = True
        r.border_min_x, r.border_max_x = x0/RX, x1/RX; r.border_min_y, r.border_max_y = 1-y1/RY, 1-y0/RY
    else:
        r.use_border = False
    r.filepath = path; bpy.ops.render.render(write_still=True)

pts = dict(
    glass=[proj(128, 252, F-0.0355), proj(587, 252, F-0.0355), proj(587, 592, F-0.0355), proj(128, 592, F-0.0355)],
    knob=proj(KX, KY, F-0.2), b1=proj(721, 424, F-0.1), b1m=proj(700, 424, F-0.1), b2=proj(715, 496, F-0.1), b3=proj(716, 572, F-0.1),
    sk=[proj(zx, 652, F-0.065) for zx in (403, 468, 535)],
    body=[proj(25, 200, F), proj(790, 200, F), proj(790, 900, F), proj(25, 900, F)],
    handle_top=proj(420, 40, YH), res=[RX, RY])

if MODE == "check":
    nm = sys.argv[-1].split(",")
    render(OUT, bbox_px([bpy.data.objects[n] for n in nm], 20))
elif MODE == "base":
    piv.rotation_euler = (0, 0, 0)
    render(OUT)
    json.dump(pts, open(os.path.splitext(OUT)[0]+".json", "w"), indent=1)
    print("OK", OUT)
else:
    os.makedirs(OUT, exist_ok=True); boxes = {}
    kb = bbox_px(KNOB+[bpy.data.objects["aro_mando"]], 30)
    for a in [-48+4.8*i for i in range(11)]:
        piv.rotation_euler = (0, math.radians(a), 0); bpy.context.view_layer.update()
        n = "knob_%+04d" % round(a); render(f"{OUT}/{n}.png", kb); boxes[n] = kb
    piv.rotation_euler = (0, 0, 0)
    def pressed(o, dy=0.03):
        o.location.y += dy; bpy.context.view_layer.update()
    for n, objs, extra in (("b1", [B1], None), ("b2", [B2], None), ("b3", [B3, BOLT], None), ("sk1", [SOFTK[0]]+SKCH[403], None)):
        bx = bbox_px(objs, 34)
        for o in objs: pressed(o)
        render(f"{OUT}/{n}_on.png", bx); boxes[n+"_on"] = bx
        for o in objs: pressed(o, -0.03)
    B3.data.materials[0] = M_ORG_LIT; bx = bbox_px([B3, BOLT], 60)
    render(f"{OUT}/b3_lit.png", bx); boxes["b3_lit"] = bx
    for o in (B3, BOLT): pressed(o)
    render(f"{OUT}/b3_lit_on.png", bx); boxes["b3_lit_on"] = bx
    json.dump(boxes, open(f"{OUT}/boxes.json", "w"), indent=1)
    print("OK sprites")
