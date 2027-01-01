"""Libro de consulta y algoritmos en tres niveles (Fichas 01-15). python3 tools/libro_reyes.py <dir> [basico intermedio avanzado libro]
Texto en tools/libro/NN.md. Referencias en tools/libro/refs.py. FINAL=1 quita las marcas † (dato por cotejar): solo cuando Eduardo las haya cerrado."""
import os,sys,re,html; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.path.insert(0,os.path.join(H,"libro"))
from estilo27 import CSS,crono,papel,fluor,Y,K,R,G,A,_browser
from estilo27 import _nb as _nb0
from pdf_reyes_datos import D,SIGUE,REF_COMUN
from refs import REFS
OUT=os.path.abspath(sys.argv[1]); os.makedirs(OUT,exist_ok=True); QUE=sys.argv[2:] or ["basico","intermedio","avanzado","libro"]; FINAL=os.environ.get("FINAL")
def m(t):
    t=re.sub(r'([<>≥≤±]) (\d)',"\\1\u00a0\\2",t)
    t=html.escape(t,quote=False); t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t); t=re.sub(r'(?<!\*)\*([^*]+?)\*',r'<i>\1</i>',t)
    t=re.sub(r'(\d) (mg|ml|µg|UI|U|mmol|mEq|min|h|s|kg|g|l|%|cmH₂O|mmHg|años|días|d|puls|copias)\b',"\\1\u00a0\\2",t); t=re.sub(r'(\d) %',"\\1\u00a0%",t); t=re.sub(r'([<>≥≤±]) (\d)',"\\1\u00a0\\2",t)
    t=re.sub(r'(?<![\w./])(\d[\d.,]*-\d[\d.,]*\d|\d-\d)(?![\w/])(\u00a0\S+)?',r'<span style="white-space:nowrap">\1\2</span>',t) if 'http' not in t else t
    return t.replace("†","" if FINAL else f'<sup style="color:{R};font-weight:700;font-size:.75em;line-height:0">†</sup>')
def lee(n):
    s=open(f"{H}/libro/{n}.md").read(); cab,*al=re.split(r'\n=(ALG\d)\n',s); T={"n":n,"alg":{}}
    for k,b in zip(al[::2],al[1::2]):
        niv=[];pan=[]
        for l in b.strip().split("\n"):
            if l.startswith("@panel"): pan.append((l[7:],[]))
            elif pan: pan[-1][1].append(l)
            elif l.startswith("[?]"): niv.append(["preg",l[4:],[]])
            elif l[0] in "+x" and l[1]==" ": a,b2=l[2:].split(" :: "); niv[-1][2].append((a,b2.split(" ; "),l[0]=="+"))
            else: k2,t=re.match(r'\[(\w+)\] (.*)',l).groups(); niv.append([k2,t])
        T["alg"][k]=(niv,pan)
    L=cab.strip().split("\n"); T["t"]=L[0][2:]; T["idea"]=L[1][2:]; T["refs"]=next(l for l in L if l.startswith("@refs"))[6:].split(); T["cuerpo"]=[l for l in L[2:] if not l.startswith("@refs")]
    return T
T=[lee(f"{i:02d}") for i in range(1,16)]
for d in D:
    t=T[int(d["n"])-1]; niv=[]
    for k,x in enumerate(d["alg"]):
        if x[0]!="preg": niv.append(list(x)); continue
        ult=k==len(d["alg"])-1; s=SIGUE.get(x[1],[]); niv.append(["preg",x[1],[(l,L,ult or z in s) for z,(l,L) in enumerate(x[2])]])
    t["alg"]["ALG1"]=(niv,[]); t["idea"]=d["idea"]
