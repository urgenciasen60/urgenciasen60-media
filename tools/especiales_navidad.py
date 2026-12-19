"""Especiales de Navidad 2026-27 de Urgencias en 60: historias (1080x1920) y dos carruseles (1080x1350).
python3 tools/especiales_navidad.py  -> borradores/especiales-navidad/
Cada historia sale en dos versiones: limpia (para publicar) y _guia (con el hueco del sticker marcado)."""
import os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ficha import page, render, big as fbig, kicker as fkicker, line, num, Y, K, R, G, A, FONT
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "borradores", "especiales-navidad")
HIST = os.path.join(OUT, "historias"); os.makedirs(HIST, exist_ok=True)
W = "#FFFFFF"

def guirnalda(trace, bulb):
    """Trazado de ECG que hace de guirnalda: en cada complejo QRS cuelga una bombilla."""
    pts = []; bulbs = []
    x = -20
    while x < 1100:
        pts += [(x, 60), (x + 40, 60), (x + 50, 52), (x + 60, 60), (x + 70, 66), (x + 80, 10), (x + 92, 82), (x + 100, 60), (x + 125, 60), (x + 140, 46), (x + 160, 60), (x + 180, 60)]
        bulbs.append(x + 92)
        x += 180
    poly = " ".join(f"{a},{b}" for a, b in pts)
    bl = "".join(f'<line x1="{b}" y1="82" x2="{b}" y2="104" stroke="{trace}" stroke-width="5"/><ellipse cx="{b}" cy="122" rx="15" ry="20" fill="{bulb}"/>' for b in bulbs)
    return f'<svg width="1080" height="150" viewBox="0 0 1080 150"><polyline points="{poly}" fill="none" stroke="{trace}" stroke-width="7" stroke-linejoin="round"/>{bl}</svg>'

THEME = {Y: (K, R, K, W), K: (W, Y, Y, K), W: (K, R, K, W), R: (W, Y, K, W)}  # fondo: texto, acento, etiqueta fondo, etiqueta texto

def h_big(t, size, color=None): return f'<div style="{A};font-size:{size}px;{"color:"+color if color else ""}">{t}</div>'
def h_txt(t, size=56, color=None, weight=800): return f'<div style="font-size:{size}px;font-weight:{weight};line-height:1.22;{"color:"+color if color else ""}">{t}</div>'
def h_kick(t, color=None): return f'<div style="font-size:42px;font-weight:800;letter-spacing:7px;{"color:"+color if color else ""}">{t}</div>'
def sp(h): return f'<div style="height:{h}px"></div>'

def story(name, bg, blocks, sticker=None, fuente=None):
    """sticker: (alto_px, texto de guía). El hueco queda vacío en la versión limpia."""
    fg, acc, tb, tf = THEME[bg]
    gtrace = {Y: K, K: Y, W: K, R: W}[bg]; gbulb = {Y: R, K: R, W: R, R: Y}[bg]
    def doc(guia):
        st = ""
        if sticker:
            h, t = sticker
            inner = f'<div style="font-size:34px;font-weight:800;letter-spacing:3px;color:{acc}">{t}</div>' if guia else ""
            border = f"6px dashed {acc}" if guia else "none"
            st = f'<div style="height:{h}px;border:{border};border-radius:28px;display:flex;align-items:center;justify-content:center;text-align:center;padding:0 30px">{inner}</div>'
        src = f'<div style="font-size:24px;line-height:1.35;color:{fg};opacity:.75">{fuente}</div>' if fuente else ""
        body = "".join(blocks) + st + src
        return f'''<!doctype html><html><head><meta charset="utf-8"><style>@font-face{{font-family:Anton;src:url("file://{FONT}") format("woff2")}}body{{margin:0}}</style></head><body>
<div style="width:1080px;height:1920px;box-sizing:border-box;background:{bg};color:{fg};font-family:Inter,sans-serif;position:relative;overflow:hidden">
<div style="position:absolute;top:210px;left:0">{guirnalda(gtrace, gbulb)}</div>
<div style="position:absolute;top:420px;bottom:400px;left:90px;right:90px;display:flex;flex-direction:column;justify-content:flex-start;gap:38px">{body}</div>
<div style="position:absolute;bottom:300px;left:90px;right:90px;display:flex;justify-content:space-between;align-items:center">
<div style="background:{tb};color:{tf};padding:12px 22px;border-radius:10px;font-size:26px;font-weight:800;letter-spacing:4px">URGENCIAS EN 60 · FIESTAS</div>
<div style="font-size:34px;font-weight:800">@urgenciasen60</div></div>
</div></body></html>'''
    outs = []
    for guia in ([False, True] if sticker else [False]):
        png = os.path.join(HIST, f"{name}{'_guia' if guia else ''}.png"); hp = png[:-4] + ".html"
        open(hp, "w").write(doc(guia))
        subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", "--window-size=1080,1920", f"--screenshot={png}", "--virtual-time-budget=3000", "file://" + hp], capture_output=True)
        os.remove(hp); jpg = png[:-4] + ".jpg"
        Image.open(png).convert("RGB").save(jpg, quality=95, subsampling=0); os.remove(png); outs.append(jpg)
    return outs

