"""PDF de Reyes: las 10 primeras fichas en cuatro formatos. python3 tools/pdf_reyes.py <dir>
A fichas unidas (móvil, 4:5) · B esquema (A4, dos por hoja) · C libro (A5) · D algoritmos (A4)."""
import os,sys,re,html,runpy; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import estilo27 as e; from estilo27 import CSS,crono,papel,fluor,Y,K,R,G,W,A,_nb,_browser
from pdf_reyes_datos import D,ANAF,REF_COMUN,SIGUE
OUT=os.path.abspath(sys.argv[1]); os.makedirs(OUT,exist_ok=True)
def m(t,fl=True):
    t=html.escape(t); return re.sub(r'\*\*(.+?)\*\*',lambda x:(f'<b>{x[1]}</b>'),t)
def salida(nombre,css,cuerpo,w,h,titulo):
    doc=f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{titulo}</title><style>{CSS}@page{{size:{w} {h};margin:0}}.p{{width:{w};height:{h};position:relative;overflow:hidden;break-after:page;font-family:Barlow;color:{K};background:#fff}}.p:last-child{{break-after:auto}}{css}</style></head><body>{_nb(cuerpo)}</body></html>'
    f=os.path.join(OUT,"."+nombre+".html"); open(f,"w").write(doc); pg=_browser().new_page(); pg.goto("file://"+f); pg.evaluate("document.fonts.ready")
    pg.evaluate("""()=>{for(const p of document.querySelectorAll('.p')){for(const c of p.querySelectorAll('.fit')){const l=c.parentElement.querySelector('.tope')||p.querySelector('.tope');const L=l.getBoundingClientRect().top-10;const mx=+c.dataset.max;for(let z=mx;z>.7;z-=.01){c.style.zoom=z;let ov=c.getBoundingClientRect().bottom>L;const R=c.parentElement.getBoundingClientRect().right;if(!ov)for(const x of c.querySelectorAll('*'))if(x.getBoundingClientRect().right>R+1){ov=true;break}if(!ov)break}}}}""")
    av=pg.evaluate("()=>[...document.querySelectorAll('.p')].flatMap((p,i)=>{const P=p.getBoundingClientRect();return [...p.querySelectorAll('.c *')].filter(x=>{const r=x.getBoundingClientRect();const l=p.querySelector('.pie');const L=l?l.getBoundingClientRect().top:P.bottom;return r.width&&(r.bottom>L+1||r.right>P.right-8)}).slice(0,1).map(x=>(i+1)+': '+x.textContent.slice(0,50))})")
    if av: print("DESBORDA",nombre,av)
    pg.pdf(path=os.path.join(OUT,nombre+".pdf"),prefer_css_page_size=True,print_background=True); pg.close(); os.remove(f)
def portada(w,h,sub,fs=1):
    return f'''<div class="p" style="background-color:{Y};{papel()}"><div style="position:absolute;left:9%;top:7%">{crono(1,int(150*fs))}</div><div style="position:absolute;left:9%;right:9%;bottom:9%"><div style="{A};font-size:{92*fs}px;line-height:1.02">DIEZ FICHAS<br>PARA LA GUARDIA</div><div style="font-size:{27*fs}px;font-weight:600;margin-top:{16*fs}px;line-height:1.3">{sub}</div><div style="font-size:{22*fs}px;margin-top:{26*fs}px;font-weight:700">@urgenciasen60 <span style="font-weight:400">· Reyes 2027</span></div></div></div>'''
# ---------- A · fichas unidas, tal como se publicaron ----------
def pagina_ficha(mod):
    import importlib,ficha; cap=[]; orig=ficha.render; ficha.render=lambda P,*a,**k:cap.append(P)
    argv=sys.argv; sys.argv=["x","/tmp/x"]
    try: runpy.run_path(os.path.join(H,mod+".py"))
    finally: sys.argv=argv; ficha.render=orig
    return cap[0][-1]
def A_unidas():
    import ficha
    ps=[ficha.page(7,7,"ANAFILAXIA",ficha.ficha_body("ANAFILAXIA","Adulto",ANAF,"GALAXIA 2022 · Shaker et al., JACI 2020 · Whyte et al., Clin Med 2022",size=136,fs=38),ficha="01")]
    ps+=[pagina_ficha(x) for x in ("hiperpotasemia","asma","pl_tc","hipoglucemia","colico","vih_ppe","hta","ica_eap","codigo_ictus")]
    ps=[p.replace("gap:16px","gap:12px").replace("padding-top:16px;display:flex","padding-top:12px;display:flex") if k in (6,7,8,9) else p for k,p in enumerate(ps)]
    out=portada("1080px","1350px","Las diez primeras fichas del canal, una por pantalla. Pensadas para el móvil.",1.85)
    for i,h in enumerate(ps):
        b=re.search(r'<body>(.*)</body>',h,re.S)[1]; b=re.sub(r'(Guárdalo|Envíaselo a tu R1)[^<]*</div></div>\s*</div>$',f'{i+1} de 10</div></div></div>',b.strip())
        out+=f'<div class="p">{b}</div>'
    salida("A - Fichas unidas","",out,"1080px","1350px","Diez fichas para la guardia · Fichas unidas")
# ---------- B · esquema ----------
def B_esquema():
    css=f'''.car{{position:absolute;left:12mm;right:12mm;height:134mm}}.car.a{{top:9mm}}.car.b2{{top:157mm}}.corte{{position:absolute;left:0;right:0;top:148.5mm;border-top:1px dashed #999}}
.t{{font-family:Anton;font-size:23pt;line-height:1.05;text-wrap:balance}}.i{{font-size:12pt;font-weight:600;margin:1.5mm 0 3mm;line-height:1.5}}.g{{display:grid;grid-template-columns:1fr 1fr;gap:2.5mm 7mm}}.b h3{{font-size:12.5pt;margin:0 0 1mm;padding-top:1.4mm;border-top:1.6px solid {K};font-weight:800}}.b li{{font-size:11pt;line-height:1.26;margin:0 0 1.2mm;list-style:none;padding-left:3.6mm;position:relative}}.b li::before{{content:"";position:absolute;left:0;top:.52em;width:1.9mm;height:2px;background:{R}}}.b ul{{margin:0;padding:0}}.tope{{position:absolute;left:0;right:0;bottom:0;font-size:6.8pt;color:{G};line-height:1.25}}'''
    out=portada("210mm","297mm","En esquema. Imprime a doble cara, corta por la mitad y al bolsillo.",.9)
    for i in range(0,10,2):
        c=""
        for d,cl in zip(D[i:i+2],("a","b2")):
            bl="".join(f'<div class="b"><h3>{t}</h3><ul>{"".join(f"<li>{m(x)}</li>" for x in L)}</ul></div>' for t,L in d["esq"])
            c+=f'<div class="car {cl}"><div class="fit" data-max="1.22"><div style="display:flex;justify-content:space-between;gap:4mm;align-items:start"><div class="t">{d["t"].upper()}</div><div style="font-weight:700;font-size:10.5pt;white-space:nowrap">Ficha {d["n"]}</div></div><div class="i">{fluor(d["idea"])}</div><div class="g">{bl}</div></div><div class="tope">Fuentes: {" ".join(d["ref"])}<br>{REF_COMUN} <b>@urgenciasen60</b></div></div>'
        out+=f'<div class="p">{c}<div class="corte"></div></div>'
    salida("B - Esquema de bolsillo",css,out,"210mm","297mm","Diez fichas para la guardia · Esquema")
# ---------- C · libro ----------
def C_libro():
    css=f'''.p{{padding:15mm 14mm 0}}.c{{display:block}}.pie{{position:absolute;left:14mm;right:14mm;bottom:8mm;font-size:8pt;display:flex;justify-content:space-between;color:{G}}}
.cap{{font-size:9.5pt;font-weight:600;color:{G}}}h1{{font-family:Anton;font-weight:400;font-size:27pt;line-height:1.08;margin:1mm 0 3mm;text-wrap:balance}}.i{{font-size:12.5pt;font-weight:600;line-height:1.5;margin-bottom:5mm}}h2{{font-size:12pt;font-weight:800;margin:0 0 1mm}}p{{font-size:11pt;line-height:1.42;margin:0 0 4mm;hyphens:auto;text-wrap:pretty}}table{{width:100%;border-collapse:collapse}}td{{font-size:10.5pt;border-top:1px solid {K};padding:1.6mm 0;vertical-align:top;line-height:1.25}}td:first-child{{width:42%;color:{G};padding-right:3mm}}td:last-child{{font-weight:700}}.ref{{font-size:8pt;line-height:1.32;color:{G};margin:0 0 1mm}}.notas{{border:1px dashed #888;font-size:8.5pt;color:{G};padding:2mm 3mm;position:absolute;left:14mm;right:14mm;bottom:15mm}}'''
    out=portada("148mm","210mm","Para leer antes y consultar durante.<br>Dos páginas por tema.",.62)
    ind="".join(f'<tr><td style="width:12%">{d["n"]}</td><td style="font-weight:600">{d["t"]}</td><td style="text-align:right;width:12%">{4+2*i}</td></tr>' for i,d in enumerate(D))
    out+=f'<div class="p"><div class="c"><h1>Cómo usar esto</h1><p>Diez problemas que caen en cualquier guardia. En la página izquierda, el razonamiento: cuándo sospecharlo, qué hacer y qué se suele torcer. En la derecha, las dosis, el resto de decisiones y un hueco para apuntar cómo se hace en tu hospital.</p><p>Las dosis son de adulto. Lo que va subrayado en amarillo es lo que conviene recordar aunque se olvide todo lo demás.</p><p>{REF_COMUN} Comprueba siempre las dosis en la ficha técnica.</p></div><div class="pie"><span>@urgenciasen60</span><span>2</span></div></div>'
    out+=f'<div class="p"><div class="c"><h1>Índice</h1><table>{ind}</table></div><div class="pie"><span>3</span><span>@urgenciasen60</span></div></div>'
    for i,d in enumerate(D):
        L=d["lib"]; a="".join(f'<h2>{t}</h2><p>{m(x)}</p>' for t,x in L[:3]); b="".join(f'<h2>{t}</h2><p>{m(x)}</p>' for t,x in L[3:])
        t="".join(f'<tr><td>{x}</td><td>{html.escape(y)}</td></tr>' for x,y in d["dosis"]); r="".join(f'<div class="ref">{x}</div>' for x in d["ref"])
        tt={"04":"Si la punción puede esperar","06":"Escalones","08":"Fármacos y objetivos"}.get(d["n"],"Dosis")
        out+=f'<div class="p"><div class="fit" data-max="1.14"><div class="cap">Ficha {d["n"]}</div><h1>{d["t"]}</h1><div class="i">{fluor(d["idea"])}</div>{a}</div><div class="pie tope"><span>{4+2*i}</span><span>Diez fichas para la guardia</span></div></div>'
        out+=f'<div class="p"><div class="fit" data-max="1.14">{b}<h2 style="margin-top:1mm">{tt}</h2><table>{t}</table><h2 style="margin-top:6mm">Fuentes</h2>{r}</div><div class="notas tope" style="height:{34 if d["n"] not in ("03","07","08","09","10") else 24}mm">En mi hospital:</div><div class="pie"><span>{d["t"]}</span><span>{5+2*i}</span></div></div>'
    salida("C - Libro de bolsillo",css,out,"148mm","210mm","Diez fichas para la guardia · Libro")
# ---------- D · algoritmos ----------
def D_algo():
    FL=f'<svg width="22" height="30" style="display:block;margin:0 auto"><path d="M11 0V22" stroke="{K}" stroke-width="2.5"/><path d="M4 19L11 29L18 19Z" fill="{K}"/></svg>'
    css=f'''.p{{padding:14mm 15mm 0}}.t{{font-family:Anton;font-size:33pt;line-height:1.05;text-wrap:balance}}.i{{font-size:13pt;font-weight:600;margin:2.5mm 0 6mm;line-height:1.5}}.caja,.fin{{border:2px solid {K};padding:3.2mm 5mm;font-size:12.5pt;font-weight:600;text-align:center;line-height:1.3}}.accion{{background:{Y};border:2px solid {K};padding:3.2mm 5mm;font-size:13pt;font-weight:800;text-align:center;line-height:1.3}}.fin{{background:{K};color:#fff}}.q{{font-family:Anton;font-size:15.5pt;line-height:1.25;text-align:center;border-top:2px solid {K};border-bottom:2px solid {K};padding:2.4mm 8mm;text-wrap:balance}}.ram{{display:grid;gap:5mm;position:relative}}.rama{{display:flex;flex-direction:column}}.et{{font-weight:800;font-size:12pt;text-align:center;margin-bottom:1.4mm;line-height:1.15}}.res{{border:1.5px solid {K};padding:2.8mm 4mm;flex:1}}.res div{{font-size:11.4pt;line-height:1.32;margin-bottom:1.2mm}}.res div:last-child{{margin:0}}.pie{{position:absolute;left:15mm;right:15mm;bottom:8mm;font-size:7.6pt;line-height:1.3;color:{G}}}'''
    out=portada("210mm","297mm","En algoritmos. Una decisión por paso, una hoja por tema.",.9)
    for d in D:
        c=""
        for k,niv in enumerate(d["alg"]):
            if k and d["alg"][k-1][0]!="preg": c+=FL
            if niv[0]!="preg": c+=f'<div class="{niv[0]}">{m(niv[1])}</div>'
            else:
                n=len(niv[2]); ramas="".join(f'<div class="rama"><svg width="14" height="12" style="display:block;margin:0 auto 1mm"><path d="M7 0V12" stroke="{K}" stroke-width="2.5"/></svg><div class="et">{html.escape(l)}</div><div class="res">{"".join(f"<div>{m(x)}</div>" for x in L)}</div></div>' for l,L in niv[2])
                c+=f'<div class="q">{html.escape(niv[1])}</div><div class="ram" style="grid-template-columns:repeat({n},1fr)">{ramas}</div>'
                if k<len(d["alg"])-1:
                    s=SIGUE[niv[1]]; c+=f'<div class="ram" style="grid-template-columns:repeat({n},1fr)">'+"".join(f"<div>{FL if z in s else ''}</div>" for z in range(n))+'</div>'
        out+=f'<div class="p"><div class="fit" data-max="1.32"><div style="display:flex;justify-content:space-between;gap:6mm;align-items:start"><div class="t">{d["t"].upper()}</div><div style="font-weight:700;font-size:12pt;white-space:nowrap">Ficha {d["n"]}</div></div><div class="i">{fluor(d["idea"])}</div>{c}</div><div class="pie tope">Fuentes: {" ".join(d["ref"])}<br>{REF_COMUN} <b>@urgenciasen60</b></div></div>'
    salida("D - Algoritmos",css,out,"210mm","297mm","Diez fichas para la guardia · Algoritmos")
A_unidas(); B_esquema(); C_libro(); D_algo()
