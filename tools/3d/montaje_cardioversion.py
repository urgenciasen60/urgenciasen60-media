"""Montaje del vídeo de la Técnica 05 · Cardioversión sincronizada (v1, 6/12/2026). 60 s, sin voz: subtítulos y música del canal.
Desfibrilador genérico (sin logotipo) con los textos del BeneHeart D6 en español; ECG sintético sobre rejilla; paciente en 3D.
Uso: python3 montaje_cardioversion.py [salida.mp4]   |   --foto t1,t2,... (fotogramas de revisión en /tmp/ref)"""
import os, sys, math, subprocess, textwrap
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
E = os.environ.get("CVOUT", "/home/claude/v3d/cv"); WD = "/home/claude/v3d/mont_cv"; os.makedirs(WD, exist_ok=True)
W, H, FPS, END = 1080, 1920, 30, 60.0
Y = (255, 214, 10); K = (17, 17, 17); R = (215, 20, 26); WH = (255, 255, 255); BG = (9, 13, 17)
GRN = (74, 232, 120); GREY = (150, 158, 166)
_f = {}
def AN(s): return _f.setdefault(("a", s), ImageFont.truetype(f"{REPO}/tools/fonts/anton-latin-400-normal.woff2", s))
def IN(s, w="Bold"): return _f.setdefault((w, s), ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{w}.otf", s))
ease = lambda x: 0 if x <= 0 else 1 if x >= 1 else x*x*(3-2*x)

# ---------------------------------------------------------------- ECG
T_SVT = 60/172; T_SIN = 60/76
SHOCK = math.ceil(51.9/T_SVT)*T_SVT + 0.012          # descarga sobre una onda R
SIN0 = SHOCK + 0.95                                   # primer latido sinusal
def g(x, mu, s): return np.exp(-0.5*((x-mu)/s)**2)
def ecg(t):
    """amplitud en mV en el instante t (vector). Antes de la descarga: taquicardia regular de QRS estrecho (R en múltiplos de T_SVT)."""
    out = np.zeros_like(t)
    pre = t < SHOCK
    ph = ((t[pre]+T_SVT/2) % T_SVT) - T_SVT/2          # 0 = onda R
    v = (-0.12*g(ph, -0.022, 0.007) + 1.30*g(ph, 0, 0.0105) - 0.30*g(ph, 0.026, 0.010)
         - 0.07*g(ph, 0.085, 0.020) + 0.30*g(ph, 0.165, 0.030) + 0.30*g(ph+T_SVT, 0.165, 0.030))
    out[pre] = v + 0.012*np.sin(t[pre]*41) + 0.008*np.sin(t[pre]*113)
    d = t - SHOCK
    art = (d >= 0) & (d < 0.95)
    x = d[art]
    out[art] = np.where(x < 0.02, 2.3, 0) + np.where((x >= 0.02) & (x < 0.05), -1.6, 0) + np.where(x >= 0.05, -0.9*np.exp(-(x-0.05)*7), 0)
    post = t >= SIN0
    ph = ((t[post]-SIN0-0.2) % T_SIN) - 0.2            # R en 0; P antes
    v = (0.14*g(ph, -0.155, 0.022) - 0.10*g(ph, -0.022, 0.007) + 1.20*g(ph, 0, 0.0105) - 0.27*g(ph, 0.026, 0.010)
         + 0.30*g(ph, 0.26, 0.045))
    out[post] = v + 0.010*np.sin(t[post]*37) + 0.007*np.sin(t[post]*101)
    return out
def r_times(a, b):
    ts = [k*T_SVT for k in range(int(a/T_SVT)-1, int(b/T_SVT)+2) if k*T_SVT < SHOCK]
    ts += [SIN0+k*T_SIN for k in range(0, 40)]
    return [x for x in ts if a <= x <= b]

def traza(d, box, t, sync, win=3.6, gain=150, base=0.66, col=GRN):
    """barrido de monitor: rejilla, trazo y marcas de sincronía"""
    x0, y0, x1, y1 = box; w = x1-x0; pxs = w/win
    d.rectangle(box, fill=(2, 8, 6))
    step = pxs*0.04                                    # cuadro pequeño = 0,04 s
    for i in range(int(w/step)+1):
        x = x0+i*step; d.line([(x, y0), (x, y1)], fill=(14, 52, 32) if i % 5 == 0 else (7, 26, 18), width=2 if i % 5 == 0 else 1)
    j = 0; y = y0
    while y <= y1:
        d.line([(x0, y), (x1, y)], fill=(14, 52, 32) if j % 5 == 0 else (7, 26, 18), width=2 if j % 5 == 0 else 1); j += 1; y = y0+j*step
    cur = (t % win)*pxs; gap = 34
    xs = np.arange(0, w, 1.0)
    age = (cur-xs) % w                                  # píxeles desde que se dibujó
    tt = t - age/pxs
    vals = ecg(tt)
    yb = y0+(y1-y0)*base
    ys = np.clip(yb - vals*gain, y0+4, y1-4)
    seg = []
    for i in range(len(xs)):
        if age[i] > w-gap:
            if len(seg) > 1: d.line(seg, fill=col, width=4, joint="curve")
            seg = []; continue
        if seg and i > 0 and abs(age[i]-age[i-1]) > 5:
            if len(seg) > 1: d.line(seg, fill=col, width=4, joint="curve")
            seg = []
        seg.append((x0+xs[i], ys[i]))
    if len(seg) > 1: d.line(seg, fill=col, width=4, joint="curve")
    if sync is not None:
        for rt in r_times(max(sync, t-win+gap/pxs), t):
            if rt >= SHOCK: continue
            x = x0+(rt % win)*pxs
            if x0+10 < x < x1-10:
                top = yb-1.30*gain-34
                d.polygon([(x-12, top), (x+12, top), (x, top+22)], fill=WH)

# ---------------------------------------------------------------- aparato genérico
SCR = (66, 478, 752, 978); DY = 58
def knob(d, cx, cy, ang):
    labs = [("Apagado", -150), ("Monitor", -92), ("Desfib.\nmanual", -30), ("DEA", 40), ("Marcap.", 140)]
    a = math.radians(ang-90)
    d.line([(cx, cy), (cx+44*math.cos(a), cy+44*math.sin(a))], fill=(200, 30, 30), width=12)
    d.ellipse([cx-9, cy-9, cx+9, cy+9], fill=K)
    pos = {"Apagado": (cx-122, cy-30), "Monitor": (cx-92, cy-112), "Desfib.\nmanual": (cx+36, cy-134), "DEA": (cx+82, cy+8), "Marcap.": (cx+30, cy+82)}
    for name, an in labs:
        sel = name.startswith("Desfib") and abs(ang-35) < 8
        for k, ln in enumerate(name.split("\n")):
            x, y = pos[name]; f = IN(21, "Black" if sel else "Bold")
            d.text((x, y+k*23), ln, font=f, fill=(200, 30, 30) if sel else K, stroke_width=3, stroke_fill=(245, 246, 248))
def boton(d, cx, cy, num, label, col, press=0.0, lit=False):
    r = 52
    if lit: d.ellipse([cx-r-9, cy-r-9, cx+r+9, cy+r+9], outline=(255, 170, 60), width=5)
    if press > 0: d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=(0, 0, 0, int(110*press)))
    f = AN(58); wt = d.textlength(num, font=f); d.text((cx-wt/2, cy-42), num, font=f, fill=K if num == "2" else WH, stroke_width=3, stroke_fill=(245, 246, 248) if num == "2" else (20, 22, 26))
    f = IN(22, "Black"); wt = d.textlength(label, font=f); d.text((cx-wt/2, cy+r+11), label, font=f, fill=K, stroke_width=3, stroke_fill=(245, 246, 248))
