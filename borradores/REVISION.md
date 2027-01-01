# Lote del 17/11/2026: borradores pendientes de revisión

Nada de este lote está programado. Cada bloque recoge la fuente, lo que NO pude comprobar en el texto original y las preguntas para Eduardo.

## Ficha 04 · Sepsis (`sepsis/`, con reel)
- Fuente: Prescott HC, Antonelli M, Alhazzani W, et al. Surviving Sepsis Campaign: international guidelines for management of sepsis and septic shock 2026. Crit Care Med. 2026. doi:10.1097/CCM.0000000000007075. Consultada a través de la página de la SCCM y de resúmenes (UMEM), no del texto completo.
- Verificado 21/11 con el texto de la SSC 2026 (Intensive Care Med, doi:10.1007/s00134-026-08361-1, y página de la SCCM): hemocultivos lo antes posible e idealmente antes del antibiótico (recomendación fuerte); añadir vasopresina cuando la noradrenalina va en aumento; corticoide IV sugerido en shock séptico; relleno capilar como complemento; lactato seriado. Nuevo en 2026: con disfunción cardíaca, noradrenalina o adrenalina como primer vasopresor (no incluido en la ficha).
- Renumerada como Ficha 06 (sale vie 27/11).
- Preguntas: ¿añadimos dosis de hidrocortisona (200 mg/día) y noradrenalina?; ¿citamos el documento INFURG-SEMES 2026 del atlas (no lo he localizado en abierto)?; ¿«Ringer lactato» como ejemplo o el balanceado de vuestro hospital?

## Ficha 05 · Crisis de asma (`crisis-asma/`)
- Fuente declarada: GEMA 5.5. Las dosis proceden de protocolos de urgencias que reproducen la tabla de GEMA 5.4; no he abierto el PDF de GEMA 5.5.
- [VERIFICAR] Que 5.5 no cambie dosis; FiO2 < 40 % si saturación < 92 %; metilprednisolona 60–80 mg.
- Preguntas: ¿mantenemos el gancho «el inhalador con cámara vale lo que el nebulizador»?; ¿añadimos criterios de alta (PEF > 70 %)?

## Ficha 06 · Cólico nefrítico (`colico-nefritico/`)
- Fuentes: EAU Guidelines on Urolithiasis (edición de bolsillo 2026); García Sierra A, et al. (criterios de derivación en Atención Primaria) para diclofenaco 75 mg IM.
- [VERIFICAR] Metamizol 1–2 g IV procede de una revisión española de 2012; la EAU 2026 cita opioides (hidromorfona, pentazocina, tramadol) o ketamina de segunda línea.
- Preguntas: ¿preferís dexketoprofeno 50 mg IV como ejemplo de AINE, que es lo habitual en puerta?; ¿mantenemos la tamsulosina (fuera de ficha técnica)?

## Ficha 07 · Hipoglucemia (`hipoglucemia/`)
- Fuente: ADA Standards of Care (niveles y regla 15/15).
- [VERIFICAR] La dosis IV (10–25 g; 100–250 ml al 10 % o 20–50 ml al 50 %) y los criterios de observación NO salen de la ADA: son práctica habitual. Necesita una fuente española (¿protocolo SEMES-Diabetes o el de vuestro hospital?).
- Preguntas: ¿qué pauta IV usáis (glucosmón al 33 % o al 50 %)?; ¿horas de observación con sulfonilureas?

## Técnica 02 · Epistaxis (`tecnica-epistaxis/`, con reel) — prototipo de la familia Técnica
- Fuentes: Tunkel DE, Anne S, Payne SC, et al. Clinical practice guideline: nosebleed (epistaxis). Otolaryngol Head Neck Surg. 2020;162(1 Suppl):S1-38. doi:10.1177/0194599819890327 [VERIFICAR DOI]; protocolo de Urgencias de La Rioja para el algodón con anestésico y vasoconstrictor.
- 25/11 (vídeo v2, 60 s sin voz). Dudas para Eduardo:
  - La compresión la hace el propio paciente con su mano (con guante se veía como un bulto). ¿Bien así?
  - Corte sagital de elaboración propia sobre la cabeza del modelo: proporciones aproximadas, no medidas en imagen real. El área de Kiesselbach se sitúa en el tercio anteroinferior del tabique.
  - «Paralelo al suelo de la fosa» sigue marcado [VERIFICAR] en el guion: es técnica habitual, no enunciado de la guía.
  - El reel solo se ha renumerado; sigue teniendo cifras y no cumple aún la regla del 22/11 (gancho sin datos). Lo rehago cuando apruebes el contenido.
- Preguntas: ¿añadimos el ácido tranexámico tópico (la guía de 2020 no lo recoge)?; ¿nombramos materiales genéricos (esponja expansible, gasa orillada)?; ¿os convence la portada negra y la numeración de pasos como seña de la familia?
- 26/11 (vídeo v3, rehecho tras «no me gusta nada» la v2). Modelo principal: sesión «Manejo de la epistaxis», ORL HU Álava (notas en `tecnica-epistaxis/REFERENCIA-ORL-ALAVA.md`).
  - Cambios:
    - Sin el modelo 3D del paciente: postura, compresión, corte de la fosa y rinoscopia pasan a ilustración vectorial animada (`tools/svg_epistaxis.py`), porque las manos del modelo 3D no resultaban creíbles.
    - Material real modelado en 3D (`tools/3d/material_epistaxis.py`): bandeja, esponja que se hidrata y expande, gelatina y celulosa, balón que se hincha con jeringa de aire, varillas de nitrato.
    - En pantalla, solo etiqueta, paso y subtítulo, con la marca como ejemplo pequeño («tipo Merocel®»), según lo que pidió Eduardo el 25/11.
  - Ácido tranexámico tópico fuera: el ensayo NoPAC (Reuben A, et al. Ann Emerg Med 2021;77:631-40; 496 pacientes) no redujo la necesidad de taponamiento (43,7 % frente a 41,3 %).
  - Duda: la guía AAO-HNS 2020 (KAS 3b) pide reabsorbible con anticoagulantes o antiagregantes. La sesión de Álava acepta el no reabsorbible si solo hay anticoagulación. El vídeo sigue la guía.
  - Carrusel: diapositiva 4 corregida («no lo ves» no equivale a epistaxis posterior); diapositiva 6 con las tres opciones de taponamiento y marcas de ejemplo.

## Técnica 02 · Punción lumbar (`tecnica-puncion-lumbar/`, con reel)
- Fuentes: criterios de TC previa de Hasbun R, et al. N Engl J Med. 2001;345(24):1727-33; técnica de Ellenby MS, et al. N Engl J Med. 2006;355(13):e12. Consultadas a través de resúmenes docentes, no del original. [VERIFICAR páginas]
- [VERIFICAR] Umbral de plaquetas: no lo he puesto porque las fuentes discrepan (25.000 a 50.000); INR > 1,5.
- Preguntas: ¿ponemos cifra de plaquetas según vuestro protocolo?; ¿añadimos aguja atraumática y tubos/orden de muestras?; el esquema de L1–L5 es propio: ¿sirve o preferís dibujo más anatómico?

## Guía 01 · Sepsis 2026, ¿qué cambia? (`guia-sepsis-2026/`) — prototipo de la familia Guía
- Misma fuente que la Ficha 04. Solapa en parte con ella: propongo publicar la Guía primero y la Ficha otra semana.
- Pregunta: ¿franja azul compartida para Guía y Paper, o un color propio para cada una?

## Paper 01 · Ensayo BEST (`paper-best/`) — prototipo de la familia Paper
- Fuente (texto completo leído, acceso abierto CC BY-NC-ND): Goyal A, Kacchap S, Singla K, Samra T, Bhatia N, Kant KR, et al. Bougie guided versus endotracheal tube with stylet guided intubation in critically injured patients with difficult airway characteristics (BEST trial): randomised clinical trial. Scand J Trauma Resusc Emerg Med. 2026;34:171. doi:10.1186/s13049-026-01670-w.
- La licencia no permite uso comercial ni obras derivadas: el carrusel usa redacción propia y ninguna figura; habrá que revisarlo si la cuenta se monetiza.
- Preguntas: ¿traducimos «bougie» como «guía de Eschmann/introductor»?; ¿es lo bastante relevante para vuestra práctica o preferís papers de médico de puerta (no de anestesia)?

## Ficha 08 · Punción lumbar: ¿TC antes? (`pl-tc-antes/`)
- Fuentes (aportadas por Eduardo): Herlihy FO, Dempsey PJ, Gorman D, Muldoon EG, Gibney B. Comparison of international guidelines for CT prior to lumbar puncture in patients with suspected meningitis. Emerg Radiol. 2024;31(3):373-9. doi:10.1007/s10140-024-02234-0 (leído a través del resumen del Club Bibliográfico SERAM, no el texto completo). Banco de Preguntas Preevid. TC previa a la punción lumbar. Murciasalud; 2023 (pregunta 25020).
- [VERIFICAR] «Hemocultivos y antibiótico antes de la TC» no aparece en estas dos fuentes (es la recomendación clásica de la IDSA 2004 y de ESCMID 2016); las contraindicaciones de infección local y coagulación tampoco (Preevid dice que sus fuentes no las abordan).
- Preguntas: ¿añadimos la cifra de plaquetas o INR de vuestro protocolo?; ¿incluimos la recomendación NICE de no fiarse de la TC en menores de 16 años o lo dejamos solo en adultos?

## Técnica 02 · Punción lumbar (actualizada el 18/11)
- Ahora solo técnica: se quitan las diapositivas de TC previa y contraindicaciones. Nuevas: «La aguja» (atraumática; Nath S, et al. Lancet. 2018;391(10126):1197-204) y «Al terminar».
- Vídeo de 63,5 s rehecho con locución solo de técnica.
- 18/11: Eduardo confirma hemocultivos antes de la TC, infección local y anticoagulación como contraindicaciones, cifras y solo adultos. Cifras de la guía ABN 2026 (Dodd KC, et al. Periprocedural antithrombotic management for lumbar puncture: ABN 2026 guideline update) y AABB (50.000/µl).
- 18/11: añadidas diapositivas de antiagregados y anticoagulados (Ficha 08 pasa a 9 diapositivas). Fuente: Dodd KC, Ahmed F, Desborough M, Dobson R, Emsley HCA, Rizvi K, Chhetri SK. Periprocedural antithrombotic management for lumbar puncture: Association of British Neurologists 2026 guideline update (corrección oct 2026). [VERIFICAR] La guía es inconsistente entre texto (P2Y12 3–7 días) y tabla (clopidogrel 5–7, ticagrelor 3–5, prasugrel 7); se usa la tabla. «Acenocumarol hasta INR < 1,5» es extrapolación de la recomendación para warfarina.
- 18/11 (tarde): Eduardo pide ficha práctica, una sola guía (la más conservadora) y sin comparativas. Rehecha a 7 diapositivas: indicaciones, TC previa (criterios IDSA, los más amplios), antibiótico, contraindicaciones (plaquetas < 50.000/µl, INR ≥ 1,5), antitrombóticos (ABN 2026). [VERIFICAR] Indicaciones (meningitis/encefalitis, HSA con TC normal, Guillain-Barré, HII) redactadas sin fuente consultada en esta sesión.
- 24/11 (vídeo v4, 60 s). Dudas para Eduardo:
  - Corte sagital: grosores y distancias aproximados de un adulto delgado (piel 3 mm, subcutáneo 17 mm, espacio subaracnoideo a unos 6,7 cm), no medidos en una imagen real. ¿Te parecen razonables o quieres otra referencia?
  - Aguja del corte dibujada a 12° en sentido craneal y algo más gruesa que una de 22 G para que se vea en el móvil.
  - El paño cubre pelvis y glúteos y deja libre la línea de crestas; en la vista transparente solo se ven columna, sacro y palas ilíacas.
  - Gotas de LCR transparentes (líquido claro), una por segundo. ¿Prefieres un tubo de muestras debajo?
  - Quité las pausas largas de la locución para llegar a 60 s (mismo texto); el reel del día siguiente no se ha rehecho.
  - 25/11: añadido el tubo de muestras y guante mate; dos versiones (con locución / sin voz, solo subtítulos y música). ¿Cuál publicamos?
  - Carrusel renumerado de «Técnica 02» a «Técnica 01» (solo cambia el número), según `PLANNING.md`.