SW = "Mohammad MA, et al. BMJ 2018;363:k4811 (registro sueco SWEDEHEART, 1998-2013)."

HISTORIAS = [
 # ---------- jue 24/12 Nochebuena ----------
 ("24a-encuesta-guardia", Y, [h_kick("24 DE DICIEMBRE"), h_big("¿DE GUARDIA<br>ESTA<br>NOCHEBUENA?", 150)], (300, "STICKER ENCUESTA<br>«Sí, dentro» / «Esta vez, en casa»"), None),
 ("24b-quiz-hora", W, [h_kick("NOCHEBUENA · QUIZ"), h_big("¿A QUÉ HORA SUBE MÁS EL RIESGO DE INFARTO?", 118), h_txt("Pista: no es la de siempre.", 50, G, 700)], (420, "STICKER QUIZ<br>08:00 / 15:00 / 22:00 ✓"), None),
 ("24c-respuesta-22h", R, [h_kick("LA RESPUESTA"), h_big("22:00", 330), h_txt("En Nochebuena, el pico de infartos llega a las diez de la noche. El resto del año, hacia las ocho de la mañana.", 52), h_txt("Todo el estudio, en nuestro último post.", 44, None, 700)], None, SW),
 ("24d-gracias", K, [h_kick("SON LAS 22:00", Y), h_big("A LOS QUE ESTÁIS DENTRO:", 120, W), h_big("GRACIAS.", 230, Y), h_txt("Médicos, enfermería, TCAE, celadores, técnicos, admisión, seguridad y limpieza.", 44, W, 700)], None, None),
 # ---------- vie 25/12 Navidad ----------
 ("25a-hospital", Y, [h_kick("25 DE DICIEMBRE"), h_txt("A quien hoy trabaja", 70), h_big("EN EL HOSPITAL,", 150), h_big("FELIZ<br>NAVIDAD", 210, R)], None, None),
 ("25b-quiz-dia", W, [h_kick("QUIZ DE NAVIDAD"), h_big("¿QUÉ DÍA DE LAS FIESTAS SE DISPARA MÁS EL RIESGO DE INFARTO?", 104)], (420, "STICKER QUIZ<br>24 dic ✓ / 25 dic / 31 dic"), None),
 ("25c-respuesta-dia", K, [h_kick("LA RESPUESTA", Y), h_big("EL 24", 300, Y),h_txt("+37 % en Nochebuena<br>+29 % el día de Navidad<br>+21 % el 26", 62, W), h_txt("Frente a las dos semanas de alrededor. Datos suecos.", 40, W, 600)], None, SW),
 # ---------- jue 31/12 Nochevieja ----------
 ("31a-aviso-uvas", Y, [h_kick("31 DE DICIEMBRE"), h_txt("Esta tarde, en el perfil:", 56), h_big("LAS 12 UVAS<br>DE LA GUARDIA", 168), h_txt("Para quien despide el año con el pijama puesto.", 50, None, 700)], (230, "STICKER CUENTA ATRÁS<br>«Las 12 uvas» · 18:00"), None),
 ("31b-quiz-nochevieja", W, [h_kick("QUIZ DE NOCHEVIEJA"), h_big("NOCHEVIEJA: ¿MÁS O MENOS INFARTOS QUE UN DÍA NORMAL?", 112)], (420, "STICKER QUIZ<br>Más / Igual / Menos ✓"), None),
 ("31c-respuesta-menos", R, [h_kick("LA RESPUESTA"), h_big("MENOS", 300), h_txt("En Nochevieja el riesgo bajó un 8 %. El 1 de enero subió un 20 %.", 60), h_txt("La factura llega al día siguiente.", 50, Y)], None, SW),
 ("31d-feliz-2027", K, [h_kick("00:00", Y), h_big("FELIZ<br>2027", 280, Y), h_txt("A los que lo empezáis con el pijama puesto, el busca en el bolsillo y las uvas en un vaso de plástico.", 50, W, 700)], None, None),
 # ---------- vie 1/1 Año Nuevo ----------
 ("01a-primer-paciente", Y, [h_kick("1 DE ENERO"), h_big("¿CUÁL FUE TU PRIMER PACIENTE DE 2027?", 140), h_txt("Sin datos que lo identifiquen: solo el motivo de consulta.", 42, G, 700)], (330, "STICKER PREGUNTAS<br>«Mi primer paciente del año fue…»"), None),
 ("01b-plantilla-respuestas", K, [h_kick("VUESTROS PRIMEROS PACIENTES", Y), h_big("ASÍ EMPEZÓ 2027", 140, W)], (760, "AQUÍ, 3-4 RESPUESTAS<br>compartidas desde la caja"), None),
 # ---------- mar 5/1 víspera de Reyes ----------
 ("05a-carta-reyes", Y, [h_kick("5 DE ENERO"), h_big("CARTA A LOS REYES DEL RESIDENTE", 150), h_txt("Queridos Reyes Magos: este año he sido bueno y he pedido la troponina con criterio. Os pido…", 46, None, 700)], (300, "STICKER PREGUNTAS<br>«Queridos Reyes, os pido…»"), None),
 ("05b-encuesta-reyes", W, [h_kick("SI SOLO PUDIERAS PEDIR UNO"), h_big("¿QUÉ PIDES A LOS REYES PARA TU PRÓXIMA GUARDIA?", 118)], (360, "STICKER ENCUESTA<br>«Una noche tranquila» / «Un adjunto que me lo explique todo»"), None),
 # ---------- mié 6/1 Reyes ----------
 ("06a-plantilla-trajeron", R, [h_kick("6 DE ENERO"), h_big("LO QUE PEDISTEIS A LOS REYES", 140)], (760, "AQUÍ, 3-4 RESPUESTAS<br>de la caja del día 5"), None),
 ("06b-regalo-pdf", K, [h_kick("NUESTRO REGALO DE REYES", Y), h_big("LAS 10 PRIMERAS FICHAS, EN UN PDF", 150, W), h_txt("Para llevarlas en el móvil a la guardia.", 54, Y, 700)], (260, "SOLO SI ESTÁ LISTA LA ENTREGA<br>Sticker enlace o «Comenta FICHAS»"), None),
]