def anillo(d, cx, cy, t, r=74, grow=34):
    """señal de pulsación"""
    p = (t*1.6) % 1
    for k in (0, 0.5):
        q = (p+k) % 1; rr = r+grow*q
        d.ellipse([cx-rr, cy-rr, cx+rr, cy+rr], outline=(255, 214, 10, int(255*(1-q))), width=8)
BK = {"1": (906, 826), "2": (906, 978), "3": (906, 1130)}
SOFT = [(66, 1016, 232, 1074), (240, 1016, 406, 1074), (414, 1016, 580, 1074), (588, 1016, 752, 1074)]

_body = None
def body():
    global _body
    if _body is None: _body = Image.open(f"{E}/defi_base.png").convert("RGBA")
    return _body
_glare = None
def glare():
    global _glare
    if _glare is None:
        a = np.zeros((H, W), np.float32); yy, xx = np.mgrid[0:H, 0:W]
        u = (xx - SCR[0] + 0.55*(yy - SCR[1] - DY)) / 700.0
        a = np.clip(1 - np.abs(u - 0.35)/0.28, 0, 1)*34
        m = np.zeros((H, W), np.float32); m[SCR[1]+DY:SCR[3]+DY, SCR[0]:SCR[2]] = 1
        _glare = Image.fromarray(np.dstack([np.full((H, W), 255), np.full((H, W), 255), np.full((H, W), 255), (a*m).astype(np.uint8)]).astype(np.uint8), "RGBA")
    return _glare
