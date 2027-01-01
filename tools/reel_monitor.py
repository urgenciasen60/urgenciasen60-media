"""Reel «El monitor» (plantilla aprobada por Eduardo el 28/12/2026). Basado en borradores/monitor-prototipo/mon.py.
python3 tools/reel_monitor.py <caso> <salida.mp4>     casos: pancreatitis, hda, epistaxis, mir12, paper01, tep, toracocentesis
Cambios frente al prototipo: contenido desde y=340, constantes por caso, alarma sonora suave, TA no invasiva opcional.
1/1/2027: «clip» (imagen real o escena del propio canal a la izquierda y constantes a la derecha), «reloj» (tiempo en Urgencias en la fila grande),
«cab» (color de la cabecera) y «calma» (sin alarma sonora ni parpadeo).
Siempre «SIMULACIÓN» y sin dosis. Necesita cairocffi, numpy, ffmpeg y las fuentes Anton (tools/fonts, convertida a ttf) e Inter."""
import cairocffi as c, numpy as np, subprocess, wave, math, sys, os, tempfile
W,H,F,D=1080,1920,30,15
Y=(1,.839,.039);R=(.92,.12,.14);G=(.2,.95,.45);C=(.25,.8,1);WH=(1,1,1);K=(.07,.07,.07)
T1,T2,T3=2.4,9.5,12.4   # gancho | decisión | solución | cierre
def lin(a,b,d):   # a -> b durante la decisión, -> d tras la respuesta
    return lambda t: a+(b-a)*min(max(t,0),T2)/T2 if t<T2 else b+(d-b)*min((t-T2)/3.8,1)
