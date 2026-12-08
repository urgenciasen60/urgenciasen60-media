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

def pleth(t):
    """pletismografía sincronizada con los latidos (pulso débil en la taquicardia, amplio tras la cardioversión)"""
    out = np.zeros_like(t)
    pre = t < SHOCK
    ph = (t[pre]-0.18) % T_SVT
    out[pre] = 0.42*np.sin(np.pi*np.clip(ph/(T_SVT*0.62), 0, 1))**1.6 - 0.2
    post = t >= SIN0+0.25
    ph = (t[post]-SIN0-0.25) % T_SIN
    x = ph/T_SIN
    out[post] = 0.95*np.where(x < 0.22, np.sin(np.pi*x/0.44), np.exp(-(x-0.22)*3.2)) + 0.18*np.exp(-((x-0.45)/0.05)**2) - 0.45
    mid = (t >= SHOCK) & (t < SIN0+0.25)
    out[mid] = -0.25
    return out

def traza(d, box, t, sync, win=3.6, gain=150, base=0.66, col=GRN, grid=True, fn=None, lw=4, mark=12):
    """barrido de monitor: rejilla (opcional), trazo y marcas de sincronía"""
    x0, y0, x1, y1 = box; w = x1-x0; pxs = w/win
    if grid:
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
    vals = (fn or ecg)(tt)
    yb = y0+(y1-y0)*base
    ys = np.clip(yb - vals*gain, y0+4, y1-4)
    seg = []
    for i in range(len(xs)):
        if age[i] > w-gap:
            if len(seg) > 1: d.line(seg, fill=col, width=lw, joint="curve")
            seg = []; continue
        if seg and i > 0 and abs(age[i]-age[i-1]) > 5:
            if len(seg) > 1: d.line(seg, fill=col, width=lw, joint="curve")
            seg = []
        seg.append((x0+xs[i], ys[i]))
    if len(seg) > 1: d.line(seg, fill=col, width=lw, joint="curve")
    marks = []
    if sync is not None:
        for rt in r_times(max(sync, t-win+gap/pxs), t):
            if rt >= SHOCK: continue
            x = x0+(rt % win)*pxs
            if x0+10 < x < x1-10:
                top = yb-1.30*gain-12-2*mark
                d.polygon([(x-mark, top), (x+mark, top), (x, top+1.8*mark)], fill=WH); marks.append((x, top+0.9*mark))
    return marks

# ---------------------------------------------------------------- desfibrilador (render 3D a 2160×3840 + pantalla y estados)
D6 = os.environ.get("D6OUT", "/home/claude/v3d/d6")
CW, CH = 2160, 3840
CYAN = (60, 220, 240)
_d6 = {}
def d6():
    if not _d6:
        import json
        _d6["base"] = Image.open(f"{D6}/base.png").convert("RGB")
        P = json.load(open(f"{D6}/base.json")); _d6["P"] = P
        _d6["boxes"] = json.load(open(f"{D6}/spr/boxes.json"))
        q = np.array(P["glass"], float)                       # TL, TR, BR, BL
        bx = (int(q[:, 0].min())-2, int(q[:, 1].min())-2, int(q[:, 0].max())+3, int(q[:, 1].max())+3); _d6["gbox"] = bx
        src = np.array([(0, 0), (SW, 0), (SW, SH), (0, SH)], float); dst = q-np.array(bx[:2])
        _d6["coef"] = homog(dst, src)                         # salida → contenido (PIL)
        _d6["fwd"] = homog(src, q)                            # contenido → lienzo
        m = Image.new("L", ((bx[2]-bx[0])*4, (bx[3]-bx[1])*4), 0)
        ImageDraw.Draw(m).polygon([tuple(v*4) for v in dst], fill=255)
        _d6["gmask"] = np.asarray(m.resize((bx[2]-bx[0], bx[3]-bx[1]), Image.LANCZOS), np.float32)/255
        yy, xx = np.mgrid[0:CH, 0:CW]
        v = 1-0.38*np.clip(((xx-CW/2)/(CW*0.75))**2+((yy-CH/2)/(CH*0.62))**2, 0, 1)
        _d6["vig"] = v.astype(np.float32)
        _d6["states"] = {}; _d6["masks"] = {}
    return _d6