def aparato(t, st):
    im = _aparato(t, st); out = body().copy(); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); lay.paste(im, (0, DY))
    out.alpha_composite(lay); out.alpha_composite(glare()); return out
def _aparato(t, st):
    """st: dict(ang, sync, syncq, energy, charge, soft_press, press1, press2, press3, hr, soft_label, msg)"""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = SCR
    d.rectangle([x0, y0, x1, y0+150], fill=(10, 14, 18))
    d.text((x0+16, y0+12), "Desfib. manual" if st.get("ang", 35) > 20 else "Monitor", font=IN(30, "Black"), fill=WH)
    d.text((x0+16, y0+62), "II   ×1", font=IN(26, "Bold"), fill=GRN)
    d.text((x0+500, y0+8), "FC", font=IN(24, "Bold"), fill=GRN)
    d.text((x0+545, y0+2), st.get("hr", "172"), font=AN(96), fill=GRN)
    if st.get("sync"):
        blink = st.get("syncq") and int(t*3) % 2 == 0
        label = "Sincr ?" if st.get("syncq") else "Sincr"
        d.rounded_rectangle([x0+300, y0+10, x0+300+d.textlength(label, font=IN(36, "Black"))+30, y0+64], 8, fill=(120, 120, 120) if blink else Y)
        d.text((x0+315, y0+16), label, font=IN(36, "Black"), fill=K)
    if st.get("energy"):
        d.text((x0+16, y0+104), "Energía:", font=IN(28, "Bold"), fill=GREY)
        d.text((x0+152, y0+96), f"{st['energy']} J", font=IN(38, "Black"), fill=Y)
    traza(d, (x0, y0+150, x1, y1-84), t, st.get("sync_from") if st.get("sync") else None, gain=96, base=0.74)
    # barra de estado
    d.rectangle([x0, y1-80, x1, y1], fill=(10, 14, 18))
    ch = st.get("charge")
    if st.get("msg"):
        f = IN(32, "Black"); wt = d.textlength(st["msg"], font=f); d.text(((x0+x1)/2-wt/2, y1-60), st["msg"], font=f, fill=(255, 170, 60))
    elif ch is not None:
        d.rounded_rectangle([x0+20, y1-58, x0+450, y1-24], 8, outline=GREY, width=3)
        d.rounded_rectangle([x0+24, y1-54, x0+24+422*max(0.03, ch), y1-28], 6, fill=(255, 150, 40))
        d.text((x0+470, y1-60), "Cargando…" if ch < 1 else "Listo", font=IN(32, "Black"), fill=WH)
    # teclas programables
    for k, b in enumerate(SOFT):
        lab = st.get("soft_label", "Activar sinc.") if k == 0 else ""
        press = st.get("soft_press", 0) if k == 0 else 0
        if press > 0.5: d.rounded_rectangle(b, 14, fill=(255, 214, 10))
        if lab:
            f = IN(24, "Black"); wt = d.textlength(lab, font=f); d.text(((b[0]+b[2])/2-wt/2, b[1]+16), lab, font=f, fill=K)
    knob(d, 884, 596, st.get("ang", 35))
    boton(d, *BK["1"], "1", "Selec. energ.", (70, 78, 90), st.get("press1", 0))
    boton(d, *BK["2"], "2", "Carga", (190, 140, 0), st.get("press2", 0))
    boton(d, *BK["3"], "3", "Descarga", (200, 60, 20), st.get("press3", 0), lit=bool(ch is not None and ch >= 1))
    f = IN(22, "Medium"); t_ = "Equipo representado de forma genérica"
    d.text((W/2-d.textlength(t_, font=f)/2, 1308), t_, font=f, fill=(150, 156, 164))
    return im