## Ficha 05 · Crisis de asma (rehecha 18/11)
- Fuente: GEMA 5.5 (2025), cap. 4: tabla 4.2 (gravedad), tabla 4.3 (dosis), tabla 4.4 (ingreso), págs. 101-112. Protocolo HUPM (sesión de Eduardo y Gemma Cubero) como contraste.
- Diferencias con el protocolo HUPM: metilprednisolona 80 mg en bolo (HUPM) frente a 20–40 mg cada 8–12 h (GEMA); budesonida nebulizada junto a salbutamol e ipratropio desde el inicio (HUPM) frente a escalón si no responde (en el borrador).

# Lote del 18/11/2026 (ejecución programada)

## Ficha 09 · Fibrilación auricular (`fibrilacion-auricular/`)
- Fuente principal (texto completo leído): Martín A, Calvo D, Llamas P, Roldán V, Cózar R, Fernández de Simón A, et al. Manejo de la fibrilación auricular en los servicios de urgencias hospitalarios: actualización a 2023 del consenso SEMES, SEC y SETH. Emergencias. 2023;35:359-77. [VERIFICAR DOI: no figura en el PDF consultado].
- Contraste: Van Gelder IC, et al. 2024 ESC Guidelines for the management of atrial fibrillation. Eur Heart J. 2024;45(36):3314-414. doi:10.1093/eurheartj/ehae176.
- Discrepancias de dosis (se usa la española): diltiazem 0,25 mg/kg en 2 min (SEMES) frente a 5 min (ESC); digoxina 0,25 mg y 0,25/6 h, máx. 1 mg (SEMES) frente a bolo de 0,5 mg y 0,75–1,5 mg/24 h (ESC); flecainida IV 1,5–3 mg/kg en 20 min (SEMES) frente a 1–2 mg/kg en 10 min (ESC); propafenona IV en 20 min (SEMES) frente a 10 min (ESC); amiodarona 5–7 mg/kg en 30 min (SEMES) frente a 300 mg en 30–60 min (ESC).
- Metoprolol: la tabla 4 del consenso dice «2,5–5 mg/kg», casi seguro errata por mg; se pone 2,5–5 mg hasta 3 dosis (coincide con la ESC: máx. 15 mg).
- Anticoagulación: el consenso usa CHA2DS2-VASc (≥ 2 varón, ≥ 3 mujer); la ESC 2024 usa CHA2DS2-VA ≥ 2 (umbral equivalente). Se pone la española y una nota de equivalencia.
- [VERIFICAR] Matiz de la FA < 24 h: el consenso permite omitir la anticoagulación previa solo si CHA2DS2-VASc es 0; en el resto, anticoagular antes de cardiovertir. La diapositiva 3 dice «cardioversión posible en Urgencias» sin detallarlo.
- Preguntas: ¿añadimos la energía de la cardioversión eléctrica (el consenso no la da)?; ¿mantenemos vernakalant (disponibilidad irregular en España)?; ¿preferís bisoprolol/atenolol oral como alternativa al metoprolol IV?; ¿diapositiva «CLAVE MIR» (no cabe sin quitar otra)?

## Ficha 11 · Síncope (`sincope/`) — OK de Eduardo el 5/12
- Fuente: Brignole M, Moya A, de Lange FJ, Deharo JC, Elliott PM, Fanciulli A, et al. Guía ESC 2018 sobre el diagnóstico y el tratamiento del síncope. Rev Esp Cardiol. 2018;71(10):837.e1-e92. doi:10.1016/j.recesp.2018.08.018.
- Criterios mayores y menores contrastados con reproducciones de la tabla 6 (no con la tabla original en este cambio). Bloqueo de rama, HVI y ondas Q: mayores. Preexcitación y muerte súbita familiar: menores, con su condición.
- Destino adaptado a un hospital sin unidad de síncope: causa grave a su especialidad; bajo, alta; intermedio (por exclusión), observación y consulta preferente; alto, monitor, cardiología e ingreso. La ESC admite también evaluación intensiva en observación de Urgencias.
- Pendiente para el libro o pieza aparte: Canadian Syncope Risk Score.

## Ficha 11 — HTA en Urgencias (borrador 18/11/2026)
Fuentes: ESC 2024 (McEvoy JW, et al. Eur Heart J 2024;45(38):3912-4018): umbral ≥ 180/110 para valorar emergencia, HTA grave sin daño con tratamiento oral y revisión ambulatoria, confirmar preferiblemente en una semana, ictus (reperfusión < 185/110 antes y < 180/105 24 h; sin reperfusión solo si ≥ 220/110-120, −15 % en 24 h) y HIC (PAS 140–160 en 6 h; no bajar > 70 mmHg en 1 h). La tabla de emergencias concretas de la ESC 2024 está en material suplementario (tabla S13), así que los objetivos y fármacos por cuadro (SCA, EAP, disección, encefalopatía, HTA maligna, preeclampsia) se han tomado de la tabla 24 de la ESH 2023 (idéntica a la ESC/ESH 2018). ACEP 2013/2025: no buscar daño de rutina en asintomático, no bajar rápido, valorar oral al alta y seguimiento. Dosis: fichas técnicas AEMPS de labetalol (50 mg IV en ≥ 1 min, repetir cada 5 min, máx 200 mg) y urapidilo (25 mg en 20 s, repetir a los 5 min).
Dudas para Eduardo:
- ¿Ponemos dosis de nitroglicerina en perfusión (la habitual de vuestra guardia) y de esmolol? Ahora mismo solo dice «perfusión, titulando» [VERIFICAR DATO CLÍNICO].
- Nicardipino IV no aparece porque no se usa habitualmente en España; confirmar.
- «Fármacos sublinguales» es genérico (captopril/nifedipino): ¿quieres nombrarlos?
- Son 9 diapositivas (las fichas anteriores tienen 7). ¿Lo dejamos así o fusionamos 3 y 4?
- 18/11 (Eduardo): fusionadas 3 y 4 (sin daño + evita) y añadida diapo 4 «¿Cefalea + HTA?». Dato de la nota de la diapo 3: Patel KK, Young L, Howell EH, et al. Characteristics and outcomes of patients presenting with hypertensive urgency in the office setting. JAMA Intern Med. 2016;176(7):981-8 (58 535 pacientes; MACE < 1 % a 6 meses; derivar al hospital no mejoró resultados). Ojo: es población de consulta ambulatoria, no de Urgencias.
- 18/11 (Eduardo): sin dosis de nitroglicerina ni esmolol; nombrar captopril y nifedipino sublinguales en «evita»; nicardipino no se usa (no aparece). Quitado «derivar al hospital no lo mejora» (diapo 3 y reel): no aplica a quien ya está en Urgencias; se sustituye por «lo que le protege es el seguimiento» (Patel 2016: la mayoría seguía mal controlada a los 6 meses).

# Lote del 20/11/2026 (ejecución programada)

Nota de diseño común: siguiendo `TEMARIO.md`, las franjas van por color de urgencia (ictus naranja, IC aguda roja, EPOC verde). Las fichas anteriores llevan todas la roja: ¿mantenemos el código de colores o volvemos a la roja para todas?

**Decidido (Eduardo, 5/12):** franja roja en todas las fichas clínicas. Ficha 10 cambiada (carrusel y reel). 7/12: Eduardo lo reitera («roja en todas»); pasadas a rojo las Fichas 16 crisis convulsiva, 17 pielonefritis, 20 agitación y 21 neumonía. No usar código de colores por gravedad.

## Ficha 11 · Código ictus (`codigo-ictus/`)
Fuentes (texto completo): Ministerio de Sanidad. Estrategia en Ictus del SNS. Actualización 2024 (activación, Rec. 5; tiempos, Rec. 6 y p. 74). Berge E, et al. ESO guidelines on intravenous thrombolysis for acute ischaemic stroke. Eur Stroke J. 2021;6(1):I-LXII. doi:10.1177/2396987321989865. Alamowitch S, et al. ESO expedited recommendation on tenecteplase. Eur Stroke J. 2023;8(1):8-54. doi:10.1177/23969873221150022. Turc G, et al. ESO-ESMINT guidelines on mechanical thrombectomy. J Neurointerv Surg. 2019. doi:10.1136/neurintsurg-2018-014569. Prabhakaran S, et al. 2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke. Stroke. 2026;57(8):e316-e436. doi:10.1161/STR.0000000000000513. RACE: Pérez de la Ossa N, et al. Stroke. 2014;45(1):87-91. doi:10.1161/STROKEAHA.113.003071.
Dudas y discrepancias:
- [VERIFICAR DATO CLÍNICO] Tenecteplasa «máx. 25 mg»: el documento ESO 2023 no da el máximo; sale de la ficha técnica europea, que no he leído en esta ejecución.
- PA antes de trombolizar: 185/110 (ESO, AHA) frente a 185/105 en la GEECV-SEN 2014 (versión inglesa). Se pone 185/110.
- Glucemia > 400 mg/dl: la GEECV 2014 y la AHA la consideran exclusión; la ESO 2021 sugiere trombolizar. En la ficha solo figura «glucemia < 50» como contraindicación; ¿añadimos > 400?
- Labetalol: dosis de la ficha técnica AEMPS (la misma que en la Ficha 08 HTA, ya aprobada). Ni la GEECV ni la Estrategia del SNS dan dosis. ¿Añadimos urapidilo (25 mg en 20 s)?
- Imagen < 15 min y puerta-aguja de 30 min son objetivos de la Estrategia del SNS; la AHA 2026 dice 25 min para la imagen y no fija puerta-aguja.
- Oxígeno si SatO2 < 95 % (GEECV/SNS) frente a > 94 % (AHA). Antitérmico > 37,5 °C (GEECV/SNS).
- Trombectomía con núcleo grande (ASPECTS 3-5): solo la recoge la AHA 2026; no la he puesto. ¿Añadir?
- ¿Diapositiva «CLAVE MIR»? El ictus es preguntable, pero no cabe sin quitar otra.

## Ficha 12 · IC aguda y EAP (`ica-eap/`), revisada el 20/11 con el PDF del consenso que aportó Eduardo
Fuente principal (texto completo leído): Miró Ò, Masip J, Chioncel O, et al. Acute heart failure in emergency settings. A clinical consensus statement of the ACVC and the HFA of the ESC and the EuSEM. Eur Heart J. 2026. doi:10.1093/eurheartj/ehag744. Contraste: Køber L, et al. 2026 ESC Guidelines for the management of heart failure. Eur Heart J. 2026. doi:10.1093/eurheartj/ehag100.
Cambios respecto al primer borrador (todos del consenso; tabla 1, tabla 2, figura 3 y apartados de oxígeno y ventilación, diuréticos, vasodilatadores, inotrópicos y tratamientos concomitantes):
- Furosemida sin diurético previo: 40 mg IV (antes 20–40). Con diurético previo: 1–2 veces la dosis oral diaria.
- Respuesta: sodio en orina > 70 mEq/l a las 2 h o diuresis ≥ 100–150 ml/h a las 6 h (figura 3). Si responde, misma dosis cada 12 h; si no, doblar hasta la dosis máxima (bolo máx. 250 mg; 400–600 mg/día, hasta 1000 mg en ERC grave) y valorar acetazolamida (dosis bajas de mantenimiento y alcalosis hipoclorémica) o tiazida (dosis altas previas).
- CPAP 5–10 cmH2O (antes 7–15, de SEMES 2011); BiPAP si hipercapnia; alto flujo si no tolera; fracaso = sin mejoría de FR y oxigenación en la primera hora. Oxígeno si SatO2 < 90 %, evitando hiperoxia (objetivo SatO2 ≥ 94 %).
- Vasodilatadores: PAS > 110 o EAP hipertensivo; nitratos sublinguales o IV. Objetivo: bajar la PAS ≤ 25 % en la primera hora y 130–140 mmHg en 6 h; suspender si PAS < 100 o hipotensión sintomática. El consenso no da dosis: se retira la perfusión 5–200 µg/min (resuelve la duda de la unidad).
- Morfina no de rutina; alternativa para la ansiedad: midazolam 1 mg IV en bolos hasta 3 mg.
- Noradrenalina de elección en el shock (evitar con PAD > 65 mmHg, no incluido en la ficha); dobutamina con PAS < 90 e hipoperfusión.
- Ecografía pulmonar: ≥ 3 líneas B en ≥ 2 espacios intercostales bilaterales.
- Destino: MEESSI-AHF o EHMRG; bajo riesgo, candidato a alta, y revisión a la semana. Se mantiene el tratamiento crónico de la IC.
- 20/11 (Eduardo): nitroglicerina IV, inicio 10–20 µg/min con incrementos de 10–20 µg/min cada 5–10 min; preparación de su urgencia: 25 mg en 500 ml de SG 5 % (50 µg/ml; 10 µg/min = 12 ml/h). Sin noradrenalina en la ficha.
Dudas que quedan:
- 20/11 (Eduardo): la diapositiva 2 mantiene las cuatro formas con títulos clínicos (IC descompensada, edema agudo de pulmón, fallo derecho aislado, shock cardiogénico) y una línea de cómo se presenta y qué pide cada una. Se añade la diapositiva 7, «Destino» (MEESSI-AHF; bajo riesgo, alta posible con mortalidad < 2 % a 30 días; resto, ingreso; hipoperfusión, UCI o intermedios; al alta, mantener el tratamiento y revisión en 1 semana). Total: 8 diapositivas.