FL=f'<svg width="20" height="22" style="display:block;margin:0 auto"><path d="M10 0V15" stroke="{K}" stroke-width="2.4"/><path d="M4 12L10 21L16 12Z" fill="{K}"/></svg>'
ACSS=f'''.caja,.fin,.accion{{border:.5mm solid {K};padding:2.2mm 4mm;font-size:11pt;font-weight:500;text-align:center;line-height:1.28;text-wrap:pretty}}.accion{{background:{Y};font-weight:700}}.fin{{background:{K};color:#fff;font-weight:600}}
.q{{font-family:Anton,Barlow,Liberation Sans,sans-serif;font-size:13.5pt;line-height:1.22;text-align:center;border-top:.5mm solid {K};border-bottom:.5mm solid {K};padding:1.6mm 6mm;text-wrap:balance}}.ram{{display:grid;gap:3mm}}.rama{{display:flex;flex-direction:column}}.et{{font-weight:800;font-size:10.8pt;text-align:center;margin-bottom:1mm;line-height:1.12;min-height:2.3em;display:flex;align-items:end;justify-content:center;text-wrap:balance}}.uno .et{{min-height:0}}.fin sup{{color:{Y}!important}}.res{{border:.4mm solid {K};padding:2mm 2.8mm;flex:1}}.res.x{{border-bottom-width:1.6mm}}.res div{{font-size:10.3pt;line-height:1.26;margin-bottom:.9mm}}.res div:last-child{{margin:0}}
.pan h3{{font-size:11.2pt;font-weight:800;margin:0 0 1mm;line-height:1.15}}.pan{{border-top:.5mm solid {K};padding-top:1.5mm}}.pan div{{font-size:10pt;line-height:1.28;margin-bottom:.8mm}}'''
def algo(niv,esc=1):
    c=""
    for k,x in enumerate(niv):
        if k and niv[k-1][0]!="preg": c+=FL
        if x[0]!="preg": c+=f'<div class="{x[0]}">{m(x[1])}</div>'; continue
        n=len(x[2]); ult=k==len(niv)-1; g=f'grid-template-columns:repeat({n},1fr)'; uno=max(len(l) for l,_,_ in x[2])<150/n/2.4
        c+=f'<div class="q">{m(x[1])}</div><div class="ram{" uno" if uno else ""}" style="{g}">'+"".join(f'<div class="rama"><svg width="12" height="8" style="display:block;margin:0 auto .6mm"><path d="M6 0V8" stroke="{K}" stroke-width="2.4"/></svg><div class="et"><span>{m(l)}</span></div><div class="res{"" if s or ult else " x"}">{"".join(f"<div>{m(z)}</div>" for z in L)}</div></div>' for l,L,s in x[2])+'</div>'
        if not ult: c+=f'<div class="ram" style="{g}">'+"".join(f"<div>{FL if s else ''}</div>" for _,_,s in x[2])+'</div>'
    return c
def corto(t): return " · ".join(REFS[r]["corto"] for r in t["refs"])
def panel(p): return f'<div class="pan"><h3>{m(p[0])}</h3>{"".join(f"<div>{m(l)}</div>" for l in p[1])}</div>'
AJUSTE="""()=>[...document.querySelectorAll('.p')].map((p,i)=>{const z0=[];for(const c of p.querySelectorAll('.fit')){const L=p.querySelector('.tope').getBoundingClientRect().top-8;let z=+c.dataset.max;for(;z>.6;z-=.01){c.style.zoom=z;const P=p.getBoundingClientRect();let ov=c.getBoundingClientRect().bottom>L;if(!ov)for(const x of c.querySelectorAll('*')){const r=x.getBoundingClientRect();if(r.right>P.right-30){ov=true;break}}if(!ov)break}z0.push(+z.toFixed(2))}return [i+1,...z0]})"""
def salida(nombre,css,cuerpo,titulo,pag="210mm 297mm",fijo=True):
    w,h=pag.split(); fx=f'@page{{size:{pag};margin:0}}.p{{width:{w};height:{h};position:relative;overflow:hidden;break-after:page;background:#fff}}.p:last-child{{break-after:auto}}' if fijo else ''
    doc=f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{titulo}</title><style>{CSS}{fx}body{{font-family:Barlow,Liberation Sans,sans-serif;color:{K}}}{css}</style></head><body>{cuerpo}</body></html>'
    f=os.path.join(OUT,"."+nombre+".html"); open(f,"w").write(doc); pg=_browser().new_page(); pg.goto("file://"+f); pg.evaluate("document.fonts.ready")
    if fijo: print(nombre,"zoom:",pg.evaluate(AJUSTE))
    r=os.path.join(OUT,nombre+".pdf"); pg.pdf(path=r,prefer_css_page_size=True,print_background=True,outline=not fijo,tagged=True); pg.close(); os.remove(f); return r
