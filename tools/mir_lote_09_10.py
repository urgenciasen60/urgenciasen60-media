"""Cuenta atrás MIR · Ep. 09 y 10: python3 tools/mir_lote_09_10.py <dir_base>. Mismo diseño que el lote 05-08."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mir_ep02 import render, Y
from mir_lote_05_08 import episodio

E = {}
E["09"] = episodio("EP. 09", 32, "17", "18", "DIVERTICULITIS EN LA TC", "¿ANTIBIÓTICO A TODOS?",
 "2 casos MIR: hernia y diverticulitis", [
 dict(texto="Mujer de 84 años con un <b>bulto doloroso en la ingle derecha</b>, por debajo del ligamento inguinal, que <b>no se reduce desde hace 18 horas</b>. Vómitos y sin deposiciones. Piel <b>enrojecida</b> y muy dolorosa sobre el bulto. T 38,1&nbsp;°C, FC 112, leucocitos 17.400/µl, <b>lactato 3,6 mmol/l</b>.",
  pregunta="¿QUÉ HACES?",
  opciones=[("A","Reducción manual con analgesia y, si entra, alta con cirugía programada"),("B","Antibiótico y cirugía urgente, sin demorarla"),("C","Dieta absoluta, sonda nasogástrica y observación 24 h; cirugía si no mejora"),("D","Ecografía de la ingle y cita preferente en Cirugía")],
  ok="B", titulo="HERNIA ESTRANGULADA:<br>CIRUGÍA INMEDIATA",
  explica="Hernia irreductible y dolorosa con vómitos, fiebre, eritema, leucocitosis y lactato alto: sospecha de <b>estrangulación</b>. La WSES indica <b>cirugía inmediata</b> en cuanto se sospecha. Mujer y bulto bajo el ligamento inguinal: probable <b>hernia crural</b>, la que más se estrangula. Toda hernia estrangulada lleva <b>antibiótico</b>.",
  no=[("A","Con sospecha de estrangulación se opera; si el contenido se reduce, hay que comprobar igualmente que el intestino es viable."),("C","Operar pasadas 12-24 h aumenta las complicaciones, la mortalidad y las resecciones intestinales."),("D","Con esta clínica, ninguna prueba ni cita debe retrasar el quirófano.")],
  perla="<b>mujer, hernia crural (sobre todo derecha) y más de 65 años</b> aumentan el riesgo de complicación."),
 dict(texto="Mujer de 54 años, sana, <b>sin inmunodepresión</b>. Dolor en fosa ilíaca izquierda de 2 días. T 37,4&nbsp;°C, FC 86, TA 128/76. <b>Tolera líquidos.</b> Leucocitos 11.200/µl, PCR 64 mg/l. <b>TC: diverticulitis de sigma</b> con pared engrosada y grasa trabeculada, <b>sin gas extraluminal ni absceso</b>.",
  pregunta="¿CUÁL ES LA CONDUCTA MÁS ADECUADA?",
  opciones=[("A","Ingreso, dieta absoluta y antibiótico IV"),("B","Alta con antibiótico oral 7 días: obligatorio en toda diverticulitis"),("C","Alta sin antibiótico, con analgesia y revisión en 7 días, o antes si empeora"),("D","Colonoscopia urgente para descartar un cáncer")],
  ok="C", titulo="NO COMPLICADA:<br>SIN ANTIBIÓTICO",
  explica="Inmunocompetente, diverticulitis <b>no complicada en la TC</b> y sin signos de inflamación sistémica: la WSES <b>recomienda no dar antibiótico</b> (recomendación fuerte, evidencia alta). Sin comorbilidad y si tolera por boca, <b>tratamiento ambulatorio</b> y <b>revisión en 7 días</b>, antes si empeora.",
  no=[("A","Una diverticulitis no complicada que tolera por boca y sin comorbilidad no necesita ingreso ni antibiótico IV."),("B","El antibiótico ya no es obligatorio: en este perfil la guía recomienda no darlo."),("D","No es urgente. Tras una no complicada confirmada por TC, la colonoscopia no es de rutina salvo cribado (50 años o más) u otros datos.")],
  perla="si la TC muestra un absceso, <b>menor de 4-5 cm: antibiótico</b>; <b>mayor: drenaje percutáneo y antibiótico</b>.")],
 'INGLE Y SIGMA:<br><span style="color:'+Y+'">¿QUIRÓFANO O CASA?</span>',
 [("HERNIA QUE NO ENTRA Y DUELE","Fiebre, eritema, vómitos, leucocitosis o lactato alto: sospecha de estrangulación y cirugía inmediata."),
  ("DIVERTICULITIS SIN ANTIBIÓTICO","Solo si es no complicada en la TC, el paciente es inmunocompetente y no hay inflamación sistémica."),
  ("DIVERTICULITIS CON ABSCESO","Menor de 4-5 cm: antibiótico. Mayor: drenaje percutáneo y antibiótico.")],
 "<b>Inmunodeprimido:</b> la WSES lo considera de alto riesgo de que fracase el tratamiento no quirúrgico habitual.",
 "Fuentes: Birindelli A, et al. WSES 2017, hernias complicadas; HerniaSurge Group. Hernia 2018; Sartelli M, et al. WSES 2020, diverticulitis.", cta="Guárdalo para tu próxima guardia",
 portada=("borradores/mir-ep09/assets/tc_diverticulitis.jpg", "Imagen real: diverticulitis aguda no complicada de sigma (otra paciente). Araujo MJ, et al. Cureus 2026 · CC BY 4.0 · recortada, flecha original", "DIVERTICULITIS EN LA TC", "¿ANTIBIÓTICO A TODOS?", 920))

E["10"] = episodio("EP. 10", 28, "19", "20", "24&nbsp;°C Y FC 35", "¿ATROPINA?",
 "2 casos MIR: tóxicos y frío", [
 dict(texto="Varón de 47 años que fumigaba en un <b>invernadero sin protección</b>. Llega sudoroso, con <b>pupilas puntiformes</b>, sialorrea, vómitos, diarrea y <b>fasciculaciones</b>. Crepitantes y sibilancias bilaterales. SatO2 88 %, <b>FC 42, TA 84/50</b>.",
  pregunta="¿QUÉ ANTÍDOTO Y CÓMO?",
  opciones=[("A","Naloxona IV por la miosis y la bradicardia"),("B","Atropina IV en bolos, doblando la dosis cada 5 min hasta secar el tórax, y pralidoxima"),("C","Atropina 1 mg IV y repetir solo si persiste la miosis"),("D","Fisostigmina IV")],
  ok="B", titulo="SÍNDROME COLINÉRGICO:<br>ATROPINA HASTA SECAR",
  explica="Miosis, secreciones, broncorrea, bradicardia y fasciculaciones tras usar un plaguicida: <b>organofosforado</b>. Oxígeno y vía aérea, <b>atropina 1-3 mg IV</b> y, si a los 5 min no mejora, <b>el doble</b>, hasta <b>tórax seco, FC &gt; 80 y PAS &gt; 80</b>. <b>Pralidoxima 2 g IV en 20-30 min</b> y después en perfusión. Protégete y reduce la absorción.",
  no=[("A","La naloxona revierte opioides; el sudor, la broncorrea y las fasciculaciones no son de opioide."),("C","La miosis tarda en revertir y no sirve de objetivo: se titula por el tórax, la FC y la PA."),("D","La fisostigmina inhibe la colinesterasa: sumaría más acetilcolina.")],
  perla="<b>la taquicardia no contraindica la atropina</b>. Vigila la fuerza del cuello: si flojea, puede llegar el <b>síndrome intermedio</b> con fallo respiratorio."),
 dict(texto="Varón de 81 años encontrado en el suelo de su casa, sin calefacción, tras toda la noche. <b>Inconsciente</b>, respira y tiene pulso. <b>Temperatura central 24&nbsp;°C</b> (termómetro de baja lectura), <b>FC 35, TA 82/50</b>. ECG en la portada: bradicardia de la unión con <b>ondas&nbsp;J</b>.",
  pregunta="¿CUÁL ES LA ACTITUD?",
  opciones=[("A","Atropina IV y marcapasos transcutáneo por la bradicardia"),("B","Moverlo con cuidado y en horizontal, evitar que pierda más calor y trasladarlo a un centro con ECMO"),("C","Adrenalina en perfusión hasta una TAS &gt; 90"),("D","Mantas, recalentamiento pasivo y observación en planta")],
  ok="B", titulo="HIPOTERMIA INESTABLE:<br>CENTRO CON ECMO",
  explica="Temperatura &lt; 30&nbsp;°C, <b>TAS &lt; 90</b> y <b>FC &lt; 45</b>: para el ERC 2025 son criterios de <b>traslado directo a un centro con ECMO</b> para recalentar. Manejo suave y <b>en horizontal</b>: los movimientos bruscos pueden desencadenar una arritmia y la parada.",
  no=[("A","La bradicardia de la hipotermia no responde a la atropina, el marcapasos no suele estar indicado y revierte al recalentar."),("C","Por debajo de 30&nbsp;°C la adrenalina se acumula y puede hacer más daño que beneficio."),("D","Con estos datos, el riesgo de parada es alto: no es un paciente de planta.")],
  perla="las <b>ondas J (de Osborn)</b> son típicas, pero no exclusivas de la hipotermia. Mide siempre la temperatura central.")],
 'BRADICARDIA:<br><span style="color:'+Y+'">¿ATROPINA SÍ O NO?</span>',
 [("ORGANOFOSFORADO: SÍ","Dosis dobles cada 5 min hasta tórax seco, FC &gt; 80 y PAS &gt; 80. Oxima a todo paciente sintomático que necesite atropina (OMS)."),
  ("HIPOTERMIA: NO","La bradicardia no responde a la atropina y revierte al recalentar; el marcapasos no suele estar indicado."),
  ("¿CENTRO CON ECMO?","FC &lt; 45, TAS &lt; 90, arritmia ventricular, temperatura &lt; 30&nbsp;°C o parada (ERC 2025).")],
 "<b>Hipotérmico en parada:</b> si la FV sigue tras 3 descargas, no más hasta superar 30&nbsp;°C. Adrenalina a partir de 30&nbsp;°C, y entre 30 y 35&nbsp;°C, cada 6-10 min. <b>SVA completo: Guía 02</b> del perfil.",
 "Fuentes: Eddleston M, et al. Lancet 2008; Lott C, et al. ERC 2025, circunstancias especiales; Paal P, et al. Scand J Trauma Resusc Emerg Med 2016.", cta="Envíaselo a tu R1",
 portada=("borradores/mir-ep10/assets/ecg_osborn.jpg", "Imagen real: hipotermia a 24&nbsp;°C, bradicardia de la unión con ondas J (flechas). Forlemu AN, et al. Cureus 2021 · CC BY · recortada", "24&nbsp;°C Y FC 35", "¿ATROPINA?", 1000))

if __name__ == "__main__":
    base = os.path.abspath(sys.argv[1])
    for n, P in E.items():
        print(render(P, os.path.join(base, f"mir-ep{n}"), f"urgenciasen60-mir-ep{n}"))
