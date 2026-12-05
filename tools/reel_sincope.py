"""Reel de la Ficha 11 · Síncope (5/12/2026). Gancho sin dosis ni cifras sueltas; sin voz.
Fórmula 2 («lo que ya no se hace»). CTA variante B. Ningún plano > 4 s.
python3 tools/reel_sincope.py <dir_salida> [frames]"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel import *
ROOT=os.path.dirname(HERE)
sp=lambda h: f'<div style="height:{h}px"></div>'
f=os.path.join(ROOT,"borradores","sincope","urgenciasen60-sincope-7.jpg")
S=[
 (Y,[big("¿TC CRANEAL A TODO SÍNCOPE?",140),big("YA NO",230,R)],[(2,2.8)]),
 (W,[kicker("1 · A TODOS",G)+sp(30)+big("ECG",260,R),txt("Con anamnesis y PA tumbado y de pie",60)],[(1,1.4),(2,3.2)]),
 (R,[kicker("2 · ALARMA")+sp(30)+big("EN PLENO ESFUERZO",180),txt("O tumbado: es de alto riesgo",62,Y)],[(1,1.4),(2,3.2)]),
 (K,[kicker("3 · MIRA EL TRAZADO")+sp(30)+big("BLOQUEOS, QT, BRUGADA",150,Y),txt("Y preexcitación si la historia sugiere arritmia",62)],[(1,1.4),(2,3.4)]),
 (Y,[kicker("4 · DESTINO")+sp(30)+big("MANDA EL RIESGO",180,R),txt("La causa decide a quién avisas",62)],[(1,1.4),(2,3.2)]),
 (K,[big("FICHA 11",130,Y),f'<img src="file://{f}" style="width:500px;display:block;box-shadow:0 24px 70px rgba(0,0,0,.6)">',txt("Guárdalo para tu próxima guardia",46,Y)],[(2,2.4),(3,3.4)]),
]
print(build(S,"SÍNCOPE",os.path.abspath(sys.argv[1]),"urgenciasen60-sincope-reel.mp4",frames_only=(len(sys.argv)>2)))