## Ficha 12 · Agudización de EPOC (`epoc/`)
Cambios del 5/12 (Eduardo):
- Gravedad con la escala de GesEPOC en lugar de Roma (FR moderada 24-29 para no solapar con la grave). Tabla tomada del protocolo del HUPM; la figura 2 original de GesEPOC no se ha podido leer.
- VMNI: sin umbral de pH 7,25 como criterio de intubación o de aviso a UCI; se maneja en Urgencias.
- Corticoide e indicaciones de antibiótico según GesEPOC; contraindicaciones de VMNI; gasometría a los 30-60 min (BTS).
- Franja roja como el resto de fichas; corticoide en recuadro propio (diapositiva 3).
- GOLD 2027: solo leída la guía de bolsillo.
- El reel antiguo (`urgenciasen60-epoc-reel.mp4`) tiene contenido anterior: no publicar.
Notas anteriores (20-21/11), superadas en lo que contradigan lo anterior:
Fuentes (texto completo): Soler-Cataluña JJ, Piñera P, Trigueros JA, et al. Actualización 2021 de GesEPOC. Diagnóstico y tratamiento del síndrome de agudización de la EPOC. Arch Bronconeumol. 2022;58(2):159-70. doi:10.1016/j.arbres.2021.05.011. Global Initiative for Chronic Obstructive Lung Disease. GOLD 2026 Report, cap. 4. Rochwerg B, et al. Official ERS/ATS clinical practice guidelines: noninvasive ventilation for acute respiratory failure. Eur Respir J. 2017;50(2):1602426. doi:10.1183/13993003.02426-2016.
Dudas y discrepancias:
- [VERIFICAR DATO CLÍNICO] GOLD 2027 salió el 18/11/2026; según la prensa no cambia el tratamiento de la agudización, pero no he leído su capítulo 4.
- La gravedad se presenta con los criterios de Roma (GOLD), verificados en texto completo. Los umbrales de GesEPOC (4 niveles, figura 2) no se han podido leer en el original. ¿Prefieres la clasificación de GesEPOC?
- Corticoide: 40 mg/día 5 días (GOLD) frente a 0,5 mg/kg/día, hasta 5 días en la moderada y hasta 14 en la grave (GesEPOC). Se muestra el rango.
- Antibiótico: indicación de GesEPOC (cambio de color del esputo, PCR ≥ 20 mg/l, soporte ventilatorio). GOLD usa Anthonisen y ≤ 5 días. Sin dosis (GesEPOC no las da). ¿Ponemos dosis de amoxicilina-clavulánico?
- «pH < 7,25: valora intubación y UCI» es de GesEPOC; la ERS/ATS no fija un pH mínimo para intentar la VMNI.
- Parámetros iniciales de VMNI (IPAP/EPAP): ninguna fuente leída los da; no se incluyen.
- Criterios de ingreso: tabla 9 de GesEPOC (se omiten PaCO2 > 50 sin hipercapnia previa, comorbilidad y soporte domiciliario por espacio).
- 21/11 (Eduardo): añadir dosis de hidrocortisona y noradrenalina y ejemplos de antibiótico (sin dosis). Dosis tomadas del protocolo basado en SSC 2021 (Michigan Medicine, NCBI Bookshelf NBK598311): NA inicio 0,05–0,15 µg/kg/min; vasopresina 0,03 UI/min cuando NA 0,25–0,5; hidrocortisona 50 mg/6 h si NA ≥ 4 h. Antibióticos: ejemplos genéricos [VERIFICAR con la guía antimicrobiana del HUPM (guia.implemento.es)].
- 21/11: antibióticos cotejados con la guía antimicrobiana HUPM/H. San Carlos (guia.implemento.es, «Sepsis - Shock séptico», sin foco): ceftriaxona; asociada a cuidados o riesgo de multirresistentes: ceftriaxona + amikacina o pip-tazo; shock: meropenem + vancomicina (o daptomicina o linezolid) ± amikacina. Discrepancias con SSC 2026 que se dejan como en la SSC: fluidos 30 ml/kg en 3 h (la guía HUPM dice en los primeros 30 min) y cribado (HUPM usa qSOFA + criterios propios). La guía HUPM da noradrenalina 0,01–3 µg/kg/min «aumentando 0,5 µg/kg/min cada 3-5 min» (probable errata, 0,05) y prepara 10 mg en 50 ml de G5 % = 200 µg/ml.
- 22/11 (Eduardo): en su Urgencias el cólico típico no lleva TC ni aviso a Urología solo por fiebre o una creatinina algo elevada; imagen si mal estado, fracaso renal importante, dolor refractario o duda. Ficha adaptada: ecografía (también a pie de cama) para ver dilatación si hay fiebre; Urología si sepsis o fiebre con riñón dilatado (riñón obstruido e infectado, que es lo que la EAU considera indicación de descompresión urgente), fracaso renal, anuria, riñón único o dolor refractario.

## Guía 01 · Sepsis en Urgencias 2026 (`guia-01-sepsis/`, 10 diapositivas + reel de 63 s sin locución)
- Fuente principal: GT-LATINFURG, Emergencias 2026;38:27-63 (publicado 9/1/2026). Dosis y fluidos de SSC 2026 y guía HUPM, como en la Ficha 06. Hay una corrección del editor de la SSC en Intensive Care Med (jun 2026, 52:1411-1413) que no he podido leer: [VERIFICAR DATO CLÍNICO] que no toque lo usado.
- El GT-LATINFURG no da dosis de noradrenalina, hidrocortisona ni antibióticos, ni recomendación de corticoides. Las dosis (NA 0,05–0,15 µg/kg/min; hidrocortisona 50 mg/6 h) son de la Ficha 06 ya aprobada, basada en un protocolo de SSC 2021; la SSC 2026 no da dosis. [Probable].
- Umbrales de procalcitonina incoherentes dentro del documento (0,25, 0,5 y 0,51 ng/mL): omitidos. Criterios de código sepsis tomados de la Tabla 15; los matices en ≥ 65 años, no incluidos.
- Diferencia con la guía HUPM: fluidos (HUPM, primeros 30 min; aquí 3 h, como SSC y GT). Decide Eduardo.
- Texto leído hasta ~200000 de 219060 caracteres (el resto son referencias); la Figura 3 (algoritmo) no es legible.
- Pregunta: ¿franja azul para Guía y Paper?
- 23/11 (Eduardo): fluidos de la Guía 01 a 3 h (SSC y GT-LATINFURG); se trata como errata la cifra de 30 min de la guía HUPM. Corrección del editor de la SSC (Intensive Care Med 2026;52:1411-3, doi:10.1007/s00134-026-08410-9) leída en la ficha del repositorio de UMC Utrecht: solo corrige apellidos de cuatro autores; no toca recomendaciones.

# Lote del 25/11/2026 (petición de Eduardo: nueva serie de fichas + VIH por el 1/12)
Todas con franja roja (estilo de las fichas ya publicadas) y reel en formato gancho (regla del 22/11: sin dosis ni cifras). Números según el planning v4.

## Ficha 07 · Profilaxis posexposición al VIH (`vih-ppe/`)
- 25/11 (Eduardo): ficha normal, no especial. Sale el mar 1/12 como Ficha 07; la FA pasa al lun 25/1 (Ficha 26). Historia de Instagram unas horas antes avisando del Día Mundial y de la ficha (`urgenciasen60-vih-ppe-historia.jpg`, propuesta 17:00).
Enfoque: decisión de guardia (PPE) con un guiño al diagnóstico oportunista (las 6 situaciones de SEMES) en la diapositiva 6.
Fuentes: GeSIDA/GEHEP-SEIMC, SEIP, SEMPSPGS. Documento de consenso sobre la profilaxis posexposición ocupacional y no ocupacional al VIH, VHB y VHC en adultos y niños. Actualización 2025 (sustituye al de 2015; sin DOI). Calpe Delgado P, et al. Enferm Infecc Microbiol Clin. 2025;43:496-503. doi:10.1016/j.eimc.2025.04.001 (las 6 situaciones de «Deja tu huella»). Contraste: CDC 2025 nPEP (MMWR Recomm Rep 2025;74(1). doi:10.15585/mmwr.rr7401a1).
Dudas:
- [VERIFICAR DATO CLÍNICO] El documento 2025 se leyó con una herramienta que resume por tramos (el proxy bloqueó el PDF en bruto). Conviene que Eduardo confirme en el PDF: ventana (2/12/72 h), tabla 4.2 de indicaciones, pautas de la tabla 6.1 y la nota de agresión sexual.
- Embarazo: discrepancia interna en lo leído (raltegravir + TDF/FTC en el cap. 5.3 frente a dolutegravir «de elección» en la tabla 6.1). En la ficha solo dice «comenta con Infecciosas».
- Insuficiencia renal: el documento no fija alternativa a tenofovir disoproxilo; misma solución.
- Anticoncepción de emergencia: no aparece en las partes leídas; no se ha incluido. ¿La añadimos (con otra fuente) en la diapositiva 6?
- ¿Quieres que la ficha incluya los riesgos por exposición (anal receptivo 1/90, pinchazo 1/333…)? Hoy no caben.
- Reel: el mié 2/12 a las 21:00 está ocupado por la Técnica 01; propuesta mié 2/12 a las 12:00.

## Ficha 13 · Vértigo (`vertigo/`) — rehecha el 5/12 con las fuentes de Eduardo
Fuentes: en `vertigo/pie-carrusel.txt`. Material completo para la sesión: doc del proyecto `claude/vertigo-material-sesion`.
Dudas: render pendiente de su OK; reel después. No cotejado con García Gil/Mensa. El árbol del Virgen del Rocío se resume sin dosis y sin la asociación sulpirida + metoclopramida.

## Ficha 14 · SCACEST (`scacest/`)
Fuentes: Byrne RA, et al. 2023 ESC Guidelines for the management of acute coronary syndromes. Eur Heart J. 2023;44(38):3720-826. doi:10.1093/eurheartj/ehad191. Grupo de Trabajo de la SEC. Comentarios a la guía ESC 2023 sobre SCA. Rev Esp Cardiol. 2024;77(3):201-5. doi:10.1016/j.rec.2023.11.006. Ficha técnica AEMPS de tenecteplasa.
Dudas:
- [VERIFICAR DATO CLÍNICO] No se ha leído el suplemento de la ESC 2023: enoxaparina con fibrinólisis (por eso no aparece), lista de contraindicaciones de la fibrinólisis y tabla de dosis de tenecteplasa de la guía (se usa la de la ficha técnica).
- Media dosis de tenecteplasa en > 75 años: la guía la apoya (STREAM-2); la ficha técnica solo pide precaución. Puesto como «valora».
- Ventana de fibrinólisis: 12 h en la guía frente a 6 h en la ficha técnica de tenecteplasa.
- Pretratamiento con P2Y12: IIb en la ESC; la SEC lo discute. Puesto como «sigue tu código infarto».
- Patrón de De Winter y 5.ª Definición Universal del IAM (2026): no verificados; no incluidos.
- ¿Quieres los tiempos de tu código infarto (Andalucía) o los dejamos genéricos?

