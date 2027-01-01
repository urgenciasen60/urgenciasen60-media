"""Kit de historias con sticker (especiales de fiestas): guía en PDF + zip con las imágenes.
python3 tools/guia_stickers_navidad.py"""
import os, subprocess, zipfile, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "borradores", "especiales-navidad"); H = os.path.join(D, "historias")
KIT = os.path.join(D, "kit-stickers"); os.makedirs(KIT, exist_ok=True)

# (archivo, día, hora, sticker, texto exacto del sticker, respuesta correcta / nota)
FICHAS = [
 ("24a-encuesta-guardia", "Jue 24/12", "11:00", "ENCUESTA", "Pregunta: (vacía, ya está en la imagen) · Opciones: «Sí, dentro» / «Esta vez, en casa»", "No publiques luego el porcentaje si hay pocos votos."),
 ("24b-quiz-hora", "Jue 24/12", "19:00", "QUIZ", "Pregunta: «¿A qué hora?» · Opciones: 08:00 / 15:00 / 22:00", "Correcta: 22:00. A las 21:00 sale sola la respuesta (24c)."),
 ("25b-quiz-dia", "Vie 25/12", "18:00", "QUIZ", "Pregunta: «¿Qué día?» · Opciones: 24 dic / 25 dic / 31 dic", "Correcta: 24 dic. A las 21:00 sale sola la respuesta (25c)."),
 ("31a-aviso-uvas", "Jue 31/12", "12:00", "CUENTA ATRÁS", "Nombre: «Las 12 uvas de la guardia» · Fecha: 31/12, 18:00", "Activa «Recordatorio» para que avise a quien la toque."),
 ("31b-quiz-nochevieja", "Jue 31/12", "20:00", "QUIZ", "Pregunta: «¿Más o menos?» · Opciones: Más / Igual / Menos", "Correcta: Menos. A las 21:30 sale sola la respuesta (31c)."),
 ("01a-primer-paciente", "Vie 1/1", "12:00", "PREGUNTAS", "Texto: «Mi primer paciente del año fue…»", "Por la tarde, comparte 3-4 respuestas sin datos identificables sobre la plantilla 01b (ver paso 6)."),
 ("05a-carta-reyes", "Mar 5/1", "12:00", "PREGUNTAS", "Texto: «Queridos Reyes, os pido…»", "Guarda las mejores para la plantilla 06a del día 6."),
 ("05b-encuesta-reyes", "Mar 5/1", "19:00", "ENCUESTA", "Opciones: «Una noche tranquila» / «Un adjunto que me lo explique todo»", ""),
 ("06b-regalo-pdf", "Mié 6/1", "13:00", "ENLACE", "Enlace al PDF de los 15 algoritmos (te lo paso cuando esté cerrado)", "Solo si el PDF está listo y aprobado."),
]
PLANTILLAS = [("01b-plantilla-respuestas", "Vie 1/1", "21:00"), ("06a-plantilla-trajeron", "Mié 6/1", "11:00")]

