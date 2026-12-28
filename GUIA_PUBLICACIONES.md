# Guía de publicaciones de @urgenciasen60

Reglas aprendidas de los datos. Se aplican a toda pieza nueva y a los reels. Base:
- `investigacion/auditoria-2026-11.md`: nuestros datos de Metricool del 16 al 28/11.
- `investigacion/tendencias-2026-11.md`: 10 cuentas del nicho.
- `investigacion/auditoria-2026-12.md` y `investigacion/plan-experimentos-2026-12.md`: auditoría del 16/11 al 1/12 y pruebas aprobadas por Eduardo el 1/12/2026 (hora, CTA y gancho del reel).

Se revisa cada mes con una auditoría y un estudio de tendencias nuevos. Si choca con una regla de `COLA.md`, manda `COLA.md`, y se anota la discrepancia en `borradores/REVISION.md`.

## 1. Qué medimos

- La métrica principal son los **envíos y guardados por cada 1000 personas alcanzadas**, no las visualizaciones ni los me gusta. Lo que más se ha enviado en noviembre: Punción lumbar (91–114 ‰) e Hiperpotasemia (100 ‰).
- Cada pieza se compara con la mediana de su formato en la propia cuenta (múltiplo). Por debajo de 1,5× es un día normal.
- Con menos de 5 piezas en una familia no se sacan conclusiones.

## 2. Ganchos

En noviembre, el 78 % de quien abre un reel se fue antes de los 3 s.

- El primer segundo enseña el problema clínico, no el título: el ECG, la cifra que engaña o la decisión pendiente. Nunca abrir con «Ficha 05» ni con el nombre del tema solo.
- **Excepción (Eduardo, 28/11): las Guías** resumen un documento existente y pueden abrir con su título, en la portada del carrusel y en el primer plano del reel. El resto de reglas se les aplica igual.
- El gancho dura 3 s o menos y no lleva saludos ni dosis (regla de reels del 22/11).
- Fórmulas que funcionan en el nicho (usar una por pieza):
  1. **Caso de guardia con una decisión de destino**: «Son las 4 de la mañana… ¿alta?». Incluye el dato que engaña: troponina normal, ECG trampa.
  2. **Lo que ya no se hace / lo que nunca se hace**, con la guía que lo cambió: «Corticoide a todos al alta. Ya no».
  3. **Atajo numerado**: «Solo 2 de los 4 se desfibrilan», «3 preguntas antes de…».
- El tono sigue siendo para aprender: el gancho puede ir contra lo aprendido, pero el texto no señala a nadie. «Error» puede usarse de forma puntual en un gancho cuando sume (Eduardo, 6/12/2026), nunca como recurso fijo en todos los vídeos o carruseles.
- **Prueba (1/12/2026):** en los reels nuevos se alternan la fórmula 1 y la fórmula 2, hasta 5 reels por variante. Se mide el salto en 3 s y el tiempo medio. Objetivo: más del 35 % pasa de 3 s (hoy ~21 %).

## 3. Temas

- Además de la regla de las 4 de la mañana, se prioriza la **decisión con matices** (¿TC antes?, ¿cuándo dializar?, ¿alta o ingreso?) frente al algoritmo de tratamiento puro: es lo que más se envía entre compañeros.
- Una vez al mes, como mínimo, una pieza con la fórmula «ya no se hace», respaldada por una guía reciente.

## 4. Formatos

- **Carrusel**: sigue siendo la pieza principal. Los carruseles de TikTok (modo fotos) rinden más que los vídeos, en nuestra cuenta y en el nicho (en @mirmedic, 3,4 veces más). Todo carrusel se publica también en TikTok.
- **Orden de producción (Eduardo, 5/12/2026):** no se produce ningún reel hasta que Eduardo confirme la ficha o el carrusel. Primero diapositivas, ficha final y pie; con el OK, el reel. Vale para piezas nuevas y revisiones.
- **Reel**: el primer segundo sigue el punto 2, cada plano dura 4 s o menos y cada escena lleva un solo mensaje. El cierre remite a la ficha y lleva el CTA del punto 5. Objetivo: que más del 35 % pase de los 3 s.
- **Estilo de los reels desde el 28/12/2026 (Eduardo): «El monitor».** Todo reel que se monte a partir de hoy usa esta plantilla; la de texto sobre fondo de color (`tools/reel.py`) deja de usarse para piezas nuevas.
  - Modelo: `borradores/monitor-prototipo/mon.py`. Monitor simulado con constantes en movimiento, pitido, alarma y cronómetro; unos 15 s; cuatro fases: gancho, decisión, solución y cierre que remite a la ficha con el CTA del punto 5.
  - Siempre con el rótulo «SIMULACIÓN». Sin dosis. Las constantes tienen que ser coherentes con la ficha y Eduardo las ve en el guion antes de montar el reel.
  - Se mantienen la orden de producción (primero el OK de la ficha), los 340 px libres arriba, la fuente en el pie y la marca abajo.
  - Los reels ya programados el 28/12 salen como están: pielonefritis (29/12), MIR 11 (30/12) y MIR 12 (8/1). El de la Técnica 02 (3/1) también, porque ya está validado. El de TEP se rehace con el monitor cuando la ficha tenga el OK.
  - Series MIR, guías, papers y técnicas: mismo estilo (fondo, tipografía, sonido y cronómetro). Si la pieza tiene una imagen real (ECG, TC, radiografía), ocupa la pantalla en lugar de las constantes. El vídeo de técnica de 60 s no cambia.
  - Revisión tras los 5 primeros reels: comparar el abandono antes de 3 s con la mediana anterior (77 %) y llevar el dato a Eduardo.