# ---------------------------------------------------------------- rótulos comunes
def base(d):
    tag = "TÉCNICA 05 · CARDIOVERSIÓN"; tw = d.textlength(tag, font=IN(30, "Black"))
    d.rounded_rectangle([60, 236, 100+tw, 294], 8, fill=Y); d.text((80, 247), tag, font=IN(30, "Black"), fill=K)
    h = "@urgenciasen60"; d.rounded_rectangle([60, H-300, 96+d.textlength(h, font=IN(34)), H-244], 8, fill=K); d.text((78, H-292), h, font=IN(34), fill=Y)
def sub(d, text):
    lines = textwrap.wrap(text, 31); y = H-340-len(lines)*70
    for l in lines:
        w = d.textlength(l, font=IN(52, "Black")); d.rectangle([44, y-8, 76+w, y+62], fill=(17, 17, 17, 232)); d.text((60, y), l, font=IN(52, "Black"), fill=WH); y += 70
def key(d, text, col=Y, size=112, y=318): d.text((60, y), text, font=AN(size), fill=col, stroke_width=6, stroke_fill=K)
def pill(d, text, x=60, y=478, col=Y, fg=K, size=40):
    f = IN(size, "Black"); w = d.textlength(text, font=f)
    d.rounded_rectangle([x, y, x+w+44, y+size+28], 10, fill=col); d.text((x+22, y+11), text, font=f, fill=fg)
def label(d, p, q, text, col=Y, size=40):
    f = IN(size, "Black"); w = d.textlength(text, font=f)
    d.line([p, (q[0]+w/2, q[1]+size/2)], fill=col, width=5); d.ellipse([p[0]-10, p[1]-10, p[0]+10, p[1]+10], fill=col, outline=K, width=3)
    d.rounded_rectangle([q[0]-16, q[1]-10, q[0]+w+16, q[1]+size+16], 8, fill=K); d.text(q, text, font=f, fill=col)

_img = {}
def still(name):
    if name not in _img:
        p = f"{E}/{name}.jpg"
        _img[name] = Image.open(p).convert("RGB").resize((W, H), Image.LANCZOS)
    return _img[name]
def zoom(name, k, cx=0.5, cy=0.45):
    im = still(name); w, h = W/k, H/k; x = (W-w)*cx; y = (H-h)*cy
    return im.resize((W, H), Image.BICUBIC, box=(x, y, x+w, y+h)).convert("RGBA")
def zmap(pt, k, cx=0.5, cy=0.45):
    w, h = W/k, H/k; x = (W-w)*cx; y = (H-h)*cy; return ((pt[0]-x)*k, (pt[1]-y)*k)
def fondo(): return Image.new("RGBA", (W, H), (*BG, 255))

# puntos de rótulo sobre los planos 3D (coordenadas del fotograma 1080×1920)
PT = dict(esternal=(370, 880), apical=(735, 1100))
if os.path.exists(f"{E}/puntos.txt"):
    for ln in open(f"{E}/puntos.txt"):
        n, x, y = ln.split(); PT[n] = (float(x), float(y))

def panel_trazo(t):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([40, 1125, 1040, 1405], 24, fill=(6, 10, 12, 242), outline=(60, 70, 80), width=3)
    d.text((70, 1140), "Derivación II · QRS alto y claro", font=IN(34, "Black"), fill=GRN)
    traza(d, (60, 1190, 1020, 1390), t, None, win=4.6, gain=108, base=0.74)
    return im

