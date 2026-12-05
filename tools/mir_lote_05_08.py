"""Cuenta atrás MIR · Ep. 05 a 08: python3 tools/mir_lote_05_08.py <dir_base>. Sin imagen. Mismo diseño que ep. 04."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mir_ep02 import page, opts, sol, render, LOGO, A, MG, Y, K, R, G, W

def card(t, x):
    return f'<div style="background:{W};color:{K};padding:20px 24px"><div style="{A};font-size:36px;color:{MG};margin-bottom:6px">{t}</div><div style="font-size:28px;line-height:1.38">{x}</div></div>'

def episodio(ep, dias, c1, c2, hook, hook_y, tema, casos, clave_titulo, clave_cards, clave_extra, fuentes, cta="Guárdalo para el repaso", portada=None):
    P = []
    P.append(page(f'''<div style="display:flex;gap:26px;align-items:center"><img src="{LOGO}" style="width:150px;height:150px">
<div style="border:5px solid {Y};padding:12px 24px"><div style="color:{Y};font-size:26px;font-weight:800;letter-spacing:4px;line-height:1.2;margin-bottom:12px">FALTAN</div><div style="{A};font-size:64px;line-height:1.1">{dias} DÍAS</div></div></div>
<div style="{A};font-size:124px;line-height:1.06">{hook}</div>
<div style="{A};font-size:88px;color:{Y};line-height:1.08">{hook_y}</div>
<div style="font-size:34px;font-weight:500">{tema}</div>''', f"{ep} · CASOS {c1}-{c2}", "Responde y desliza →", green=True))
    if portada and os.path.exists(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), portada[0])):
        src, credito, h1, h2 = portada[:4]; anch = portada[4] if len(portada) > 4 else 1000
        src = "file://" + os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), src)
        P[0] = page(f'''<div style="display:flex;gap:26px;align-items:center"><img src="{LOGO}" style="width:120px;height:120px">
<div style="border:5px solid {Y};padding:10px 24px"><div style="color:{Y};font-size:24px;font-weight:800;letter-spacing:4px;line-height:1.2;margin-bottom:8px">FALTAN</div><div style="{A};font-size:52px;line-height:1.1">{dias} DÍAS</div></div></div>
<div style="margin:0 -40px"><img src="{src}" style="width:{anch}px;display:block;margin:0 auto;border-radius:6px"><div style="font-size:18px;color:#CFE3D9;margin-top:8px">{credito}</div></div>
<div style="{A};font-size:88px;line-height:1.08">{h1}</div>
<div style="{A};font-size:70px;color:{Y};line-height:1.08">{h2}</div>
<div style="font-size:32px;font-weight:500">{tema}</div>''', f"{ep} · CASOS {c1}-{c2}", "Responde y desliza →", green=True)
    def caso(n, c, pos):
        return page(f'''<div style="font-size:31px;line-height:1.42">{c["texto"]}</div>
<div style="{A};font-size:44px">{c["pregunta"]}</div>
{opts(c["opciones"], 29)}''', f"CASO {n} · {pos}/7", "Comenta A, B, C o D y desliza →")
    def solucion(n, c, pos):
        return page(sol(c["ok"], c["titulo"], c["explica"], c["no"], c["perla"]), f"SOLUCIÓN {n} · {pos}/7", "Desliza →")
    P.append(caso(c1, casos[0], 2))
    P.append(page(f'''<img src="{LOGO}" style="width:110px;height:110px">
<div style="{A};font-size:190px;line-height:.98">¿A, B, C<br>O D?</div>
<div style="{A};font-size:58px">ESCRÍBELO EN COMENTARIOS <span style="color:{Y}">ANTES DE DESLIZAR</span></div>
<div style="font-size:32px;font-weight:500">Sin trampas: la solución está en la siguiente.</div>''', ep, "3/7 · Desliza →", green=True))
    P.append(solucion(c1, casos[0], 4)); P.append(caso(c2, casos[1], 5)); P.append(solucion(c2, casos[1], 6))
    P.append(page(f'''<div style="{A};font-size:80px;line-height:1.05">{clave_titulo}</div>
<div style="display:flex;flex-direction:column;gap:16px">{"".join(card(t, x) for t, x in clave_cards)}</div>
<div style="background:{Y};color:{K};padding:20px 26px;font-size:28px;line-height:1.4">{clave_extra}</div>
<div style="font-size:18px;line-height:1.4;color:#CFE3D9">{fuentes} Casos de elaboración propia. Contenido formativo; no sustituye a los protocolos de tu centro.</div>''', "CLAVE MIR · 7/7", cta, green=True))
    return P

E = {}
E["05"] = episodio("EP. 05", 48, "09", "10", "SODIO 112 Y CONVULSIONA", "¿QUÉ SUERO Y A QUÉ RITMO?",
 "2 casos MIR de sodio y potasio", [
 dict(texto="Mujer de 68 años en tratamiento con <b>hidroclorotiazida</b>. Dos días de vómitos y confusión. En Urgencias sufre una <b>crisis convulsiva</b> y queda con <b>Glasgow 8</b>. Glucemia 104 mg/dl. <b>Na 112 mmol/l.</b>",
  pregunta="¿QUÉ HACES PRIMERO?",
  opciones=[("A","Suero salino 0,9 %, 1.000 ml en la primera hora"),("B","Salino hipertónico al 3 %, 150 ml en 20 min, y repetir según el sodio y la clínica"),("C","Restricción hídrica y control del sodio en 6 horas"),("D","Tolvaptán oral y observación")],
  ok="B", titulo="HIPONATREMIA CON SÍNTOMAS<br>GRAVES: SALINO AL 3 %",
  explica="Con convulsión y coma se trata ya, sea cual sea la causa: <b>150 ml de salino al 3 % en 20 min</b>, repetidos hasta que el sodio suba <b>unos 5 mmol/l</b> o mejoren los síntomas. Alcanzado el objetivo, se suspende el hipertónico y se retira la tiazida.",
  no=[("A","El salino 0,9 % no es el tratamiento de una hiponatremia con síntomas graves."),("C","La restricción hídrica es demasiado lenta para un edema cerebral."),("D","El vaptán no es un tratamiento de urgencia y puede corregir demasiado rápido.")],
  perla="techo de <b>10 mmol/l en las primeras 24 h</b> y 8 mmol/l en cada día siguiente."),
 dict(texto="Varón de 71 años que toma <b>furosemida</b>, con diarrea desde hace 5 días y gran debilidad. <b>K 2,3 mmol/l</b> y magnesio bajo. ECG: descenso del ST, ondas U y <b>extrasístoles ventriculares frecuentes</b>.",
  pregunta="¿CUÁL ES LA CONDUCTA CORRECTA?",
  opciones=[("A","Una ampolla de cloruro potásico en bolo directo"),("B","Cloruro potásico oral y alta con control en su centro de salud"),("C","Cloruro potásico IV diluido en salino, con monitor, y reponer a la vez el magnesio"),("D","Cloruro potásico diluido en glucosado al 5 %, sin monitorizar")],
  ok="C", titulo="HIPOPOTASEMIA GRAVE:<br>IV, MONITOR Y MAGNESIO",
  explica="K &lt; 2,5 mmol/l con alteraciones del ECG. Reposición <b>IV diluida en salino 0,9 %</b>, con monitorización. Por vía periférica, en general hasta <b>20 mmol/h</b>; ritmos mayores, según protocolo y con monitor. Repón <b>magnesio, 1-2 g IV</b>: sin él, el potasio no remonta.",
  no=[("A","El potasio nunca se administra en bolo directo fuera de protocolos de parada."),("B","Con arritmias y K 2,3 no basta la vía oral ni cabe el alta."),("D","La glucosa estimula la insulina y puede bajar más el potasio al inicio.")],
  perla="repite el potasio a las <b>2-4 horas</b> y vigila el ECG mientras repones.")],
 'SODIO Y POTASIO:<br><span style="color:'+Y+'">LAS CIFRAS DE LA GUARDIA</span>',
 [("SODIO CON SÍNTOMAS GRAVES","Salino 3 % 150 ml en 20 min. Objetivo inicial: +5 mmol/l. Máximo 10 en 24 h."),
  ("SI TE PASAS","Suspende el tratamiento. Con un experto, valora glucosado 10 ml/kg en 1 h y desmopresina 2 µg IV."),
  ("POTASIO GRAVE","K &lt; 2,5 o síntomas: IV en salino, monitor y magnesio 1-2 g IV.")],
 "<b>En el ECG de la hipopotasemia:</b> T aplanada, descenso del ST, onda U y QT-U largo.",
 "Fuentes: Spasovski G, et al. Eur J Endocrinol 2014; ERC 2025, circunstancias especiales; guías de urgencias de la Clínica Universidad de Navarra (2018) y del Parc Taulí.", cta="Guárdalo para tu próxima guardia",
 portada=("borradores/mir-ep05/assets/ecg_hipok.jpg", "Imagen real de hipopotasemia (otro paciente): Sameer S, et al. Cureus 2025 · CC BY 4.0 · V2, V3, V5 y V6 · recortada", "K 2,3 Y DIARREA", "¿CÓMO LO REPONES?"))

E["06"] = episodio("EP. 06", 45, "11", "12", "TA 82/54 Y PULMONES LIMPIOS", "¿LE PONES NITROGLICERINA?",
 "2 casos MIR de infarto con elevación del ST", [
 dict(texto="Varón de 62 años con dolor opresivo de 1 hora. <b>Elevación del ST en II, III y aVF.</b> TA 82/54, FC 58, <b>ingurgitación yugular</b> y <b>auscultación pulmonar limpia</b>.",
  pregunta="¿QUÉ ES LO MÁS ADECUADO?",
  opciones=[("A","Nitroglicerina sublingual, morfina y activar el código infarto"),("B","Furosemida IV por la ingurgitación yugular y activar el código infarto"),("C","Seriar troponina y ECG antes de activar el código infarto"),("D","Derivaciones V3R-V4R, bolo de salino y activar el código infarto")],
  ok="D", titulo="INFARTO INFERIOR CON<br>VENTRÍCULO DERECHO",
  explica="Hipotensión, yugulares llenas y pulmones limpios: <b>infarto de ventrículo derecho</b>. Un ST elevado <b>≥ 1 mm en V4R</b> lo apoya. Depende de la precarga: <b>bolo de salino</b> y reevaluar; sin nitratos. La prioridad es la <b>reperfusión</b> (ICP primaria).",
  no=[("A","Nitratos y opiáceos reducen la precarga y pueden hundir la tensión."),("B","El diurético vacía un ventrículo que necesita llenado."),("C","Con elevación del ST y clínica compatible no se espera a la troponina.")],
  perla="si sigue hipotenso tras optimizar el volumen, <b>noradrenalina</b>; no sigas cargando líquido sin respuesta."),
 dict(texto="Mujer de 78 años, <b>infarto anterior con elevación del ST</b> de 2 horas, en un hospital sin hemodinámica. TA 138/80, sin contraindicaciones. El traslado permitiría la angioplastia en <b>160 minutos</b>.",
  pregunta="¿QUÉ ESTRATEGIA ELIGES?",
  opciones=[("A","Fibrinólisis con tenecteplasa a mitad de dosis, tratamiento antitrombótico y traslado"),("B","Traslado para angioplastia primaria sin administrar fibrinolítico"),("C","Fibrinólisis y dejarla ingresada en planta del mismo hospital"),("D","Seriar troponina y decidir en 3 horas")],
  ok="A", titulo="MÁS DE 120 MINUTOS:<br>FIBRINÓLISIS Y TRASLADO",
  explica="Si la angioplastia primaria no es posible en <b>120 minutos</b>, se fibrinolisa. Con <b>más de 75 años</b> se debe considerar <b>media dosis de tenecteplasa</b>. Se asocia AAS, clopidogrel y enoxaparina, y se traslada a un centro con hemodinámica.",
  no=[("B","160 minutos supera el límite: se pierde miocardio por el camino."),("C","Tras fibrinolizar hay que trasladar: la coronariografía sigue siendo necesaria."),("D","El diagnóstico es electrocardiográfico; esperar retrasa la reperfusión.")],
  perla="si la fibrinólisis funciona, coronariografía <b>entre 2 y 24 h</b>; si fracasa, <b>ICP de rescate</b> cuanto antes.")],
 'INFARTO CON ST:<br><span style="color:'+Y+'">TRES DECISIONES</span>',
 [("¿INFERIOR?","Pide V3R y V4R. Si hay afectación derecha, evita los nitratos."),
  ("¿HAY HEMODINÁMICA EN 120 MIN?","Sí: angioplastia primaria. No: fibrinólisis y traslado."),
  ("¿HA FIBRINOLIZADO?","Éxito: coronariografía en 2-24 h. Fracaso: rescate sin demora.")],
 "<b>ECG:</b> interprétalo en los primeros 10 minutos. Si sospechas infarto posterior, añade V7-V9.",
 "Fuentes: Byrne RA, et al. Guía ESC 2023 de síndromes coronarios agudos; Nägele MP, Flammer AJ. Curr Heart Fail Rep 2022 (ventrículo derecho).", cta="Envíaselo a tu R1",
 portada=("borradores/mir-ep06/assets/ecg_inferior.jpg", "Imagen real de infarto inferoposterior (otro paciente): Fadah K, et al. Cureus 2021 · CC BY · II, III, aVL y aVF · recortada", "TA 82/54", "¿NITROGLICERINA?"))

E["07"] = episodio("EP. 07", 41, "13", "14", "PEOR CEFALEA DE SU VIDA, TC NORMAL", "¿ALTA?",
 "2 casos MIR: hemorragia subaracnoidea e ictus", [
 dict(texto="Mujer de 46 años con <b>cefalea explosiva</b>, máxima en menos de un minuto, que empezó <b>hace 14 horas</b>. Exploración neurológica normal. <b>TC craneal sin contraste: normal.</b>",
  pregunta="¿CUÁL ES EL SIGUIENTE PASO?",
  opciones=[("A","Alta con analgesia: la TC descarta el sangrado"),("B","Triptán y observación 2 horas"),("C","Punción lumbar"),("D","Cita preferente en Neurología")],
  ok="C", titulo="TC NORMAL PASADAS 6 HORAS:<br>PUNCIÓN LUMBAR",
  explica="La sensibilidad de la TC cae con las horas. En la cohorte canadiense fue del <b>100 % antes de las 6 h</b> y del <b>85,7 % después</b>. Pasadas 6 h o con déficit neurológico, una TC negativa se completa con <b>punción lumbar</b>.",
  no=[("A","A las 14 h, una TC normal no descarta la hemorragia subaracnoidea."),("B","Que el dolor ceda con tratamiento no excluye un sangrado."),("D","El resangrado precoz no espera a una cita.")],
  perla="la cifra del 100 % exige TC moderna, antes de 6 h y leída por un radiólogo experto."),
 dict(texto="Varón de 70 años, <b>afasia y hemiplejia derecha</b> desde hace 2 horas (escala RACE 7). Toma <b>apixabán</b>, última dosis hace 3 horas. TA 160/90, glucemia 110. TC sin hemorragia. <b>Angio-TC: oclusión del segmento M1.</b>",
  pregunta="¿QUÉ TRATAMIENTO INDICAS?",
  opciones=[("A","Alteplasa y esperar 1 hora a ver la respuesta"),("B","Trombectomía mecánica sin demora"),("C","Ácido acetilsalicílico e ingreso en planta"),("D","Ninguno: la anticoagulación contraindica la reperfusión")],
  ok="B", titulo="GRAN VASO Y ANTICOAGULADO:<br>TROMBECTOMÍA",
  explica="El anticoagulante directo en las <b>últimas 48 h</b> contraindica, en general, la trombólisis IV, pero <b>no la trombectomía</b>. Oclusión de gran vaso a las 2 h: traslado o sala de intervencionismo ya.",
  no=[("A","Está anticoagulado; además, nunca se espera la respuesta para pedir trombectomía."),("C","Deja sin reperfusión una oclusión tratable."),("D","Contraindica el fibrinolítico, no el tratamiento endovascular.")],
  perla="la trombectomía llega <b>hasta las 24 h</b> en pacientes seleccionados por imagen.")],
 'CABEZA:<br><span style="color:'+Y+'">SANGRADO Y GRAN VASO</span>',
 [("REGLA DE OTTAWA: ¿PIDO TC?","Cefalea aguda con máximo en menos de 1 h, Glasgow 15 y sin déficit focal. <b>Con un solo criterio, TC:</b> edad ≥ 40, dolor o rigidez de nuca, pérdida de consciencia presenciada, inicio con esfuerzo, cefalea en trueno o flexión cervical limitada. <b>Sin ninguno, se descarta HSA.</b> No vale tras TCE reciente, con HSA, aneurisma o tumor previos, ni en cefalea recurrente idéntica."),
  ("HSA CONFIRMADA","Nimodipino 60 mg enteral cada 4 h y tratar el aneurisma, a poder ser en 24 h."),
  ("ICTUS","Glucemia, hora de inicio, TC y angio-TC. RACE ≥ 5: piensa en gran vaso.")],
 "<b>Código ictus completo</b> (tiempos, presión arterial y dosis): <b>Ficha 10</b> del perfil.",
 "Fuentes: Hoh BL, et al. Stroke 2023; Perry JJ, et al. BMJ 2011; Estrategia en Ictus del SNS 2024; ESO 2021; ESO-ESMINT 2019.", cta="Guárdalo para tu próxima guardia",
 portada=("borradores/mir-ep07/assets/tc_normal.jpg", "Imagen real de TC craneal normal (otro paciente): Renga V. Case Rep Neurol Med 2025 · CC BY · recortada", "PEOR CEFALEA, TC NORMAL", "¿ALTA?", 700))

E["08"] = episodio("EP. 08", 38, "15", "16", "ASMA QUE YA NO PITA", "¿ESTÁ MEJORANDO?",
 "2 casos MIR: asma grave y neumotórax", [
 dict(texto="Mujer de 28 años con crisis de asma. Tras las nebulizaciones está <b>somnolienta</b>, con <b>silencio auscultatorio</b>, SatO2 89 % con oxígeno, FC 118 y <b>PaCO2 48 mmHg</b>.",
  pregunta="¿CÓMO LO INTERPRETAS?",
  opciones=[("A","Riesgo vital: avisar a UCI, preparar la intubación y seguir el tratamiento"),("B","Mejoría: han desaparecido las sibilancias"),("C","VMNI en planta y gasometría a las 6 horas"),("D","Benzodiacepina para disminuir el trabajo respiratorio")],
  ok="A", titulo="SILENCIO Y PaCO2 ALTA:<br>RIESGO VITAL",
  explica="Sin ruido porque <b>no entra aire</b>. La PaCO2 alta y la somnolencia indican <b>agotamiento</b>. Avisar a UCI, preparar la vía aérea y mantener broncodilatadores nebulizados, corticoide sistémico y <b>sulfato de magnesio 2 g IV en 20 min</b>.",
  no=[("B","El silencio auscultatorio es un signo de gravedad extrema."),("C","Con bajo nivel de consciencia no se puede demorar el control de la vía aérea."),("D","Sedar sin vía aérea asegurada deprime la ventilación.")],
  perla="en una crisis, una <b>PaCO2 «normal»</b> ya es mala señal: el paciente debería estar hiperventilando."),
 dict(texto="Varón de 21 años, delgado, no fumador y sin enfermedad pulmonar. Dolor pleurítico desde ayer, hoy casi asintomático. SatO2 98 %, FC 76, TA 122/74. <b>Rx: neumotórax derecho de 3 cm.</b>",
  pregunta="¿QUÉ MANEJO ES ACEPTABLE?",
  opciones=[("A","Drenaje torácico obligatorio porque supera los 2 cm"),("B","Toracoscopia urgente en el primer episodio"),("C","Descompresión inmediata con aguja"),("D","Observación y revisión precoz, con instrucciones de alarma")],
  ok="D", titulo="PRIMARIO Y SIN APENAS<br>SÍNTOMAS: CONSERVADOR",
  explica="Neumotórax <b>espontáneo primario</b>, estable y con pocos síntomas. La guía BTS 2023 admite el <b>manejo conservador sea cual sea el tamaño</b>, con seguimiento ambulatorio cada 2-4 días y acceso rápido si empeora.",
  no=[("A","El tamaño ya no obliga por sí solo a drenar."),("B","La cirugía no es de entrada en un primer episodio habitual."),("C","La descompresión urgente es para el neumotórax a tensión.")],
  perla="si hace falta intervenir, hay opciones antes del tubo grueso: <b>dispositivo ambulatorio</b> o <b>aspiración</b>.")],
 'TÓRAX:<br><span style="color:'+Y+'">CUÁNDO NO ESPERAR</span>',
 [("ASMA DE RIESGO VITAL","PaCO2 &gt; 45, bradicardia, bradipnea, silencio o bajo nivel de consciencia: UCI."),
  ("NEUMOTÓRAX DE ALTO RIESGO","Inestable, hipoxemia importante, bilateral, pulmón enfermo, ≥ 50 años muy fumador o hemoneumotórax."),
  ("A TENSIÓN","Es un diagnóstico clínico: descomprime sin esperar la radiografía.")],
 "<b>Crisis de asma completa</b> (dosis de la primera hora y alta o ingreso): <b>Ficha 03</b> del perfil.",
 "Fuentes: GEMA 5.5 (2025); Roberts ME, et al. BTS Guideline for pleural disease. Thorax 2023.", cta="Envíaselo a tu R1",
 portada=("borradores/mir-ep08/assets/rx_neumotorax.jpg", "Imagen real de neumotórax apical izquierdo (otro paciente): Shakhloul M, Amer A. Cureus 2025 · CC BY 4.0 · recortada", "NEUMOTÓRAX DE 3 CM", "¿HAY QUE DRENAR?", 760))

if __name__ == "__main__":
    base = os.path.abspath(sys.argv[1])
    for n, P in E.items():
        print(render(P, os.path.join(base, f"mir-ep{n}"), f"urgenciasen60-mir-ep{n}"))