def portada(sub,fs,tit="QUINCE FICHAS<br>PARA LA GUARDIA"):
    return f'''<div style="position:absolute;inset:0;background-color:{Y};{papel()}"><div style="position:absolute;left:9%;top:7%">{crono(1,int(150*fs))}</div><div style="position:absolute;left:9%;right:9%;bottom:9%"><div style="{A};font-size:{88*fs}px;line-height:1.04">{tit}</div><div style="font-size:{27*fs}px;font-weight:600;margin-top:{16*fs}px;line-height:1.3">{sub}</div><div style="font-size:{22*fs}px;margin-top:{26*fs}px;font-weight:700">@urgenciasen60 <span style="font-weight:400">· Reyes 2027</span></div></div></div>'''
def cot(t,k): return "" if FINAL or "†" not in str(t["alg"][k]) else f'<b style="color:{R}">†</b> Dato pendiente de cotejar con la fuente original. '
def algoritmos(clave,nombre,sub,maxz,tit="QUINCE FICHAS<br>PARA LA GUARDIA"):
    css=ACSS+f'.p{{padding:11mm 12mm 0}}.t{{font-family:Anton;font-size:27pt;line-height:1.08;text-wrap:balance}}.i{{font-size:12pt;font-weight:600;margin:1.5mm 0 4mm;line-height:1.5}}.pie{{position:absolute;left:12mm;right:12mm;bottom:7mm;font-size:7.4pt;line-height:1.3;color:{G}}}'
    out=f'<div class="p"><div class="tope" style="position:absolute;bottom:0"></div>{portada(sub,.9,tit)}</div>'
    for t in T:
        niv,pan=t["alg"][clave]; fl=algo(niv)
        if clave=="ALG3": c=f'<div style="display:grid;grid-template-columns:minmax(0,1fr) 56mm;gap:6mm"><div>{fl}</div><div style="display:flex;flex-direction:column;gap:3.5mm">{"".join(map(panel,pan))}</div></div>'
        elif pan: c=fl+f'<div style="display:grid;grid-template-columns:repeat({len(pan)},1fr);gap:6mm;margin-top:5mm">{"".join(map(panel,pan))}</div>'
        else: c=fl
        out+=f'<div class="p"><div class="fit" data-max="{maxz}"><div style="display:flex;justify-content:space-between;gap:6mm;align-items:start"><div class="t">{t["t"].upper()}</div><div style="font-weight:700;font-size:11pt;white-space:nowrap">Ficha {t["n"]}</div></div><div class="i">{fluor(t["idea"])}</div>{c}</div><div class="pie tope">{cot(t,clave)}Barra negra bajo una caja: esa rama termina ahí. Fuentes: {corto(t)}. {REF_COMUN} <b>@urgenciasen60</b></div></div>'
    return salida(nombre,css,out,nombre)
def tabla(L):
    if L[0].startswith("||"):
        F=[[c.strip() for c in l.strip("|").split("|")] if not l.startswith("|| |") else [""]+[c.strip() for c in l[4:].strip("|").split("|")] for l in L]
        return '<table class="ancha"><tr>'+"".join(f"<th>{m(c)}</th>" for c in F[0])+'</tr>'+"".join('<tr>'+"".join(f"<td>{m(c)}</td>" for c in f)+'</tr>' for f in F[1:])+'</table>'
    return '<table class="dos">'+"".join('<tr>'+"".join(f"<td>{m(c.strip())}</td>" for c in l.strip("|").split("|"))+'</tr>' for l in L)+'</table>'
def cuerpo(L):
    o="";i=0
    while i<len(L):
        l=L[i]
        if not l.strip(): i+=1; continue
        if l.startswith("## "): o+=f"<h2>{m(l[3:])}</h2>"; i+=1
        elif l.startswith("### "): o+=f"<h3>{m(l[4:])}</h3>"; i+=1
        elif l[0]=="|":
            j=i
            while j<len(L) and L[j].startswith("|"): j+=1
            o+=tabla(L[i:j]); i=j
        elif re.match(r'- |\d+\. ',l):
            num=l[0]!="-"; j=i
            while j<len(L) and re.match(r'\d+\. ' if num else r'- ',L[j]): j+=1
            st=f' start="{l.split(".")[0]}"' if num else ''
            o+=f'<{"ol" if num else "ul"}{st}>'+"".join(f"<li>{m(re.sub(r'^(- |[0-9]+[.] )','',x))}</li>" for x in L[i:j])+f'</{"ol" if num else "ul"}>'; i=j
        else: o+=f"<p>{m(l)}</p>"; i+=1
    return o