## Ficha 15 · Cetoacidosis diabética (`cetoacidosis/`)
Fuentes: Umpierrez GE, et al. Hyperglycemic crises in adults with diabetes: a consensus report. Diabetes Care. 2024;47(8):1257-75. doi:10.2337/dci24-0032. JBDS-IP. The management of diabetic ketoacidosis in adults (revisión 2021; algoritmo 2023).
Dudas:
- No hay protocolo español (SED/SEEN/SEMES) de CAD del adulto con texto completo localizable: se sigue el consenso internacional 2024.
- Discrepancias con JBDS: bicarbonato diagnóstico < 15 (JBDS) frente a < 18; 1 l en la primera hora (JBDS) frente a 500–1000 ml/h 2–4 h; potasio 40 mmol/l si 3,5–5,5 (JBDS) frente a 20–30 mmol/l si < 5. ¿Cuál usáis en vuestra urgencia?
- Bicarbonato si pH < 7,0: el consenso da 100 mmol en 400 ml cada 2 h; no se ha puesto la dosis.
- Pauta SC en la CAD leve-moderada: sin dosis en la fuente; no incluida.
- 7/12 (Eduardo): se sigue ADA 2024 (no JBDS). Aplicado: portada «Mira el potasio antes de la insulina», consciencia moderada «alerta o somnoliento», bolo «IM o IV», balanceado «resuelve antes», CTA B. Pauta SC e ICU por desencadenante: no añadidas.

## Ficha 16 · Estado epiléptico (`estado-epileptico/`)
Fuentes: García Morales I, et al. Documento de consenso para el tratamiento del paciente con crisis epiléptica urgente (SEEP-SEN-SEMES). Emergencias. 2020;32:353-62. Alonso Avilés R, et al. Manejo del estado epiléptico en urgencias. Emergencias. 2026;38:200-8. doi:10.55633/s3me/045.2026. Kapur J, et al. ESETT. N Engl J Med. 2019;381:2103-13. doi:10.1056/NEJMoa1905795. Orden PRE/2356/2010 (conducción).
Dudas:
- Diazepam IV: máx. 10 mg (Emergencias 2026) frente a 20 mg (consenso 2020). Puesto «máx. 10 mg por dosis».
- Levetiracetam 60 mg/kg (Emergencias 2026, ESETT) frente a 30–60 mg/kg (consenso 2020). Lacosamida 200–400 mg (2026) frente a 6 mg/kg (2020).
- Ketamina: tercera línea preferente en 2020, cuarta en 2026. En la ficha va junto a midazolam y propofol.
- [VERIFICAR DATO CLÍNICO] Dosis de tiamina, pruebas concretas de la primera crisis y criterios de TC: no confirmados en texto completo (no se dan cifras).
- «Evita los bloqueantes neuromusculares» tal cual el consenso 2020; ¿matizamos que en la secuencia rápida se usa uno de acción corta?
- Conducción: 6 meses sin crisis tras una primera crisis (turismo), Orden PRE/2356/2010. Comprobar que no haya cambios posteriores del Anexo IV.
- Eclampsia/sulfato de magnesio: fuera de la ficha (no está en las fuentes leídas).

## Guía 02 · SVA del adulto, ERC 2025 (`guia-02-sva/`), 25/11
Eduardo descarta abrir una serie nueva: pasa a ser la Guía 02 (formato guía, 11 diapositivas y reel con locución), adelantada del dom 20/12 al lun 30/11. Contenido tomado íntegramente de las guías ERC 2025.
Fuentes: Soar J, Böttiger BW, Carli P, et al. European Resuscitation Council Guidelines 2025 Adult Advanced Life Support. Resuscitation. 2025;215 Suppl 1:110769. doi:10.1016/j.resuscitation.2025.110769. Greif R, et al. ERC Guidelines 2025 Executive Summary. Resuscitation. 2025;215 Suppl 1:110770. doi:10.1016/j.resuscitation.2025.110770. Smyth MA, et al. ERC 2025 Adult BLS. doi:10.1016/j.resuscitation.2025.110771. Nolan JP, et al. ERC-ESICM 2025 Post-Resuscitation Care. doi:10.1016/j.resuscitation.2025.110809. Texto leído en una copia del capítulo en inglés y en la traducción de la AESP-RCP (no oficial; no hay traducción del CERCP).
Dudas:
- [VERIFICAR DATO CLÍNICO] La lista de 4H y 4T está dentro de la figura 2 (imagen) y no se pudo extraer como texto; se usa la lista clásica del ERC (hipoxia, hipovolemia, hipo/hiperpotasemia y metabólicas, hipo/hipertermia; trombosis, neumotórax a tensión, taponamiento, tóxicos). Comprobar en la figura.
- Tras la RCE: PAM > 65 (el resumen ejecutivo dice «por encima de 60–65»); fiebre: mantener ≤ 37,5 °C en el paciente en coma (puesto como «evita la fiebre»). Normocapnia y ECG de 12 derivaciones están en la figura, no confirmados en texto.
- Dosis del fibrinolítico en el TEP: no aparece en lo leído; solo «RCP 60–90 min tras el fibrinolítico».
- No se nombra el dispositivo supraglótico preferido (la guía prefiere uno concreto frente al tubo laríngeo) para evitar marcas.
- Diapositiva 10 «¿Qué cambia?» resume la tabla 1 de la guía (cambios de énfasis).
- Reel de 46 s con la voz del canal (locución en `tools/voz/guia-sva/`); «ERC» se lee «Consejo Europeo de Resucitación» y «4H y 4T» como «cuatro hache y cuatro te».

## Técnica 03 · Toracocentesis (`tecnica-toracocentesis/`, con reel y vídeo de 60 s sin voz) — 25/11

Fuentes leídas a texto completo: Asciak R, et al. BTS Clinical Statement on pleural procedures. Thorax. 2023;78(Suppl 3):s43-s68. doi:10.1136/thorax-2022-219371 · Botana Rial M, et al. Diagnosis and treatment of pleural effusion. SEPAR update 2022. Arch Bronconeumol. 2023;59(1):27-35. doi:10.1016/j.arbres.2022.09.017 · Thomsen TW, et al. Thoracentesis. N Engl J Med. 2006;355(15):e16. doi:10.1056/NEJMvcm053812

Dudas para Eduardo:
- Sitio: la BTS pide «triángulo de seguridad, directamente encima de una costilla» y evitar el abordaje posterior porque ahí el paquete no queda cubierto por la costilla. He escrito «lateral o posterolateral, nunca pegado a la columna» con el paciente sentado e inclinado. ¿Te parece bien así o prefieres «línea axilar media-posterior»?
- La BTS pide hacerlo en sala dedicada y en horario laborable salvo urgencias; no lo he puesto porque en Urgencias no aplica igual.
- Anticoagulación (ficha): electiva, warfarina suspendida 5 días con INR ≤ 1,5 y ACOD 24-48 h; en urgencia, valorar riesgo-beneficio. La BTS no da umbral de plaquetas. ¿Lo dejamos en la ficha?
- Dosis de lidocaína al 1 %: hasta 3 mg/kg (máx. 250 mg = 25 ml), como la BTS (alguno usa hasta 4,5 mg/kg).
- Vídeo: no hay imagen ecográfica. Una simulada no daba la talla; si me pasas un clip tuyo de derrame (con signo de la columna y pulmón flotando), lo inserto en el paso 1.
- Corte de la pared torácica de elaboración propia: grosores aproximados; vena, arteria y nervio de arriba abajo bajo cada costilla.

## Ficha 17 · Pielonefritis e ITU febril (`pielonefritis/`, con reel), 27/11
Fuentes: EAU Guidelines on Urological Infections 2026 (actualización limitada de la 2025; clasificación localizada/sistémica, sección 3.1). Bonkat G, et al. Classification of urinary tract infections in 2025. Eur Urol Open Sci 2025. doi:10.1016/j.euros.2025.03.010. Kranz J, et al. EAU Guidelines on Urological Infections: summary of the 2024 guidelines. Eur Urol 2024;86:27-41. doi:10.1016/j.eururo.2024.03.035 (dosis y duraciones: tablas 5, 6, 8 y 11). de Cueto M, et al. Guía SEIMC de ITU. Enferm Infecc Microbiol Clin 2017;35:314-20. doi:10.1016/j.eimc.2016.11.005. Trautner BW, et al. IDSA 2025 cUTI (selección y duración). Clin Infect Dis 2025;82(Suppl 3). doi:10.1093/cid/ciaf460 y 10.1093/cid/ciaf462.
Lectura: EAU 2024 (Eur Urol) en texto completo hasta la urosepsis; EAU 2026 en texto completo hasta la sección 3.5 (la 3.6-3.7 de pielonefritis no se pudo leer literal); SEIMC 2017 en texto completo solo hasta los criterios de ingreso; IDSA 2025 solo por resúmenes (abstract en PubMed y emDocs).
Dudas:
- **No hay guía española actual** de pielonefritis para Urgencias: la SEIMC es de 2017. ¿Queréis citar la guía de antimicrobianos del HU Puerta del Mar o el PRIOAM, como en la sepsis?
- **Quinolonas en España:** la EAU solo las admite si la resistencia local es < 10 %; la SEIMC desaconseja en empírico quinolonas, amoxicilina-clavulánico y cotrimoxazol por resistencias (dato del tramo que no se leyó literal). En la ficha va la condición de < 10 % y «ajusta al antibiograma». ¿Ponemos de primera opción ambulatoria «ceftriaxona IV + cefalosporina oral»?
- **Cefalosporina oral:** la EAU da cefpodoxima 200 mg/12 h y ceftibuteno 400 mg/24 h, 10 días. ¿Están disponibles en vuestro centro? En España se usa mucho cefixima (400 mg/24 h según material docente antiguo) [VERIFICAR DATO CLÍNICO]: no va en la ficha.
- **Levofloxacino:** 750 mg/24 h 5 días (EAU 2024 literal); la versión web 2026, en un resumen no literal, da 500 mg/24 h o cada 12 h. Revisar con el PDF 2026.
- **Ceftriaxona:** EAU 2024 da 1–2 g/24 h y dice que se recomienda la dosis alta; la 2026 (no literal) añade 2 g/12 h como dosis alta. En la ficha, 1–2 g/24 h.
- **Riesgo de BLEE:** la lista (aislamiento previo, antibiótico reciente, sonda, manipulación urológica) es una síntesis; la ventana temporal (3, 6 o 12 meses) no está verificada [VERIFICAR DATO CLÍNICO]. IDSA: evitar la quinolona si se usó en los últimos 12 meses.
- **Ertapenem si riesgo de BLEE** y **meropenem ± amikacina en shock o ligada a cuidados:** proceden del tramo de la SEIMC que no se leyó literal; las dosis (ertapenem 1 g/24 h, meropenem 1 g/8 h, amikacina 15 mg/kg/24 h) sí son de la tabla 11 de la EAU 2024. La EAU reserva los carbapenémicos para cultivos con multirresistentes, pero pide cubrir BLEE en la urosepsis. ¿Os parece bien tal cual?
- **Duración:** EAU 2024 dice 7–10 días tras el paso a oral (cotrimoxazol 14 días; cefalosporina oral 10 días); IDSA 2025, 5–7 días de quinolona o 7 días de otro fármaco, también con bacteriemia. Puesto «quinolona 5–7 d; otros 7–10 d» (rango, se individualiza).
- **Varón febril:** EAU 2024 literal, mínimo 2 semanas, preferiblemente con quinolona; IDSA y la ITU complicada de la EAU, 14 días solo si no se descarta prostatitis. Puesto «hasta 14 días si puede ser prostatitis». ¿Preferís «14 días» sin matiz?
- **Criterio ambulatorio** (fiebre < 39 °C, sin dolor intenso ni vómitos): SEIMC 2017, para mujeres sin factores de riesgo. Lo hemos extendido al adulto sin sepsis; ¿lo dejamos así?
- Sin diapositiva CLAVE MIR. Fuera de la ficha: embarazo, sonda vesical y cistitis (posible ficha aparte).

