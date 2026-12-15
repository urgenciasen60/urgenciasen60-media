"""Reel de la Ficha 15 · Cetoacidosis diabética (15/12/2026; sustituye al reel del 25/11). Regla del 22/11: gancho, sin dosis ni cifras sueltas; sin voz.
Gancho: MEJORA.md A («Glucemia normal y en cetoacidosis: sí, pasa»). CTA variante B («Guárdalo para tu próxima guardia»). Ningún plano > 4 s.
python3 tools/reel_cetoacidosis.py <dir_salida> [frames]"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel import *
ROOT=os.path.dirname(HERE)
sp=lambda h: f'<div style="height:{h}px"></div>'
f=os.path.join(ROOT,"cetoacidosis","urgenciasen60-cetoacidosis-7.jpg")
S=[
 (Y,[big("GLUCEMIA NORMAL Y EN CETOACIDOSIS",130),big("SÍ, PASA",170,R)],[(2,2.8)]),
 (W,[kicker("PISTA",G)+sp(30)+big("PREGUNTA POR LAS GLIFLOZINAS",150,R),txt("Con iSGLT2, la glucemia puede engañar",60)],[(1,1.4),(2,3.2)]),
 (K,[kicker("1 · DIAGNÓSTICO")+sp(30)+big("DIABETES + CETOSIS + ACIDOSIS",140,Y),txt("Mejor la cetonemia en sangre que la tira de orina",58)],[(1,1.4),(2,3.2)]),
 (R,[kicker("2 · LO PRIMERO")+sp(30)+big("SUERO",220),txt("Y antes de la insulina, mira el potasio",60,Y)],[(1,1.4),(2,3.2)]),
 (Y,[kicker("3 · INSULINA IV EN PERFUSIÓN")+sp(30)+big("LA BASAL, NO LA QUITES",150,R)],[(1,3.0)]),
 (W,[kicker("4 · ¿RESUELTA?",G)+sp(30)+big("MANDA LA CETONEMIA",160,R),txt("No la glucemia",64)],[(1,1.4),(2,3.2)]),
 (K,[big("FICHA 15",130,Y),f'<img src="file://{f}" style="width:500px;display:block;box-shadow:0 24px 70px rgba(0,0,0,.6)">',txt("Guárdalo para tu próxima guardia",46,Y)],[(2,2.4),(3,3.4)]),
]
print(build(S,"CETOACIDOSIS",os.path.abspath(sys.argv[1]),"urgenciasen60-cetoacidosis-reel.mp4",frames_only=(len(sys.argv)>2)))
