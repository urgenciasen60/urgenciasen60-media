"""Reel de la Ficha 16 · Crisis convulsiva (7/12/2026). Regla del 22/11: gancho, sin dosis ni cifras sueltas; sin voz.
Gancho: MEJORA.md A (fórmula 2: lo que ya no se hace). CTA variante A («Envíaselo a tu R1»). Ningún plano > 4 s.
python3 tools/reel_crisis_convulsiva.py <dir_salida> [frames]"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel import *
ROOT=os.path.dirname(HERE)
sp=lambda h: f'<div style="height:{h}px"></div>'
f=os.path.join(ROOT,"borradores","crisis-convulsiva","urgenciasen60-crisis-convulsiva-7.jpg")
S=[
 (Y,[big("PRIMERA CRISIS. YA HA CEDIDO",130),big("YA NO SE EMPIEZA EL ANTIEPILÉPTICO",130,R)],[(2,2.8)]),
 (W,[kicker("1 · ¿ERA UNA CRISIS?",G)+sp(30)+big("¿O FUE UN SÍNCOPE?",180,R),txt("ECG a todos: un síncope arrítmico también convulsiona",60)],[(1,1.4),(2,3.2)]),
 (K,[kicker("2 · ¿PROVOCADA?")+sp(30)+big("BUSCA LA CAUSA",180,Y),txt("Glucemia, sodio, alcohol y tóxicos",62)],[(1,1.4),(2,3.2)]),
 (R,[kicker("3 · TC URGENTE")+sp(30)+big("HAY SEÑALES QUE LO PIDEN",150),txt("Focalidad, no recupera, TCE o anticoagulado",62,Y)],[(1,1.4),(2,3.2)]),
 (Y,[kicker("4 · ¿TRATAR?")+sp(30)+big("NI ANTIEPILÉPTICO NI BENZODIACEPINA",130,R),txt("Si fue la primera, no provocada y ya ha cedido",62)],[(1,1.4),(2,3.2)]),
 (W,[kicker("5 · AL ALTA",G)+sp(30)+big("UNA ESCALA ESPAÑOLA DECIDE",140,R),txt("Y hay que hablar de conducir",62)],[(1,1.4),(2,3.2)]),
 (K,[big("FICHA 16",130,Y),f'<img src="file://{f}" style="width:560px;display:block;box-shadow:0 24px 70px rgba(0,0,0,.6)">',txt("Envíaselo a tu R1",64,Y)],[(2,2.4),(3,3.4)]),
]
print(build(S,"CRISIS CONVULSIVA",os.path.abspath(sys.argv[1]),"urgenciasen60-crisis-convulsiva-reel.mp4",frames_only=(len(sys.argv)>2)))
