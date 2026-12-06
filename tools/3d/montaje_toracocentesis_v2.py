"""Montaje del vídeo de la Técnica 03 · Toracocentesis v2 (6/12/2026). 60 s, sin voz: subtítulos, rótulos y música del canal.
Cambios sobre la v1: gancho con rayos X (pulmones y derrame), órbita de posición, eco real con licencia libre y rótulos,
zona paravertebral marcada, corte rotulado, jeringa de anestesia propia, gráfico de muestras, «saber parar» con lista,
cierre «¿Disnea o dolor durante la evacuación? Para» y CTA único «Guárdalo para tu próxima guardia».
Entradas: renders de toracocentesis_v2.py y corte_torax.py en $TOROUT (por defecto /home/claude/v3d/tora2)."""
import subprocess, textwrap, os, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1920; Y = (255, 214, 10); K = (17, 17, 17); R = (215, 20, 26); WH = (255, 255, 255)
REPO = "/home/claude/urgenciasen60-media"
AN = lambda s: ImageFont.truetype(f"{REPO}/tools/fonts/anton-latin-400-normal.woff2", s)
IN = lambda s, w="Bold": ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{w}.otf", s)
E = os.environ.get("TOROUT", "/home/claude/v3d/tora2"); WD = "/home/claude/v3d/mont_tora2"; OV = f"{WD}/ov"; os.makedirs(OV, exist_ok=True); os.chdir(WD)
ECO = f"{REPO}/borradores/tecnica-toracocentesis/eco/eco_derrame_pulmon_flotante_ackermann.ogv"
FICHA = os.environ.get("FICHA", f"{REPO}/borradores/tecnica-toracocentesis/urgenciasen60-tecnica-toracocentesis-7.jpg")
OUTV = os.environ.get("OUTV", f"{REPO}/borradores/tecnica-toracocentesis/urgenciasen60-tecnica-toracocentesis-video60.mp4")
END = 60.0
def png(name, draw):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); draw(ImageDraw.Draw(im), im); im.save(f"{OV}/{name}.png"); return f"{OV}/{name}.png"
def base(d, im):
    tag = "TÉCNICA 03 · TORACOCENTESIS"; tw = d.textlength(tag, font=IN(30, "Black"))
    d.rounded_rectangle([60, 236, 60+tw+40, 294], 8, fill=Y); d.text((80, 247), tag, font=IN(30, "Black"), fill=K)
    h = "@urgenciasen60"; d.rounded_rectangle([60, H-300, 60+d.textlength(h, font=IN(34, "Bold"))+36, H-244], 8, fill=K); d.text((78, H-292), h, font=IN(34, "Bold"), fill=Y)
def sub(text):
    def f(d, im):
        lines = textwrap.wrap(text, 30); y = H-340-len(lines)*70
        for l in lines:
            w = d.textlength(l, font=IN(52, "Black")); d.rectangle([60-16, y-8, 60+w+16, y+62], fill=(17, 17, 17, 228)); d.text((60, y), l, font=IN(52, "Black"), fill=WH); y += 70
    return f
def key(text, col=Y, size=118): return lambda d, im: d.text((60, 330), text, font=AN(size), fill=col, stroke_width=6, stroke_fill=K)
def pill(text, col=Y, fg=K):
    def f(d, im):
        w = d.textlength(text, font=IN(44, "Black")); d.rounded_rectangle([60, 505, 60+w+44, 573], 10, fill=col); d.text((82, 513), text, font=IN(44, "Black"), fill=fg)
    return f
def label(x, y, tx, ty, text, col=Y, size=40):
    """rótulo con línea: (x, y) punto señalado; (tx, ty) posición del texto"""
    def f(d, im):
        fnt = IN(size, "Black"); w = d.textlength(text, font=fnt)
        d.line([(x, y), (tx, ty+size*0.6)], fill=col, width=5); d.ellipse([x-9, y-9, x+9, y+9], fill=col, outline=K, width=3)
        d.rounded_rectangle([tx-14, ty-8, tx+w+14, ty+size+14], 8, fill=K); d.text((tx, ty), text, font=fnt, fill=col)
    return f
