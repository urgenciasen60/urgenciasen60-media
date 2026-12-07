"""Reel de la Ficha 17 · Pielonefritis (7/12/2026; sustituye al reel del 27/11). Regla del 22/11: gancho, sin dosis ni cifras sueltas; sin voz.
Gancho: MEJORA.md A («La quinolona ya no va de entrada»). CTA variante B («Guárdalo para tu próxima guardia»). Ningún plano > 4 s.
python3 tools/reel_pielonefritis.py <dir_salida> [frames]"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel import *
ROOT=os.path.dirname(HERE)
sp=lambda h: f'<div style="height:{h}px"></div>'
f=os.path.join(ROOT,"borradores","pielonefritis","urgenciasen60-pielonefritis-7.jpg")
S=[
 (Y,[big("FIEBRE Y PUÑOPERCUSIÓN POSITIVA",130),big("LA QUINOLONA YA NO VA DE ENTRADA",130,R)],[(2,2.8)]),
 (W,[kicker("1 · CLASIFICA",G)+sp(30)+big("¿LOCALIZADA O SISTÉMICA?",150,R),txt("Ya no se habla de complicada o no complicada",60)],[(1,1.4),(2,3.2)]),
 (K,[kicker("2 · ANTES DEL ANTIBIÓTICO")+sp(30)+big("UROCULTIVO",190,Y),txt("Y si está obstruida e infectada: drenaje urgente",62)],[(1,1.4),(2,3.2)]),
 (R,[kicker("3 · ¿A CASA?")+sp(30)+big("SI TOLERA LA VÍA ORAL",160),txt("Ceftriaxona y cefalosporina oral; la quinolona, por antibiograma",58,Y)],[(1,1.4),(2,3.2)]),
 (Y,[kicker("4 · INGRESO")+sp(30)+big("CARBAPENEM, SOLO EN EL SHOCK",140,R),txt("Lo demás, según la sepsis y el riesgo de BLEE",62)],[(1,1.4),(2,3.2)]),
 (K,[big("FICHA 17",130,Y),f'<img src="file://{f}" style="width:500px;display:block;box-shadow:0 24px 70px rgba(0,0,0,.6)">',txt("Guárdalo para tu próxima guardia",46,Y)],[(2,2.4),(3,3.4)]),
]
print(build(S,"PIELONEFRITIS",os.path.abspath(sys.argv[1]),"urgenciasen60-pielonefritis-reel.mp4",frames_only=(len(sys.argv)>2)))
