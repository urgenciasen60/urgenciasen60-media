"""Reel de la Ficha 14 · SCACEST (5/12/2026). Gancho y guion aprobados por Eduardo; sin dosis ni cifras clínicas; sin voz.
Fórmula 1 (caso de guardia). CTA variante A. Ningún plano > 4 s. Lleva la música del canal.
python3 tools/reel_scacest.py <dir_salida> [frames]"""
import os, sys, subprocess; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel import *
ROOT=os.path.dirname(HERE)
sp=lambda h: f'<div style="height:{h}px"></div>'
f=os.path.join(ROOT,"borradores","scacest","urgenciasen60-scacest-7.jpg")
S=[
 (Y,[big("LAS 4 DE LA MAÑANA",120),big("¿ICP O LISIS?",200,R)],[(2,3.0)]),
 (W,[kicker("1 · EL ECG",G)+sp(30)+big("NO TODOS LOS INFARTOS",165,R),big("ELEVAN EL ST",150)],[(1,1.3),(2,3.0)]),
 (K,[kicker("2 · EQUIVALENTES")+sp(30)+big("HAY DERIVACIONES",165,Y),big("QUE TIENES QUE PEDIR",120)],[(1,1.3),(2,3.0)]),
 (R,[kicker("3 · TIEMPOS")+sp(30)+big("EL RELOJ DECIDE",190),big("LA REPERFUSIÓN",130,Y)],[(1,1.3),(2,3.0)]),
 (Y,[kicker("4 · TRATAMIENTO")+sp(30)+big("LOS FÁRMACOS CAMBIAN",160,R),big("CON LA ESTRATEGIA",120)],[(1,1.3),(2,3.0)]),
 (W,[kicker("5 · SEGURIDAD",G)+sp(30)+big("ANTES DE LISAR,",180,R),big("MIRA ESTA LISTA",130)],[(1,1.3),(2,2.1)]),
 (K,[big("TODO EN EL CARRUSEL",90,Y),f'<img src="file://{f}" style="width:520px;display:block;box-shadow:0 24px 70px rgba(0,0,0,.6)">',txt("Envíaselo a tu R1",64,Y)],[(2,2.2),(3,3.2)]),
]
out=os.path.abspath(sys.argv[1])
if len(sys.argv)>2: print(build(S,"SCACEST",out,"x.mp4",frames_only=True)); sys.exit()
v,T=build(S,"SCACEST",out,"sinmusica.mp4")
wav=os.path.join(out,"m.wav"); subprocess.run([sys.executable,os.path.join(HERE,"musica.py"),wav,str(T)],check=True)
final=os.path.join(out,"urgenciasen60-scacest-reel.mp4")
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",v,"-i",wav,"-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","160k","-af","loudnorm=I=-14:TP=-1.5","-ar","44100","-shortest",final],check=True)
print(final,T)
