"""Reel de la Ficha 10 · Código ictus (4/12/2026). Gancho sin dosis ni cifras sueltas; sin voz.
Fórmula 1 (caso de guardia). CTA variante A. Ningún plano > 4 s.
python3 tools/reel_ictus.py <dir_salida> [frames]"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel import *
ROOT=os.path.dirname(HERE)
sp=lambda h: f'<div style="height:{h}px"></div>'
f=os.path.join(ROOT,"borradores","codigo-ictus","urgenciasen60-codigo-ictus-7.jpg")
S=[
 (Y,[big("SE DESPERTÓ SIN PODER HABLAR",130),big("¿LLEGA TARDE?",170,R)],[(2,2.8)]),
 (W,[kicker("1 · LA HORA",G)+sp(30)+big("¿CUÁNDO ESTABA BIEN?",170,R),txt("No es la hora en que lo encontraron",60)],[(1,1.4),(2,3.2)]),
 (R,[kicker("2 · ANTES DE LA IMAGEN")+sp(30)+big("PINCHA EL DEDO",190),txt("La hipoglucemia puede imitar un ictus",62,Y)],[(1,1.4),(2,3.2)]),
 (K,[kicker("3 · PRESIÓN ARTERIAL")+sp(30)+big("TIENE UN LÍMITE",190,Y),txt("Contrólala antes de trombolizar",62)],[(1,1.4),(2,3.2)]),
 (Y,[kicker("4 · GRAN VASO")+sp(30)+big("AVISA YA",220,R),txt("La trombólisis no debe retrasar la trombectomía",62)],[(1,1.4),(2,3.2)]),
 (K,[big("FICHA 10",130,Y),f'<img src="file://{f}" style="width:560px;display:block;box-shadow:0 24px 70px rgba(0,0,0,.6)">',txt("Envíaselo a tu R1",64,Y)],[(2,2.4),(3,3.4)]),
]
print(build(S,"CÓDIGO ICTUS",os.path.abspath(sys.argv[1]),"urgenciasen60-codigo-ictus-reel.mp4",frames_only=(len(sys.argv)>2)))
