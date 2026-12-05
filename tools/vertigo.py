from _comun_2511 import *
T="VÉRTIGO"; N=7
red=lambda t: f'<div style="border-top:4px solid {K};padding-top:16px;font-size:35px;font-weight:800;line-height:1.28;color:{R}">{t}</div>'
def compacta(h): return h.replace('width:250px','width:200px').replace('gap:28px;align-items:baseline','gap:20px;align-items:baseline').replace('letter-spacing:2px','letter-spacing:1px').replace('padding-top:16px','padding-top:12px').replace('flex-direction:column;gap:16px','flex-direction:column;gap:12px')
def pasos(*x):
    return '<div style="display:flex;flex-direction:column;gap:14px">'+"".join(f'<div style="display:flex;gap:24px;align-items:baseline;border-top:3px solid {K};padding-top:12px"><div style="{A};font-size:54px;color:{R};width:40px;flex-shrink:0">{i}</div><div style="font-size:36px;font-weight:700;line-height:1.25">{t}</div></div>' for i,t in enumerate(x,1))+'</div>'
def bloque(k,t,red_=False):
    return f'<div style="border-top:4px solid {K};padding-top:16px"><div style="{A};font-size:46px;color:{R if red_ else K}">{k}</div><div style="font-size:32px;font-weight:600;line-height:1.28;margin-top:8px">{t}</div></div>'
P=[
page(1,N,T,big("VÉRTIGO",250,nowrap=True)+big(f'EL POSICIONAL <span style="color:{R}">NO SE CURA CON PASTILLAS</span>',118)+'<div style="font-size:40px;font-weight:600;line-height:1.3;max-width:860px">VPPB, neuritis, Ménière o central: cómo distinguirlos y qué hacer con cada uno. Con ficha final.</div>',cover=True),
page(2,N,T,kicker("TIEMPO Y OÍDO")+big("¿QUÉ TIENES DELANTE?",100,R,True)+tabla(["","Tiempo","Oído","Pista"],[
 ["VPPB","&lt; 1 min, al mover la cabeza","Normal","Maniobra posicional positiva"],
 ["Neuritis","Continuo, días","Normal","Nistagmo en una dirección"],
 ["Ménière","Horas, se repite","Hipoacusia y acúfenos","Crisis previas"],
 ["Central","Variable","Puede haber hipoacusia","Focalidad o no camina"]],"180px 1fr 1fr 1fr",31)+note("La hipoacusia no descarta un origen central. Una primera crisis con hipoacusia no es Ménière hasta demostrarlo.")),
page(3,N,T,kicker("EXPLORACIÓN")+big("EN ESTE ORDEN",120,R,True)+pasos("TA, glucemia y ECG","Otoscopia y diapasón","Ojos en reposo: ¿hay nistagmo?","Pares, habla, dismetría, fuerza y sensibilidad","Marcha","Con nistagmo en reposo: <b>HINTS</b>. Sin él y posicional: <b>Dix-Hallpike y giro en supino</b>")+red("Alarma: cefalea o dolor cervical nuevos, bajo nivel de consciencia, focalidad, no puede andar, fiebre u otalgia intensa, inicio brusco con riesgo vascular")),
page(4,N,T,kicker("CON NISTAGMO EN REPOSO")+big("¿PERIFÉRICO O CENTRAL?",90,R,True)+tabla(["Mira","Periférico","Central"],[
 ["Nistagmo","Una sola dirección, horizontal-torsional","Cambia de dirección o es vertical"],
 ["Al fijar la vista","Disminuye","No cede"],
 ["Impulso cefálico","Sacada correctora",f'<span style="color:{R}">Normal</span>'],
 ["Skew (tapar y destapar)","Sin salto vertical","Salto vertical"],
 ["Marcha","Inestable, pero camina","A menudo no puede"],
 ["Neurológico","Normal","Puede haber focalidad"]],"270px 1fr 1fr",30)+red("Basta un dato central. Un TC normal no descarta ictus")+note("HINTS exige formación. No se usa en el posicional.")),
page(5,N,T,kicker("SIN NISTAGMO EN REPOSO")+big("VPPB",110,R,True)+bloque("CANAL POSTERIOR","<b>Dix-Hallpike:</b> nistagmo torsional hacia arriba, tras unos segundos, &lt; 1 min.<br><b>Trata:</b> Epley o Semont.")+bloque("CANAL HORIZONTAL","<b>Giro cefálico en supino.</b><br>Hacia el suelo: Lempert o Gufoni (lado sano).<br>Hacia el techo: Gufoni (lado afecto).")+red("Piensa en central: vertical hacia abajo persistente sin torsión, cambio de dirección sin mover la cabeza, focalidad o mala respuesta a maniobras")+note("Sin fármacos para recolocar, ni collarín, ni dormir semisentado.")),
page(6,N,T,kicker("EL RESTO")+big("TRATAMIENTO",120,R,True)+bloque("NEURITIS","Observación y aviso a ORL. Sintomático el menor tiempo posible (máximo 72 h). Moverse pronto.")+bloque("MÉNIÈRE (CON CRISIS PREVIAS)","Sintomático en la crisis, betahistina y ORL.")+bloque("SOSPECHA CENTRAL","Código ictus si procede o Neurología. RM; una precoz puede ser falsamente normal.",True)+bloque("FÁRMACOS","Alivian, no curan. Cinarizina/dimenhidrinato: máximo 72 h en la crisis aguda; no en glaucoma de ángulo cerrado ni retención urinaria; cuidado en el anciano. Sulpirida: lo menos posible.")),
page(7,N,T,compacta(ficha_body("VÉRTIGO","Adulto",[
 ("DISTINGUE","VPPB: &lt; 1 min al moverse. Neuritis: continuo, oído normal. Ménière: repetido, con hipoacusia y acúfenos"),
 ("ALARMA","Focalidad, no camina, cefalea o cervicalgia nueva, bajo nivel de consciencia",True),
 ("HINTS","Solo con nistagmo en reposo. Central: impulso normal, nistagmo cambiante o vertical, o skew",True),
 ("IMAGEN","TC normal no descarta. VPPB típico: no hace falta"),
 ("TRATA",'<span style="color:{R}">VPPB posterior:</span> Dix-Hallpike → Epley o Semont<br><span style="color:{R}">VPPB horizontal:</span> supino → Lempert o Gufoni<br><span style="color:{R}">Neuritis:</span> observación, sintomático ≤ 72 h, ORL<br><span style="color:{R}">Ménière:</span> sintomático, betahistina, ORL'.replace("{R}",R)),
 ("AVISA A ORL","Otalgia intensa, otorrea, parálisis facial, TCE")],
 "Pérez-Vázquez P, et al. Acta Otorrinolaringol Esp 2018; Manual de Urgencias H. U. Virgen del Rocío 2024; Álvarez L, et al. CUN 2018; Martín-Enguix D, et al. Semergen 2024; García E, et al. AMF 2019; Edlow JA, et al. Acad Emerg Med 2023",size=104,fs=30)),ficha="13",cta="Guárdalo para tu próxima guardia"),
]
render(P,sys.argv[1] if len(sys.argv)>1 else "out","vertigo")
