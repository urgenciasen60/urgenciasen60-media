"""Reel de la Ficha 18 · TEP (4/12/2026). Regla del 22/11: gancho, sin dosis ni cifras sueltas; sin voz.
Gancho: fórmula 1 (caso de guardia con decisión de destino). CTA variante A («Envíaselo a tu R1»). Ningún plano > 4 s.
python3 tools/reel_tep.py <dir_salida> [frames]"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel import *
ROOT=os.path.dirname(HERE)
sp=lambda h: f'<div style="height:{h}px"></div>'
f=os.path.join(ROOT,"borradores","tep","urgenciasen60-tep-7.jpg")
if not os.path.exists(f): f=os.path.join(ROOT,"tep","urgenciasen60-tep-7.jpg")
S=[
 (Y,[big("4:00 · TEP EN LA ANGIO-TC",120),big("ESTABLE. ¿SE VA A CASA?",150,R)],[(2,2.8)]),
 (W,[kicker("1 · ANTES DEL TC",G)+sp(30)+big("¿ES PROBABLE?",190,R),txt("Probabilidad alta: angio-TC directa, sin dímero",60)],[(1,1.4),(2,3.2)]),
 (K,[kicker("2 · DÍMERO D")+sp(30)+big("AJÚSTALO A LA EDAD",170,Y),txt("Con el corte clásico, el anciano acaba en el TC sin motivo",60)],[(1,1.4),(2,3.2)]),
 (R,[kicker("3 · GRAVEDAD")+sp(30)+big("ESTABLE NO ES BAJO RIESGO",150),txt("Escala, ventrículo derecho y troponina",62,Y)],[(1,1.4),(2,3.2)]),
 (Y,[kicker("4 · DESTINO")+sp(30)+big("MUCHOS SE VAN A CASA",160,R),txt("Riesgo bajo, anticoagulante oral y revisión precoz",62)],[(1,1.4),(2,3.2)]),
 (K,[big("FICHA 18",130,Y),f'<img src="file://{f}" style="width:560px;display:block;box-shadow:0 24px 70px rgba(0,0,0,.6)">',txt("Envíaselo a tu R1",64,Y)],[(2,2.4),(3,3.4)]),
]
print(build(S,"TEP",os.path.abspath(sys.argv[1]),"urgenciasen60-tep-reel.mp4",frames_only=(len(sys.argv)>2)))