def subir(im, dy=185):
    # sube el plano para que el electrodo inferior quede por encima del panel
    out = Image.new("RGBA", (W, H), (*BG, 255)); out.paste(im, (0, -dy))
    cola = im.crop((0, H-2, W, H)).resize((W, dy)); out.paste(cola, (0, H-dy))
    return out

def marco(d, t):
    b = SOFT[0]; g = 8+4*abs(math.sin(t*5))
    d.rounded_rectangle([b[0]-g, b[1]+DY-g, b[2]+g, b[3]+DY+g], 18, outline=Y, width=6)

_grad = None
def velo():
    global _grad
    if _grad is None:
        a = Image.new("L", (1, H), 0)
        for y in range(480): a.putpixel((0, y), int(215*min(1, (480-y)/260)))
        _grad = Image.new("RGBA", (W, H), (*BG, 0)); _grad.putalpha(a.resize((W, H)))
    return _grad

def preparar(d, n):
    items = [("Anestesia o sedación", "si está consciente"), ("Vía venosa", "permeable"), ("Aspirador", "encendido y a mano"), ("Vía aérea", "bolsa-mascarilla y oxígeno")]
    for k, (a, b) in enumerate(items[:n]):
        y = 700+k*168
        d.rounded_rectangle([50, y, 800, y+150], 18, fill=(17, 17, 17, 236))
        d.ellipse([76, y+40, 146, y+110], fill=Y); d.line([(92, y+76), (108, y+93), (133, y+60)], fill=K, width=10, joint="curve")
        d.text((172, y+20), a, font=IN(48, "Black"), fill=WH); d.text((172, y+88), b, font=IN(36, "Bold"), fill=(190, 196, 204))

def energias(d, n, hi=1):
    d.rounded_rectangle([40, 770, 764, 1300], 22, fill=(12, 12, 14, 248), outline=Y, width=4)
    d.text((70, 786), "ENERGÍA INICIAL · ERC 2025", font=AN(46), fill=Y)
    items = [("FA", "máxima (D6: 360 J)"), ("Flutter y TPSV", "70–120 J"), ("TV con pulso", "120–150 J")]
    for k, (a, b) in enumerate(items[:n]):
        y = 870+k*130
        if k == hi and n == 3: d.rounded_rectangle([56, y-6, 748, y+112], 14, fill=(86, 70, 0, 255))
        d.text((74, y), a, font=IN(36, "Bold"), fill=(205, 210, 216)); d.text((74, y+48), b, font=IN(52, "Black"), fill=WH)
    if n == 3:
        d.text((74, 1254), "Si falla, sube la energía.", font=IN(30, "Bold"), fill=(205, 210, 216))

SUBS = [(0.15, 4.0, "¿Has activado la sincronía?"),
        (4.0, 7.5, "Monitoriza con los cables del desfibrilador."),
        (7.5, 11.0, "Elige la derivación con el QRS más claro."),
        (11.0, 18.0, "Sedación y vía aérea preparadas antes del choque."),
        (18.0, 21.6, "Un parche bajo la clavícula derecha."),
        (21.6, 27.0, "El otro en la axila izquierda, en la línea axilar media."),
        (27.0, 30.2, "Mando en «Desfib. manual»."),
        (30.2, 32.6, "Pulsa «Activar sinc.»."),
        (32.6, 37.0, "Marca sobre cada onda R. Si falla, cambia de derivación."),
        (37.0, 41.4, "Selecciona la energía según el ritmo."),
        (41.4, 44.0, "Pulsa «Carga» y avisa."),
        (44.0, 46.6, "Oxígeno a 1 m o más del tórax."),
        (46.6, 49.0, "Nadie toca al paciente ni la camilla."),
        (49.0, SHOCK, "Mantén pulsado «Descarga»: el choque sale en una onda R."),
        (SHOCK, 54.0, "Suelta tras la descarga y mira el ritmo."),
        (54.0, 57.2, "Reevalúa. Antes de repetir: ¿sigue «Sincr»?")]

