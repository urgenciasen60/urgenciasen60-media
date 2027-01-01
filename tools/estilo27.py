"""Línea visual 2027 de Urgencias en 60 · nivel 1 (cambio pequeño sobre ficha.py).
Se conserva: amarillo, rojo y negro, Anton en los titulares, portada amarilla, 1080x1350, ficha final.
Cambia:
  1. Paginación con el cronómetro de la marca: la esfera se llena según avanza el carrusel (la última diapositiva marca 60).
  2. El dato clave va en negro subrayado con fluorescente amarillo, no en letra roja.
  3. Fuera la píldora negra en mayúsculas y los antetítulos espaciados: texto normal.
  4. El contenido arranca siempre a la misma altura (antes, centrado) y en la portada baja al pie, como un cartel.
  5. El pie dice qué viene después en vez de «Desliza →».
  6. Portada con papel de ECG de fondo. Texto en Barlow en lugar de Inter.
Mismas funciones que ficha.py y _comun_2511.py, así que una ficha antigua se rehace sin tocar su texto:
  ESTILO27=1 python3 tools/shock.py salida/
Uso directo: from estilo27 import *"""
import os, math, re, html as _h
HERE=os.path.dirname(os.path.abspath(__file__)); F=os.path.join(HERE,"fonts")
Y="#FFD60A"; K="#111111"; R="#D7141A"; G="#4A4A4A"; B="#0B4F9E"; V="#962AF5"; MG="#0E4A37"; W="#FFFFFF"
A="font-family:Anton,sans-serif;line-height:1.05"
CSS=f'''@font-face{{font-family:Anton;src:url("file://{F}/anton-latin-400-normal.woff2")}}
'''+"".join(f'@font-face{{font-family:Barlow;font-weight:{w};src:url("file://{F}/barlow-latin-{w}-normal.woff2")}}\n' for w in (400,500,600,700,800))+f'''
@font-face{{font-family:Kalam;font-weight:400;src:url("file://{F}/kalam-latin-400-normal.woff2")}}
@font-face{{font-family:Kalam;font-weight:700;src:url("file://{F}/kalam-latin-700-normal.woff2")}}
*{{box-sizing:border-box}} .big{{text-wrap:balance}} body{{margin:0}} b{{font-weight:800}}
.fl{{background-image:linear-gradient(176deg,transparent 14%,#FFE14A 17%,#FFD60A 84%,transparent 88%);padding:.02em .16em;margin:0 -.1em;border-radius:.25em .1em .3em .12em;-webkit-box-decoration-break:clone;box-decoration-break:clone}}
.big .fl{{background-image:linear-gradient(178.5deg,transparent 58%,#FFE14A 60%,#FFD60A 93%,transparent 95%);padding:0 .08em 0 .04em;margin:0 -.04em}}'''
def crono(frac,size=104,fg=K,fondo="transparent",txt=None,rojo=R):
    """Cronómetro de la marca. frac = parte de la esfera llena (0-1)."""
    r=36; cx=cy=50; a=2*math.pi*min(frac,.9999); x=cx+r*math.sin(a); y=cy-r*math.cos(a)
    sector=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{rojo}"/>' if frac>=.999 else f'<path d="M{cx} {cy}L{cx} {cy-r}A{r} {r} 0 {1 if frac>.5 else 0} 1 {x:.2f} {y:.2f}Z" fill="{rojo}"/>'
    marcas="".join(f'<line x1="{cx+36*math.sin(t):.1f}" y1="{cy-36*math.cos(t):.1f}" x2="{cx+31*math.sin(t):.1f}" y2="{cy-31*math.cos(t):.1f}" stroke="{fg}" stroke-width="2"/>' for t in [i*math.pi/6 for i in range(12)])
    n=txt if txt is not None else str(round(60*frac))
    return f'<svg width="{size}" height="{size}" viewBox="0 -4 100 104" style="flex-shrink:0"><rect x="44" y="-3" width="12" height="9" rx="2" fill="{fg}"/><line x1="78" y1="17" x2="85" y2="10" stroke="{fg}" stroke-width="7" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="41" fill="{fondo}" stroke="{fg}" stroke-width="6"/>{sector}{marcas}<circle cx="{cx}" cy="{cy}" r="19" fill="{W}" stroke="{fg}" stroke-width="2.5"/><text x="{cx}" y="{cy+8}" text-anchor="middle" font-family="Anton" font-size="21" fill="{K}">{n}</text></svg>'
