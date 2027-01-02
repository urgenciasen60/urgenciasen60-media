# «¿Por qué…?» 01 · Potasio e insulina en la cetoacidosis (borrador del 2/1/2027)
**Aprobado por Eduardo el 2/1/2027 (vídeo sin voz y los dos ajustes clínicos). Sale el lun 11/1/2027 a las 21:00. Lo sube él a mano desde la app, con música, en Instagram y TikTok. No programar en Buffer ni Metricool; no publicar sin sonido.** Encargo: `claude/encargo-reels-por-que` (proyecto). 37 s (versión 3, 2/1/2027: sin voz, a petición de Eduardo; solo subtítulos y pista en silencio, la música la pone él en la app) (excepción aprobada para estos 4 reels).

## Ganchos
- A (usado): «El potasio era normal. Pones la insulina, y horas después, esto.»
- B: «En la cetoacidosis, el potasio de la sangre engaña.»
- C: «Potasio normal. ¿Pones ya la insulina?»

## Escenas
| Tiempo | Pantalla | Subtítulo |
|---|---|---|
| 0-3,5 s | Monitor. K 4,6 → 2,9; 0 → 24 h; T aplanada, onda U y extrasístoles | El potasio era normal. Pones la insulina, y horas después, esto. |
| 3,5-4 s | «¿POR QUÉ?» | ¿Por qué? |
| 4-14 s | Esquema: el K sale a la sangre y se va por la orina. Barras: cuerpo vacío, analítica 4,6 | En la cetoacidosis, el potasio de la sangre engaña. Casi todo está dentro de la célula. Sin insulina y con acidosis, se sale. Y se pierde por la orina. El cuerpo se vacía, y la analítica, normal. |
| 14-15,7 s | «EL PELIGRO VIENE AHORA» | Pero el peligro viene ahora. |
| 15,7-19 s | La insulina activa la bomba; el K entra; analítica 4,6 → 2,9 | La insulina lo devuelve a la célula. Y en la sangre, apenas queda. |
| 19-20 s | Monitor, K 2,9, extrasístoles | Riesgo de arritmia. |
| 20-29 s | Tarjetas: K bajo; K normal («Si orina y sin fallo renal. K alto: insulina sola»); repite a las 2 h | Por eso, potasio antes que insulina. ¿Está bajo? La insulina espera, y repones. ¿Es normal? Insulina, y repones también. Y a las dos horas, repites. |
| 29-34 s | Ficha 15 y CTA | Las cifras, en la Ficha quince. Envíaselo a quien vaya a poner la insulina sin ver el potasio. |

## Comprobación clínica
Texto completo del consenso, en su publicación simultánea (Diabetologia 2024, doi:10.1007/s00125-024-06183-8, PMC11343900), apartado «Potassium» y tabla 3: depleción corporal con K sérico normal o alto al ingreso; salida de K por acidosis y déficit de insulina; K < 3,5: retrasar la insulina; reponer por debajo de 5,0; control a las 2 h de iniciar la insulina y después cada 4 h; riesgo de arritmias.
- La bomba (Na/K-ATPasa) es fisiología general; el consenso habla solo de entrada de K en la célula con la insulina.
- La caída simulada (4,6 → 2,9) se muestra en 24 h, no en 4 h como en la versión 1. El consenso describe 1-2 mmol/l en 48 h. OK de Eduardo el 2/1/2027.
- Añadido en la tarjeta de K normal: «Si orina y sin fallo renal». OK de Eduardo el 2/1/2027.

Montaje: `tools/reel_porque01.py tools/voz/porque01-subtitulos.txt salida.mp4`. Los tiempos de la tabla son de la versión con voz; los vigentes están en ese archivo de subtítulos. En las tarjetas no hay subtítulo, porque repetiría el texto. Portada: `portada.jpg`.