- **Serie MIR**:
  - en vídeo, la imagen (ECG, radiografía o TC) a pantalla completa desde el primer segundo, con la pregunta encima, nunca solo texto;
  - en carrusel, la imagen va en la portada.
  - El reel de pregunta en texto tuvo un 92 % de salto.
- **Técnicas**: vídeo de 60 s sin voz, con subtítulos (regla del 25/11).

## 5. Pie de foto y CTA

- Los primeros 125 caracteres (lo que se ve antes de «… más») llevan el gancho o la perla completa.
- **CTA (cambio del 1/12/2026):** cada pieza lleva **un solo CTA**, visible en la imagen (última diapositiva del carrusel y último plano del reel), y el pie de foto termina con ese mismo CTA. Se retira la pregunta final del pie mientras dure la prueba (en noviembre hubo 1 comentario en 15 piezas).
  - Variante A: «Envíaselo a tu R1».
  - Variante B: «Guárdalo para tu próxima guardia».
  - Se alternan por pieza; hasta 5 piezas por variante. Se mide en envíos y guardados por 1000 de alcance.
- Fuente en estilo Vancouver y aviso de que el contenido es formativo, al final. Como mucho 5 hashtags específicos.
- Antes de dar una pieza por lista, pasar la revisión de la skill `urgencias-control-copy` (pie de foto y ritmo) si está disponible. Si no, aplicar a mano los criterios de este punto y del punto 4.

## 5 bis. Checklist «Mejora por pieza» (Eduardo, 5/12/2026)

Obligatorio en cada ficha o carrusel. Se guarda en `borradores/<tema>/MEJORA.md` y **se muestra completo en la conversación** (no basta con citar el archivo). No toca el contenido clínico.

Orden (Eduardo, 5/12): primero se propone, él elige y después se produce.
1. Entrega: diapositivas, pie, checklist completo y guion del reel escena por escena (textos exactos).
2. Eduardo elige ganchos y valida carrusel y guion.
3. Solo entonces se aplica lo elegido y se monta el reel.

- 3 ganchos de portada (marcar el usado).
- 3 ganchos de reel, sin cifras ni dosis (marcar el propuesto y su fórmula).
- Guion del reel (escenas, textos y tiempos). El reel no se monta hasta el OK de la ficha y del guion.
- 8 términos de búsqueda.
- 3 grupos de hashtags (tema, urgencias, formación); en el pie, 5 como máximo.
- 3 titulares de historia.
- Lo que dependa de un tema o fecha no decididos (encuesta, fecha de historia) se deja sin hacer y se avisa.

## 6. Horarios

- **Prueba de hora (1/12/2026):** los carruseles de ficha de la Ficha 10 a la 19 se publican a las **12:00 o a las 18:00**, alternando por pieza y con Instagram y TikTok en franjas distintas (calendario en `investigacion/plan-experimentos-2026-12.md`). Línea base: las piezas ya publicadas a las 21:00. Gana la franja con mediana ≥1,3× la de las 21:00 y mayor que la otra; si no, se mantiene 21:00. Revisión hacia el 9/1/2027.
- Siguen igual durante la prueba: la serie MIR (14:00), los reels, las técnicas (vídeo 17:00 y carrusel 21:00), los domingos de guías y papers (21:00; reel 12:00) y las Fichas 07, 08 y 09, ya programadas a las 21:00.
- Metricool, TikTok: máximos a las 10:00, 12:00 y 18:00; las 21:00 rinden en torno al 45 % del máximo. Instagram: Metricool no tiene datos propios aún (todo en 0).

## 7. Qué no copiar

Humor de guardia, vídeos personales y promociones dan mucho alcance en el nicho, pero apenas se guardan (1–3 ‰). No encajan en un canal sin cara de consulta rápida. Las colaboraciones con otras cuentas sí multiplican el alcance, pero con la cuenta pequeña (Eduardo, 1/12) se aplazan hasta que pase de unos 150 seguidores: entonces, como mucho una al mes, con cuentas sanitarias afines (por ejemplo @tambienllego_ o @semesmir).
