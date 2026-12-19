"""Reels de Cuenta atrás MIR, episodios 09 y 10 (19/12/2026), según GUIA_PUBLICACIONES: imagen real a pantalla
desde el primer segundo, gancho ≤ 3 s, planos ≤ 4 s, sin voz, CTA único igual que el carrusel.
MIR 09: fórmula 1 (decisión de destino), CTA B. MIR 10: fórmula 2 («aquí no»), CTA A.
python3 tools/reel_mir_09_10.py <09|10> <dir_salida> [frames]"""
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
"09": [
 (K, [img(B("09", "assets/tc_diverticulitis.jpg")), big("DIVERTICULITIS EN LA TC", 96, Y), big("¿ALTA SIN ANTIBIÓTICO?", 112)], [(3, 3.0)]),
 (W, [kicker("CASO 18 · MIR", G) + sp(20) + big("54 AÑOS Y SANA", 150, R), txt("Tolera por boca · sin fiebre · no inmunodeprimida", 58), txt("No complicada en la TC", 64)], [(1, 1.3), (3, 3.2)]),
 (W, [big("¿QUÉ HACES?", 140, R), op("A", "Ingreso y antibiótico IV"), op("B", "Alta con antibiótico oral"), op("C", "Alta sin antibiótico"), op("D", "Colonoscopia urgente")], [(3, 2.4), (5, 3.0)]),
 PIENSA,
 (Y, [kicker("RESPUESTA") + sp(24) + big("C · SIN ANTIBIÓTICO", 150, R), txt("Con revisión programada, o antes si empeora", 60)], [(1, 1.4), (2, 3.0)]),
 (R, [big("¿Y LA HERNIA QUE NO ENTRA?", 130), txt("El otro caso: ¿quirófano o casa?", 60, Y)], [(2, 3.0)]),
 fin("09", "Guárdalo para tu próxima guardia")],
"10": [
 (K, [img(B("10", "assets/ecg_osborn.jpg")), big("ATROPINA A TODA BRADICARDIA", 92, Y), big("AQUÍ NO", 190, R)], [(3, 3.0)]),
 (W, [kicker("CASO 20 · MIR", G) + sp(20) + big("24&nbsp;°C · FC 35", 150, R), txt("81 años · toda la noche en casa sin calefacción", 58), txt("Inconsciente, con pulso y TAS baja", 64)], [(1, 1.3), (3, 3.2)]),
 (W, [big("¿QUÉ HACES?", 140, R), op("A", "Atropina y marcapasos"), op("B", "Moverlo con cuidado y a un centro con ECMO"), op("C", "Adrenalina en perfusión"), op("D", "Mantas y a planta")], [(3, 2.6), (5, 3.0)]),
 PIENSA,
 (Y, [kicker("RESPUESTA") + sp(24) + big("B · CENTRO CON ECMO", 140, R), txt("Se recalienta, no se acelera", 64)], [(1, 1.4), (2, 3.0)]),
 (R, [big("¿Y EL QUE FUMIGABA?", 140), txt("Pupilas puntiformes: ese sí pide atropina", 60, Y)], [(2, 3.0)]),
 fin("10", "Envíaselo a tu R1")],
}
ep = sys.argv[1]; out = os.path.abspath(sys.argv[2])
if len(sys.argv) > 3: print(build(E[ep], "MIR", out, "x.mp4", frames_only=True)); sys.exit()
v, T = build(E[ep], "MIR", out, "sinmusica.mp4")
wav = os.path.join(out, "m.wav"); subprocess.run([sys.executable, os.path.join(HERE, "musica.py"), wav, str(T)], check=True)
final = os.path.join(out, f"urgenciasen60-mir-ep{ep}-reel.mp4")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", v, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-af", "loudnorm=I=-14:TP=-1.5", "-ar", "44100", "-shortest", final], check=True)
os.remove(v); os.remove(wav); print(final, T)