SW, SH = 1350, 1000
def homog(a, b):
    """coeficientes h (8) tales que b = H(a)"""
    A = []; B = []
    for (x, y), (u, v) in zip(a, b):
        A += [[x, y, 1, 0, 0, 0, -u*x, -u*y], [0, 0, 0, x, y, 1, -v*x, -v*y]]; B += [u, v]
    return tuple(np.linalg.solve(np.array(A, float), np.array(B, float)))
def happ(h, p):
    x, y = p; w = h[6]*x+h[7]*y+1
    return ((h[0]*x+h[1]*y+h[2])/w, (h[3]*x+h[4]*y+h[5])/w)

def sprite(name):
    """recorte renderizado + máscara de las zonas que cambian respecto a la base"""
    D = d6()
    if name not in D["masks"]:
        sp = Image.open(f"{D6}/spr/{name}.png").convert("RGB"); bx = D["boxes"][name]
        bs = D["base"].crop((bx[0], bx[1], bx[0]+sp.width, bx[1]+sp.height))
        df = np.abs(np.asarray(sp, np.int16)-np.asarray(bs, np.int16)).max(2)
        m = Image.fromarray((df > 6).astype(np.uint8)*255).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(4))
        D["masks"][name] = (sp, m, (bx[0], bx[1]))
    return D["masks"][name]

def estado(st):
    """imagen 2160×3840 del equipo con mando y botones en el estado pedido (en caché)"""
    D = d6()
    ang = st.get("ang", 0); kn = None
    if ang < -0.5:
        steps = [-48+4.8*i for i in range(11)]; a = min(steps, key=lambda s: abs(s-ang)); kn = "knob_%+04d" % round(a)
        if kn == "knob_+000": kn = None
    b3 = ("b3_lit" if st.get("lit") else "b3")+("_on" if st.get("b3") else "") if (st.get("lit") or st.get("b3")) else None
    if b3 == "b3": b3 = None
    if b3 == "b3_on": b3 = "b3_on"
    key = (kn, bool(st.get("b1")), bool(st.get("b2")), b3, bool(st.get("sk")))
    if key not in D["states"]:
        im = D["base"].copy()
        for n in [kn, "b1_on" if key[1] else None, "b2_on" if key[2] else None, b3, "sk1_on" if key[4] else None]:
            if n:
                sp, m, xy = sprite(n); im.paste(sp, xy, m)
        if len(D["states"]) > 40: D["states"].clear()
        D["states"][key] = im
    return D["states"][key]

