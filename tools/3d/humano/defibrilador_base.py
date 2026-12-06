"""Cuerpo del desfibrilador/monitor (genérico, sin logotipo) para el vídeo de la Técnica 05. Vista frontal ortográfica, 1080×1920,
mismas coordenadas en píxeles que montaje_cardioversion.py (DY desplaza todo hacia abajo). Distribución según el manual de la familia
BeneHeart: pantalla a la izquierda con teclas programables bajo ella, panel derecho con mando de modo y botones 1-2-3.
El contenido de la pantalla, rótulos y el puntero del mando se dibujan después en PIL.
Uso: python3 defibrilador_base.py -- SALIDA.png [MUESTRAS]"""
import bpy, bmesh, math, sys
from mathutils import Vector

argv = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
OUT = argv[0] if argv else "/tmp/defi_base.png"; SAMP = int(argv[1]) if len(argv) > 1 else 96
DY = 58
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = SAMP; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; sc.render.resolution_percentage = 100
sc.render.film_transparent = True; sc.view_settings.view_transform = "Standard"
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGBA"; sc.render.filepath = OUT

def X(px): return (px-540)/100.0
def Z(py): return (960-(py+DY))/100.0

def mat(name, col, rough=0.5, metal=0.0, emit=None, spec=0.5, coat=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*[c/255.0 for c in col], 1)
    b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    for k in ("Specular IOR Level", "Specular"):
        if k in b.inputs: b.inputs[k].default_value = spec
    for k in ("Coat Weight", "Clearcoat"):
        if k in b.inputs: b.inputs[k].default_value = coat
    if emit:
        b.inputs["Emission Color"].default_value = (*[c/255.0 for c in emit[0]], 1); b.inputs["Emission Strength"].default_value = emit[1]
    return m

def finish(ob, m, bevel=0.03, seg=3, smooth=True):
    ob.data.materials.append(m)
    if bevel:
        bv = ob.modifiers.new("b", "BEVEL"); bv.width = bevel; bv.segments = seg; bv.limit_method = "NONE"
    if smooth:
        for p in ob.data.polygons: p.use_smooth = True
    return ob

def rrect(name, x0, y0, x1, y1, r, y_back, depth, m, bevel=0.03, seg=3):
    """rectángulo redondeado (píxeles) extruido hacia la cámara: cara frontal en y = y_back - depth"""
    me = bpy.data.meshes.new(name); ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob)
    bm = bmesh.new(); pts = []
    n = 10
    for cx, cy, a0 in ((x1-r, y0+r, -90), (x1-r, y1-r, 0), (x0+r, y1-r, 90), (x0+r, y0+r, 180)):
        for i in range(n+1):
            a = math.radians(a0+90*i/n); pts.append((cx+r*math.cos(a), cy+r*math.sin(a)))
    vs = [bm.verts.new((X(px), y_back, Z(py))) for px, py in pts]
    f = bm.faces.new(vs); bm.normal_update()
    res = bmesh.ops.extrude_face_region(bm, geom=[f]); mv = [e for e in res["geom"] if isinstance(e, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, vec=(0, -depth, 0), verts=mv)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.to_mesh(me); bm.free()
    return finish(ob, m, bevel, seg)

def disc(name, cx, cy, rpx, y_back, depth, m, dome=0.0, bevel=0.02, seg=3):
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=rpx/100.0, depth=depth, location=(X(cx), y_back-depth/2, Z(cy)), rotation=(math.pi/2, 0, 0))
    ob = bpy.context.object; ob.name = name; return finish(ob, m, bevel, seg)

def dot(name, cx, cy, rpx, y, m):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=rpx/100.0, location=(X(cx), y, Z(cy)), segments=24, ring_count=12)
    ob = bpy.context.object; ob.name = name; ob.scale = (1, 0.35, 1); ob.data.materials.append(m)
    for p in ob.data.polygons: p.use_smooth = True
    return ob

