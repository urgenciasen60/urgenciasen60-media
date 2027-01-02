# «¿Por qué…?» 01 · Potasio e insulina en la cetoacidosis (borrador del 2/1/2027)
**Pendiente del OK de Eduardo a guion, constantes y vídeo. No programar.** Encargo: `claude/encargo-reels-por-que` (proyecto). 54 s, voz D y subtítulos (excepción aprobada para estos 4 reels).

## Ganchos
- A (usado): «El potasio era normal. Pones la insulina, y unas horas después, esto.»
- B: «En la cetoacidosis, el potasio de la sangre engaña.»
- C: «Potasio normal. ¿Pones ya la insulina?»

## Escenas
| Tiempo | Pantalla | Locución |
|---|---|---|
| 0-5 s | Monitor. K 4,6 → 2,9; 0 → 4 h; T aplanada, onda U y extrasístole | El potasio era normal. Pones la insulina, y unas horas después, esto. |
| 5-6 s | «¿POR QUÉ?» | ¿Por qué? |
| 6-23 s | Esquema: el K sale de la célula a la sangre y se va por la orina. Barras: cuerpo vacío, analítica 4,6 | Porque en la cetoacidosis, el potasio de la sangre engaña. Casi todo el potasio está dentro de la célula. Sin insulina y con acidosis, se sale a la sangre. Y de ahí, se pierde por la orina. El cuerpo se vacía. Pero la analítica sigue normal, o incluso alta. |
| 23-26 s | «Y ESO NO ES LO PELIGROSO» | Y eso todavía no es lo peligroso. |
| 26-31 s | La insulina activa la bomba; el K entra; analítica 4,6 → 2,9 | La insulina enciende la bomba que mete el potasio en la célula. Y en la sangre, apenas queda. |
| 31-34 s | Monitor, K 2,9, extrasístoles | Ahí pueden llegar las arritmias. |
| 34-46 s | Tarjetas: K bajo, K normal (y alto), repite a las 2 h | Por eso, antes de la insulina, mira el potasio. Si está bajo, la insulina espera, y primero repones. Si es normal, pones insulina y también repones. Y a las dos horas, lo repites. |
| 46-54 s | Ficha 15 y CTA | Las cifras, en la Ficha quince. Envíaselo a quien vaya a poner la insulina sin ver el potasio. |

## Comprobación clínica
Texto completo del consenso, en su publicación simultánea (Diabetologia 2024, doi:10.1007/s00125-024-06183-8, PMC11343900), apartado «Potassium» y tabla 3: depleción corporal con K sérico normal o alto al ingreso; salida de K por acidosis y déficit de insulina; K < 3,5: retrasar la insulina; reponer por debajo de 5,0; control a las 2 h de iniciar la insulina y después cada 4 h; riesgo de arritmias.
- La bomba (Na/K-ATPasa) es fisiología general; el consenso habla solo de entrada de K en la célula con la insulina.
- La caída simulada (4,6 → 2,9 en 4 h) es más rápida que la típica del consenso (1-2 mmol/l en 48 h). **Decisión de Eduardo.**
- «Si es normal, también repones»: supone que orina y que no hay insuficiencia renal. No se dice en el vídeo. **Decisión de Eduardo.**

Montaje: `tools/voz/locucion.py tools/voz/porque01.txt voz.wav 0.95` y `tools/reel_porque01.py voz.wav salida.mp4`. Portada: `portada.jpg`.