def multi(*fs):
    def f(d, im):
        for g in fs: g(d, im)
    return f
# ---------------- gráficos propios
def tubos(d, im):
    """cinco muestras: tubos con tapón de color y su rótulo"""
    d.rounded_rectangle([40, 640, W-40, 1360], 28, fill=(17, 17, 17, 235))
    d.text((80, 670), "QUÉ ENVIAR", font=AN(78), fill=Y)
    items = [("Bioquímica", "proteínas, LDH, glucosa", (250, 200, 30)), ("pH", "jeringa de gasometría", (60, 150, 230)),
             ("Citología", "", (150, 150, 155)), ("Cultivos", "y frascos de hemocultivo", (220, 60, 60)), ("ADA", "", (90, 190, 110))]
    x0 = 95; dx = 190
    for k, (t, s_, c) in enumerate(items):
        cx = x0+k*dx+40
        d.rounded_rectangle([cx-26, 800, cx+26, 1050], 26, fill=(235, 235, 235), outline=(200, 200, 200), width=3)
        d.rounded_rectangle([cx-24, 955, cx+24, 1048], 22, fill=(250, 215, 110))                     # líquido pleural
        d.rounded_rectangle([cx-32, 772, cx+32, 830], 10, fill=c)
        fnt = IN(34, "Black"); w = d.textlength(t, font=fnt); d.text((cx-w/2, 1075), t, font=fnt, fill=WH)
        for j, ln in enumerate(textwrap.wrap(s_, 12)):
            f2 = IN(25, "Bold"); w2 = d.textlength(ln, font=f2); d.text((cx-w2/2, 1122+j*32), ln, font=f2, fill=(200, 200, 200))
    t = "Proteínas y LDH también en sangre (criterios de Light)"; f3 = IN(32, "Bold")
    d.text((W/2-d.textlength(t, font=f3)/2, 1270), t, font=f3, fill=Y)