## Cuenta atrás MIR 05-08 (`mir-ep05/` a `mir-ep08/`, solo carruseles), 30/11
Generador: `python3 tools/mir_lote_05_08.py borradores`. Sin imágenes (no se ha descargado ninguna sin permiso). Casos propios; no se tuvo acceso al documento de planificación de casos de la serie. Sin revisor clínico independiente. Fuentes y justificación en el `CASOS.md` de cada carpeta.
Dudas:
- MIR 05: **Velocidad del potasio:** la CUN permite hasta 20 mEq/h sin vía central (máximo 40 mEq/h); el Parc Taulí, 20-40 mEq/h con ≤ 60 mEq/L. En la diapositiva va la cifra prudente (20). La cifra de la ERC 2025 no se pudo leer en la copia consultada [VERIFICAR DATO CLÍNICO]. ¿Cuál es el protocolo del HUPM?
- MIR 05: La dosis de magnesio no figura en las diapositivas. ¿La añadimos?
- MIR 06: No se dan en las diapositivas la tabla de dosis de tenecteplasa por peso, los tiempos del bolo ni la carga de clopidogrel en > 75 años (no verificados).
- MIR 06: El bolo de 250 ml de salino: confirma que coincide con vuestro protocolo.
- MIR 07: **Numeración:** PLANNING v5 da al código ictus la Ficha 10, pero `tools/codigo_ictus.py` y COLA siguen con 11. Hay que renumerar la ficha antes de publicarla. Si no sale antes del 13/12, quitar la remisión.
- MIR 07: La regla de Ottawa se ha leído en un resumen secundario (American Family Physician), no en el artículo original.
- MIR 07: La PL frente a la angio-TC tras TC negativa depende del centro. La diapositiva da PL como respuesta, según AHA/ASA 2023. ¿Os encaja?
- MIR 08: «Neumotórax a tensión: descomprime sin esperar la radiografía» no se ha comprobado literalmente en las fuentes leídas [VERIFICAR DATO CLÍNICO].
- MIR 08: «PaCO2 normal ya es mala señal» es enseñanza clásica; no se ha citado una frase literal.
- MIR 08: La guía ERS/EACTS/ESTS 2024 (leído solo el resumen) es más cauta con el manejo conservador (recomendación condicional) y prefiere la aspiración al drenaje si hay que intervenir. El enunciado pregunta qué manejo es «aceptable».

## Ficha 18 · TEP (`tep/`, con reel), 4/12
Fuentes leídas a texto completo: Lobo JL, et al. Consenso multidisciplinar para el manejo de la TEP. Arch Bronconeumol. 2022;58(3):246-54. doi:10.1016/j.arbres.2021.01.031 (texto completo en español; los anexos S1-S7 con Hestia, PESI y la tabla S4 de reperfusión no estaban accesibles) · Konstantinides SV, et al. 2019 ESC/ERS Guidelines on acute PE. Eur Heart J. 2020;41(4):543-603. doi:10.1093/eurheartj/ehz405 (copia ERJ del texto completo, leída por tramos) · Creager MA, et al. 2026 AHA/ACC/ACCP/ACEP/… Guideline for acute PE in adults. Circulation. 2026;153(12):e977-e1051. doi:10.1161/CIR.0000000000001415 (**solo el resumen y el documento de mensajes para urgenciólogos de la AHA**; no se leyó el texto completo) · Ficha técnica de apixabán (CIMA). La pauta de rivaroxabán procede de una fuente secundaria (Mediately), coherente con la ficha técnica, que no se abrió.
Dudas:
- **PERC:** el consenso español recomienda no usarla de forma aislada; ESC 2019 la recoge en el texto sin recomendación formal y la AHA/ACC 2026 es más permisiva [VERIFICAR DATO CLÍNICO: no se leyó su recomendación literal]. En la diapositiva 2 va la postura española en la nota. ¿La quitamos del todo?
- **YEARS (corte 1000 con 0 criterios; 500 con ≥ 1):** el consenso español la sugiere, pero las cifras proceden del estudio original (van der Hulle T, et al. Lancet 2017;390:289-97. doi:10.1016/S0140-6736(17)30885-1), del que solo se leyó el resumen [VERIFICAR DATO CLÍNICO]. El consenso sugiere no usar estos cortes en cáncer ni insuficiencia renal: no cabe en la diapositiva.
- **Unidades del dímero D:** «edad × 10 µg/l» es para ensayos en unidades FEU (AHA 2026). ¿Vuestro laboratorio informa en ng/ml FEU o en DDU? Si es DDU, el corte cambia y conviene decirlo.
- **sPESI ≥ 1 → mirar VD y troponina:** esquema ESC 2019 (intermedio-alto = VD dilatado en eco o TC + troponina elevada). No se han puesto las categorías A–E de la AHA/ACC 2026 para no mezclar sistemas. ¿Las queréis en una pieza aparte («Guía nueva, ¿qué cambia?»)?
- **Fibrinólisis:** alteplasa 100 mg en 2 h y pauta acelerada 0,6 mg/kg en 15 min (máx. 50 mg) en la PCR (ESC 2019 tabla 10; el consenso español da las mismas cifras como dosis completa y reducida). No se nombra la tenecteplasa.
- **ACOD:** apixabán 10 mg/12 h 7 días → 5 mg/12 h (ficha técnica); rivaroxabán 15 mg/12 h 21 días → 20 mg/24 h. Dabigatrán y edoxabán, tras al menos 5 días de heparina. Fuera de la ficha: ajustes renales y de peso.
- **Heparina sódica en el inestable** (ESC 2019: HNF en inestabilidad, ClCr ≤ 30 o obesidad grave). No se da la dosis.
- **Alta:** «en las primeras 24 h» (consenso español) y «revisión en una semana» (AHA 2026, mensaje para urgenciólogos). ESC 2019 pide además descartar disfunción de VD y trombo en cavidades derechas antes del alta precoz: va en la nota de la diapositiva 6.
- Sin diapositiva CLAVE MIR (límite de 7). Fuera de la ficha: embarazo (YEARS adaptado), TEP subsegmentario aislado, filtro de cava, duración de la anticoagulación.
- Pie de foto sin pregunta final, por la prueba de CTA del 1/12 (choca con la skill `urgencias-control-copy`, que pide pregunta: manda `GUIA_PUBLICACIONES.md`).

## MIR 07 y 08, reestructura del 5/12
Adaptados a la guía vigente: CTA único alternado (05 B, 06 A, 07 B, 08 A) en la última diapositiva y al final del pie; pie sin pregunta final; checklist en `MEJORA.md`; portada con imagen real (MIR 07: Renga 2025, TC sin hemorragia; MIR 08: Costumbrado y Kim, JETem 2017), a la espera de permiso de descarga. Sin imagen se mantiene la portada de texto del 30/11. Reel sin producir.

## MIR 07, cambios del 5/12 (noche)
Regla de Ottawa reescrita con el texto de Eduardo (cuándo aplicarla, con un criterio TC, exclusiones). PL tras TC normal: se mantiene. Trombectomía en anticoagulados: pendiente de la guía de ictus del HUPM. Portadas con imagen real de MIR 07 y 08: el proxy de la sesión solo deja llegar a GitHub, así que no se pueden descargar; hace falta que Eduardo aporte los archivos.


### MIR 07 y 08, imágenes (5/12, noche)
Portadas con imagen real CC BY descargada desde el PC con permiso de Eduardo (commit 7568ead). 07: TC normal (Renga V, Case Rep Neurol Med 2025; caso con HSA al día siguiente). 08: Rx de neumotórax derecho (Costumbrado J, Kim S, 2017; revista [VERIFICAR]). Aviso: la Rx muestra un neumotórax grande con flechas; el caso 16 dice 3 cm casi asintomático. Trombectomía en anticoagulados: guía HUPM no localizada en la web pública; la diapositiva del caso 14 no se ha tocado.

### MIR 07 y 08, cambios del 5/12 (00:00)
- 08: portada con neumotórax apical izquierdo pequeño (Shakhloul M, Amer A. Cureus 2025, CC BY 4.0, confirmado en PMC11968114). Sustituye a la Rx grande. Gancho del pie alineado con la portada.
- Ganchos elegidos por Claude por encargo de Eduardo: portada 1 en ambos; reel 1 en ambos.
- Trombectomía en anticoagulados, cotejado con el Protocolo de actuación en patología cerebrovascular, HUPM (Moya Molina, Rubio Esteban; Cádiz 2023, del Drive): alteplasa contraindicada si ACOD en las 48 h previas o INR > 1,7 con acenocumarol; la trombectomía solo excluye anticoagulación oral con INR > 3 (no cita los ACOD como exclusión). La diapositiva del caso 14 cuadra; sin cambios.

- 08 (6/12, 00:30): portada cambiada de nuevo a la Rx con flecha de Jain R et al. (Tomography 2025, PMC12656181, CC BY 4.0), porque Eduardo no veía el neumotórax en la de Cureus. Paciente con FQ.


## Ficha 16 (nueva) · Crisis convulsiva (`crisis-convulsiva/`), 7/12
Detalle completo en `crisis-convulsiva/DUDAS.md`.

# Ficha 16 · Crisis convulsiva (`crisis-convulsiva/`) · 7/12/2026

## Fuentes leídas
Leídas a texto completo (vía navegador de texto; los PDF se procesan por fragmentos, no siempre íntegros):
1. García Morales I, Fernández Alonso C, Behzadi Koochani N, Serratosa Fernández JM, Gil-Nagel Rein A, Toledo M, et al. Documento de consenso para el tratamiento del paciente con crisis epiléptica urgente (SEEP-SEN-SEMES). Emergencias. 2020;32(5):353-62. PMID: 33006837 (sin DOI en PubMed).
2. Alonso Avilés R, Fernández Alonso C, González Martínez F, Liñán López M; Grupo de Trabajo de NeuroSEMES. Management of status epilepticus in the emergency department: systematic review and clinical update. Emergencias. 2026;38(3):200-8. doi:10.55633/s3me/045.2026
3. National Institute for Health and Care Excellence. Epilepsies in children, young people and adults (NG217). London: NICE; 2022. Capítulo 1 (diagnóstico y evaluación). https://www.nice.org.uk/guidance/ng217
4. Brignole M, Moya A, de Lange FJ, Deharo JC, Elliott PM, Fanciulli A, et al. 2018 ESC Guidelines for the diagnosis and management of syncope. Eur Heart J. 2018;39(21):1883-948. doi:10.1093/eurheartj/ehy037 (tabla 10 y sección 7).
5. Beghi E, Carpio A, Forsgren L, Hesdorffer DC, Malmgren K, Sander JW, et al. Recommendation for a definition of acute symptomatic seizure. Epilepsia. 2010;51(4):671-5. doi:10.1111/j.1528-1167.2009.02285.x
6. ACEP Clinical Policies Committee. Clinical policy: critical issues in the evaluation and management of adult patients presenting to the emergency department with seizures. Ann Emerg Med. 2004;43(5):605-25. doi:10.1016/j.annemergmed.2004.01.017
7. Smith MD, Sampson CS, Wall SP, Diercks DB. Clinical policy: critical issues in the management of adult patients presenting to the emergency department with seizures (ACEP 2024). Ann Emerg Med. 2024;84(1):e1-e12. doi:10.1016/j.annemergmed.2024.02.018 (solo trata el estado epiléptico; remite a 2014 para la primera crisis).
8. Unidad de Epilepsia, Hospital del Mar. Epilepsia y conducción (resumen del Anexo IV del Reglamento General de Conductores).

