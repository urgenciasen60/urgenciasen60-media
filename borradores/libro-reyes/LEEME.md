# Libro y algoritmos de Reyes, 15 temas (28/12/2026). Intermedio elegido para Reyes (OK de Eduardo, 1/1/2027)
- `Algoritmos 1 - Basico.pdf`, `2 - Intermedio`, `3 - Avanzado` (A4) y `Libro de consulta.pdf` (A5).
- Texto: `tools/libro/NN.md`. Generador: `python3 tools/libro_reyes.py <carpeta>`. `FINAL=1` quita las marcas †: solo cuando estén cotejadas.
- Referencias: `referencias/referencias.xlsx` y `.ris` (`python3 tools/referencias.py`). Al citar una fuente nueva, añadirla a `tools/libro/refs.py` o con su DOI en el pie; los metadatos salen de `referencias/pubmed.json`.
- † = dato que no se ha leído en la fuente original. Lista completa en la hoja «Datos por cotejar».

**Bloqueo antes de publicar:** la página del asma usa la GEMA 5.5 y SEMES 2026. La GEMA 6.0 (25/11/2026) mantiene SaO₂ > 92 %, pero cambia la clasificación (no grave, grave, muy grave; corte en 92 %) y valora el alta a la hora. Visto solo en extractos: falta el PDF.

## Diferencias con las fichas publicadas
1. Hiperpotasemia: la UKKA (julio de 2026) usa 30 ml de gluconato cálcico en 10 min; la ficha, 10 ml en 2-3 min. El libro mantiene la ficha y cita la otra.
2. Asma: SEMES 2026 (Rev Esp Urg Emerg 2026;5:134-43) pide SpO₂ > 92 %; la ficha decía > 90 %. El libro lleva 92. Al alta, corticoide inhalado con formoterol.
3. SCACEST, ICP entre 12 y 48 h: no estaba en la ficha; marcada †.
4. Código ictus: el despertar se cuenta desde que se le vio bien (ficha); la ESO usa el punto medio del sueño (†).
5. HTA (cotejada el 28/12 con la ESC 2024): en el embarazo la emergencia empieza en 160/110 mantenida 15 min; magnesio 4 g y 1 g/h; feocromocitoma, fentolamina o labetalol. La Ficha 08 no recoge el umbral del embarazo.
6. Punción lumbar (ESCMID 2016, leída el 28/12): dexametasona tardía hasta 4 h tras el antibiótico (otras fuentes, 12 h); ampicilina desde los 50 años y también con diabetes o cáncer; se añade la profilaxis de contactos. La ESCMID pide TC solo con GCS < 10; el libro mantiene < 15 (IDSA) y explica la diferencia.

## Cotejado el 28/12
El intermedio no tiene ya ninguna †. Fuentes: ESC 2024, fichas técnicas AEMPS (labetalol, dexketoprofeno, esmolol), de Gans 2002, Glatstein 2012, Ong 2026. ESCMID 2016 (PDF completo). La posición ESC 2019 no se ha leído y no se cita en el libro.
