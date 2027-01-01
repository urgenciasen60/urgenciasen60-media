"""Cuenta atrás MIR · Ep. 11 y 12: python3 tools/mir_lote_11_12.py <dir_base>. Mismo diseño que los ep. 05-08.
Portadas con imagen real CC BY si el archivo existe en assets/; si no, portada de texto."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mir_lote_05_08 import episodio, Y
from mir_ep02 import render

E = {}
E["11"] = episodio("EP. 11", 25, "21", "22", "K 7,2 Y ANÚRICO", "¿DIÁLISIS YA?",
 "2 casos MIR: diálisis urgente y lisis tumoral", [
 dict(texto="Varón de 76 años con ERC que toma <b>enalapril y espironolactona</b>. Cuatro días de diarrea y <b>anuria</b> pese a reponer volumen. <b>K 7,6 mmol/l</b>, pH 7,12, HCO<sub>3</sub> 11 mmol/l. ECG: <b>QRS ancho y T picudas</b>. Tras gluconato cálcico, insulina con glucosa y salbutamol, el potasio sigue en <b>7,2</b>.",
  pregunta="¿QUÉ HACES AHORA?",
  opciones=[("A","Furosemida IV a dosis altas y repetir el potasio en 6 horas"),("B","Captor de potasio oral y esperar a que haga efecto"),("C","Hemodiálisis urgente, sin retirar las medidas puente ni el monitor"),("D","Esperar: la creatinina todavía no indica diálisis")],
  ok="C", titulo="HIPERPOTASEMIA REFRACTARIA<br>Y ANURIA: DIÁLISIS",
  explica="Un trastorno de líquidos, electrolitos o equilibrio ácido-base que <b>amenaza la vida</b> es indicación de diálisis urgente. El calcio solo protege el miocardio; la insulina y el salbutamol meten el potasio en la célula de forma transitoria. Sin diuresis, <b>solo la diálisis lo saca</b>.",
  no=[("A","Sin diuresis, el diurético no elimina potasio."),("B","Los captores ayudan, pero no sustituyen a la diálisis en una emergencia con anuria."),("D","Indican la diálisis urgente las complicaciones, no una cifra de creatinina.")],
  perla="la decisión se toma con el contexto clínico y la <b>tendencia</b> de la analítica, no con un umbral aislado de urea o creatinina."),
 dict(texto="Varón de 31 años con <b>linfoma de Burkitt</b>. Empezó la quimioterapia hace 48 horas. Consulta por náuseas y orina escasa, sin calambres ni tetania. Creatinina 2,4 mg/dl (basal 0,9). <b>K 6,3 mmol/l, fósforo 7,8 mg/dl, calcio 6,9 mg/dl, ácido úrico 13,5 mg/dl.</b> ECG sin alteraciones.",
  pregunta="¿CUÁL ES LA ACTITUD CORRECTA?",
  opciones=[("A","Bicarbonato IV para alcalinizar la orina y alopurinol"),("B","Sueroterapia IV intensa con balance estricto, rasburicasa, tratar la hiperpotasemia y monitor; diálisis si no responde"),("C","Gluconato cálcico IV hasta normalizar el calcio"),("D","Restringir líquidos por la insuficiencia renal y furosemida")],
  ok="B", titulo="LISIS TUMORAL CLÍNICA:<br>SUERO Y RASBURICASA",
  explica="Dos o más alteraciones (urato, potasio, fósforo, calcio) tras la quimioterapia definen la lisis tumoral; con fracaso renal es <b>clínica</b> (Cairo-Bishop). Hidratación IV intensa y <b>rasburicasa 0,2 mg/kg</b>, que degrada el ácido úrico ya formado. La hiperpotasemia se trata como siempre; diálisis si no hay respuesta.",
  no=[("A","No se recomienda alcalinizar: favorece el depósito de fosfato cálcico. El alopurinol no elimina el urato ya formado."),("C","La hipocalcemia sin síntomas no se corrige: el calcio puede precipitar con el fósforo."),("D","Restringir líquidos empeora el daño renal por urato.")],
  perla="la rasburicasa está <b>contraindicada en el déficit de G6PD</b> (hemólisis y metahemoglobinemia).")],
 '¿CUÁNDO<br><span style="color:'+Y+'">DIALIZAR?</span>',
 [("DIÁLISIS URGENTE","Hiperpotasemia o acidosis graves y edema pulmonar que no responden, complicaciones urémicas e intoxicaciones dializables (metanol, etilenglicol, salicilatos, metformina)."),
  ("LISIS TUMORAL (CAIRO-BISHOP)","Dos o más, de 3 días antes a 7 después del tratamiento: ácido úrico ≥ 8 mg/dl, K ≥ 6, fósforo ≥ 4,5 mg/dl, calcio ≤ 7 mg/dl (o cambio del 25 %). Clínica si además hay creatinina ≥ 1,5 veces el límite, arritmia o convulsión."),
  ("EN LA LISIS TUMORAL, NO","Alcalinizar la orina ni tratar la hipocalcemia sin síntomas.")],
 "<b>Hiperpotasemia completa</b> (calcio, insulina y salbutamol): <b>Ficha 02</b> del perfil.",
 "Fuentes: KDIGO AKI 2012; Ortiz A, et al. Nefrología 2023; Cairo MS, Bishop M. Br J Haematol 2004; Coiffier B, et al. J Clin Oncol 2008; Jones GL, et al. Br J Haematol 2015.", cta="Guárdalo para tu próxima guardia",
 portada=("borradores/mir-ep11/assets/ecg_hiperk.jpg", "Imagen real de hiperpotasemia (otro paciente, K 8,5): Naz A, et al. Cureus 2021 · CC BY 4.0 · recortada", "K 7,2 Y ANÚRICO", "¿DIÁLISIS YA?"))

E["12"] = episodio("EP. 12", 16, "23", "24", "TA DISTINTA EN CADA BRAZO", "¿CÓDIGO INFARTO?",
 "2 casos MIR: disección aórtica e isquemia arterial aguda", [
 dict(texto="Varón de 64 años, hipertenso. Dolor torácico brusco, <b>desgarrador</b>, que pasa a la espalda. <b>TA 168/96 en el brazo derecho y 132/80 en el izquierdo.</b> Soplo diastólico aórtico. ECG sin elevación del ST. Angio-TC: <b>flap intimal en la aorta ascendente y en la descendente</b>.",
  pregunta="¿QUÉ HACES?",
  opciones=[("A","AAS, ticagrelor y heparina; activar el código infarto"),("B","Betabloqueante IV, analgesia y cirugía cardíaca urgente"),("C","Prótesis endovascular (TEVAR) urgente"),("D","Tratamiento médico en planta y TC de control en 7 días")],
  ok="B", titulo="DISECCIÓN TIPO A:<br>CONTROL Y QUIRÓFANO",
  explica="El flap en la aorta ascendente la hace <b>tipo A</b>: valoración e <b>intervención quirúrgica inmediata</b>. Mientras, betabloqueante IV (labetalol o esmolol) con objetivo de <b>PAS &lt; 120 mmHg y FC ≤ 60 lpm</b>, analgesia, vía arterial y monitor.",
  no=[("A","No es un síndrome coronario: antiagregar y anticoagular una disección es peligroso."),("C","El TEVAR es de primera línea en la tipo B complicada, no en la tipo A."),("D","Sin cirugía, la mortalidad de la tipo A es mucho mayor.")],
  perla="la diferencia de presión entre brazos y un soplo de insuficiencia aórtica nuevo son <b>datos de alto riesgo</b>: piensa en la aorta antes de antiagregar."),
 dict(texto="Mujer de 79 años con <b>fibrilación auricular</b>; dejó el anticoagulante hace un mes. Dolor <b>brusco</b> en la pierna derecha desde hace 4 horas. Pierna fría y pálida. Pulso femoral presente; poplíteo y distales, ausentes. <b>Hipoestesia hasta el tobillo</b> y debilidad leve para la flexión dorsal del pie. Doppler: sin señal arterial en el pie; señal venosa presente.",
  pregunta="¿QUÉ HACES?",
  opciones=[("A","AAS, analgesia y eco-Doppler programado en 24-48 horas"),("B","Heparina IV, analgesia y revascularización urgente"),("C","Fibrinólisis sistémica IV con alteplasa"),("D","Amputación primaria")],
  ok="B", titulo="RUTHERFORD IIb:<br>REVASCULARIZAR YA",
  explica="Inicio brusco con FA sin anticoagular: <b>embolia arterial</b>. La hipoestesia más allá de los dedos y la debilidad la sitúan en <b>Rutherford IIb</b> (amenaza inmediata). Heparina, analgesia y <b>revascularización urgente</b>; la prueba de imagen, solo si no la retrasa.",
  no=[("A","Con déficit neurológico, esperar 24-48 horas es perder la pierna."),("C","La trombólisis en la isquemia aguda es dirigida por catéter y, en el grado IIb, solo si empieza sin demora; nunca sistémica."),("D","La amputación primaria es para el grado III: parálisis, anestesia profunda y sin Doppler arterial ni venoso.")],
  perla="tras revascularizar, vigila el <b>síndrome compartimental</b>: si aparece, fasciotomía.")],
 'AORTA Y PIERNA:<br><span style="color:'+Y+'">EL RELOJ CORRE</span>',
 [("DISECCIÓN: ¿A O B?","Tipo A (aorta ascendente): cirugía urgente. Tipo B no complicada: tratamiento médico. Tipo B complicada (rotura, malperfusión, dolor o HTA refractarios): TEVAR."),
  ("CONTROL INICIAL","Betabloqueante IV (labetalol o esmolol): PAS &lt; 120 mmHg y FC ≤ 60 lpm, con buena analgesia. Angio-TC de cuello a pelvis."),
  ("ISQUEMIA AGUDA (RUTHERFORD)","I: viable. IIa: hipoestesia solo en los dedos, sin déficit motor. IIb: más allá de los dedos o debilidad: revascularizar ya. III: parálisis y sin Doppler: irreversible.")],
 "<b>Las 6 P:</b> dolor, palidez, ausencia de pulso, frialdad, parestesias y parálisis. Rara vez aparecen las seis.",
 "Fuentes: Mazzolai L, et al. Guía ESC 2024 de enfermedad arterial periférica y aórtica; Björck M, et al. Guía ESVS 2020 de isquemia aguda de las extremidades.", cta="Guárdalo para tu próxima guardia",
 portada=("borradores/mir-ep12/assets/tc_diseccion.jpg", "Imagen real de disección tipo A (otro paciente): Eremia IA, et al. Life 2025 · CC BY · recortada", "TA DISTINTA EN CADA BRAZO", "¿CÓDIGO INFARTO?"))

if __name__ == "__main__":
    base = os.path.abspath(sys.argv[1])
    for n, P in E.items():
        print(render(P, os.path.join(base, f"mir-ep{n}"), f"urgenciasen60-mir-ep{n}"))
