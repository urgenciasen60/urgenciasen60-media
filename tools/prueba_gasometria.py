"""Prueba 01 · Gasometría en 5 pasos (prototipo de la familia Prueba, franja morada; borrador 18/12/2026).
Fuente principal leída en texto completo: Alcázar Arroyo R, Albalate Ramón M, de Sequera Ortíz P.
Alteraciones del metabolismo ácido-base. Nefrología al día (SEN), actualizado el 22/3/2025.
Apoyo: Preevid 20377 (Murcia Salud), gasometría venosa frente a arterial en Urgencias.
CTA de la prueba del 1/12: variante A («Envíaselo a tu R1»).
python3 tools/prueba_gasometria.py <dir_salida>"""
from _comun_2511 import *
T="GASOMETRÍA"; N=7
MOR="#6A1B9A"   # franja morada de la familia Prueba (TEMARIO.md)
CTA="Envíaselo a tu R1 →"
nw=lambda t: f"<span style='white-space:nowrap'>{t}</span>"
pg=lambda n,body,**k: page(n,N,T,body,strip=MOR,fam="PRUEBA",**k)
P=[
pg(1,big("GASOMETRÍA EN 5 PASOS",120)+big(f'<span style="color:{R}">Y UNA CUENTA QUE NO TE PUEDES SALTAR</span>',84)+'<div style="font-size:40px;font-weight:600;line-height:1.3;max-width:880px">Venosa o arterial, qué trastorno manda, si compensa bien, el anión gap corregido por albúmina y la causa. Con ficha final.</div>',cover=True),
pg(2,kicker("PASO 1 · ¿VENOSA O ARTERIAL?")+big("LA VENOSA VALE…",132)+rows(row("pH","Parecido al arterial"),row("HCO₃⁻","Parecido al arterial"),row("pCO₂","Unos 6 mmHg más alta y variable"),row("pO₂","No sirve"))+red("Problema respiratorio o necesitas la pO₂: arterial")+note("Si usas venosa, siempre con pulsioximetría. En la EPOC agudizada, la primera, arterial.")),
pg(3,kicker("PASO 2 · ¿QUIÉN MANDA?")+big("MIRA EL pH",150)+rows(row("pH &lt; 7,35","Acidemia"),row("pH &gt; 7,45","Alcalemia"),row("HCO₃⁻ en el mismo sentido","Metabólico"),row("pCO₂ en sentido contrario","Respiratorio"))+red("pH bajo + HCO₃⁻ bajo = acidosis metabólica")+note(f"Normales: pCO₂ {nw('35-45 mmHg')}; HCO₃⁻ {nw('22-28 mEq/l')}.")),
pg(4,kicker("PASO 3 · ¿COMPENSA BIEN?")+big("1 POR 1",150,R,True)+rows(row("Ac. metabólica","pCO₂ ↓ 1 por cada 1 de HCO₃⁻"),row("Alc. metabólica","pCO₂ ↑ 0,7 por cada 1 de HCO₃⁻"),row("Ac. resp. aguda","HCO₃⁻ ↑ 1 por cada 10 de pCO₂"),row("Ac. resp. crónica","HCO₃⁻ ↑ 3-4 por cada 10 de pCO₂"))+red("Si no cuadra: trastorno mixto")+note("Nunca normaliza el pH. Alcalosis resp.: HCO₃⁻ ↓ 2 (aguda) o 4 (crónica) por cada 10.")),
pg(5,kicker("PASO 4 · ANIÓN GAP")+big("Na − (Cl + HCO₃)",120,K,True)+rows(row("Normal","10 ± 2 mEq/l"),row("Con electrodo selectivo","8 ± 2 mEq/l"),row("Albúmina baja","+2,5 por cada g/dl por debajo de 4"))+red("Sin corregir por albúmina, el anión gap alto se esconde")+note("Ejemplo: AG 12 con albúmina de 2 g/dl. Corregido: 12 + 2 × 2,5 = 17. Ya está elevado.")),
pg(6,kicker("PASO 5 · LA CAUSA")+tabla(["AG ELEVADO","AG NORMAL"],[["Cetoacidosis (también euglucémica con iSGLT2)","Diarrea"],["Láctica","Salino 0,9 % en gran volumen"],["Metanol, etilenglicol","Acidosis tubular renal"],["Piroglutámica (paracetamol); ERC avanzada","ERC"]],"1fr 1fr",34)+red("AG alto sin causa clara: calcula el hiato osmolar")+note("Osm calculada = 2 × Na + glucosa/18 + urea/5,6. Hiato &gt; 20: piensa en alcoholes tóxicos. Un hiato normal no los descarta.")),
pg(7,ficha_body("GASOMETRÍA","5 pasos",[("1 · MUESTRA","Venosa: pH y HCO₃⁻. pO₂ o EPOC: arterial",True),("2 · pH","&lt; 7,35 acidemia; &gt; 7,45 alcalemia"),("3 · ORIGEN","HCO₃⁻ mismo sentido = metabólico; pCO₂ contrario = respiratorio"),("4 · COMPENSA","Ac. metabólica: pCO₂ baja 1 por cada 1 de HCO₃⁻"),("MIXTO","pH normal con valores alterados",True),("5 · AG","Na − (Cl + HCO₃⁻); normal 10 ± 2"),("ALBÚMINA","+2,5 al AG por cada g/dl por debajo de 4",True),("HIATO OSM.","&gt; 20: alcoholes tóxicos")],"Alcázar Arroyo R, Albalate Ramón M, de Sequera Ortíz P. Alteraciones del metabolismo ácido-base. Nefrología al día (SEN), 2025",size=118,fs=30),ficha="01",cta=CTA),
]
render(P,sys.argv[1] if len(sys.argv)>1 else "out","gasometria")