def pantalla(t, st):
    """contenido de la pantalla (plano, 1350×1000)"""
    im = Image.new("RGB", (SW, SH), (3, 5, 7)); d = ImageDraw.Draw(im)
    man = st.get("ang", 0) > -8
    d.rectangle([0, 0, SW, 64], fill=(20, 26, 34))
    d.text((24, 10), "DESFIB. MANUAL" if man else "MONITOR", font=IN(36, "Black"), fill=WH)
    d.text((420, 16), "Adulto", font=IN(30, "SemiBold"), fill=(160, 168, 178))
    d.text((1150, 14), "09:42", font=IN(32, "Bold"), fill=WH)
    d.rounded_rectangle([1262, 20, 1318, 46], 4, outline=WH, width=3); d.rectangle([1318, 28, 1324, 38], fill=WH); d.rectangle([1268, 26, 1306, 40], fill=GRN)
    # ECG II
    d.text((24, 76), "II", font=IN(32, "Bold"), fill=GRN); d.text((76, 80), "×1", font=IN(26, "SemiBold"), fill=GRN)
    sync = st.get("sync_from") if (st.get("sync") and man) else None
    st["_marks"] = traza(d, (8, 112, 922, 468), t, sync, win=3.2, gain=112, base=0.72, grid=False, lw=6, mark=14)
    d.line([(0, 474), (930, 474)], fill=(36, 42, 50), width=2)
    d.text((24, 482), "Pleth", font=IN(28, "Bold"), fill=CYAN)
    traza(d, (8, 515, 922, 640), t, None, win=3.2, gain=92, base=0.55, col=CYAN, grid=False, fn=pleth, lw=5)
    d.line([(0, 650), (930, 650)], fill=(36, 42, 50), width=2); d.line([(936, 64), (936, 905)], fill=(36, 42, 50), width=2)
    # zona de desfibrilación
    if man:
        d.text((24, 664), "Energía", font=IN(30, "SemiBold"), fill=(160, 168, 178))
        e = st.get("energy")
        if e:
            f = AN(120); d.text((24, 694), f"{e}", font=f, fill=WH); w = d.textlength(f"{e}", font=f); d.text((34+w, 744), "J", font=AN(64), fill=WH)
        if st.get("sync"):
            blink = st.get("syncq") and int(t*2.4) % 2 == 0
            d.rounded_rectangle([330, 690, 560, 780], 10, fill=(90, 90, 70) if blink else Y); d.text((350, 696), "Sincr", font=IN(60, "Black"), fill=K)
            st["_sync_xy"] = (445, 784)
        ch = st.get("charge")
        if st.get("msg"):
            d.text((24, 840), st["msg"], font=IN(38, "Black"), fill=(255, 176, 60))
        elif ch is not None:
            d.rounded_rectangle([24, 846, 560, 886], 8, outline=(170, 176, 184), width=3)
            d.rounded_rectangle([29, 851, 29+526*max(0.03, ch), 881], 6, fill=(255, 150, 40))
            d.text((584, 842), "Cargando…" if ch < 1 else "Cargado", font=IN(36, "Black"), fill=WH)
    else:
        pass
    # columna de parámetros
    d.text((956, 76), "FC", font=IN(32, "Bold"), fill=GRN); d.text((1010, 82), "lpm", font=IN(24, "Medium"), fill=GRN)
    hr = st.get("hr", "172"); f = AN(190); d.text((1336-d.textlength(hr, font=f), 96), hr, font=f, fill=GRN)
    d.line([(940, 336), (SW, 336)], fill=(36, 42, 50), width=2)
    sp_ = "97" if t > SHOCK+2.5 and t < 57.2 else "93"
    d.text((956, 348), "SpO₂", font=IN(32, "Bold"), fill=CYAN); d.text((1050, 354), "%", font=IN(24, "Medium"), fill=CYAN)
    f = AN(150); d.text((1336-d.textlength(sp_, font=f), 368), sp_, font=f, fill=CYAN)
    d.line([(940, 576), (SW, 576)], fill=(36, 42, 50), width=2)
    d.text((956, 588), "PNI", font=IN(32, "Bold"), fill=WH); d.text((1030, 594), "mmHg  09:40", font=IN(24, "Medium"), fill=(170, 176, 184))
    f = AN(104); d.text((956, 630), "78/44", font=f, fill=(255, 90, 80)); d.text((1210, 690), "(55)", font=IN(40, "Bold"), fill=(255, 90, 80))
    # barra inferior y pestañas de las teclas programables
    d.rectangle([0, 905, SW, SH], fill=(14, 18, 24))
    lab = st.get("soft_label", "Activar sinc.") if man else ""
    if lab:
        cx = 809; hi = st.get("tabhi")
        d.rounded_rectangle([cx-118, 918, cx+118, 990], 10, fill=Y if hi else (36, 78, 140), outline=(120, 160, 210), width=2)
        f = IN(32, "Bold"); d.text((cx-d.textlength(lab, font=f)/2, 934), lab, font=f, fill=K if hi else WH)
    return im

def scr2cv(p):
    return happ(d6()["fwd"], p)