def papel(op=1,c="17,17,17"):
    return f'background-image:linear-gradient(rgba({c},{.10*op}) 2px,transparent 2px),linear-gradient(90deg,rgba({c},{.10*op}) 2px,transparent 2px),linear-gradient(rgba({c},{.045*op}) 1px,transparent 1px),linear-gradient(90deg,rgba({c},{.045*op}) 1px,transparent 1px);background-size:90px 90px,90px 90px,18px 18px,18px 18px;'
def _norm(t):
    """MAYÚSCULAS con seguimiento -> frase normal, respetando siglas y números."""
    SIG={"IM","IV","UCI","ECG","EEG","TC","PL","TEP","SCA","EAP","VMNI","IBP","IDSA/ATS","PSI","CURB-65","MIR","II","FA","TV","FV","SVA","ERC","ESC","AG","HDA","TSV","ST","PH","IC","CVE","AAS","ACO","ACOD","ACV","HTA","EPOC","RCP","PCR","CPRE","AINE","TAC","PA","K","PRESC1SE-MI","ASPIRED","TCE","GCS","AVK","HBPM","GFAP","UCH-L1","LCR","NICE","EIAS","ACEP"}
    out=[]
    for i,w in enumerate(re.split(r'(\s+)',t)):
        if re.match(r'&\w+;$',w): out.append(w); continue   # entidades HTML: no tocar
        c=w.strip("¿?¡!.,:;()«»")
        out.append(w if (c.upper() in SIG or not c.isupper()) else w.lower())
    s="".join(out); m=re.search(r'(?<![&\w])[a-záéíóúñA-ZÁÉÍÓÚÑ]',s)
    if m: s=s[:m.start()]+s[m.start()].upper()+s[m.start()+1:]
    s=re.sub(r'(\d) H\b',r'\1 h',s); s=re.sub(r'^(\d\.[ªº]) ([A-Z])',lambda m:m[1]+' '+m[2].lower(),s)
    s=re.sub(r'^(\w+(?: \d+)?) · (¿?)([a-záéíóúñ])',lambda m:f'{m[1]} · {m[2]}{m[3].upper()}',s)
    s=re.sub(r'(<[^>]*>)|((?<!\w)(?:glasgow|blatchford|wells|valsalva|atlanta)(?!\w))',lambda m:m[1] or m[2].capitalize(),s)
    return s
def fluor(t): return f'<span class="fl">{t}</span>'
def mano(t,fs=42,rot=-2,c=R): return f'<div style="font-family:Kalam;font-weight:700;font-size:{fs}px;line-height:1.2;color:{c};transform:rotate({rot}deg);transform-origin:left">{t}</div>'
def kicker(t): return f'<div class="kk" style="font-size:42px;font-weight:700;color:{G}">{_norm(t)}</div>'
def _sinrojo(t): return re.sub(r'<span style="color:#D7141A">(.*?)</span>',lambda m:fluor(m[1]),t,flags=re.S)
def big(t,size,color=K,nowrap=False):
    nw="white-space:nowrap;" if nowrap else ""
    if color==R: t=fluor(t); color=K
    return f'<div class="big" style="{A};font-size:{size}px;color:{color};{nw}">{t}</div>'
def row(k,v): return f'<div style="{"border-top:2px solid "+K+";padding-top:16px" if k else "margin-top:-8px"};display:grid;grid-template-columns:330px 1fr;gap:30px;font-size:42px;line-height:1.22;align-items:baseline"><div style="color:{G};font-weight:500">{k}</div><div style="font-weight:700">{v}</div></div>'
def rows(*x): return '<div style="display:flex;flex-direction:column;gap:18px">'+"".join(x)+'</div>'
def line(t,bold=False): return f'<div style="border-top:2px solid {K};padding-top:16px;font-size:42px;font-weight:{800 if bold else 500};line-height:1.27">{t}</div>'
def num(i,t): return f'<div style="display:flex;gap:28px;align-items:baseline"><div style="{A};font-size:76px;width:60px">{i}</div><div style="font-size:48px;font-weight:700;line-height:1.2">{t}</div></div>'
def red(t): return f'<div style="font-size:42px;font-weight:800;line-height:1.42;padding-top:4px">{fluor(t)}</div>'
def note(t): return f'<div style="font-size:35px;line-height:1.36;color:{G}">{t}</div>'
def tabla(H,D,cols,fs=34):
    th="".join(f'<div style="font-weight:700;font-size:{fs}px;color:{G}">{_norm(h)}</div>' for h in H)
    tr="".join("".join(f'<div style="font-size:{fs+2}px;font-weight:{800 if j==0 else 500};border-top:2px solid {K};padding-top:10px;line-height:1.22">{c}</div>' for j,c in enumerate(r)) for r in D)
    return f'<div style="display:grid;grid-template-columns:{cols};gap:10px 20px">{th}{tr}</div>'
