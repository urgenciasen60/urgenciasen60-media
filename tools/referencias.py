"""Base de referencias del canal y del libro. python3 tools/referencias.py  -> referencias/{referencias.xlsx,referencias.ris}
Lee referencias/pubmed.json (metadatos de PubMed), tools/libro/refs.py y busca cada DOI en los textos del repo."""
import os,re,json,glob,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,R+'/tools/libro'); os.chdir(R)
from refs import REFS
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.worksheet.table import Table,TableStyleInfo
from openpyxl.utils import get_column_letter as L
M=json.load(open('referencias/pubmed.json')); LEIDA=json.load(open('referencias/consulta.json'))
TEMA={f"{i:02d}":open(f"tools/libro/{i:02d}.md").readline()[2:].strip() for i in range(1,16)}
NOM={'guia_sva_erc2025':'Guía 02 SVA','guia-02-sva':'Guía 02 SVA','PAPERS_2026':'Lista de papers','TEMARIO':'Temario','COLA':'Cola','mir_lote':'Serie MIR'}
MANO={'10.1016/s0140-6736(00)04561-x':'Stiell IG, Wells GA, Vandemheen K, et al. The Canadian CT Head Rule for patients with minor head injury. Lancet. 2001;357(9266):1391-6. doi:10.1016/S0140-6736(00)04561-X',
'10.1016/j.recesp.2021.10.025':'Glikson M, Nielsen JC, Kronborg MB, et al. Guía ESC 2021 sobre estimulación cardiaca y terapia de resincronización. Rev Esp Cardiol. 2022;75(5):430.e1-430.e86. doi:10.1016/j.recesp.2021.10.025',
'10.31744/einstein_journal/2024rw0775':'Oliveira MDC, Santos OFP, Colombo G, et al. Uncomplicated circulatory shock: a narrative review. einstein (São Paulo). 2024. doi:10.31744/einstein_journal/2024RW0775',
'10.1016/j.arbres.2020.01.014':'Menéndez R, Cilloniz C, España PP, Almirall J, Uranga A, Méndez R, et al. Neumonía adquirida en la comunidad. Normativa de la Sociedad Española de Neumología y Cirugía Torácica (SEPAR). Actualización 2020. Arch Bronconeumol. 2020;56(Supl 1):1-10. doi:10.1016/j.arbres.2020.01.014',
'10.5070/m512032465':'Baker J, Patane J, Chandwani C. Perforated Duodenal Ulcer. J Educ Teach Emerg Med. 2016;1(2):V3-4. doi:10.5070/M512032465',
'10.1016/j.annemergmed.2023.01.014':'American College of Emergency Physicians Clinical Policies Subcommittee on Mild Traumatic Brain Injury, Valente JH, Anderson JD, Paolo WF, Sarmiento K, Tomaszewski CA, et al. Clinical Policy: Critical Issues in the Management of Adult Patients Presenting to the Emergency Department With Mild Traumatic Brain Injury. Ann Emerg Med. 2023;81(5):e63-105. doi:10.1016/j.annemergmed.2023.01.014',
'10.1136/gutjnl-2020-321790':"Aithal GP, Palaniyappan N, China L, Härmälä S, Macken L, Ryan JM, et al. Guidelines on the management of ascites in cirrhosis. Gut. 2021;70(1):9-29. doi:10.1136/gutjnl-2020-321790",
'10.1016/j.annemergmed.2026.09.025':'Driver BE, Robinson AE, Kuo J, Prekker ME. Frequency and Causes of Waveform Capnography Failure After Successful Emergency Tracheal Intubation. Ann Emerg Med. 2026. doi:10.1016/j.annemergmed.2026.09.025. Publicación electrónica previa a la impresa.'}
uso={}
for f in glob.glob('**/*',recursive=True):
    if not f.endswith(('.py','.md','.txt')) or f.startswith(('referencias','tools/libro','tools/referencias')): continue
    s=open(f,errors='ignore').read()
    p=f.split('/'); n=(p[1] if p[0] in('borradores','tools','guiones','investigacion') and len(p)>1 else p[0]); n=re.sub(r'\.(py|md|txt)$','',n); n=NOM.get(n,n).replace('_','-').replace('estilo27','')
    for d in set(x.rstrip('.),;:').lower() for x in re.findall(r'10\.\d{4,}/[A-Za-z0-9./()_:;-]+',s)):
        if n not in('REVISION','reel-lote','pdf-reyes','pdf-reyes-datos'): uso.setdefault(d,set()).add(n)
cap={}
for n in TEMA:
    for r in re.search(r'^@refs (.+)$',open(f'tools/libro/{n}.md').read(),re.M)[1].split(): cap.setdefault(r,[]).append(n)