def carrusel_nochebuena():
    T = "NOCHEBUENA"; n = 7
    def cl(t, size=44): return f'<div style="font-size:{size}px;font-weight:600;line-height:1.3">{t}</div>'
    def irr(dia, v, nota, color=K):
        return f'<div style="border-top:4px solid {K};padding-top:16px;display:flex;justify-content:space-between;align-items:baseline"><div style="font-size:42px;font-weight:800">{dia}</div><div style="display:flex;gap:24px;align-items:baseline"><div style="font-size:30px;color:{G};font-weight:700">{nota}</div><div style="{A};font-size:72px;color:{color}">{v}</div></div></div>'
    p = []
    p.append(page(1, n, T, fkicker("24 DE DICIEMBRE") + fbig("NOCHEBUENA,<br>22:00", 190) + f'<div style="font-size:54px;font-weight:800;line-height:1.2">La hora en la que más sube el riesgo de infarto. Y no es la que esperas.</div>', cover=True))
    p.append(page(2, n, T, fkicker("EL ESTUDIO") + fbig("283.014 INFARTOS", 130) + line("Registro sueco SWEDEHEART, 1998-2013.") + line("Hora de inicio de los síntomas anotada al minuto en el 88 %.") + line("Cada festivo, comparado con las dos semanas de antes y de después.") + cl(f'<span style="color:{G}">En Suecia la gran cena también es el 24, como aquí.</span>', 38)))
    p.append(page(3, n, T, fkicker("RIESGO FRENTE A DÍAS NORMALES") + irr("Nochebuena", "+37 %", "IRR 1,37", R) + irr("Navidad", "+29 %", "IRR 1,29") + irr("26 de diciembre", "+21 %", "IRR 1,21") + irr("1 de enero", "+20 %", "IRR 1,20") + irr("Nochevieja", "−8 %", "IRR 0,92") + irr("Reyes", "−8 %", "IRR 0,92") + cl(f'<span style="color:{G}">Todo el periodo Navidad-Año Nuevo: +15 %. Semana Santa y grandes eventos deportivos: sin aumento.</span>', 34)))
    p.append(page(4, n, T, fkicker("LA HORA") + num("1", "Un día cualquiera, el pico llega hacia las <b>08:00</b>, y el lunes es el día de más riesgo.") + num("2", f'En Nochebuena, el pico se va a las <span style="color:{R}">22:00</span>: la sobremesa.') + cl(f'<span style="color:{G}">Análisis a posteriori: tómalo como una señal, no como una ley.</span>', 36)))
    p.append(page(5, n, T, fkicker("A QUIÉN LE PASA") + line("Más en mayores de 75 años, diabéticos y con cardiopatía isquémica previa.", True) + line("Sobre todo IAMSEST: +48 % en Nochebuena.", True) + line("El IAMCEST no subió de forma significativa tras ajustar.") + line("En fumadores activos no se vio el efecto Navidad.")))
    p.append(page(6, n, T, fkicker("¿POR QUÉ?") + fbig("NO ESTÁ DEMOSTRADO", 104, R) + line("Estrés, ansiedad, enfado o tristeza: los autores lo proponen como disparador en pacientes vulnerables.") + line("El 1 de enero suman comida, alcohol, frío y poco sueño.") + line("En EE. UU., más muertes cardiacas el 25, el 26 y el 1 de enero (Phillips, Circulation 2004).") + line("El alcohol de fiesta también desencadena arritmias: el «holiday heart».")))
    ficha = (f'<div style="{A};font-size:120px">EN LA GUARDIA</div>'
             + line("Mayor, diabético, «me ha sentado mal la cena»: ECG y troponina antes de llamarlo empacho.", True)
             + line("Más IAMSEST que IAMCEST: el ECG normal no cierra el caso.", True)
             + line("Estudio observacional y sueco: asociación, no causa.")
             + f'<div style="font-size:21px;line-height:1.4;color:{G}">Fuentes: Mohammad MA, et al. BMJ 2018;363:k4811. Phillips DP, et al. Circulation 2004;110:3781-8. Ettinger PO, et al. Am Heart J 1978;95:555-62. Contenido formativo para profesionales sanitarios; no sustituye a los protocolos de tu centro.</div>')
    p.append(page(7, n, T, ficha, cta="Envíaselo a quien esté de guardia"))
    return render(p, os.path.join(OUT, "carrusel-nochebuena"), "nochebuena")

