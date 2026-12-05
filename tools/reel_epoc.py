"""Reel de la Ficha 12 · Agudización de EPOC (5/12/2026). Gancho sin dosis ni cifras; sin voz.
Fórmula 1 (caso de guardia). CTA variante A. Ningún plano > 4 s. Lleva la música del canal.
python3 tools/reel_epoc.py <dir_salida> [frames]"""
import os, sys, subprocess; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel import *
ROOT=os.path.dirname(HERE)
sp=lambda h: f'<div style="height:{h}px"></div>'
f=os.path.join(ROOT,"borradores","epoc","urgenciasen60-epoc-7.jpg")
S=[
 (Y,[big("EPOC QUE SE AHOGA",150),big("¿OXÍGENO A TOPE?",170,R)],[(2,2.8)]),
 (W,[kicker("1 · OXÍGENO",G)+sp(30)+big("CON OBJETIVO",190,R),txt("Y gasometría de control",60)],[(1,1.4),(2,3.2)]),
 (R,[kicker("2 · SI RETIENE CO2")+sp(30)+big("NEBULIZA CON AIRE",180),txt("No con oxígeno",62,Y)],[(1,1.4),(2,3.2)]),
 (K,[kicker("3 · ACIDOSIS HIPERCÁPNICA")+sp(30)+big("VMNI SIN DEMORA",180,Y),txt("Un pH muy bajo no la contraindica",62)],[(1,1.4),(2,3.2)]),
 (Y,[kicker("4 · ANTES DE PONERLA")+sp(30)+big("¿CUÁNDO NO?",200,R),txt("Revisa las contraindicaciones",62)],[(1,1.4),(2,3.2)]),
 (K,[big("FICHA 12",130,Y),f'<img src="file://{f}" style="width:520px;display:block;box-shadow:0 24px 70px rgba(0,0,0,.6)">',txt("Envíaselo a tu R1",64,Y)],[(2,2.4),(3,3.4)]),
]
out=os.path.abspath(sys.argv[1])
if len(sys.argv)>2: print(build(S,"EPOC",out,"x.mp4",frames_only=True)); sys.exit()
v,T=build(S,"EPOC",out,"sinmusica.mp4")
wav=os.path.join(out,"m.wav"); subprocess.run([sys.executable,os.path.join(HERE,"musica.py"),wav,str(T)],check=True)
final=os.path.join(out,"urgenciasen60-epoc-reel.mp4")
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",v,"-i",wav,"-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","160k","-af","loudnorm=I=-14:TP=-1.5","-ar","44100","-shortest",final],check=True)
print(final,T)