Leídas solo en resumen o en fuente secundaria (NO texto completo):
9. Huff JS, Melnick ER, Tomaszewski CA, Thiessen MEW, Jagoda AS, Fesmire FM. Clinical policy: critical issues in the evaluation and management of adult patients presenting to the emergency department with seizures. Ann Emerg Med. 2014;63(4):437-47. doi:10.1016/j.annemergmed.2014.01.018 (recomendaciones nivel C leídas en resumen de MDedge).
10. Mercadé Cerdá JM, Toledo Argani M, Mauri Llerda JA, López González FJ, Salas Puig X, Sancho Rieger J. Guía oficial de la Sociedad Española de Neurología de práctica clínica en epilepsia. Neurología. 2016;31(2):121-9. doi:10.1016/j.nrl.2013.12.008 (extracto de la edición inglesa; algoritmo de primera crisis en figura no legible).
11. Krumholz A, Wiebe S, Gronseth GS, Gloss DS, Sanchez AM, Kabir AA, et al. Evidence-based guideline: management of an unprovoked first seizure in adults (AAN/AES). Neurology. 2015;84(16):1705-13. doi:10.1212/WNL.0000000000001487 (solo resumen; PMC no da el texto).
12. Alonso Avilés R, Fernández Alonso C, Liñán López M, González Martínez F, Fuentes Ferrer ME, Gros Bañeres B. Pacientes dados de alta tras una crisis epiléptica: modelo de riesgo de evento adverso a 30 días (RACESUR). Emergencias. 2019;31(4):245-51. PMID: 31347804 (solo resumen).
13. Harden CL, et al. Practice parameter: neuroimaging in the emergency patient presenting with seizure (AAN). Neurology. 2007;69(18):1772-80 (resumen de AFP 2008; criterios de TC urgente tomados del parámetro de 1996 citado en Kvam KA, et al. Neurohospitalist. 2019;9(2):71-8. doi:10.1177/1941874418808676).
14. Orden PRE/2356/2010 (Anexo IV del Reglamento General de Conductores): no leída en el BOE, solo a través del resumen del Hospital del Mar.

## Dudas para Eduardo
- RACESUR, variable del tipo de crisis: el resumen original (2019) dice literalmente «crisis epiléptica no convulsiva generalizada tónico-clónica», contradictorio; el artículo de 2026 lo traduce como «ausencia de crisis generalizada tónico-clónica». He puesto «crisis que no fue tónico-clónica generalizada». ¿Lo confirmas con el texto original?
- RACESUR: puntos de corte 0–1 / 2 / 3 y conductas (alta, seguimiento 48–72 h u observación, ingreso u observación prolongada) del artículo de 2026. El consenso 2020 habla de «RACESUR > 2» como alto riesgo. La escala se derivó en pacientes dados de alta (incluye epilepsia conocida), no solo en primeras crisis.
- TC urgente: ni el consenso 2020 («individualizar TC») ni NICE dan criterios; la lista (focalidad nueva, no recupera, TCE, anticoagulado, fiebre o cefalea persistente, cáncer o inmunodepresión) es la del parámetro AAN de 1996 citada en fuentes secundarias. ¿Añadimos «crisis de inicio focal» y «> 40 años», que algunas versiones incluyen? [VERIFICAR DATO CLÍNICO]
- «Primera crisis sin criterios: neuroimagen igualmente, en Urgencias o diferida si el seguimiento es fiable» es de ACEP 2004. En España se hace TC en el 85,6 % de las primeras crisis (registro ACESUR). ¿Lo dejamos así o «TC en Urgencias» sin matiz?
- Inmunodeprimido: TC y luego punción lumbar (ACEP 2004). Lo quité de la diapositiva 4 por espacio; ¿lo quieres?
- Umbrales de crisis provocada (ILAE 2010): glucemia < 36 mg/dl, Na < 115 mmol/l, Ca < 5 mg/dl, Mg < 0,8 mg/dl; la propia ILAE dice que son arbitrarios y la tabla original tiene erratas de unidades (Na figura en «mg/dl»). Se ha corregido a mmol/l. La hiperglucemia (> 450 mg/dl con cetoacidosis), urea y creatinina no se han incluido.
- Benzodiacepina tras una crisis que ya ha cedido: ninguna guía leída lo dice con esas palabras; el consenso 2020 la reserva para crisis en acúmulos. ¿Te vale «sin benzodiacepina» en la diapositiva 5 y la ficha, o lo suavizamos a «benzodiacepina solo si se repite»?
- Antiepiléptico tras primera crisis no provocada: guía SEN (nivel 1: no iniciar hasta una segunda crisis tónico-clónica de causa no determinada) y ACEP 2014 (nivel C). Con lesión cerebral previa: «puede iniciarse» (ACEP 2014, nivel C); he puesto «valóralo con Neurología».
- Cifra del 21–45 % de recurrencia a 2 años (AAN/AES 2015, solo resumen): la quité de la diapositiva 5 por espacio; no está en ninguna diapositiva.
- Diferencial síncope/crisis: cifras de la tabla 10 de la ESC 2018 (< 10 sacudidas en el síncope, 20–100 en la crisis; recuperación 10–30 s). «Ojos cerrados → psicógena» de la sección 7 (dicho para la pérdida de conciencia psicógena en general).
- EEG: NICE pide hacerlo lo antes posible (ideal < 72 h) si se solicita; el consenso 2020 habla de vídeo-EEG urgente en el «código crisis». En la ficha solo pone «Neurología y EEG», sin plazo. ¿Plazo según tu hospital?
- Conducción: grupo 1, 6 meses sin crisis tras primera crisis no provocada; también 6 meses con informe neurológico favorable si fue provocada. Grupo 2: 5 años sin crisis ni fármacos (no provocada) y 1 año con EEG (provocada). No leído en el BOE: comprobar que no haya cambios posteriores del Anexo IV. [VERIFICAR DATO CLÍNICO]
- Pie: el CTA va antes de los hashtags (igual que TEP); si quieres que el pie termine literalmente con «Envíaselo a tu R1.», hay que mover los hashtags arriba.
- Fuera de la ficha: crisis en la embarazada (eclampsia), epilepsia conocida con crisis habitual y niveles de fármaco, prolactina/CK/lactato.


## Ficha 19 · HDA (`hda/`), 7/12
Detalle completo en `borradores/hda/DUDAS.md`.

# Ficha 19 · HDA — fuentes y dudas (7/12/2026)

## Fuentes (Vancouver)
1. García-Iglesias P, Botargues JM, Feu Caballé F, Villanueva Sánchez C, Calvet Calvo X, Brullet Benedi E, et al. Management of non variceal upper gastrointestinal bleeding: position statement of the Catalan Society of Gastroenterology. Gastroenterol Hepatol. 2017;40(5):363-74. doi:10.1016/j.gastrohep.2016.11.009 — LEÍDO COMPLETO (edición inglesa, elsevier.es; últimos ~12 000 caracteres, referencias, sin leer). Edición inglesa: doi:10.1016/j.gastre.2016.11.011.
2. Gallach M, Calvet X, Lanas A, Feu F, Ponce J, Gisbert JP, et al. Guía práctica para el manejo de la hemorragia digestiva alta no varicosa. Emergencias. 2013;25:472-81. — LEÍDO COMPLETO (PDF). Sin DOI localizado; no está en PubMed. Solo como apoyo, no citado en ficha ni pie.
3. Gralnek IM, Stanley AJ, Morris AJ, Camus M, Lau J, Lanas A, et al. Endoscopic diagnosis and management of nonvariceal upper gastrointestinal hemorrhage (NVUGIH): European Society of Gastrointestinal Endoscopy (ESGE) Guideline - Update 2021. Endoscopy. 2021;53(3):300-32. doi:10.1055/a-1369-5274 — LEÍDO COMPLETO (copia del repositorio de Leiden; Thieme bloquea el acceso automático).
4. de Franchis R, Bosch J, Garcia-Tsao G, Reiberger T, Ripoll C; Baveno VII Faculty. Baveno VII - Renewing consensus in portal hypertension. J Hepatol. 2022;76(4):959-74. doi:10.1016/j.jhep.2021.12.022 — LEÍDO COMPLETO el capítulo 6 (hemorragia aguda por varices); el resto, revisado por encima (PMC11090185).
5. European Association for the Study of the Liver. EASL Clinical Practice Guidelines for the management of patients with decompensated cirrhosis. J Hepatol. 2018;69(2):406-60. doi:10.1016/j.jhep.2018.03.024 — LEÍDA la sección de hemorragia por varices (dosis de vasoactivos y antibiótico); el resto del documento (ascitis, SHR, etc.) no.
6. Gralnek IM, Camus Duboc M, Garcia-Pagan JC, et al. Endoscopic diagnosis and management of esophagogastric variceal hemorrhage: ESGE Guideline. Endoscopy. 2022;54(11):1094-120. doi:10.1055/a-1939-4887 — SOLO RESUMEN (texto completo bloqueado). Concuerda con Baveno VII/EASL; no se usa como fuente única de ningún dato.
7. Gralnek IM, Morris J, Laursen SB, et al. Endoscopic diagnosis and management of peptic ulcer bleeding: ESGE Guideline - Update 2026. Endoscopy. 2026;58(8):899-924. doi:10.1055/a-2863-8314 — SOLO RESUMEN. No citado en ficha.
No consultadas: ACG 2021 (Laine), consenso internacional 2019 (Barkun). No localicé documento AEG/SEPD ni AEEH más reciente sobre HDA; el documento español de referencia usado es el de la Societat Catalana de Digestologia (2017).

AVISO: el DOI del encargo para la ESGE 2021 (10.1055/a-1496-8969) corresponde a la guía ESGE de hemorragia digestiva BAJA (Triantafyllou K, et al. Endoscopy 2021;53:850-68). El DOI correcto de la NVUGIH es 10.1055/a-1369-5274.

## Discrepancias resueltas
- Blatchford para el alta: guías españolas, 0 puntos (y avisan de que el corte de bajo riesgo varía 0-3 según estudios); ESGE 2021, ≤ 1. En diapositiva: «0-1» con nota «española 0; ESGE ≤ 1; con melenas (1 punto) se individualiza».
- Transfusión con cardiopatía: ESGE, umbral ≤ 8 g/dl y objetivo ≥ 10; guías españolas, mantener 9-10 g/dl si cardiopatía y/o sangrado activo. En ficha: «umbral más alto»; en diapositiva 2, ESGE ≤ 8 con nota de la española y «se individualiza».
- Endoscopia en inestable: Gallach 2013, 4-6 h tras estabilizar; ESGE 2021 desaconseja ≤ 6 h y ≤ 12 h; ESGE 2026 (resumen): no ≤ 6/≤ 12 h salvo inestabilidad pese a reanimación. En diapositiva: «inestable pese a reanimar, lo antes posible».
- IBP previo: dosis 80 mg + 8 mg/h de la guía española (2017 y 2013); ESGE solo dice «dosis altas IV, considerar». La alternativa de dosis altas intermitentes (bolo IV /12 h) la recoge la ESGE para el postendoscopia, no antes; no va en diapositiva.

## Dudas clínicas para Eduardo
1. Gancho «Melenas, estable, Blatchford bajo: ¿a casa?»: con melenas el Blatchford mínimo es 1, alta solo según ESGE (la española exige 0). ¿Te parece bien o prefieres el gancho B del reel?
2. Terlipresina: puse la pauta EASL 2018 (2 mg/4 h 48 h, luego 1 mg/4 h). No verifiqué el ajuste por peso (1/1,5/2 mg según < 50, 50-70, > 70 kg) [VERIFICAR DATO CLÍNICO]. ¿Pauta de tu hospital?
3. Somatostatina: bolo 250 µg + 250 µg/h (hasta 500 µg/h) según EASL 2018. ¿Bolos repetidos en tu centro?
4. Ceftriaxona: Baveno VII la indica «en cirrosis avanzada» y según resistencias; EASL, primera elección en cirrosis avanzada; ESGE 2022 (resumen), en todos con hepatopatía crónica avanzada. Puse «ceftriaxona 1 g/24 h» sin matiz Child. ¿Suficiente?
5. ACOD: puse «revierte si es grave» sin nombrar antídotos. Idarucizumab para dabigatrán está verificado (ESGE 2021); andexanet no aparece en las fuentes leídas [VERIFICAR DATO CLÍNICO]. ¿Añadimos protocolo local?
6. Reinicio: ACO hacia el día 7 (ESGE) o 7-15 días (española); P2Y12 en ≤ 5 días. No entró en la diapositiva por espacio. ¿Lo quieres en el pie?
7. Urea < 6,5 mmol/l: en España se informa en mg/dl (≈ 39 mg/dl de urea). No lo puse en la diapositiva [VERIFICAR DATO CLÍNICO]: ¿añadimos la conversión?
8. IOT antes de la endoscopia si bajo nivel de conciencia o hematemesis activa (Baveno VII, solo varices): no incluido. ¿Lo añadimos?