css = """@page{size:148mm 260mm;margin:10mm}body{font-family:Inter,sans-serif;color:#111;font-size:11pt;line-height:1.4}
h1{font-family:Anton,sans-serif;font-weight:400;font-size:30pt;margin:0 0 4mm;line-height:1}h2{font-size:13pt;margin:6mm 0 2mm}
.band{background:#FFD60A;padding:4mm 5mm;border-radius:3mm;margin-bottom:5mm}.card{display:flex;gap:5mm;border-top:1.2mm solid #111;padding:4mm 0;page-break-inside:avoid}
.card img{width:38mm;border-radius:2mm;border:0.3mm solid #999}.tag{display:inline-block;background:#111;color:#FFD60A;font-weight:800;font-size:9pt;letter-spacing:1px;padding:1mm 2.5mm;border-radius:1.5mm}
.when{font-weight:800;font-size:12pt}.ok{color:#D7141A;font-weight:800}ol{padding-left:5mm}li{margin-bottom:1.5mm}small{color:#4A4A4A}"""
font = os.path.join(ROOT, "tools", "fonts", "anton-latin-400-normal.woff2")
pasos = """<ol>
<li>Descarga el zip en el móvil y guarda las imágenes en la galería (en iPhone: abrir el zip en Archivos → seleccionar → Compartir → Guardar imágenes).</li>
<li>En Instagram, desliza a la derecha desde el inicio para abrir la cámara de historias y elige la imagen <b>limpia</b> (la que no lleva «_guia») de la galería.</li>
<li>Toca el icono de stickers (el cuadrado con la cara sonriente) y elige el tipo que indica cada ficha: Quiz, Encuesta, Preguntas, Cuenta atrás o Enlace.</li>
<li>Escribe el texto y las opciones tal cual aparecen abajo. En el Quiz, toca la opción correcta para marcarla.</li>
<li>Colócalo en el hueco vacío: es el recuadro discontinuo de la imagen «_guia». Ajusta el tamaño con dos dedos.</li>
<li>Comparte en «Tu historia» a la hora indicada.</li>
</ol>
<p><b>Plantillas de respuestas (01b y 06a).</b> En la historia con la caja de preguntas, desliza hacia arriba → «Ver todo» → toca una respuesta → «Compartir respuesta». En el editor, añade la plantilla como foto (sticker «Galería») y colócala de fondo, o pon el fondo amarillo o negro del canal. [Probable: los menús cambian según la versión de Instagram.]</p>
<p><b>Las demás historias</b> (respuestas 24c, 25c, 31c; gracias 24d; hospital 25a; Feliz 2027 31d) salen solas: están programadas.</p>"""

cards = ""
for f, dia, hora, st, txt, nota in FICHAS:
    img = os.path.join(H, f + "_guia.jpg")
    cards += f'<div class="card"><img src="file://{img}"><div><div class="when">{dia} · {hora}</div><span class="tag">{st}</span><p>{html.escape(txt)}</p>{f"<p class=ok>{html.escape(nota)}</p>" if nota else ""}<small>Archivo: {f}.jpg</small></div></div>'
for f, dia, hora in PLANTILLAS:
    img = os.path.join(H, f + "_guia.jpg")
    cards += f'<div class="card"><img src="file://{img}"><div><div class="when">{dia} · {hora}</div><span class="tag">PLANTILLA</span><p>Fondo para compartir las respuestas de la caja de preguntas.</p><small>Archivo: {f}.jpg</small></div></div>'

doc = f'<!doctype html><html><head><meta charset="utf-8"><style>@font-face{{font-family:Anton;src:url("file://{font}")}}{css}</style></head><body><div class="band"><h1>HISTORIAS CON STICKER</h1>Especiales de fiestas · @urgenciasen60<br>9 historias para subir desde la app y 2 plantillas. Los quiz son 3: <b>24b, 25b y 31b</b>.</div><h2>Cómo se hace (una vez)</h2>{pasos}<h2>Una por una</h2>{cards}</body></html>'
hp = os.path.join(KIT, "guia.html"); open(hp, "w").write(doc)
pdf = os.path.join(D, "Guia historias con sticker.pdf")
subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}", "--virtual-time-budget=4000", "file://" + hp], capture_output=True)
os.remove(hp)
zp = os.path.join(D, "Historias con sticker.zip")
with zipfile.ZipFile(zp, "w", zipfile.ZIP_STORED) as z:
    for f, *_ in FICHAS:
        z.write(os.path.join(H, f + ".jpg"), f"publicar/{f}.jpg"); z.write(os.path.join(H, f + "_guia.jpg"), f"referencia/{f}_guia.jpg")
    for f, *_ in PLANTILLAS:
        z.write(os.path.join(H, f + ".jpg"), f"publicar/{f}.jpg")
    z.write(pdf, "Guia historias con sticker.pdf")
os.rmdir(KIT); print(pdf, zp)
