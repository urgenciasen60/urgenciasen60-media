"""Reels de Cuenta atrás MIR, episodios 11 y 12 (28/12/2026), según GUIA_PUBLICACIONES: imagen real a pantalla
desde el primer segundo, gancho ≤ 3 s, planos ≤ 4 s, sin voz, CTA único igual que el carrusel.
MIR 11: fórmula 1 (decisión), CTA B. MIR 12: fórmula 2 («no con esta aorta»), CTA B (28/12).
python3 tools/reel_mir_11_12.py <11|12> <dir_salida> [frames]"""
import os, sys, subprocess; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel import *
MG = "#0E4A37"; THEME[MG] = (W, Y, "#DDEEE6", Y, K)
ROOT = os.path.dirname(HERE); sp = lambda h: f'<div style="height:{h}px"></div>'
B = lambda ep, f: "file://" + os.path.join(ROOT, "borradores", f"mir-ep{ep}", f)
def img(src, w=900): return f'<img src="{src}" style="width:{w}px;display:block;border:4px solid {Y}">'
def op(l, t): return f'<div style="display:flex;gap:26px;align-items:baseline;font-size:52px;font-weight:700;line-height:1.2"><span style="font-family:Anton;font-size:64px;color:{R}">{l}</span><span>{t}</span></div>'
PIENSA = (K, [big("PIENSA", 300, Y), txt("3 segundos", 80)], [(2, 3.0)])
def fin(ep, cta): return (K, [big("SOLUCIÓN JUSTIFICADA EN EL CARRUSEL", 92, Y), f'<img src="{B(ep, f"urgenciasen60-mir-ep{ep}-1.jpg")}" style="width:430px;display:block;box-shadow:0 24px 70px rgba(0,0,0,.6)">', txt(cta, 58, Y)], [(2, 2.4), (3, 3.2)])
E = {
"11": [
 (K, [img(B("11", "assets/ecg_hiperk.jpg")), big("EL POTASIO NO BAJA Y NO ORINA", 92, Y), big("¿DIÁLISIS?", 190, R)], [(3, 3.0)]),
 (W, [kicker("CASO 21 · MIR", G) + sp(20) + big("K 7,2 · ANURIA", 150, R), txt("Ya ha recibido calcio, insulina y salbutamol", 58), txt("QRS ancho en el ECG", 64)], [(1, 1.3), (3, 3.2)]),
 (W, [big("¿QUÉ HACES?", 140, R), op("A", "Furosemida a dosis altas"), op("B", "Captor de potasio y esperar"), op("C", "Hemodiálisis urgente"), op("D", "Esperar a que suba la creatinina")], [(3, 2.4), (5, 3.0)]),
 PIENSA,
 (Y, [kicker("RESPUESTA") + sp(24) + big("C · DIÁLISIS URGENTE", 140, R), txt("Sin diuresis, solo la diálisis saca el potasio", 60)], [(1, 1.4), (2, 3.0)]),
 (R, [big("¿Y LA LISIS TUMORAL?", 140), txt("El otro caso: ¿bicarbonato o rasburicasa?", 60, Y)], [(2, 3.0)]),
 fin("11", "Guárdalo para tu próxima guardia")],
"12": [
 (K, [img(B("12", "assets/tc_diseccion.jpg")), big("¿ANTIAGREGAR YA?", 110, Y), big("NO CON ESTA AORTA", 150, R)], [(3, 3.0)]),
 (W, [kicker("CASO 23 · MIR", G) + sp(20) + big("DOLOR DESGARRADOR", 140, R), txt("Hacia la espalda · presión distinta en cada brazo", 58), txt("ECG sin elevación del ST", 64)], [(1, 1.3), (3, 3.2)]),
 (W, [big("¿QUÉ HACES?", 140, R), op("A", "Activar el código infarto"), op("B", "Betabloqueante IV y cirugía"), op("C", "TEVAR urgente"), op("D", "Planta y TC en 7 días")], [(3, 2.4), (5, 3.0)]),
 PIENSA,
 (Y, [kicker("RESPUESTA") + sp(24) + big("B · QUIRÓFANO", 150, R), txt("Tipo A: control de la tensión y cirugía urgente", 60)], [(1, 1.4), (2, 3.0)]),
 (R, [big("¿Y LA PIERNA FRÍA?", 140), txt("El otro caso: ¿Doppler mañana o revascularizar ya?", 60, Y)], [(2, 3.0)]),
 fin("12", "Guárdalo para tu próxima guardia")],
}
ep = sys.argv[1]; out = os.path.abspath(sys.argv[2])
if len(sys.argv) > 3: print(build(E[ep], "MIR", out, "x.mp4", frames_only=True)); sys.exit()
v, T = build(E[ep], "MIR", out, "sinmusica.mp4")
wav = os.path.join(out, "m.wav"); subprocess.run([sys.executable, os.path.join(HERE, "musica.py"), wav, str(T)], check=True)
final = os.path.join(out, f"urgenciasen60-mir-ep{ep}-reel.mp4")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", v, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-af", "loudnorm=I=-14:TP=-1.5", "-ar", "44100", "-shortest", final], check=True)
os.remove(v); os.remove(wav); print(final, T)