M_RUB = mat("goma", (176, 181, 187), 0.7, spec=0.3)
M_PLA = mat("plastico", (226, 229, 232), 0.38, spec=0.5, coat=0.2)
M_PAN = mat("panel", (240, 241, 243), 0.35, spec=0.55, coat=0.25)
M_BEZ = mat("bisel", (28, 31, 36), 0.25, spec=0.7, coat=0.6)
M_GLS = mat("pantalla", (3, 5, 7), 0.35, spec=0.3, coat=0.2)
M_KNB = mat("mando", (236, 238, 241), 0.3, spec=0.6, coat=0.3)
M_KTP = mat("mando_tapa", (250, 250, 252), 0.25, spec=0.7, coat=0.4)
M_SFT = mat("teclas", (86, 140, 205), 0.4, spec=0.45, coat=0.2)
M_B1 = mat("b1", (80, 140, 210), 0.3, spec=0.6, coat=0.3)
M_B2 = mat("b2", (245, 196, 0), 0.3, spec=0.6, coat=0.3)
M_B3 = mat("b3", (240, 110, 20), 0.3, spec=0.6, coat=0.3)
M_RNG = mat("anillo", (96, 102, 110), 0.5)
M_SMB = mat("pequenos", (150, 190, 230), 0.4)
M_ASA = mat("asa", (84, 89, 96), 0.45, spec=0.4, coat=0.1)
M_LED = mat("led", (60, 255, 120), 0.3, emit=((60, 255, 120), 6.0))
M_LAM = mat("lampara", (70, 8, 8), 0.2, emit=((255, 40, 30), 0.35))
M_GRL = mat("rejilla", (110, 116, 124), 0.8)

YB = 0.0
rrect("goma", 34, 440, 1046, 1292, 44, YB+0.2, 0.4, M_RUB, 0.05, 4)                 # carcasa con parachoques de goma
rrect("cuerpo", 44, 450, 1036, 1282, 36, YB-0.2, 0.46, M_PLA, 0.035, 3)         # plástico frontal
rrect("bisel_o", 48, 460, 770, 1004, 22, YB-0.66, 0.1, M_PAN, 0.02, 3)          # marco de la pantalla
rrect("bisel", 54, 466, 764, 998, 16, YB-0.72, 0.06, M_BEZ, 0.015, 3)          # hueco negro
rrect("cristal", 62, 474, 756, 982, 8, YB-0.80, 0.02, M_GLS, 0.008, 2)         # cristal de la pantalla
rrect("panel", 782, 470, 1030, 1262, 22, YB-0.66, 0.1, M_PAN, 0.02, 3)          # panel de mandos
# mando de modo
disc("anillo_m", 884, 596, 80, YB-0.76, 0.05, M_RNG, bevel=0.01)
disc("mando", 884, 596, 66, YB-0.80, 0.30, M_KNB, bevel=0.03, seg=4)
disc("mando_t", 884, 596, 50, YB-1.12, 0.03, M_KTP, bevel=0.01)
# estrías del mando
for i in range(36):
    a = 2*math.pi*i/36; rr = 63
    bpy.ops.mesh.primitive_cube_add(size=1, location=(X(884+rr*math.cos(a)), YB-0.95, Z(596+rr*math.sin(a))))
    o = bpy.context.object; o.scale = (0.025, 0.28, 0.12); o.rotation_euler = (0, -a, 0); o.data.materials.append(M_KNB)
# botones pequeños (derivación, ganancia, menú)
for cx in (828, 884, 940):
    disc("pq%d" % cx, cx, 742, 22, YB-0.76, 0.05, M_SMB, bevel=0.015)
# botones 1, 2, 3
for (cx, cy), m in (((906, 826), M_B1), ((906, 978), M_B2), ((906, 1130), M_B3)):
    disc("an%d" % cy, cx, cy, 62, YB-0.76, 0.04, M_RNG, bevel=0.01)
    disc("b%d" % cy, cx, cy, 52, YB-0.79, 0.16, m, bevel=0.04, seg=4)