UVAS = [
 ("Las campanadas, en el móvil de alguien, con cuatro segundos de retraso.", "Las uvas, en un bote de muestras. Sin estrenar."),
 ("El turrón del control, que nadie sabe quién trajo.", "El busca, que suena a las 00:01."),
 ("«Feliz año» dicho con mascarilla.", "El primer ECG del año, antes que el primer brindis."),
 ("Brindar con el zumo de la máquina.", "Felicitar a la familia por videollamada desde el pasillo."),
 ("La sala de espera, que se llena a las dos de la mañana.", "Tu cena de Nochevieja: un sándwich a las cuatro."),
 ("Escribir 2026 en el primer informe de 2027.", "Ver amanecer el 1 de enero desde la puerta de Urgencias."),
]

def carrusel_uvas():
    T = "NOCHEVIEJA"; n = 7
    def uva(i, t):
        return f'<div style="display:flex;gap:36px;align-items:center"><div style="flex-shrink:0;width:150px;height:150px;border-radius:50%;background:{K};color:{Y};display:flex;align-items:center;justify-content:center;{A};font-size:84px">{i}</div><div style="font-size:60px;font-weight:800;line-height:1.2">{t}</div></div>'
    p = [page(1, n, T, fkicker("31 DE DICIEMBRE") + fbig("LAS 12 UVAS<br>DE LA GUARDIA", 176) + '<div style="font-size:54px;font-weight:800;line-height:1.2">Doce cosas que solo entiende quien despide el año en Urgencias.</div>', cover=True)]
    for k, (a, b) in enumerate(UVAS):
        last = k == len(UVAS) - 1
        p.append(page(k + 2, n, T, uva(2 * k + 1, a) + f'<div style="height:4px;background:{K}"></div>' + uva(2 * k + 2, b) + (f'<div style="{A};font-size:84px;color:{R}">FELIZ 2027 A LOS DE DENTRO</div>' if last else ""), cta="Etiqueta a tu compañero de Nochevieja" if last else None))
    return render(p, os.path.join(OUT, "carrusel-12-uvas"), "12-uvas")

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "todo"
    if which in ("todo", "historias"):
        for name, bg, blocks, st, src in HISTORIAS:
            story(name, bg, [b for b in blocks if b], st, src)
        # hoja de contacto de las guías
        fs = sorted(f for f in os.listdir(HIST) if f.endswith(".jpg") and ("_guia" in f or not os.path.exists(os.path.join(HIST, f[:-4] + "_guia.jpg"))))
        cols = 6; rows = (len(fs) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * 370 + 10, rows * 650 + 10), "#888888")
        for i, f in enumerate(fs): sheet.paste(Image.open(os.path.join(HIST, f)).resize((360, 640)), (10 + (i % cols) * 370, 10 + (i // cols) * 650))
        sheet.save(os.path.join(OUT, "_historias_sheet.jpg"), quality=88)
    if which in ("todo", "carruseles"):
        carrusel_nochebuena(); carrusel_uvas()
    print("ok")