def frame(t):
    if t < 4.0:                                                   # gancho
        im = fondo()
        st = dict(ang=35, sync=False, energy=100, hr="172")
        im.alpha_composite(aparato(t, st)); d = ImageDraw.Draw(im)
        key(d, "¿SINCRONIZADO?")
        if t > 1.6:
            marco(d, t)
    elif t < 11.0:                                                # monitorización
        k = 1.0+0.05*(t-4)/7
        im = subir(zoom("ecg", k)); im.alpha_composite(velo()); im.alpha_composite(panel_trazo(t)); d = ImageDraw.Draw(im)
        key(d, "1 · MONITORIZA")
    elif t < 18.0:                                                # preparar
        im = zoom("via", 1.0+0.07*(t-11)/7, 0.5, 0.35); im.alpha_composite(velo()); d = ImageDraw.Draw(im, "RGBA")
        key(d, "2 · PREPARA")
        n = min(4, int((t-11.3)/0.9)+1) if t > 11.3 else 0
        preparar(d, n)
    elif t < 27.0:                                                # parches
        if t < 19.4: name, a, b = "p0", 18.0, 21.6
        elif t < 21.6: name, a, b = "p1", 18.0, 21.6
        elif t < 22.8: name, a, b = "p1izq", 21.6, 27.0
        else: name, a, b = "p2izq", 21.6, 27.0
        k = 1.0+0.06*(t-a)/(b-a)
        im = zoom(name, k)
        if name == "p1" and t < 19.75: im = Image.blend(zoom("p0", k), im, ease((t-19.4)/0.35))
        if name == "p2izq" and t < 23.15: im = Image.blend(zoom("p1izq", k), im, ease((t-22.8)/0.35))
        d = ImageDraw.Draw(im)
        key(d, "3 · PARCHES")
        pill(d, "Anterolateral")
        if name == "p1" and t > 19.8:
            label(d, zmap(PT["esternal"], k), (560, 640), "Bajo la clavícula derecha")
        if name == "p2izq" and t > 23.2:
            label(d, zmap(PT["apical"], k), (500, 1270), "Línea axilar media")
        if t > 24.8: pill(d, "Con DAI: parche a más de 8 cm", y=566, col=K, fg=Y, size=36)
    elif t < 44.0:                                                # sincronizar, energía y carga
        im = fondo()
        st = dict(hr="172")
        st["ang"] = -92+127*ease((t-27.6)/0.9) if t < 30 else 35
        st["ang"] = max(-92, min(35, st["ang"]))
        st["soft_press"] = 1 if 30.9 <= t < 31.5 else 0
        if t >= 31.3: st.update(sync=True, sync_from=31.3, soft_label="")
        if t >= 37.0: st["energy"] = 150 if t < 38.2 else 100
        st["press1"] = 1 if 38.0 <= t < 38.4 else 0
        st["press2"] = 1 if 41.7 <= t < 42.1 else 0
        if t >= 42.0: st["charge"] = min(1.0, (t-42.0)/1.5)
        im.alpha_composite(aparato(t, st)); d = ImageDraw.Draw(im, "RGBA")
        if t < 37.0:
            key(d, "4 · SINCRONIZA")
            if 28.6 < t < 30.2: anillo(d, 884, 596+DY, t, 80)
            if 30.2 <= t < 31.6: marco(d, t)
            if t > 33.0: label(d, (330, 690+DY), (110, 880), "Marca en cada R", col=Y)
        else:
            key(d, "5 · CARGA")
            if 37.4 < t < 41.2:
                n = min(3, int((t-37.4)/0.55)+1); energias(d, n)
                anillo(d, BK["1"][0], BK["1"][1]+DY, t, 56, 0)
            if 41.4 < t < 42.1: anillo(d, BK["2"][0], BK["2"][1]+DY, t, 56, 0)
            if t >= 37.0 and t < 41.4: pass
    elif t < 49.0:                                                # seguridad
        k = 1.0+0.05*(t-44)/5
        im = zoom("o2si", k)
        if t >= 45.6: im = Image.blend(im, zoom("o2no", k), ease((t-45.6)/0.5))
        d = ImageDraw.Draw(im)
        key(d, "6 · SEGURIDAD", col=R if t >= 46.6 else Y)
        if t < 46.6: pill(d, "Oxígeno a 1 m o más")
        else:
            s = 1.0+0.10*(1-ease((t-46.6)/0.35)); f = AN(int(176*s)); tx = "¡FUERA TODOS!"; w = d.textlength(tx, font=f)
            d.rounded_rectangle([W/2-w/2-34, 1180, W/2+w/2+34, 1180+int(235*s)], 20, fill=R)
            d.text((W/2-w/2, 1180), tx, font=f, fill=WH)
    elif t < 57.2:                                                # descarga y reevaluación
        im = fondo()
        st = dict(ang=35, sync=True, sync_from=31.3, energy=100, hr="172", soft_label="")
        if t < SHOCK:
            st.update(charge=1.0, press3=1 if t > 49.8 else 0, msg="Manteniendo «Descarga»…" if t > 49.8 else None)
        elif t < SHOCK+1.4:
            st.update(hr="– –", msg="Descarga administrada")
        else:
            st.update(hr="76")
        if t >= 54.0: st["syncq"] = True
        dev = aparato(t, st)
        im.alpha_composite(dev); d = ImageDraw.Draw(im, "RGBA")
        key(d, "7 · DESCARGA" if t < 54.0 else "8 · REEVALÚA")
        if 49.8 < t < SHOCK:
            anillo(d, BK["3"][0], BK["3"][1]+DY, t, 56, 0)
        if 54.6 < t:
            label(d, (420, 515+DY), (150, 780), "Depende de la configuración", col=Y, size=36)
        fl = t-SHOCK
        if 0 <= fl < 0.35:
            im.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(230*(1-fl/0.35)))))
        d = ImageDraw.Draw(im)
    else:                                                         # cierre
        im = Image.new("RGBA", (W, H), (10, 10, 10, 255)); d = ImageDraw.Draw(im)
        d.text((80, 520), "Antes de cada choque:", font=IN(62, "Black"), fill=WH)
        d.text((72, 620), "¿SINCR?", font=AN(300), fill=Y)
        if t > 58.0:
            tx = "Guárdalo para tu próxima guardia"; f = IN(46, "Black"); w = d.textlength(tx, font=f)
            d.rounded_rectangle([W/2-w/2-26, 1180, W/2+w/2+26, 1268], 12, fill=Y); d.text((W/2-w/2, 1195), tx, font=f, fill=K)
        for k_, s_ in enumerate(["Soar J, et al. ERC Guidelines 2025: Adult ALS. Resuscitation. 2025.", "Contenido formativo para profesionales sanitarios."]):
            f = IN(28); d.text((W/2-d.textlength(s_, font=f)/2, 1330+k_*44), s_, font=f, fill=(180, 186, 194))
    d = ImageDraw.Draw(im, "RGBA")
    if t < 57.2:
        base(d)
        for a, b, tx in SUBS:
            if a <= t < b: sub(d, tx); break
    return im.convert("RGB")

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--foto":
        ts = [float(x) for x in sys.argv[2].split(",")]
        cols = min(6, len(ts)); rows = (len(ts)+cols-1)//cols
        sheet = Image.new("RGB", (cols*364, rows*646), (110, 110, 110))
        for i, t in enumerate(ts): sheet.paste(frame(t).resize((360, 640), Image.LANCZOS), ((i % cols)*364, (i//cols)*646))
        sheet.save(os.environ.get("FOTO", "/tmp/ref/foto.jpg"), quality=92)
    else:
        out = sys.argv[1] if len(sys.argv) > 1 else f"{REPO}/borradores/tecnica-cardioversion/urgenciasen60-tecnica-cardioversion-video60.mp4"
        os.makedirs(os.path.dirname(out), exist_ok=True)
        mus = f"{WD}/musica.wav"
        subprocess.run(["python3", f"{REPO}/tools/musica.py", mus, str(END)], check=True)
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-i", mus, "-filter_complex", f"[1:a]loudnorm=I=-18:TP=-1.5,afade=t=in:st=0:d=0.8,afade=t=out:st={END-2.5}:d=2.5[a]",
                              "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
                              "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-movflags", "+faststart", "-t", str(END), out], stdin=subprocess.PIPE)
        for i in range(int(END*FPS)):
            p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close(); p.wait(); assert p.returncode == 0
        print("hecho", out)