# teclas programables bajo la pantalla
for x0 in (66, 240, 414, 588):
    rrect("sf%d" % x0, x0, 1016, x0+166, 1074, 14, YB-0.74, 0.07, M_SFT, 0.02, 3)
# asa superior y portapalas
rrect("pp_i", 96, 424, 330, 462, 10, YB+0.05, 0.4, M_ASA, 0.03, 3)
rrect("pp_d", 750, 424, 984, 462, 10, YB+0.05, 0.4, M_ASA, 0.03, 3)
rrect("asa_s", 250, 380, 830, 410, 20, YB+0.0, 0.5, M_ASA, 0.05, 4)
rrect("asa_i", 250, 380, 322, 458, 20, YB+0.0, 0.5, M_ASA, 0.05, 4)
rrect("asa_d", 758, 380, 830, 458, 20, YB+0.0, 0.5, M_ASA, 0.05, 4)
# lámpara de alarma, indicadores y altavoz
rrect("lampara", 330, 456, 490, 466, 5, YB-0.64, 0.05, M_LAM, 0.01, 2)
for cx in (808, 832, 856):
    dot("led%d" % cx, cx, 488, 5, YB-0.79, M_LED)
for i in range(14):
    dot("alt%d" % i, 360+i*14, 1244, 3.4, YB-0.68, M_GRL)
# impresora, botones de navegación y mando inferior
M_PRC = mat("impresora", (206, 210, 215), 0.4, spec=0.5, coat=0.2)
M_RAN = mat("ranura", (40, 44, 50), 0.5)
M_NAV = mat("nav", (96, 104, 114), 0.35, spec=0.6, coat=0.3)
rrect("imp", 62, 1094, 330, 1256, 14, YB-0.66, 0.08, M_PRC, 0.02, 3)
rrect("imp_r", 84, 1116, 308, 1136, 6, YB-0.76, 0.03, M_RAN, 0.01, 2)
rrect("imp_t", 100, 1150, 292, 1240, 8, YB-0.72, 0.03, M_PLA, 0.01, 2)
for cx in (380, 450, 520):
    for cy in (1124, 1188):
        disc("nv%d_%d" % (cx, cy), cx, cy, 24, YB-0.76, 0.05, M_SMB, bevel=0.015)
disc("nav_a", 650, 1170, 62, YB-0.72, 0.04, M_RNG, bevel=0.01)
disc("nav_m", 650, 1170, 50, YB-0.76, 0.2, M_NAV, bevel=0.03, seg=4)

# fondo con sombra proyectada
bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 0.6, 0), rotation=(math.pi/2, 0, 0))
pl = bpy.context.object; pl.is_shadow_catcher = True
bpy.ops.object.light_add(type="AREA", location=(-4.5, -7, 6.5)); l1 = bpy.context.object
l1.data.energy = 700; l1.data.size = 7; l1.rotation_euler = (math.radians(50), 0, math.radians(-30))
bpy.ops.object.light_add(type="AREA", location=(5, -6, -1)); l2 = bpy.context.object
l2.data.energy = 260; l2.data.size = 9; l2.rotation_euler = (math.radians(95), 0, math.radians(35))
bpy.ops.object.light_add(type="AREA", location=(0, -5, 9)); l3 = bpy.context.object
l3.data.energy = 300; l3.data.size = 10; l3.rotation_euler = (math.radians(20), 0, 0)
w = bpy.data.worlds.new("w"); w.use_nodes = True; w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.05, 0.055, 0.06, 1)
w.node_tree.nodes["Background"].inputs["Strength"].default_value = 1.2; sc.world = w
bpy.ops.object.camera_add(location=(0, -14, 0), rotation=(math.pi/2, 0, 0)); cam = bpy.context.object
cam.data.type = "ORTHO"; cam.data.ortho_scale = 10.8; cam.data.sensor_fit = "HORIZONTAL"; sc.camera = cam
bpy.ops.render.render(write_still=True)
print("OK", OUT)