def frow(k,v,red=False,fs=36):
    if red: v=fluor(v)
    return f'<div style="border-top:2px solid {K};padding-top:12px;display:grid;grid-template-columns:232px 1fr;gap:22px;align-items:baseline"><div style="font-size:30px;font-weight:600;color:{G};line-height:1.1">{_norm(k)}</div><div style="font-size:{fs+3}px;font-weight:700;line-height:{1.36 if red else 1.2}">{v}</div></div>'
def ficha_body(titulo,ambito,rows,fuentes,size=136,fs=36):
    r="".join(frow(*x,fs=fs) if len(x)==2 else frow(x[0],x[1],x[2],fs) for x in rows)
    return f'<div style="display:flex;align-items:baseline;justify-content:space-between;gap:24px"><div class="big" style="{A};font-size:{size}px;white-space:nowrap">{titulo}</div><div style="font-size:34px;font-weight:600;color:{G}">{ambito}</div></div><div style="display:flex;flex-direction:column;gap:13px">{r}</div><div style="font-size:21px;line-height:1.35;color:{G}">Fuentes: {fuentes}. Contenido formativo para profesionales sanitarios; no sustituye a los protocolos de tu centro.</div>'
SIG=dict()   # texto del pie por diapositiva: SIG[n]="Fluidos"
def page(n,total,tema,body,cover=False,ficha=None,strip=None,fam="FICHA",dark=False,famc=None,cta=None,sig=None):
    esp=famc or (V if fam=="PAPER" else B if fam=="GUÍA" else None)
    c=esp or (strip if strip and strip!=R else None)
    bg=(esp or Y) if cover else W; fg=W if (cover and esp) else K
    acento=esp or c or R
    fondo=papel(1.5 if esp else 1,"255,255,255" if esp else "17,17,17") if cover else ""
    pie_bg=K if cover else (esp or Y); pie_fg=W if (cover or esp) else K
    if cover and not esp: pie_fg=Y
    if not cover: body=_sinrojo(body)
    FAM={"FICHA":"Ficha","GUÍA":"Guía","PAPER":"Paper","PRUEBA":"Prueba","TÉCNICA":"Técnica"}.get(fam,fam)
    if cover: body=re.sub(r'\s*Con ficha final(?: para guardar)?\.','',body)
    izq=_norm(tema) if not ficha else f'{FAM} {ficha}'
    der=re.sub(r'\s*→','',cta) if cta else (sig or SIG.get(n) or ("Guárdalo" if ficha else "Sigue"))
    return f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="pg" style="width:1080px;height:1350px;display:flex;flex-direction:column;background-color:{bg};{fondo}color:{fg};font-family:Barlow,sans-serif;overflow:hidden">