## Ficha 20 · Agitación psicomotriz (`agitacion/`), 7/12
Detalle completo en `borradores/agitacion/DUDAS.md`. **Revisada el 1/1/2027: las decisiones están al final de ese archivo y prevalecen sobre lo que sigue.**

# Ficha 20 · Agitación psicomotriz: fuentes y dudas para Eduardo (7/12/2026)

## Fuentes
Leídas completas:
1. Vieta E, Garriga M, Cardete L, et al. Protocol for the management of psychiatric patients with psychomotor agitation. BMC Psychiatry. 2017;17(1):328. doi:10.1186/s12888-017-1490-0 (texto completo en PMC; protocolo español avalado por SEPB y CIBERSAM; de aquí salen las dosis orales e IM, la BARS, la desescalada y la vigilancia de la contención).
2. Wilson MP, Pepper D, Currier GW, et al. The psychopharmacology of agitation: consensus statement of the American Association for Emergency Psychiatry Project BETA Psychopharmacology Workgroup. West J Emerg Med. 2012;13(1):26-34. doi:10.5811/westjem.2011.9.6866 (texto completo en PMC, salvo la tabla de dosis, que no venía en la versión extraída).
3. American College of Emergency Physicians Clinical Policies Subcommittee on Severe Agitation; Thiessen MEW, Godwin SA, et al. Clinical policy: critical issues in the evaluation and management of adult out-of-hospital or emergency department patients presenting with severe agitation. Ann Emerg Med. 2024;83(1):e1-e30. doi:10.1016/j.annemergmed.2023.09.010 (PDF de ACEP leído hasta el 93 %; faltan los últimos apartados de referencias).
4. National Institute for Health and Care Excellence. Violence and aggression: short-term management in mental health, health and community settings (NG10). London: NICE; 2015 (página de recomendaciones en la web de NICE).
5. Fichas técnicas (CIMA, AEMPS), apartados 4.1-4.5: haloperidol 5 mg/ml solución inyectable (nº 58.345); olanzapina 10 mg polvo para solución inyectable (EMA/CIMA); midazolam 5 mg/ml solución inyectable (nº 68.903).
6. Tabla de niveles de la BARS (1-7) comprobada en PMC7792138 (J Pediatr Pharmacol Ther. 2021;26(1):33-41. doi:10.5863/1551-6776-26.1.33).

No leído completo:
- Garriga M, Pacchiarotti I, Kasper S, et al. Assessment and management of agitation in psychiatry: expert consensus. World J Biol Psychiatry. 2016;17(2):86-128. doi:10.3109/15622975.2015.1132007. Solo resumen: el editor y el repositorio de la UB estaban bloqueados. El protocolo de Vieta 2017 lo adapta a España y es el que se ha usado. No se cita en el pie ni en la ficha.
- No encontré un protocolo SEMES específico de agitación en abierto ni guía de la EPA; no se citan.

## Dudas clínicas
1. Combinación haloperidol 5 mg + midazolam 5 mg IM (diapositiva 5). Cada dosis está verificada por separado (protocolo español y ficha técnica), pero la combinación concreta no aparece así en las fuentes: ACEP avala «antipsicótico + midazolam» (droperidol o atípico) y «haloperidol ± lorazepam». La pongo porque en España no hay lorazepam IM [VERIFICAR DATO CLÍNICO: disponibilidad de lorazepam parenteral en España]. ¿La mantienes?
2. Midazolam 5 mg IM para agitación está fuera de ficha técnica (indicado para sedación y premedicación; mayores de 60: 0,025-0,05 mg/kg IM). Va marcado «fuera de ficha técnica». ¿Lo dejamos?
3. Anciano: la ficha técnica de haloperidol dice «la mitad de la dosis más baja de adulto, máx. 5 mg/día», sin cifra concreta para la agitación (en síndrome confusional del adulto, 1-10 mg IM, máx. 10 mg/día). No he puesto una cifra en mg; ¿quieres «0,5-1 mg» o «2,5 mg»? [VERIFICAR DATO CLÍNICO]. Olanzapina IM en mayores de 60: 2,5-5 mg (ficha técnica).
4. Haloperidol IM: la ficha técnica recomienda ECG basal antes de la administración IM y lo contraindica con QT largo previo. En la agitación grave a veces no se puede hacer antes; NICE propone lorazepam si no hay ECG. He puesto «ECG; no si QT largo». ¿Matizas «en cuanto se pueda»?
5. Intoxicación etílica: Project BETA prefiere haloperidol y evita benzodiacepinas; el protocolo español habla de «antipsicóticos» en general. Pongo haloperidol. ¿De acuerdo?
6. Estimulantes (cocaína, anfetaminas): benzodiacepina primero (BETA y Vieta). No he incluido manejo de hipertermia ni del síndrome de delirium agitado grave (ACEP no lo aborda). ¿Merece una nota?
7. Ketamina: ACEP la contempla (nivel C, consenso) cuando hay riesgo inmediato. No la he incluido por ser poco habitual en Urgencias españolas fuera de reanimación. ¿Quieres mencionarla?
8. Droperidol: ACEP lo prefiere, pero en España su ficha técnica es solo IV para náuseas y vómitos. No lo incluyo.
9. Contención: vigilancia cada 15 min las 2 primeras horas y después cada hora (Vieta 2017). Su protocolo pide 5 personas, cabecero a 30° y comunicar a la autoridad judicial. Lo he dejado como «comunícala según la normativa vigente». ¿Algún documento autonómico o del centro que prefieras citar?
10. Tiamina en la abstinencia: en la tabla figura sin dosis (Vieta solo dice «vitamina B»). ¿Añadimos dosis?
11. Parkinson: Vieta propone evitar haloperidol y considerar ziprasidona; he puesto «Atípico» en «Elige». [VERIFICAR DATO CLÍNICO: disponibilidad de ziprasidona IM en España.]


## Ficha 21 · Neumonía (`neumonia/`), 7/12
Detalle completo en `borradores/neumonia/DUDAS.md`. **Revisada el 1/1/2027: las decisiones están al final de ese archivo y prevalecen sobre lo que sigue.**

# Ficha 21 · Neumonía (NAC) · Fuentes y dudas para Eduardo (7/12/2026)

## Fuentes (Vancouver)
1. Menéndez R, Cilloniz C, España PP, Almirall J, Uranga A, Méndez R, et al. Neumonía adquirida en la comunidad. Normativa de la Sociedad Española de Neumología y Cirugía Torácica (SEPAR). Actualización 2020. Arch Bronconeumol. 2020;56(Supl 1):1-10. doi:10.1016/j.arbres.2020.01.014 — Leída en la web de la revista (texto completo HTML, a través de un lector automático; la tabla 1 de pautas salió desordenada en la extracción: conviene cotejarla con el PDF).
2. Julián-Jiménez A, Adán Valero I, Beteta López A, Cano Martín LM, Fernández Rodríguez O, Rubio Díaz R, et al. Recomendaciones para la atención del paciente con neumonía adquirida en la comunidad en los Servicios de Urgencias. Rev Esp Quimioter. 2018;31(2):186-202. PMID: 29619807; PMCID: PMC6159381 (sin DOI en PubMed) — Leída completa (PMC). Base de escalas, PSI modificado, biomarcadores, pruebas y primera dosis en Urgencias.
3. Martin-Loeches I, Torres A, Nagavci B, Aliberti S, Antonelli M, Bassetti M, et al. ERS/ESICM/ESCMID/ALAT guidelines for the management of severe community-acquired pneumonia. Intensive Care Med. 2023;49(6):615-32. doi:10.1007/s00134-023-07033-8 — Leída completa (PMC). Sin el material suplementario.
4. Dequin PF, Meziani F, Quenot JP, Kamel T, Ricard JD, Badie J, et al. Hydrocortisone in severe community-acquired pneumonia. N Engl J Med. 2023;388(21):1931-41. doi:10.1056/NEJMoa2215145 — Solo resumen; criterios de exclusión (gripe, shock séptico) tomados de la revisión de Kaneko (ver 7), no del texto original.
5. Jones BE, Ramirez JA, Oren E, Soni NJ, Sullivan LR, Restrepo MI, et al. Diagnosis and management of community-acquired pneumonia. An official American Thoracic Society clinical practice guideline. Am J Respir Crit Care Med. 2026;212(1):24-44. doi:10.1164/rccm.202507-1692ST — Leída parcialmente (unos 200 000 de 280 000 caracteres de la versión web): recomendaciones, comentarios, corticoides, duración y criterios de estabilidad. Falta el tramo final.
6. Metlay JP, Waterer GW, Long AC, Anzueto A, Brozek J, Crothers K, et al. Diagnosis and treatment of adults with community-acquired pneumonia. An official clinical practice guideline of the American Thoracic Society and Infectious Diseases Society of America. Am J Respir Crit Care Med. 2019;200(7):e45-67. doi:10.1164/rccm.201908-1581ST — Leídas completas las recomendaciones 1-3, 5-9, 11, 12 y 15 (PMC); no el resto.
7. Revisión de apoyo (no citada en el carrusel): Current corticosteroid therapeutic strategy for community-acquired pneumonia in adults: indications, dosage, and timing. J Intensive Care. 2025. doi:10.1186/s40560-025-00809-8 — Leída completa (PMC).
8. NICE NG250 (Pneumonia: diagnosis and management, 2025) — Solo la página de recomendaciones; no citada. CURB-65 0-1 domicilio, 2 valorar, ≥ 3 ingreso; antibiótico en < 4 h; hidrocortisona iv como corticoide de elección (sin dosis en el texto leído).
No consultadas: guía SEPAR posterior a 2020 (no encontré una actualización) ni una recomendación SEMES más reciente que la de 2018.

## Decisiones tomadas y dudas
1. **Hemocultivos y antigenurias.** El encargo decía «solo si grave» (ATS/IDSA 2019). SEMES 2018 y SEPAR 2020 los piden en todo paciente que ingresa. Seguí la española y lo dejé explícito en la nota de la diapositiva 5. ¿Te parece bien o prefieres «grave»?
2. **Duración.** SEPAR 2020: mínimo 5 días, parar tras 48 h afebril (< 37,8 °C) con como mucho un signo de inestabilidad. ATS 2025: en la no grave estable, menos de 5 días (mínimo 3); en la grave, 5 o más. Puse «5 días si 48 h sin fiebre y estable» (española). SEMES 2018 aún habla de 7 días.
3. **Azitromicina.** SEPAR 2020: 500 mg/24 h, 3 días; SEMES 2018: 5 días; ATS/IDSA 2019: 500 mg el primer día y luego 250 mg. Puse 3 días (SEPAR). ERS 2023 considera razonable 3-5 días en la NAC grave.
4. **Ceftriaxona.** SEPAR 2020: 1-2 g/24 h en planta y UCI; SEMES 2018: 2 g/24 h en ambos. En la diapositiva 6 puse 1-2 g en planta y 2 g en UCI; en la ficha, 1-2 g para los dos. ¿Unificamos a 2 g en UCI también en la ficha?
5. **Corticoide en NAC grave.** Discrepancia: ERS 2023 lo sugiere solo si hay shock (metilprednisolona 0,5 mg/kg/12 h 5 días); ATS 2025 lo sugiere en toda NAC grave salvo gripe, sin fijar fármaco ni dosis; la focused update SCCM/ESICM 2024 (Chaudhuri D, Crit Care Med 2024;52:e219-33; solo resumen) lo recomienda fuerte en NAC grave; CAPE COD usó hidrocortisona 200 mg/día iv y excluyó gripe y shock séptico; REMAP-CAP 2025 no mostró beneficio (dato de la revisión, no leído en original). SEPAR 2020 no se pronuncia. Por eso la ficha dice «valóralo; no en gripe» sin dosis. [VERIFICAR DATO CLÍNICO] si quieres poner hidrocortisona 200 mg/día en la ficha.
6. **Levofloxacino.** Dosis española 500 mg/12 h 1-2 días y luego 500 mg/24 h (SEPAR y SEMES); ATS/IDSA usa 750 mg/24 h. Puse la española solo en la diapositiva 6 (alternativa). ERS 2023 prefiere macrólido frente a quinolona en la NAC grave.
7. **Umbrales de biomarcadores.** PCT ≥ 1 ng/ml y lactato ≥ 2 mmol/l como criterio de ingreso salen del PSI modificado de SEMES (Julián-Jiménez); no aparecen en SEPAR ni ATS. ATS/IDSA 2019: no usar la PCT para decidir si empezar antibiótico.
8. **«Lactato > 3, hiponatremia o hipoglucemia suman gravedad»** (SEMES citando ATS/IDSA 2007): lo quité de la diapositiva 4 por espacio. ¿Lo recuperamos?
9. **SatO2 de corte.** Ingreso con SatO2 < 90 % o PaO2 < 60 (PSI modificado); gasometría si SatO2 ≤ 93 % o FR > 20 (SEMES). SEMES pone < 93 % como criterio de derivación desde Primaria. Comprueba que no confunda.
10. **Mayores de 80 años.** Cillóniz C, et al. Arch Bronconeumol 2023;59:19-26 (doi:10.1016/j.arbres.2022.08.012; solo resumen): en ≥ 80 años con solo criterios menores, la planta puede ser aceptable. No lo incluí; podría servir para el reel «80 años, vive sola».
11. **Pie.** Termina con el CTA y después los hashtags (mismo orden que el pie de TEP). Si el pie debe acabar literalmente en «Guárdalo para tu próxima guardia.», hay que mover los hashtags arriba. 2199 caracteres: al límite.