CASOS={
 "pancreatitis":dict(hr=lin(102,112,104),sp=lin(95,89.6,94),fr=lin(22,28,23),ta=None,
  alarma="SpO2 BAJANDO",luego="SpO2 SUBIENDO",
  gancho=("PANCREATITIS","¿SUERO A CHORRO?"),A="SUERO A CHORRO",B="RITMO MODERADO",
  sol="B · RITMO MODERADO",porque="Más suero encharca y no mejora nada",cta=("GUÁRDALO PARA TU","PRÓXIMA GUARDIA"),fin="Ficha 18 completa, en el perfil"),
 "hda":dict(hr=lin(118,134,116),sp=lambda t:97,fr=None,ta=(lin(92,76,98),lin(54,42,60)),
  alarma="TA BAJA",luego="TA SUBIENDO",
  gancho=("VOMITA SANGRE, EN SHOCK","HB NORMAL. ¿ESPERAS?"),A="REPITO LA HEMOGLOBINA",B="REANIMO SIN ESPERAR",
  sol="B · NO ESPERES",porque="Una Hb normal no descarta una pérdida grave",cta=("GUÁRDALO PARA TU","PRÓXIMA GUARDIA"),fin="Ficha 19 completa, en el perfil"),
 # Técnica 02: la escena sale del reel aprobado el 6/12 (git show 77ce94a:tecnica-epistaxis/…-reel.mp4), sin sus rótulos
 "epistaxis":dict(hr=lin(98,104,92),sp=lambda t:98,fr=None,ta=None,clip="epistaxis",
  der=(("SpO2",lambda t:"98",C),("TA",lambda t:f"{round(lin(142,146,134)(t))}/{round(lin(84,86,80)(t))}",WH)),
  alarma="SANGRADO NASAL",luego="POSTURA CORRECTA",
  gancho=("SANGRA LA NARIZ","¿CABEZA HACIA ATRÁS?"),A="CABEZA HACIA ATRÁS",B="INCLINADO HACIA DELANTE",
  sol="B · HACIA DELANTE",porque="Que no trague sangre. Y pinza en la parte blanda",cta=("GUÁRDALO PARA TU","PRÓXIMA GUARDIA"),fin="Técnica 02 completa, en el perfil"),
 # Técnica 03: rayos X del propio vídeo en la pregunta y corte con la aguja en la solución (escenas en borradores/tecnica-toracocentesis/)
 "toracocentesis":dict(hr=lin(96,100,94),sp=lin(93,92,93),fr=None,ta=None,clip="toracocentesis",
  der=(("SpO2",lambda t:f"{round(lin(93,92,93)(t))}",C),("TA",lambda t:"128/78",WH)),
  alarma="DERRAME PLEURAL",luego="PUNTO MARCADO CON ECO",
  gancho=("DERRAME PLEURAL","¿DÓNDE PINCHAS?"),A="DEBAJO DE LA COSTILLA",B="ENCIMA DE LA COSTILLA DE ABAJO",
  sol="B · ENCIMA DE LA COSTILLA",porque="El paquete vasculonervioso va por debajo",cta=("GUÁRDALO PARA TU","PRÓXIMA GUARDIA"),fin="Técnica 03 completa, en el perfil"),
 # MIR 12: tensiones del caso 23; tras la respuesta, hacia el objetivo de la solución (PAS < 120, FC <= 60)
 "mir12":dict(hr=lin(96,102,60),sp=lambda t:97,fr=None,ta=None,clip="mir12",nota="TC real de otro paciente · Eremia 2025, CC BY",
  der=(("TA BRAZO DERECHO",lambda t:f"{round(lin(168,168,116)(t))}/{round(lin(96,96,68)(t))}",WH),
       ("TA BRAZO IZQUIERDO",lambda t:f"{round(lin(132,132,98)(t))}/{round(lin(80,80,60)(t))}",WH)),
  alarma="TA DISTINTA",luego="BAJANDO TA Y FC",
  gancho=("TA DISTINTA EN CADA BRAZO","¿CÓDIGO INFARTO?"),A="CÓDIGO INFARTO",B="BETABLOQUEANTE Y CIRUGÍA",
  sol="B · QUIRÓFANO",porque="Disección tipo A: control de la tensión y cirugía urgente",cta=("GUÁRDALO PARA TU","PRÓXIMA GUARDIA"),fin="Este caso y la pierna fría, en el carrusel"),
 # Paper 01: el reloj termina en 5:09 (309 min, mediana de las dos ramas)
 "paper01":dict(hr=lin(82,84,80),sp=lambda t:98,fr=None,ta=None,reloj=lin(40,309,309),calma=True,cab=(.588,.165,.961),
  alarma="DOLOR TORÁCICO",luego="MISMA ESPERA CON LAS DOS",
  gancho=("TROPONINA A LA HORA","¿SALE ANTES?"),A="SÍ, SALE ANTES",B="NO, ESPERA LO MISMO",
  sol="B · ESPERA LO MISMO",porque="No inferior en seguridad, pero no más rápida",cta=("GUÁRDALO PARA TU","PRÓXIMA GUARDIA"),fin="Paper 01 completo, en el perfil"),
 # Guía 03: la TA se mantiene normal (ta_ok: nunca en rojo); el aviso está en la cabecera
 "tep":dict(hr=lin(112,124,112),sp=lin(93,90,94),fr=None,ta=(lambda t:108,lambda t:70),ta_ok=True,
  alarma="LACTATO ALTO, NO ORINA",luego="TEP CATEGORÍA D2",
  gancho=("TEP CON TENSIÓN NORMAL","¿ESTÁ ESTABLE?"),A="SÍ, ESTÁ ESTABLE",B="NO, ESTÁ EN SHOCK",
  sol="B · SHOCK NORMOTENSIVO",porque="La tensión aguanta, los órganos no",cta=("GUÁRDALO PARA TU","PRÓXIMA GUARDIA"),fin="Guía 03 completa, en el perfil"),
}
RAIZ=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
q_=CASOS[sys.argv[1]]; out=os.path.abspath(sys.argv[2]); tmp=tempfile.mkdtemp()
hr,sp=q_["hr"],q_["sp"]; frv=q_["fr"] or (lambda t:26)
N=int((D+4)*400);tt=np.arange(N)/400-3;ph=np.cumsum([hr(max(x,0))/60/400 for x in tt])
def g(x,m,s,a):return a*np.exp(-((x-m)**2)/(2*s*s))
p=ph%1
ecg=g(p,.14,.028,.16)+g(p,.268,.009,-.12)+g(p,.295,.011,1.15)+g(p,.325,.011,-.28)+g(p,.56,.055,.3)
q=(p-.42)%1
ple=np.where(q<.18,np.sin(q/.18*np.pi/2),np.exp(-(q-.18)*3.2))+g(q,.42,.05,.13)
if q_["ta"]: ple=ple*.55   # pulso débil
res=.5-.5*np.cos(2*np.pi*np.cumsum([frv(max(x,0))/60/400 for x in tt]))
beats=[tt[i] for i in range(1,N) if p[i-1]<.295<=p[i]]
s=c.ImageSurface(c.FORMAT_RGB24,W,H);x=c.Context(s)
def f(n,b=False):x.select_font_face(n,c.FONT_SLANT_NORMAL,c.FONT_WEIGHT_BOLD if b else c.FONT_WEIGHT_NORMAL)
def T(t,px,py,sz,col,font='Anton',al='l',a=1,b=False,mx=None):
  f(font,b);x.set_font_size(sz);w=x.text_extents(t)[4]
  if mx and w>mx: sz*=mx/w;x.set_font_size(sz);w=mx
  x.move_to(px-(w if al=='r' else w/2 if al=='c' else 0),py);x.set_source_rgba(*col,a);x.show_text(t);return w