APRIETA={"02":.955,"08":.97,"12":.955}
def libro():
    import pymupdf
    css=ACSS+f'''@page{{size:148mm 210mm;margin:13mm 13mm 14mm;@bottom-left{{content:"Quince fichas para la guardia";font:7.5pt Barlow;color:{G}}}@bottom-right{{content:counter(page);font:600 8.5pt Barlow;color:{K}}}}}@page tapa{{margin:0;@bottom-left{{content:none}}@bottom-right{{content:none}}}}
.tapa{{page:tapa;position:relative;width:148mm;height:209.5mm;overflow:hidden;break-after:page}}.cap{{break-before:page}}.num{{font-size:9.5pt;font-weight:600;color:{G};margin:0}}h1{{font-family:Anton;font-weight:400;font-size:26pt;line-height:1.1;margin:.5mm 0 2.5mm;text-wrap:balance}}.i{{font-size:12pt;font-weight:600;line-height:1.5;margin-bottom:3mm}}h2{{font-size:12.5pt;font-weight:800;margin:5mm 0 1.4mm;break-after:avoid;line-height:1.2}}h3{{font-size:10.8pt;font-weight:700;margin:3mm 0 1mm;break-after:avoid;line-height:1.2}}p,li{{font-size:9.7pt;line-height:1.38;text-wrap:pretty}}p{{margin:0 0 1.8mm;orphans:2;widows:2}}ul,ol{{margin:0 0 2mm;padding-left:4.4mm}}li{{margin-bottom:.8mm;break-inside:avoid}}ul li::marker{{content:"–  ";color:{R}}}ol li::marker{{font-weight:700}}
table{{width:100%;border-collapse:collapse;margin:1mm 0 3mm;break-inside:avoid}}td,th{{font-size:9.4pt;border-top:.3mm solid {K};padding:1.1mm 2mm 1.1mm 0;vertical-align:top;line-height:1.28;text-align:left}}.dos td:first-child{{width:35%;font-weight:700}}.ancha th{{font-weight:800;border-top:0}}.ancha td:first-child{{font-weight:700}}.alg{{break-before:page;break-after:page;height:178mm;overflow:hidden}}.refs li{{font-size:8.3pt;line-height:1.32;color:{K};overflow-wrap:anywhere}}.nota{{border-top:.3mm dashed #777;padding-top:1.5mm;font-size:8.5pt;color:{G};height:48mm;margin-top:6mm;break-inside:avoid}}.ind td{{font-size:10.5pt;padding:1.8mm 0}}.ind a{{color:inherit;text-decoration:none}}'''
    def arma(pags):
        o=f'<div class="tapa">{portada("Libro de consulta. Reconocer, tratar, decidir destino.",.62)}</div>'
        o+=f'<h1 style="break-before:auto">Cómo usar este libro</h1><p>Cada capítulo sigue el mismo orden: qué es, cuándo sospecharlo, con qué se confunde, qué pedir, cómo se clasifica, cómo se trata, dosis, situaciones especiales, errores frecuentes y destino. Se cierra con un algoritmo de una página, la bibliografía y un hueco para apuntar cómo se hace en tu hospital.</p><p>Las dosis son de adulto. Cuando las guías no coinciden, se dice, y manda la que se usa en el capítulo. Lo subrayado en amarillo es lo que conviene recordar si solo queda una frase.</p>'
        if not FINAL: o+=f'<p><b style="color:{R}">†</b> <b>Borrador.</b> Esta marca señala un dato que todavía hay que cotejar con la fuente original antes de publicar. No lo uses sin comprobarlo.</p>'
        o+=f'<p>{REF_COMUN} Comprueba siempre la dosis en la ficha técnica.</p><h2>Abreviaturas</h2><p style="font-size:9pt">AAS, ácido acetilsalicílico. ACOD, anticoagulante oral de acción directa. EAP, edema agudo de pulmón. FA, fibrilación auricular. FC, frecuencia cardiaca. FG, filtrado glomerular. FR, frecuencia respiratoria. HBPM, heparina de bajo peso molecular. HIC, hemorragia intracerebral. HNF, heparina no fraccionada. HSA, hemorragia subaracnoidea. ICP, intervención coronaria percutánea. IM, intramuscular. ITS, infección de transmisión sexual. IV, intravenoso. PA, presión arterial. PAD, diastólica. PAM, media. PAS, sistólica. SC, subcutáneo. SCA, síndrome coronario agudo. SNC, sistema nervioso central. TEP, tromboembolia pulmonar. TSV, taquicardia supraventricular. TV, taquicardia ventricular. VD, ventrículo derecho. VMNI, ventilación mecánica no invasiva.</p>'
        o+='<div style="break-before:page"></div><h1>Índice</h1><table class="ind">'+"".join(f'<tr><td style="width:10%">{t["n"]}</td><td style="font-weight:600"><a href="#c{t["n"]}">{t["t"]}</a></td><td style="text-align:right;width:12%">{pags.get(t["n"],"")}</td></tr>' for t in T)+'</table>'
        for t in T:
            al=algo(t["alg"]["ALG1"][0])
            o+=f'<section class="cap" id="c{t["n"]}"><p class="num">Capítulo {t["n"]}</p><h1>{t["t"]}</h1><div class="i">{fluor(t["idea"])}</div><div style="zoom:{APRIETA.get(t["n"],1)}">{cuerpo(t["cuerpo"])}</div><div class="alg"><div class="af"><p class="num" style="margin-bottom:2mm">{t["t"]} · algoritmo</p>{al}</div></div><h2 style="margin-top:0">Bibliografía</h2><ol class="refs">'+"".join(f'<li>{html.escape(REFS[r]["cita"])}</li>' for r in t["refs"])+'</ol><div class="nota">En mi hospital:</div></section>'
        return o
    def rend(p):
        f=os.path.join(OUT,".libro.html"); doc=f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Quince fichas para la guardia</title><style>{CSS}body{{font-family:Barlow,Liberation Sans,sans-serif;color:{K};margin:0;width:122mm}}{css}</style></head><body>{arma(p)}</body></html>'; open(f,"w").write(doc)
        pg=_browser().new_page(viewport={"width":461,"height":900}); pg.goto("file://"+f); pg.evaluate("document.fonts.ready")
        z=pg.evaluate("()=>[...document.querySelectorAll('.alg')].map(a=>{const c=a.firstElementChild;const L=a.getBoundingClientRect().height;let z=1.05;for(;z>.5;z-=.01){c.style.zoom=z;if(c.getBoundingClientRect().height<L)break}return +z.toFixed(2)})")
        r=os.path.join(OUT,"Libro de consulta.pdf"); pg.pdf(path=r,prefer_css_page_size=True,print_background=True,outline=True,tagged=True); pg.close(); os.remove(f)
        d=pymupdf.open(r); q={}
        for i,x in enumerate(d,1):
            for k in re.findall(r'^Capítulo (\d\d)',x.get_text(),re.M): q[k]=i
        return q,z,len(d)
    q,_,_=rend({}); q2,z,n=rend(q); print("Libro",n,"pág.",q2==q,z)
if "basico" in QUE: algoritmos("ALG1","Algoritmos 1 - Basico","Algoritmos, nivel básico.<br>Una decisión por paso.",1.3)
if "intermedio" in QUE: algoritmos("ALG2","Algoritmos 2 - Intermedio","Algoritmos, nivel intermedio.<br>Decisión, dosis y advertencias.",1.25)
if "avanzado" in QUE: algoritmos("ALG3","Algoritmos 3 - Avanzado","Algoritmos, nivel avanzado.<br>Con dosis, criterios y excepciones al margen.",1.15)
if "reyes" in QUE: algoritmos("ALG2","15-algoritmos-urgencias","Decisión, dosis y advertencias.<br>Un tema por página.",1.25,"QUINCE ALGORITMOS<br>PARA LA GUARDIA")  # versión pública, carpeta pdf/
if "libro" in QUE: libro()