<div style="height:14px;background:{K if cover and esp else acento}"></div>
<div style="display:flex;justify-content:space-between;align-items:center;padding:34px 76px 0 76px">
<div style="font-size:34px;font-weight:600">Urgencias en 60 <span style="opacity:.55;font-weight:400">/</span> <b>{izq}</b></div>{crono(n/total,104,fg=fg,rojo=(Y if cover and esp else acento if esp else R))}</div>
<div class="cuerpo" style="flex:1;min-height:0;display:flex;flex-direction:column;justify-content:{"flex-end" if cover else "flex-start"};gap:34px;padding:{"0 76px 70px" if cover else "52px 76px 0" if not ficha else "30px 76px 0"}">{body}</div>
<div style="height:92px;background:{pie_bg};color:{pie_fg};display:flex;justify-content:space-between;align-items:center;padding:0 76px;font-size:34px;font-weight:700"><div>@urgenciasen60</div><div class="sig">{der}</div></div>
</div></body></html>'''
_br=None
def _browser():
    global _br
    if _br is None:
        from playwright.sync_api import sync_playwright
        import atexit
        p=sync_playwright().start(); _br=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"])
        atexit.register(lambda:(_br.close(),p.stop()))
    return _br
def _nb(h):
    p=re.split(r'(<[^>]*>)',h)
    u=r'(mg|g|kg|µg|ml|l|h|min|s|días|d|lpm|mmHg|mmol|mEq|%|J|mm|cm|puntos|semanas|años|meses|UI|IM|IV)'
    for i,t in enumerate(p):
        if t.startswith('<'): continue
        t=re.sub(r'(\d) '+u+r'(?=[\s.,;:)/·+]|$)','\\1\u00a0\\2',t); t=re.sub(r'((?:&lt;|&gt;|[≥≤<>])) (\d)','\\1\u00a0\\2',t); t=re.sub(r'(\d)([-–/])(?=\d)','\\1\u2060\\2\u2060',t); p[i]=t
    return "".join(p)
AJUSTE='''(max)=>{const c=document.querySelector('.cuerpo');const w=document.createElement('div');w.style.cssText='display:flex;flex-direction:column;gap:'+getComputedStyle(c).gap;while(c.firstChild)w.appendChild(c.firstChild);c.appendChild(w);
const cs=getComputedStyle(c);const H=c.clientHeight-parseFloat(cs.paddingTop)-parseFloat(cs.paddingBottom)-26,L=c.clientWidth-parseFloat(cs.paddingLeft)*2;
let z=max;for(;z>.6;z-=.01){w.style.zoom=z;const r=w.getBoundingClientRect();let ov=false;for(const x of w.querySelectorAll('*')){if(!x.closest('.sangra')&&x.getBoundingClientRect().right>76+L+4){ov=true;break}}if(r.height<=H&&!ov)break}return z}'''
JS='''()=>{const e=[];const c=document.querySelector('.cuerpo');const C=c.getBoundingClientRect();
for(const x of c.querySelectorAll('*')){const r=x.getBoundingClientRect();if(!r.width)continue;if(r.right>1080-40||r.left<40)e.push('ancho:'+x.textContent.slice(0,40));if(r.bottom>C.bottom+2||r.top<C.top-2)e.push('alto:'+x.textContent.slice(0,40))}return [...new Set(e)].slice(0,4)}'''
def render(pages,outdir,slug,q=92):
    from PIL import Image
    if not slug.startswith("urgenciasen60"): slug="urgenciasen60-"+slug
    outdir=os.path.abspath(outdir); os.makedirs(outdir,exist_ok=True); out=[]
    for i in range(len(pages)-1):   # el pie anuncia la diapositiva siguiente
        m=re.search(r'class="kk"[^>]*>(.*?)</div>',pages[i+1],re.S)
        if m and '<div class="sig">Sigue</div>' in pages[i]:
            t=re.sub(r'<[^>]+>','',m[1]); t=re.sub(r'^\s*(?:Paso )?\d+ · ','',t).split(' · ')[-1].strip()
            t="La ficha" if not t else t
            if len(t)<34: pages[i]=pages[i].replace('<div class="sig">Sigue</div>',f'<div class="sig">Sigue: {t if t[0]=="¿" or t[:2].isupper() or t.startswith(("Glasgow","Valsalva")) else t[0].lower()+t[1:]}</div>')
        elif i==len(pages)-2: pages[i]=pages[i].replace('<div class="sig">Sigue</div>','<div class="sig">Sigue: la ficha</div>')
    pg=_browser().new_page(viewport={"width":1080,"height":1350})
    for i,h in enumerate(pages,1):
        hp=os.path.join(outdir,f".{i}.html"); ficha_="class=\"sig\"" in h and i==len(pages) and "Fuentes:" in h; a,b_=h.split("</head>",1); open(hp,"w").write(a+"</head>"+_nb(b_)); pg.goto("file://"+hp); pg.evaluate("document.fonts.ready")
        z=pg.evaluate(AJUSTE,1.22 if ficha_ else 1.12)
        if z<.9: print("  escala",slug,i,round(z,2))
        e=pg.evaluate(JS)
        if e: print("AVISO",slug,i,e)
        f=os.path.join(outdir,f"{slug}-{i}.jpg"); pg.screenshot(path=f,type="jpeg",quality=q); os.remove(hp); out.append(f)
    pg.close()
    cols=4; rr=(len(out)+cols-1)//cols; s=Image.new("RGB",(cols*550+10,rr*685+10),"#888888")
    for i,f in enumerate(out): s.paste(Image.open(f).resize((540,675),Image.LANCZOS),(10+(i%cols)*550,10+(i//cols)*685))
    s.save(os.path.join(outdir,"_sheet.jpg"),quality=85); return out

# ---------- Serie Cuenta atrás MIR ----------
def mpage(n,total,body,right,foot,verde=False,cover=False):
    bg=MG if verde else W; fg=W if verde else K
    fondo=papel(1.3,"255,255,255") if cover else ""
    return f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="pg" style="width:1080px;height:1350px;display:flex;flex-direction:column;background-color:{bg};{fondo}color:{fg};font-family:Barlow,sans-serif;overflow:hidden">
<div style="height:14px;background:{Y if verde else MG}"></div>
<div style="display:flex;justify-content:space-between;align-items:center;padding:34px 76px 0 76px"><div style="font-size:34px;font-weight:600">Cuenta atrás MIR <span style="opacity:.55;font-weight:400">/</span> <b>{right}</b></div>{crono(n/total,104,fg=Y if verde else K,rojo=R)}</div>
<div class="cuerpo" style="flex:1;min-height:0;display:flex;flex-direction:column;justify-content:{"flex-end" if cover else "center" if n==3 else "flex-start"};gap:28px;padding:{"0 76px 60px" if cover else "40px 76px 0"}">{body}</div>
<div style="height:92px;background:{K};color:{W};display:flex;justify-content:space-between;align-items:center;padding:0 76px;font-size:34px;font-weight:700"><div style="color:{Y}">@urgenciasen60</div><div class="sig">{foot}</div></div></div></body></html>'''
def episodio(ep,dias,h1,h2,tema,casos,clave_t,clave,extra,fuentes,cta,portada=None):
    c=[2*int(ep)-1,2*int(ep)]; P=[]; img=""
    if portada and os.path.exists(portada[0]): img=f'<div class="sangra" style="margin:0 -30px"><img src="file://{portada[0]}" style="width:100%;display:block"><div style="font-size:25px;opacity:.9;margin:8px 30px 0">{portada[1]}</div></div>'
    P.append(mpage(1,7,f'''<div style="font-family:Kalam;font-weight:700;font-size:58px;color:{Y};transform:rotate(-3deg);transform-origin:left">faltan {dias} días</div>{img}
<div class="big" style="{A};font-size:{96 if img else 128}px">{h1}</div><div class="big" style="{A};font-size:{74 if img else 92}px;color:{Y}">{h2}</div><div style="font-size:40px;font-weight:500">{tema}</div>''',f"Casos {c[0]} y {c[1]}","Decide antes de pasar",True,True))
    def caso(k,x,n):
        o="".join(f'<div style="display:grid;grid-template-columns:62px 1fr;align-items:center;border-top:2px solid {K};padding:15px 0"><div style="{A};font-size:44px;color:{MG}">{l}</div><div style="font-size:35px;font-weight:500;line-height:1.22">{t}</div></div>' for l,t in x["op"])
        return mpage(n,7,f'<div style="font-size:37px;line-height:1.36">{x["texto"]}</div><div class="big" style="{A};font-size:50px">{x["preg"]}</div><div>{o}</div>',f"Caso {k}","¿A, B, C o D?")
    def sol(k,x,n):
        w="".join(f'<div style="display:grid;grid-template-columns:44px 1fr;align-items:baseline"><div style="{A};font-size:34px;color:{MG}">{l}</div><div style="font-size:33px;line-height:1.28">{t}</div></div>' for l,t in x["no"])
        return mpage(n,7,f'''<div style="display:flex;gap:26px;align-items:center"><div style="background:{Y};{A};font-size:100px;padding:4px 20px">{x["ok"]}</div><div class="big" style="{A};font-size:52px">{x["tit"]}</div></div>
<div style="font-size:36px;line-height:1.36">{x["exp"]}</div><div style="border-top:2px solid {K};padding-top:18px;display:flex;flex-direction:column;gap:12px">{w}</div>
<div style="font-size:36px;font-weight:600;line-height:1.42">{fluor(x["perla"])}</div>''',f"Solución {k}","Segundo caso" if n==4 else "La clave MIR")
    P.append(caso(c[0],casos[0],2))
    P.append(mpage(3,7,f'<div class="big" style="{A};font-size:200px;line-height:1">¿A, B, C<br>O D?</div><div style="font-size:52px;font-weight:700;line-height:1.2">Escribe tu respuesta en comentarios y pasa a la solución.</div>',f"Caso {c[0]}","La solución",True))
    P.append(sol(c[0],casos[0],4)); P.append(caso(c[1],casos[1],5)); P.append(sol(c[1],casos[1],6))
    cl="".join(f'<div style="border-top:2px solid rgba(255,255,255,.5);padding-top:16px"><div style="{A};font-size:40px;color:{Y};margin-bottom:6px">{t}</div><div style="font-size:34px;line-height:1.32">{x}</div></div>' for t,x in clave)
    P.append(mpage(7,7,f'''<div class="big" style="{A};font-size:88px">{clave_t}</div>{cl}<div style="background:{Y};color:{K};padding:18px 26px;font-size:34px;line-height:1.3">{extra}</div>
<div style="font-size:21px;line-height:1.35;opacity:.85">Fuentes: {fuentes} Casos de elaboración propia. Contenido formativo; no sustituye a los protocolos de tu centro.</div>''',"La clave",cta,True))
    return P