def rr(a,b,w,h,r):
  x.new_sub_path();x.arc(a+w-r,b+r,r,-1.57,0);x.arc(a+w-r,b+h-r,r,0,1.57);x.arc(a+r,b+h-r,r,1.57,3.14);x.arc(a+r,b+r,r,3.14,4.71);x.close_path()
def trace(sig,t,y,h,col,x0=40,x1=690,span=3.6):
  w=x1-x0;pos=(t%span)/span
  x.set_line_width(5);x.set_source_rgb(*col);x.set_line_join(c.LINE_JOIN_ROUND);on=False
  for i in range(w):
    u=i/w;d=(pos-u)*span
    if d<0:d+=span
    if d>span*.95:on=False;continue
    k=int((t-d+3)*400)
    if k<0:on=False;continue
    k2=max(1,int(span*400/w)+1);seg=sig[max(0,k-k2):k+1];v=y-seg[np.argmax(np.abs(seg))]*h
    (x.line_to if on else x.move_to)(x0+i,v);on=True
  x.stroke()
def surf(args,w,h,n=None):   # fotogramas BGRA de ffmpeg -> superficies cairo
  b=subprocess.run(['ffmpeg','-v','error',*args,'-pix_fmt','bgra','-f','rawvideo','-'],capture_output=True,check=True).stdout
  L=w*h*4;return [c.ImageSurface.create_for_data(bytearray(b[i:i+L]),c.FORMAT_RGB24,w,h,w*4) for i in range(0,len(b),L)]
CW,CH=700,530;clip=None
if q_.get("clip")=="mir12":
  im=surf(['-i',f'{RAIZ}/borradores/mir-ep12/assets/tc_diseccion.jpg','-vf',f'scale=-2:{CH}:flags=lanczos,crop={CW}:{CH}'],CW,CH);clip=lambda t:im[0]
elif q_.get("clip")=="epistaxis":
  src=os.environ.get('CLIP_EPISTAXIS',f'{RAIZ}/tecnica-epistaxis/escena-postura.mp4')
  i1=surf(['-i',src,'-t','0.5','-vf',f'fps={F},crop=742:562:262:438,scale={CW}:{CH}:flags=lanczos'],CW,CH)
  i2=surf(['-ss','3.5','-i',src,'-t','1.4','-vf',f'fps={F},crop=686:520:0:480,scale={CW}:{CH}:flags=lanczos'],CW,CH)
  clip=lambda t:i1[min(len(i1)-1,int(t*F))] if t<T2 else i2[min(len(i2)-1,int((t-T2)*F*.5))]
