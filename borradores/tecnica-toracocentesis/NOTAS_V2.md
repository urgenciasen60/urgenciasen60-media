# Técnica 03 · Toracocentesis v2 — notas (6/12/2026)

Eduardo (6/12, 00:02): acepta las decisiones de contenido propuestas (portada amarilla; fuera anticoagulación y dosis por peso en la ficha; cierre tipo «¿Disnea o dolor durante la evacuación? Para»; punto lateral/posterolateral, nunca paravertebral; eco obligatoria salvo emergencia; máx. 1,5 l, sin vacío; catéter si > 60 ml; edema de reexpansión < 1 %; Rx solo si síntomas/complicaciones/varios intentos). La estructura de 5 pasos vale.

Vídeo: mejorar. Arreglar la mano que sostiene la sonda (los dedos atraviesan la sonda). Insertar eco real (clips en `eco/`, ver CREDITOS.md).

Referencia de estilo (solo inspiración, no copiar): YouTube FiBsn5GWhRI, «¿Cómo se trata las efusiones pleurales?» (Cirujanos Tórax Cali / Sociedad de Cirujanos de Tórax). Primeros 20 s: fondo negro; paciente sentado inclinado sobre almohada en mesa; vista posterior con cuerpo translúcido tipo rayos X, pulmones visibles y derrame amarillo en la base; zoom a la base; primer plano lateral de jeringa con aguja entrando en la piel con mano enguantada.

## Vídeo v2 hecho (6/12, madrugada)
- Escena: `tools/3d/humano/toracocentesis_v2.py` (stills y anim orbit|eco|rayos|anestesia|puncion|cateter; `proyecta` da la posición en imagen de la marca y de la zona paravertebral). Corte: `tools/3d/corte_torax.py`. Montaje: `tools/3d/montaje_toracocentesis_v2.py` con `CORTE_LBL='[(720,700,600,640,"Derrame"),(990,520,800,800,"Pulmón"),(700,1076,640,960,"Aguja"),(430,1180,600,1150,"Costilla"),(484,1290,600,1330,"Vena · arteria · nervio")]'`.
- Render: 540 × 960, 16 muestras, 15 fps con interpolación a 30; planos fijos a 1080 × 1920. Unas 3 h en 2 núcleos.
- Portada del carrusel: se mantiene negra (T01 y T02 salieron así); dorso de la ficha con CTA «Guárdalo para tu próxima guardia».
- Reel: sin rehacer (regla: primero el OK a ficha y vídeo).

## v2.1 (6/12, mañana), pedido por Eduardo
- Fuera los rótulos de la eco (Líquido/Pulmón); queda solo el crédito.
- Rótulos sincronizados: el de la zona paravertebral aparece con la imagen de rayos X ya quieta (los 18 primeros fotogramas y se congela); los del corte salen a 22,7 s, con la aguja ya parada, y se quedan 2,3 s.
- Anestesia: «Mepivacaína o lidocaína» (en su hospital se usa más la mepivacaína). Evacuadora: set de toracocentesis (viene todo preparado) o catéter con llave de tres pasos. Mismo cambio en las diapositivas 4, 5 y 7.