filas=[];vistos=set()
def tipo(a):
    t=' '.join(a.get('article_types',[])); T=a.get('title','').lower()
    for k,v in (('Guideline','Guía'),('Consensus','Consenso'),('Meta-Analysis','Revisión sistemática'),('Systematic','Revisión sistemática'),('Randomized','Ensayo clínico'),('Case Reports','Caso clínico'),('Review','Revisión')):
        if k in t: return 'Guía' if v!='Caso clínico' and ('guideline' in T or 'standards of care' in T) else v
    return 'Guía' if 'guideline' in T or 'standards of care' in T else 'Artículo original'
def add(doi,key=None):
    a=M.get(doi.lower()) if doi else None; c=REFS[key]['cita'] if key else (a['vancouver'] if a else MANO.get((doi or '').lower()))
    i=(a or {}).get('identifiers',{}); er='; '.join(x['citation'] for x in (a or {}).get('notices',[]) if x.get('type')!='x')
    caps=', '.join(f'{n} {TEMA[n]}' for n in cap.get(key,[])); u=', '.join(sorted(uso.get((doi or '').lower(),[])))
    y=str((a.get('publication_date') or {}).get('year') or '') if a else (re.search(r'\b(19|20)\d\d(?=[;.])',c.split('doi:')[0]) or re.search(r'\b(19|20)\d\d\b',c) or [None])[0] if c else None
    est='Completa' if a else ('Por completar' if c and '[' in c else ('Completa, sin PubMed' if c else 'Falta la cita: solo DOI'))
    filas.append(dict(cita=c or '',anio=y,tipo=tipo(a) if a else ('Guía o documento' if c else ''),caps=caps,uso=u,doi=doi or '',pmid=i.get('pmid',''),pmc=i.get('pmc') or i.get('pmcid') or '',est=est,err=er,leida=LEIDA.get(key or '',LEIDA.get((doi or '').lower(),'Sin registrar')),a=a,key=key))
for k in sorted(REFS,key=lambda k:(cap.get(k,['99'])[0],REFS[k]['cita'])): add(REFS[k]['doi'],k); vistos.add(REFS[k]['doi'].lower())
for d in sorted(uso,key=lambda d:(M.get(d) or {}).get('vancouver','zz').lower()):
    if d not in vistos and d not in('10.1016/j.nefro.2023.05.004','10.1016/j.gastre.2016.11.011') and re.search(r'\d$|[a-z0-9]$',d): add(d)
F='Arial'; K='FF111111'; Y='FFFFD60A'; fina=Border(bottom=Side(style='thin',color='FFDDDDDD'))
wb=Workbook()
def hoja(ws,cab,rows,an,tab):
    ws.append(cab); [ws.append(r) for r in rows]
    for c in ws[1]: c.font=Font(name=F,bold=True,color=Y,size=10); c.fill=PatternFill('solid',fgColor=K); c.alignment=Alignment(vertical='center',wrap_text=True)
    for r in ws.iter_rows(min_row=2):
        for c in r: c.font=Font(name=F,size=10); c.alignment=Alignment(vertical='top',wrap_text=True); c.border=fina
    for i,w in enumerate(an,1): ws.column_dimensions[L(i)].width=w
    ws.freeze_panes='C2'; ws.row_dimensions[1].height=32; ws.auto_filter.ref=f'A1:{L(len(cab))}{ws.max_row}'
ws=wb.active; ws.title='Resumen'
w1=wb.create_sheet('Referencias'); cab=['N.º','Cita (Vancouver)','Año','Tipo','Capítulo del libro','Piezas del canal','DOI','PMID','PMCID','Estado de la cita','Correcciones publicadas','Cómo se ha consultado']
hoja(w1,cab,[[i,f['cita'],int(f['anio']) if f['anio'] else None,f['tipo'],f['caps'],f['uso'],f['doi'],f['pmid'],f['pmc'],f['est'],f['err'],f['leida']] for i,f in enumerate(filas,1)],[6,78,7,18,26,30,32,11,14,20,38,34],'Refs')
for r in range(2,w1.max_row+1):
    c=w1.cell(r,7)
    if c.value: c.hyperlink='https://doi.org/'+c.value; c.font=Font(name=F,size=10,color='FF0563C1',underline='single')
    e=w1.cell(r,10)
    if e.value not in('Completa','Completa, sin PubMed'): e.fill=PatternFill('solid',fgColor='FFFFE8A3')
    if w1.cell(r,11).value: w1.cell(r,11).fill=PatternFill('solid',fgColor='FFFBD5D5')
num={f['key']:i for i,f in enumerate(filas,1) if f['key']}
w2=wb.create_sheet('Por capítulo'); rows=[]
for n in TEMA:
    ks=re.search(r'^@refs (.+)$',open(f'tools/libro/{n}.md').read(),re.M)[1].split(); rows+=[[n,TEMA[n],j,num[k],REFS[k]['cita']] for j,k in enumerate(ks,1)]