def viñeta(alpha):
    def f(d, im):
        g = Image.radial_gradient("L").resize((W*2, H*2)).crop((W//2, H//2, W//2+W, H//2+H))
        g = g.point(lambda p: int(min(255, max(0, (p-90)*1.6))*alpha/255))
        red = Image.new("RGBA", (W, H), (180, 0, 10, 0)); red.putalpha(g); im.alpha_composite(red)
    return f
def parar(n):
    """lista de señales para parar; muestra las n primeras"""
    def f(d, im):
        items = ["Tos persistente", "Opresión torácica", "Dolor", "Más disnea"]
        for k, t in enumerate(items[:n]):
            y = 680+k*130; w = d.textlength(t, font=IN(58, "Black"))
            d.rounded_rectangle([60, y, 60+w+150, y+104], 16, fill=(17, 17, 17, 238))
            d.ellipse([84, y+20, 148, y+84], fill=R); d.line([(103, y+39), (129, y+65)], fill=WH, width=8); d.line([(129, y+39), (103, y+65)], fill=WH, width=8)
            d.text((172, y+18), t, font=IN(58, "Black"), fill=WH)
    return f
def edema(d, im):
    y = 1220; t1 = "Edema de reexpansión"; t2 = "raro (< 1 %), pero grave"
    d.rounded_rectangle([60, y, W-60, y+170], 16, fill=(*R, 240))
    d.text((92, y+22), t1, font=IN(54, "Black"), fill=WH); d.text((92, y+92), t2, font=IN(46, "Bold"), fill=WH)
def cierre(fase):
    def f(d, im):
        d.rectangle([0, 0, W, H], fill=(10, 10, 10, 255))
        lines = ["¿Disnea o dolor", "durante la", "evacuación?"]
        for k, l in enumerate(lines): d.text((80, 600+k*112), l, font=IN(96, "Black"), fill=WH)
        if fase > 0: d.text((70, 960), "PARA.", font=AN(330), fill=Y)
        if fase > 1:
            t = "Guárdalo para tu próxima guardia"; fn = IN(46, "Black"); w = d.textlength(t, font=fn)
            d.rounded_rectangle([80, 1420, 80+w+48, 1500], 12, fill=Y); d.text((104, 1432), t, font=fn, fill=K)
    return f
def ficha_cta(d, im):
    t = "Guárdalo para tu próxima guardia"; fn = IN(46, "Black"); w = d.textlength(t, font=fn)
    d.rounded_rectangle([W/2-w/2-24, 1430, W/2+w/2+24, 1510], 12, fill=Y); d.text((W/2-w/2, 1442), t, font=fn, fill=K)
    s_ = "Contenido formativo para profesionales sanitarios."; f2 = IN(26, "Bold"); d.text((W/2-d.textlength(s_, font=f2)/2, 1530), s_, font=f2, fill=(190, 190, 190))
# eco: panel de 900 × 750 en y = 590 (recorte 480 × 400 del clip, ×1,875)
EX, EY, ES = 90, 590, 1.875
def eco_lbl(d, im):
    c = "Eco: F. Ackermann · CC BY-SA 3.0 · Wikimedia Commons (recortado)"; f2 = IN(22, "Bold")
    d.text((EX+900-d.textlength(c, font=f2)-10, EY+750-34), c, font=f2, fill=(200, 200, 200))
# ---------------- guion: subtítulos (inicio, fin, texto)
SUBS = [(0.2, 3.0, "Derrame pleural: con eco y por encima de la costilla."),
        (3.0, 6.5, "Sentado, inclinado hacia delante, con los brazos apoyados."),
        (6.5, 9.5, "Marca el punto con eco, en la misma posición en la que vas a pinchar."),
        (9.5, 13.0, "Mide la profundidad hasta la pleura y el grosor del derrame."),
        (13.0, 15.8, "Lateral o posterolateral. Nunca junto a la columna."),
        (15.8, 18.5, "Justo por encima del borde superior de la costilla de abajo."),
        (18.5, 21.5, "Vena, arteria y nervio van por debajo de cada costilla."),
        (21.5, 25.0, "Por encima de la costilla de abajo, la aguja no los toca."),
        (25.0, 26.0, "Antiséptico, campo y guantes estériles."),
        (26.0, 28.5, "Mepivacaína o lidocaína: piel, borde de la costilla y pleura."),
        (28.5, 32.0, "Perpendicular a la piel, aspirando mientras avanzas."),
        (32.0, 35.0, "Si sale líquido, estás en la pleura."),
        (38.5, 41.5, "Más de 60 ml: set de toracocentesis o catéter con llave de tres pasos."),
        (41.5, 44.0, "Despacio, con jeringa o por gravedad. Nunca con vacío."),
        (44.0, 48.0, "Para si aparece tos persistente, opresión, dolor o más disnea."),
        (51.0, 53.5, "Radiografía de control solo si hay síntomas, complicaciones o varios intentos.")]
OVL = [(png("base", base), 0, 53.5)]+[(png(f"s{i:02d}", sub(t)), a, b) for i, (a, b, t) in enumerate(SUBS)]
OVL += [(png("k_hook", key("¿DÓNDE PINCHAS?")), 0, 3.0),
        (png("k_pos", key("POSICIÓN")), 3.0, 6.5),
        (png("k_1", key("1 · ECOGRAFÍA")), 6.5, 13.0), (png("p_1", pill("Obligatoria salvo emergencia")), 6.5, 13.0),
        (png("eco_lbl", eco_lbl), 9.5, 13.0),
        (png("k_2", key("2 · DÓNDE")), 13.0, 18.5), (png("p_2a", pill("Lateral o posterolateral")), 13.0, 15.8),
        (png("p_2b", pill("Encima de la costilla de abajo")), 15.8, 18.5),
        (png("pv_lbl", label(485, 984, 110, 1180, "Paravertebral: no", col=(255, 90, 90))), 14.3, 15.8),
        (png("aqui", label(734, 1076, 800, 1200, "Aquí")), 16.2, 18.5),
        (png("k_por", key("¿POR QUÉ?")), 18.5, 25.0), (png("p_por", pill("El paquete va bajo la costilla")), 18.5, 25.0),
        (png("k_3", key("3 · ANESTESIA")), 25.0, 28.5),
        (png("k_4", key("4 · PUNCIÓN")), 28.5, 38.5), (png("p_4", pill("Diagnóstica: aguja 21 G, ~50 ml")), 28.5, 35.0),
        (png("tubos", tubos), 35.0, 38.5),
        (png("k_ev", key("EVACUADORA")), 38.5, 44.0), (png("p_ev", pill("Catéter si más de 60 ml")), 38.5, 41.5),
        (png("p_ev2", pill("Máximo 1,5 l por sesión", R, WH)), 41.5, 44.0),
        (png("vig", viñeta(170)), 44.0, 51.0), (png("k_5", key("5 · SABER PARAR", R)), 44.0, 51.0)]
OVL += [(png(f"par{n}", parar(n)), 44.4+0.7*(n-1), 51.0 if n == 4 else 44.4+0.7*n) for n in range(1, 5)]
OVL += [(png("edema", edema), 48.0, 51.0), (png("k_rx", key("CONTROL")), 51.0, 53.5),
        (png("cie0", cierre(0)), 53.5, 54.4), (png("cie1", cierre(1)), 54.4, 55.3), (png("cie2", cierre(2)), 55.3, 56.6),
        (png("fcta", ficha_cta), 56.6, END)]
# rótulos del corte (posiciones medidas sobre el fotograma del corte; se fijan con CORTE_LBL si cambian)
CL = eval(os.environ.get("CORTE_LBL", "None") or "None")
if CL:
    OVL += [(png(f"cl{k}", label(*c)), 22.7, 25.0) for k, c in enumerate(CL)]   # cuando la aguja ya está quieta (el corte acaba en 22,5 s)
# ---------------- planos: (tipo, origen, inicio, fin, extra)
SEG = [("hook", None, 0.0, 3.0, 0), ("anim", f"{E}/f_orbit/%03d.jpg", 3.0, 6.5, 15), ("anim", f"{E}/f_eco/%03d.jpg", 6.5, 9.5, 15),
       ("eco", ECO, 9.5, 13.0, 0), ("anim18", f"{E}/f_rayos/%03d.jpg", 13.0, 15.8, 15), ("still0", f"{E}/s_rayos_cerca.jpg", 15.8, 18.5, 0),
       ("anim", f"{E}/f_corte/%03d.jpg", 18.5, 25.0, 12), ("still", f"{E}/s_marca.jpg", 25.0, 26.0, 0),
       ("anim", f"{E}/f_anestesia/%03d.jpg", 26.0, 28.5, 15), ("anim", f"{E}/f_puncion/%03d.jpg", 28.5, 35.0, 15),
       ("blur", f"{E}/f_puncion/067.jpg", 35.0, 38.5, 0), ("still", f"{E}/s_cateter.jpg", 38.5, 44.0, 0),
       ("still", f"{E}/s_lateral.jpg", 44.0, 51.0, 0), ("still", f"{E}/s_general.jpg", 51.0, 53.5, 0),
       ("black", None, 53.5, 56.6, 0), ("ficha", FICHA, 56.6, END, 0)]
ENC = ["-r", "30", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p"]
def ff(args): subprocess.run(["ffmpeg", "-y", "-loglevel", "error"]+args, check=True)
os.makedirs("seg", exist_ok=True); files = []
for i, (kind, src, a, b, x) in enumerate(SEG):
    d = b-a; out = f"seg/{i:02d}.mp4"; n = round(d*30)
    if kind == "still":
        vf = f"scale=2160:3840,zoompan=z='1+0.07*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30"
        ff(["-loop", "1", "-i", src, "-vf", vf, "-frames:v", str(n)]+ENC+[out])
    elif kind in ("anim", "anim18"):         # anim18: solo los 18 primeros fotogramas y se congela (rótulo sobre imagen quieta)
        vf = ("trim=end_frame=18," if kind == "anim18" else "")+f"fps={x},scale=1080:1920:flags=lanczos,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,tpad=stop_mode=clone:stop_duration={d}"
        ff(["-framerate", str(x), "-i", src, "-vf", vf, "-frames:v", str(n)]+ENC+[out])
    elif kind == "hook":                     # espalda real → rayos X (fundido), con acercamiento
        vf = (f"[0:v]scale=2160:3840,zoompan=z='1+0.05*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30[a];"
              f"[1:v]scale=2160:3840,zoompan=z='1+0.05*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30[b];"
              f"[a][b]xfade=transition=fade:duration=0.9:offset=0.9,trim=duration={d}")
        ff(["-loop", "1", "-t", str(d), "-i", f"{E}/s_espalda.jpg", "-loop", "1", "-t", str(d), "-i", f"{E}/f_rayos/000.jpg", "-filter_complex", vf, "-frames:v", str(n)]+ENC+[out])
    elif kind == "eco":
        vf = (f"color=c=0x111111:s=1080x1920:r=30[bg];[0:v]crop=480:400:80:30,scale=900:750:flags=lanczos,setpts=PTS-STARTPTS[e];"
              f"[bg][e]overlay={EX}:{EY}:shortest=1,trim=duration={d}")
        ff(["-stream_loop", "2", "-i", src, "-filter_complex", vf, "-frames:v", str(n)]+ENC+[out])
    elif kind == "still0":
        ff(["-loop", "1", "-i", src, "-vf", "scale=1080:1920", "-frames:v", str(n)]+ENC+[out])
    elif kind == "blur":
        ff(["-loop", "1", "-i", src, "-vf", "scale=1080:1920,boxblur=18:2,eq=brightness=-0.12", "-frames:v", str(n)]+ENC+[out])
    elif kind == "black":
        ff(["-f", "lavfi", "-i", f"color=c=0x0a0a0a:s=1080x1920:r=30:d={d}", "-frames:v", str(n)]+ENC+[out])
    else:
        ff(["-loop", "1", "-i", src, "-vf", "scale=860:-1,pad=1080:1920:(ow-iw)/2:300:color=0x111111", "-frames:v", str(n)]+ENC+[out])
    files.append(out)
open("seg/lista.txt", "w").write("".join(f"file '{os.path.abspath(f)}'\n" for f in files))
ff(["-f", "concat", "-safe", "0", "-i", "seg/lista.txt", "-c", "copy", "base.mp4"])
cur = "base.mp4"
for k in range(0, len(OVL), 12):
    batch = OVL[k:k+12]; ins = []; fcx = []; last = "[0:v]"
    for j, (p, a, b) in enumerate(batch):
        ins += ["-i", p]; tag = f"[v{j}]"; fcx.append(f"{last}[{j+1}:v]overlay=enable='between(t,{a:.3f},{b-0.034:.3f})'{tag}"); last = tag
    out = f"ovl_{k}.mp4"
    ff(["-i", cur]+ins+["-filter_complex", ";".join(fcx), "-map", last]+ENC+[out]); cur = out
subprocess.run(["python3", f"{REPO}/tools/musica.py", "musica.wav", str(END)], check=True, capture_output=True)
ff(["-i", cur, "-i", "musica.wav", "-filter_complex", f"[1:a]loudnorm=I=-16:TP=-1.5,afade=t=in:st=0:d=0.8,afade=t=out:st={END-2.5:.2f}:d=2.5[a]",
    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(END), OUTV])
print("hecho", OUTV)
