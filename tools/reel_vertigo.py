"""Reel de la Ficha 13 · Vértigo (6/12/2026). Guion aprobado por Eduardo; sin dosis ni cifras; sin voz.
Fórmula 2. CTA variante B. Ningún plano > 4 s. Lleva la música del canal.
python3 tools/reel_vertigo.py <dir_salida> [frames]"""
import os, sys, subprocess; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel import *
ROOT=os.path.dirname(HERE)
sp=lambda h: f'<div style="height:{h}px"></div>'
f=os.path.join(ROOT,"borradores","vertigo","urgenciasen60-vertigo-7.jpg")
S=[
 (Y,[big("EL VÉRTIGO POSICIONAL",120),big("YA NO SE TRATA CON PASTILLAS",160,R)],[(2,3.0)]),
 (W,[kicker("1 · VPPB",G)+sp(30)+big("Y ES LA CAUSA MÁS FRECUENTE",150,R),big("DE VÉRTIGO EPISÓDICO",120)],[(1,1.3),(2,3.0)]),
 (K,[kicker("2 · TRATAMIENTO")+sp(30)+big("SE TRATA",200,Y),big("CON LAS MANOS",150)],[(1,1.3),(2,3.0)]),
 (R,[kicker("3 · ANTES")+sp(30)+big("PERO ¿SEGURO",180),big("QUE ES POSICIONAL?",130,Y)],[(1,1.3),(2,3.0)]),
 (Y,[kicker("4 · EL RESTO")+sp(30)+big("NEURITIS, MÉNIÈRE Y CENTRAL",150,R),big("OTRO CAMINO",130)],[(1,1.3),(2,3.0)]),
 (W,[kicker("5 · CUIDADO",G)+sp(30)+big("UN SIGNO PARECE BUENO",160,R),big("Y NO LO ES",140)],[(1,1.3),(2,2.1)]),
 (K,[big("CADA UNO, EN EL CARRUSEL",80,Y),f'<img src="file://{f}" style="width:520px;display:block;box-shadow:0 24px 70px rgba(0,0,0,.6)">',txt("Guárdalo",64,Y)],[(2,2.2),(3,3.2)]),
]
out=os.path.abspath(sys.argv[1])
if len(sys.argv)>2: print(build(S,"VÉRTIGO",out,"x.mp4",frames_only=True)); sys.exit()
v,T=build(S,"VÉRTIGO",out,"sinmusica.mp4")
wav=os.path.join(out,"m.wav"); subprocess.run([sys.executable,os.path.join(HERE,"musica.py"),wav,str(T)],check=True)
final=os.path.join(out,"urgenciasen60-vertigo-reel.mp4")
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",v,"-i",wav,"-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","160k","-af","loudnorm=I=-14:TP=-1.5","-ar","44100","-shortest",final],check=True)
print(final,T)