def camara(t):
    """encuadre (x0, y0, ancho) en el lienzo 2160×3840 según el momento"""
    P = d6()["P"]
    G = np.mean(np.array(P["glass"]), 0); Kn = P["knob"]; S1 = P["sk"][0]; B1 = P["b1"]; B2 = P["b2"]; B3 = P["b3"]
    def sh(pt, w, fy=0.47, fx=0.5):
        h = w*16/9; x0 = pt[0]-fx*w; y0 = pt[1]-fy*h
        return (min(max(x0, 0), CW-w), min(max(y0, 0), CH-h), w)
    WIDE = (0, 0, CW)
    mid1 = ((S1[0]+G[0])/2, (S1[1]+np.array(P["glass"])[2][1])/2)
    bd = np.array(P["body"]); DC = ((bd[:, 0].min()+bd[:, 0].max())/2+60, (P["handle_top"][1]+bd[:, 1].max())/2)
    keys = [(0.0, sh(DC, 1960, 0.47)), (4.0, sh(DC, 1860, 0.47)),
            (27.0, sh(DC, 1900, 0.47)), (27.5, sh(Kn, 1040, 0.5, 0.62)), (30.0, sh(Kn, 980, 0.5, 0.6)),
            (30.5, sh(mid1, 1300, 0.6)), (31.6, sh(mid1, 1260, 0.6)),
            (32.2, sh(G, 1560, 0.5)), (36.8, sh(G, 1480, 0.5)),
            (37.3, sh(B1, 1500, 0.5, 0.80)), (41.2, sh(B1, 1460, 0.5, 0.80)),
            (41.6, sh(((G[0]+B2[0])/2, B2[1]), 1820, 0.5)), (44.0, sh(((G[0]+B2[0])/2, B2[1]), 1760, 0.5)),
            (49.0, sh(((G[0]+B3[0])/2, (G[1]+B3[1])/2), 1820, 0.5)), (52.6, sh(((G[0]+B3[0])/2, (G[1]+B3[1])/2), 1700, 0.5)),
            (54.3, sh(G, 1600, 0.5)), (57.2, sh(G, 1500, 0.5))]
    for (ta, a), (tb, b) in zip(keys, keys[1:]):
        if ta <= t < tb:
            if tb-ta > 1.2 and not (ta in (4.0,)):   # tramos largos: deriva lenta lineal; cortos: transición suave
                k = (t-ta)/(tb-ta); k = k if (tb-ta) > 2.2 else ease(k)
            else:
                k = ease((t-ta)/(tb-ta))
            return tuple(a[i]+(b[i]-a[i])*k for i in range(3))
    return keys[-1][1]

def aparato(t, st):
    """fotograma 1080×1920 del equipo: estado 3D + pantalla en perspectiva + encuadre"""
    D = d6(); base = estado(st); x0, y0, w = camara(t); h = w*16/9
    ix0, iy0 = int(x0), int(y0); ix1, iy1 = min(CW, int(math.ceil(x0+w))+1), min(CH, int(math.ceil(y0+h))+1)
    reg = base.crop((ix0, iy0, ix1, iy1))
    # pantalla
    gx0, gy0, gx1, gy1 = D["gbox"]
    if gx1 > ix0 and gx0 < ix1 and gy1 > iy0 and gy0 < iy1:
        con = pantalla(t, st)
        wp = con.transform((gx1-gx0, gy1-gy0), Image.PERSPECTIVE, D["coef"], Image.BICUBIC)
        c = np.asarray(wp, np.float32)/255
        glow = np.asarray(wp.filter(ImageFilter.GaussianBlur(5)), np.float32)/255
        b = np.asarray(base.crop((gx0, gy0, gx1, gy1)), np.float32)/255
        c = np.clip(c*0.94+glow*0.22, 0, 1)
        m = D["gmask"][..., None]
        out = 1-(1-c)*(1-b*0.75)
        out = b*(1-m)+out*m
        reg.paste(Image.fromarray((out*255+0.5).astype(np.uint8)), (gx0-ix0, gy0-iy0))
    # viñeteado del plano completo
    v = D["vig"][iy0:iy1, ix0:ix1, None]
    reg = Image.fromarray((np.asarray(reg, np.float32)*v).astype(np.uint8))
    out = reg.resize((W, H), Image.BICUBIC, box=(x0-ix0, y0-iy0, x0-ix0+w, y0-iy0+h), reducing_gap=2.0)
    s = W/w
    st["_map"] = lambda p: ((p[0]-x0)*s, (p[1]-y0)*s)
    st["_s"] = s
    return out.convert("RGBA")

def anillo(d, cx, cy, t, r=74, grow=34):
    """señal de pulsación"""
    p = (t*1.6) % 1
    for k in (0, 0.5):
        q = (p+k) % 1; rr = r+grow*q
        d.ellipse([cx-rr, cy-rr, cx+rr, cy+rr], outline=(255, 214, 10, int(255*(1-q))), width=8)