hoja(w2,['Cap.','Tema','Orden en el capítulo','N.º en Referencias','Cita (Vancouver)'],rows,[7,30,12,13,100],'Cap')
w3=wb.create_sheet('Datos por cotejar'); rows=[]
for n in TEMA:
    ap='';cu=open(f'tools/libro/{n}.md').read().split('\n=ALG')[0]
    for l in cu.split('\n'):
        if l.startswith('#') : ap=l.strip('# ').replace('†',' (todo el apartado)') 
        if '†' in l: rows.append([n,TEMA[n],ap.replace('  ',' '),re.sub(r'[*]','',l).strip('#|- ').replace('†',' †'),'', ''])
hoja(w3,['Cap.','Tema','Apartado','Dato marcado con † en el libro','Fuente con la que se ha cotejado','Correcto (sí / no / corregir)'],rows,[7,28,30,86,36,20],'Cot')
for r in range(2,w3.max_row+1):
    for c in (5,6): w3.cell(r,c).fill=PatternFill('solid',fgColor='FFFFF6CC')
N=len(filas)+1; C=len(rows)+1
S=[('Referencias del canal Urgencias en 60 y del libro',None),('Referencias en total',f"=COUNTA(Referencias!B2:B{N})"),('  usadas en el libro',f'=COUNTIF(Referencias!E2:E{N},"?*")'),('  con la cita comprobada en PubMed',f'=COUNTIF(Referencias!J2:J{N},"Completa")'),('  con la cita por completar',f'=COUNTIF(Referencias!J2:J{N},"Por completar")+COUNTIF(Referencias!J2:J{N},"Falta*")'),('  con correcciones publicadas',f'=COUNTIF(Referencias!K2:K{N},"?*")'),('Datos del libro por cotejar (†)',f"=COUNTA('Datos por cotejar'!D2:D{C})"),('  ya cotejados',f"=COUNTA('Datos por cotejar'!F2:F{C})")]
for i,(a,b) in enumerate(S,1): ws.cell(i,1,a).font=Font(name=F,size=16 if i==1 else 11,bold=i==1 or not a.startswith(' ')); ws.cell(i,2,b).font=Font(name=F,size=11,bold=True)
txt=['','Cómo usarlo','Referencias: una fila por fuente, en estilo Vancouver. Filtra por capítulo o por pieza.','Por capítulo: el orden con el que sale cada cita en la bibliografía del libro.','Datos por cotejar: rellena las dos columnas amarillas. Ejemplo: «Ficha técnica AEMPS, 28/12/2026» y «sí».','Fondo rosa: la revista publicó una corrección. Hay que leerla antes de imprimir.','«Sin registrar»: no consta si se leyó entera. Trátala como no leída.','El archivo referencias.ris se importa en Zotero, Mendeley o EndNote.','Se regenera con tools/referencias.py: pasa antes al repositorio lo que anotes aquí.','Fuente de los metadatos: PubMed, consulta del 28/12/2026.']
for i,t in enumerate(txt,len(S)+1): c=ws.cell(i,1,t); c.font=Font(name=F,size=11,bold=t=='Cómo usarlo'); c.alignment=Alignment(wrap_text=True,vertical='top')
ws.column_dimensions['A'].width=84; ws.column_dimensions['B'].width=12; ws.sheet_view.showGridLines=False
wb.save('referencias/referencias.xlsx')
o=[]
for f in filas:
    a=f['a']
    if a:
        o.append('TY  - JOUR'); o+=['AU  - '+(x['last_name']+', '+x.get('fore_name',x.get('initials','')) if x.get('last_name') else x.get('collective_name','')) for x in a.get('authors',[])]
        ci=a.get('citation') or {}; pg=(ci.get('pages') or '').split('-')
        o+=['TI  - '+a['title'].strip('[]'),'JO  - '+a['journal'].get('iso_abbreviation',''),'T2  - '+a['journal'].get('title',''),'PY  - '+str((a.get('publication_date') or {}).get('year',''))]+[t+'  - '+v for t,v in (('VL',ci.get('volume')),('IS',ci.get('issue')),('SP',pg[0]),('EP',pg[1] if len(pg)>1 else ''),('AN',f['pmid']),('DO',f['doi'])) if v]
    elif f['cita']:
        o+=['TY  - RPRT','TI  - '+f['cita']]+(['PY  - '+f['anio']] if f['anio'] else [])+(['DO  - '+f['doi']] if f['doi'] else [])
    else: continue
    o+=[('KW  - libro: '+f['caps']) if f['caps'] else 'KW  - canal','ER  - ','']
open('referencias/referencias.ris','w').write('\n'.join(o)); print(len(filas),sum(f['est']=='Completa' for f in filas),[ (f['est'],f['doi'] or f['cita'][:40]) for f in filas if f['est'] not in('Completa','Completa, sin PubMed')],len(rows),sum(bool(f['err']) for f in filas))