## Ficha 22 · Hiponatremia (`hiponatremia/`), 7/12
Detalle completo en `borradores/hiponatremia/DUDAS.md`.

# Ficha 22 · Hiponatremia · Fuentes y dudas (7/12/2026)

## Fuentes (Vancouver)
1. Barajas Galindo DE, Ruiz-Sánchez JG, Fernández Martínez A, Runkle de la Vega I, Ferrer García JC, Ropero-Luis G, et al. Consensus document on the management of hyponatraemia of the Acqua Group of the Spanish Society of Endocrinology and Nutrition. Endocrinol Diabetes Nutr. 2023;70(Suppl 1):7-26. doi:10.1016/j.endien.2022.11.006 — Texto completo leído en elsevier.es (edición inglesa); la parte final de la sección de sobrecorrección llegó cortada. Fuente principal (española).
2. Runkle I, Villabona C, Navarro A, Pose A, Formiga F, Tejedor A, et al. Tratamiento de la hiponatremia secundaria al síndrome de secreción inadecuada de la hormona antidiurética: algoritmo multidisciplinar. Nefrologia. 2014;34(4):439-50. doi:10.3265/Nefrologia.pre2014.Apr.12220 (también en Med Clin (Barc). 2013;141(11):507.e1-10. doi:10.1016/j.medcli.2013.09.002) — Texto completo leído (Nefrología); el diagrama del algoritmo 1 salió ilegible en la extracción, se usó la parte narrativa.
3. Spasovski G, Vanholder R, Allolio B, Annane D, Ball S, Bichet D, et al. Clinical practice guideline on diagnosis and treatment of hyponatraemia. Eur J Endocrinol. 2014;170(3):G1-47. doi:10.1530/EJE-13-1020 — Leídos completos los apartados 5 (definiciones), 6 (diagnóstico) y 7 (tratamiento, incluida la sobrecorrección); no leídos los anexos ni toda la justificación.
4. Baek SH, Jo YH, Ahn S, Medina-Liabres K, Oh YK, Lee JB, et al. Risk of overcorrection in rapid intermittent bolus vs slow continuous infusion therapies of hypertonic saline for patients with symptomatic hyponatremia: the SALSA randomized clinical trial. JAMA Intern Med. 2021;181(1):81-92. doi:10.1001/jamainternmed.2020.5519 — SOLO RESUMEN (PMC no da el texto completo). Se usa solo para la frase «bolos, no perfusión lenta: igual de seguros» (misma sobrecorrección, menos tratamiento de rebaja, más pacientes en objetivo a la hora). No se cita su pauta de bolos.
5. Verbalis JG, et al. Am J Med. 2013;126(10 Suppl 1):S1-42. doi:10.1016/j.amjmed.2013.07.006 — No leído; no se usa.

## Discrepancias anotadas (en la diapositiva va la española o el rango)
- Bolo: europea 150 ml en 20 min, repetible 2 veces (hasta 3) o hasta +5 mmol/l; SEEN 100-150 ml en 10-20 min; Runkle 100 ml hasta 3 veces. Diapositiva: 150 ml en 20 min y nota con la SEEN (coincide con MIR 05, caso 9).
- Objetivo: europea +5 mmol/l en la primera hora; SEEN +4-6 en las primeras 4-6 h; Runkle +6-8. En la diapositiva, +5 (europea, igual que MIR 05).
- Techo: europea 10 en 24 h y 8 en cada 24 h siguiente; SEEN < 10 en 24 h y < 18 en 48 h, < 8 y < 16 con factores de riesgo (desnutrición, hipopotasemia, hepatopatía, alcohol, Na ≤ 120). La europea añade tiazidas y antidepresivos como factores. Va la SEEN.
- Corrección por glucosa: SEEN 1,6 por cada 100 mg/dl por encima de 100 (y 4 por cada 100 por encima de 400); europea 2,4 por cada 5,5 mmol/l. Va el rango.
- Sobrecorrección: europea, con experto, glucosado 10 ml/kg en 1 h y desmopresina 2 µg IV no antes de cada 8 h; SEEN glucosado al 5 % 3-4 ml/kg/h 4 h y desmopresina 1-3 µg IV o SC cada 8-12 h; Runkle 1-2 µg cada 6 h. Va 2 µg IV (cabe en las tres) y ambas pautas de glucosado.
- Vómitos: grave en la europea, moderado en la SEEN (anotado en la diapositiva 3).

## Dudas para Eduardo
1. Portada «Sodio 118 y asintomático: sin hipertónico»: es correcta para la crónica sin síntomas moderados ni graves (europea 7.4), pero no dice «crónica». ¿Te vale o prefieres «Sodio 118 de días y sin síntomas»?
2. Moderados: la europea propone un solo bolo de 150 ml; Runkle, perfusión de 0,5 ml/kg/h; la SEEN no da pauta. ¿Cuál usáis en el HUPM?
3. Destino: solo está verificado «síntomas graves: entorno con monitorización clínica y bioquímica estrecha» (europea 7.1.1.4). ¿UCI, intermedios u observación en tu centro? No he puesto criterio de alta para la crónica leve asintomática [VERIFICAR DATO CLÍNICO].
4. Controles: la SEEN pide sodio cada 2 h al principio; la europea, tras cada bolo y a las 6 y 12 h una vez mejora. En la diapositiva solo «sodio tras cada bolo». ¿Añadimos la frecuencia posterior?
5. Desmopresina proactiva (pauta «clamp»): no aparece en las fuentes leídas; no se incluye.
6. No he incluido la diuresis acuosa tras reponer volemia o retirar la tiazida como causa de sobrecorrección: no la he verificado en el texto leído [VERIFICAR DATO CLÍNICO]. ¿La añadimos al pie o al reel?
7. «Tiazidas: retíralas» se apoya en MIR 05 y en la SEEN (fármaco causante); confirma que te parece bien formulado así.


## Revisión 7/12 de las Fichas 16 (crisis convulsiva) y 17 (pielonefritis): decisiones de Eduardo
Informe en el proyecto: `claude/revision-fichas-16-17.md`.
- Ficha 17, tratamiento oral: primera opción ceftriaxona IV (una dosis) + cefalosporina oral; quinolona solo dirigida.
- Ficha 17, urosepsis y BLEE: «revisa la guía del hospital». Guía antimicrobiana HUPM/San Carlos (guia.implemento.es, «Infecciones urinarias», leída en resumen, no literal): oral cefuroxima 500 mg/12 h o cefixima 400 mg/24 h, 7 días; ingreso ceftriaxona 1-2 g/24 h; riesgo de BLEE o sepsis: + amikacina 15 mg/kg/día o pip-tazo 4 g/8 h; shock: meropenem 1 g/8 h + vancomicina; alergia: aztreonam + amikacina; prostatitis 2 semanas con quinolona, 4 con otro; riesgo BLEE: contacto sanitario, antibiótico IV en 90 días, colonización. Cefpodoxima y ceftibuteno, retirados de la ficha (la guía no los cita).
- Dudas que siguen: dosis de la guía HUPM sin cotejar con el texto literal; RACESUR y criterios de TC (Ficha 16) como estaban.

## Ficha 23 · Shock indiferenciado (11/12/2026)
Dudas en `borradores/shock/DUDAS.md`. Principal: volumen en sepsis (GT-LATINFURG individualiza frente a SSC ≥ 30 ml/kg; se muestran ambas, criterio del rango), sin dosis de noradrenalina, ventanas RUSH sin leer el original.

## Ficha 24 · TSV de QRS estrecho (11/12/2026)
Dudas en `borradores/tsv/DUDAS.md`. Principal: ERC 2025 no leído (energía 70-120 J como en la Técnica 05), adenosina hasta 18 mg (ESC 2019), REVERT solo abstract para las cifras.

## Ficha 27 · Bradicardia sintomática (18/12/2026)
Dudas en `borradores/bradicardia/DUDAS.md`. Principal: **discrepancia de dosis de atropina** entre ERC/RCUK 2025 (0,5 mg) y AHA 2025 (1 mg), sin guía española propia (el CERCP adopta la ERC): se usa la europea y se muestra la de la AHA entre paréntesis; Eduardo decide. ERC 2025 no leído en texto completo (datos de RCUK 2025, derivado). Dopamina solo en AHA.

## Prueba 01 · Gasometría en 5 pasos (18/12/2026)
Dudas en `borradores/prueba-gasometria/DUDAS.md`. Principal: aprobar el prototipo de la familia Prueba; compensación de la acidosis metabólica 1 por 1 (Nefrología al día, SEN 2025) frente a 1,2 o Winter; referencia de albúmina de 4 g/dl sin cifra explícita en la fuente.

## Ficha 29 · TCE leve: a quién hacer TC (25/12/2026)
Dudas en `borradores/tce-leve/DUDAS.md`. Principal: **discrepancia entre guías en el anticoagulado con GCS 15**: el consenso español (SEMES y otras, 2024) admite GFAP + UCH-L1 con factores de riesgo; NICE 2023 dice valorar TC en < 8 h y ACEP 2023 no acepta reglas clínicas para descartarla. Observación tras TC normal: rango (ACEP sin observación sistemática; consenso español 6-24 h). Regla canadiense contrastada con la tabla de ACEP, original de Stiell solo en resumen.

## Técnica 06 · Paracentesis (25/12/2026)
Dudas en `borradores/tecnica-paracentesis/DUDAS.md`. Principal: si la albúmina (8 g/l si > 5 l, BSG/BASL 2021) va en una técnica; «2 cm» del trayecto en Z sin fuente de guía; sin guía española de la técnica en texto completo. El vídeo v2 del 7/12 no está en el repositorio: hay que renderizarlo de nuevo.

## 1/1/2027 · Ficha 30 dolor abdominal y Paper 03 lidocaína y SNG
Dudas completas en `borradores/dolor-abdominal/DUDAS.md` y `borradores/paper-sng-lidocaina/DUDAS.md`. Resumen:
- Ficha 30: sin fuente española; Gans 2015 solo en resumen [VERIFICAR DATO CLÍNICO]; aneurisma/ectópico y β-hCG sin cotejar esta semana con una guía en texto completo [VERIFICAR DATO CLÍNICO]; corte de edad 65 frente a 75; frase «Analgesiar no impide diagnosticar».
- Paper 03: dosis por pulsación del spray al 10 % en España [VERIFICAR DATO CLÍNICO]; comprobación de la posición por auscultación en el ensayo; tamaño del efecto probablemente inflado.
- Discrepancia de reglas: la skill `urgencias-control-copy` pide una pregunta como CTA; `GUIA_PUBLICACIONES.md` (punto 5) y la prueba del 1/12 piden un solo CTA sin pregunta. Se sigue la guía.