def marco(d, st, t):
    """resalta la tecla programable 1 y su pestaña"""
    P = d6()["P"]; mp = st["_map"]; s = st["_s"]
    c = mp(P["sk"][0]); r = 52*s+6+5*abs(math.sin(t*5))
    d.ellipse([c[0]-r, c[1]-r, c[0]+r, c[1]+r], outline=Y, width=7)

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
    d.rounded_rectangle([36, 770, 650, 1300], 22, fill=(12, 12, 14, 246), outline=Y, width=4)
    d.text((64, 786), "ENERGÍA INICIAL · ERC 2025", font=AN(46), fill=Y)
    items = [("FA", "máxima (D6: 360 J)"), ("Flutter y TPSV", "70–120 J"), ("TV con pulso", "120–150 J")]
    for k, (a, b) in enumerate(items[:n]):
        y = 870+k*130
        if k == hi and n == 3: d.rounded_rectangle([52, y-6, 634, y+112], 14, fill=(86, 70, 0, 255))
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
        st = dict(ang=0, sync=False, energy=100, hr="172", tabhi=t > 1.6 and int(t*3) % 2 == 0)
        im = aparato(t, st); im.alpha_composite(velo()); d = ImageDraw.Draw(im)
        key(d, "¿SINCRONIZADO?")
        if t > 1.6:
            marco(d, st, t)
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
        st = dict(hr="172")
        st["ang"] = -48+48*ease((t-27.9)/0.8)
        st["sk"] = 30.9 <= t < 31.4
        st["tabhi"] = 30.9 <= t < 31.4
        if t >= 31.3: st.update(sync=True, sync_from=31.3, soft_label="")
        if st["ang"] > -8: st["energy"] = 150 if t < 38.2 else 100
        st["b1"] = 38.0 <= t < 38.4
        st["b2"] = 41.7 <= t < 42.1
        if t >= 42.0: st["charge"] = min(1.0, (t-42.0)/1.5)
        if t >= 43.5: st["lit"] = int((t-43.5)*4) % 2 == 0
        im = aparato(t, st); im.alpha_composite(velo()); d = ImageDraw.Draw(im, "RGBA")
        mp = st["_map"]; P = d6()["P"]
        if t < 37.0:
            key(d, "4 · SINCRONIZA")
            if 28.7 < t < 30.2: anillo(d, *mp(P["knob"]), t, 120*st["_s"], 30)
            if 30.4 <= t < 31.6: marco(d, st, t)
            if t > 33.0 and st.get("_marks"):
                mk = [m_ for m_ in st["_marks"] if m_[0] < 700]
                if mk:
                    q = mp(scr2cv(mk[-1])); label(d, q, (110, 1250), "Marca en cada R", col=Y)
        else:
            key(d, "5 · CARGA")
            if 37.4 < t < 41.2:
                n = min(3, int((t-37.4)/0.55)+1); energias(d, n)
                anillo(d, *mp(P["b1m"]), t, 34*st["_s"]+20, 6)
            if 41.4 < t < 42.1: anillo(d, *mp(P["b2"]), t, 70*st["_s"]+20, 6)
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
        st = dict(ang=0, sync=True, sync_from=31.3, energy=100, hr="172", soft_label="")
        if t < SHOCK:
            st.update(charge=1.0, lit=int((t-43.5)*4) % 2 == 0, b3=t > 49.8, msg="Manteniendo «Descarga»…" if t > 49.8 else None)
            if t > 49.8: st["lit"] = True
        elif t < SHOCK+1.4:
            st.update(hr="– –", msg="Descarga administrada")
        else:
            st.update(hr="76")
        if t >= 54.0: st["syncq"] = True
        im = aparato(t, st); im.alpha_composite(velo()); d = ImageDraw.Draw(im, "RGBA")
        mp = st["_map"]; P = d6()["P"]
        key(d, "7 · DESCARGA" if t < 54.0 else "8 · REEVALÚA")
        if 49.8 < t < SHOCK:
            anillo(d, *mp(P["b3"]), t, 80*st["_s"]+20, 6)
        if 54.6 < t and st.get("_sync_xy"):
            label(d, mp(scr2cv(st["_sync_xy"])), (150, 1250), "Depende de la configuración", col=Y, size=36)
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