elif q_.get("clip")=="toracocentesis":
  d_=f'{RAIZ}/borradores/tecnica-toracocentesis'
  i1=surf(['-i',f'{d_}/escena-rayos.jpg','-vf',f'crop=440:333:100:250,scale={CW}:{CH}:flags=lanczos'],CW,CH)
  i2=surf(['-i',f'{d_}/escena-corte.mp4','-vf',f'fps={F},crop=440:333:80:375,scale={CW}:{CH}:flags=lanczos'],CW,CH)
  clip=lambda t:i1[0] if t<T2 else i2[min(len(i2)-1,int((t-T2)*F))]
def ease(a):a=max(0,min(1,a));return 1-(1-a)**3
v_=f'{tmp}/v.mp4'
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',v_],stdin=subprocess.PIPE)
O=-60   # desplazamiento de la zona de texto respecto al prototipo
for n in range(F*D):
  t=n/F;al=t<T2;bl=(t*2.2)%1<.5 and not q_.get('calma')
  x.set_source_rgb(.02,.025,.03);x.paint()
  x.set_source_rgba(1,1,1,.035);x.set_line_width(1)
  for gx in range(0,W,60):x.move_to(gx,414);x.line_to(gx,1120)
  for gy in range(420,1121,60):x.move_to(0,gy);x.line_to(W,gy)
  x.stroke()
  x.set_source_rgb(*(q_.get('cab') or ((R if bl else (.35,.03,.04)) if al else (.05,.35,.17))));x.rectangle(0,340,W,74);x.fill()
  T(q_["alarma"] if al else q_["luego"],40,394,44,WH,'Inter',b=True)
  T('SIMULACIÓN',1040,392,30,WH,'Inter','r',.85,True)
  ac=(R if bl else WH) if al else C
  if clip:
    trace(ecg,t,540,92,G);T('FC',720,462,30,G,'Inter',b=True);T(str(round(hr(t))),1040,555,120,G,al='r')
  else:
    trace(ecg,t,590,115,G);T('FC',720,470,32,G,'Inter',b=True);T(str(round(hr(t))),1040,600,140,G,al='r')
  if clip:
    seps=(1120,);x.save();rr(40,578,CW,CH,14);x.clip();x.set_source_surface(clip(t),40,578);x.paint();x.restore()
    if q_.get("nota"):
      x.set_source_rgba(0,0,0,.7);x.rectangle(40,578+CH-38,CW,38);x.fill();T(q_["nota"],56,578+CH-12,24,WH,'Inter')
    for i,(k,val,col) in enumerate(q_["der"]):
      yy=640+i*265;T(k,764,yy,30,col,'Inter',b=True,mx=276);T(val(t),764,yy+125,118,(R if bl else col) if al and len(q_["der"])==2 and k.startswith('TA B') else col,mx=276)
  elif q_.get("reloj"):
    seps=(645,840,1120);V=(.76,.55,1)
    trace(ple,t,800,100,C);T('SpO2',720,690,32,C,'Inter',b=True);T(str(round(sp(t))),1040,810,125,C,al='r')
    T('TIEMPO EN',40,900,36,V,'Inter',b=True);T('URGENCIAS',40,944,36,V,'Inter',b=True);T('h:min',40,1070,32,(.6,.63,.66),'Inter',b=True)
    m_=round(q_["reloj"](t));T(f'{m_//60}:{m_%60:02d}',1040,1075,220,V,al='r')
  elif q_["ta"]:
    seps=(645,840,1120)
    trace(ple,t,800,100,C);T('SpO2',720,690,32,C,'Inter',b=True);T(str(round(sp(t))),1040,810,125,C,al='r')
    a,b=(round(z(t)) for z in q_["ta"]);col=(R if bl else WH) if al and not q_.get("ta_ok") else WH
    T('TA',40,900,40,WH,'Inter',b=True);T('mmHg',40,1070,32,(.6,.63,.66),'Inter',b=True)
    T(f'{a}/{b}',1040,1075,220,col,al='r')
  else:
    seps=(645,905,1120)
    trace(ple,t,835,110,C);T('SpO2',720,695,32,C,'Inter',b=True);T(str(round(sp(t))),1040,875,205,ac,al='r')
    trace(res,t,1060,85,Y);T('FR',720,960,32,Y,'Inter',b=True);T(str(round(frv(t))),1040,1070,135,Y,al='r')
  x.set_source_rgba(1,1,1,.12);x.set_line_width(2)
  for gy in seps:x.move_to(40,gy);x.line_to(1040,gy);x.stroke()
  if t<T1:
    T(q_["gancho"][0],540,1360+O,112,Y,al='c',mx=980);T(q_["gancho"][1],540,1490+O,112,WH,al='c',mx=980)
  elif t<T2:
    a=ease((t-T1)/.35);T('DECIDE',250,1290+O,64,Y,a=a)
    left=max(0,(T2-.2-t)/6.9);cx,cy,r=140,1272+O,58
    x.new_path();x.set_line_width(13);x.set_source_rgba(1,1,1,.2*a);x.arc(cx,cy,r,0,6.2832);x.stroke()
    x.set_source_rgba(*Y,a);x.arc(cx,cy,r,-1.5708,-1.5708+6.2832*left);x.stroke();x.rectangle(cx-12,cy-r-26,24,16);x.fill()
    T(str(math.ceil(left*6.9)),cx,cy+22,60,WH,al='c',a=a)
    for i,(k,txt) in enumerate((('A',q_["A"]),('B',q_["B"]))):
      b=ease((t-T1-.3-i*.25)/.35);yy=1350+O+i*122;x.set_source_rgba(1,1,1,.1*b);rr(40+60*(1-b),yy,1000,108,16);x.fill()
      T(k,76+60*(1-b),yy+82,72,Y,a=b);T(txt,160+60*(1-b),yy+80,66,WH,a=b,mx=850)
  elif t<T3:
    a=ease((t-T2)/.35);x.set_source_rgba(*Y,a);rr(40,1250+O,1000,300,20);x.fill()
    T(q_["sol"],540,1390+O,110,K,al='c',a=a,mx=920);T(q_["porque"],540,1480+O,44,K,'Inter','c',a,True,mx=920)
  else:
    a=ease((t-T3)/.35);L=q_["cta"]
    if len(L)==1: T(L[0],540,1370+O,104,Y,al='c',a=a);yy=1455+O
    else: T(L[0],540,1320+O,96,Y,al='c',a=a);T(L[1],540,1430+O,96,Y,al='c',a=a);yy=1512+O
    T(q_["fin"],540,yy,44,WH,'Inter','c',a,True)
  x.set_source_rgb(*Y);rr(330,1625+O,420,62,8);x.fill();T('@urgenciasen60',540,1668+O,38,K,'Inter','c',1,True)
  s.flush();ff.stdin.write(bytes(s.get_data()))
ff.stdin.close();ff.wait()
sr=44100;A=np.zeros(sr*D)
def tono(b,fr,dur,v):
  k=int(b*sr);m=int(dur*sr);u=np.arange(m)/sr
  if k+m<len(A):A[k:k+m]+=v*np.sin(2*np.pi*fr*u)*np.minimum(1,np.minimum(u/.004,(dur-u)/.012))
for b in beats:
  if 0<=b<D-.1:tono(b,880*2**((sp(b)-97)/12*.55),.07,.32)
for i in range(0 if q_.get('calma') else 4):
  for j in range(3):tono(.35+i*2.4+j*.16,620,.1,.12)   # alarma suave, solo hasta la respuesta
w=wave.open(f'{tmp}/a.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(A,-1,1)*32767).astype('<i2').tobytes());w.close()
subprocess.run(['ffmpeg','-v','error','-y','-i',v_,'-i',f'{tmp}/a.wav','-c:v','copy','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',out],check=True)
