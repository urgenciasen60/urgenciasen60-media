"""Reel «¿Por qué…?» 01: potasio e insulina en la cetoacidosis (prueba aprobada el 2/1/2027, encargo en claude/encargo-reels-por-que).
python3 tools/voz/locucion.py tools/voz/porque01.txt voz.wav 0.86 0.07 0.1 && python3 tools/reel_porque01.py voz.wav salida.mp4 [t1,t2,… solo fotogramas]
Sin voz (versión 3, Eduardo 2/1/2027): python3 tools/reel_porque01.py tools/voz/porque01-subtitulos.txt salida.mp4
Monitor -> mecanismo animado -> decisión -> CTA. Valores de K simulados; sin dosis. Fuente: Umpierrez 2024."""
import cairocffi as c, numpy as np, subprocess, sys, os, math, wave, tempfile, random
import soundfile as sf
W,H,F=1080,1920,30
Y=(1,.839,.039);R=(.92,.12,.14);G=(.2,.95,.45);C=(.25,.8,1);WH=(1,1,1);K=(.07,.07,.07);GR=(.62,.65,.69)
voz,out=sys.argv[1],sys.argv[2]
MUDO=voz.endswith('.txt')
M=[(float(a),b) for a,b in (l.rstrip("\n").split("\t") for l in open(voz if MUDO else voz+".tiempos.txt"))]
if MUDO:
  ac=np.cumsum([0]+[a for a,_ in M]);M=[(float(ac[i]),b) for i,(_,b) in enumerate(M)];DV=float(ac[-1]);D=DV
else:A0,sr0=sf.read(voz); DV=len(A0)/sr0; D=DV+1.0
TXT=[b for _,b in M]; TXT=[s.replace("Ficha quince","Ficha 15").replace("dos horas","2 horas") for s in TXT]
t0=[a for a,_ in M]; fin=[*(t0[1:]),DV]
# instantes clave, por número de frase
I=dict(esto=1,por=2,engana=3,celula=4,sale=5,orina=6,vacia=7,peligro=8,bomba=9,apenas=10,arr=11,antes=12,bajo=13,normal=14,rep=15,cifras=16,cta=17)
q=lambda k:t0[I[k]]
s=c.ImageSurface(c.FORMAT_RGB24,W,H);x=c.Context(s)
def cl(a):return max(0,min(1,a))
def ease(a):a=cl(a);return 1-(1-a)**3
def sm(a):a=cl(a);return a*a*(3-2*a)
def f(n,b):x.select_font_face(n,c.FONT_SLANT_NORMAL,c.FONT_WEIGHT_BOLD if b else c.FONT_WEIGHT_NORMAL)
def T(t,px,py,sz,col,font='Anton',al='l',a=1,b=False,mx=None):
  f(font,b);x.set_font_size(sz);w=x.text_extents(t)[4]
  if mx and w>mx:sz*=mx/w;x.set_font_size(sz);w=mx
  x.move_to(px-(w if al=='r' else w/2 if al=='c' else 0),py);x.set_source_rgba(*col,a);x.show_text(t);return w
def rr(a,b,w,h,r):
  x.new_sub_path();x.arc(a+w-r,b+r,r,-1.5708,0);x.arc(a+w-r,b+h-r,r,0,1.5708);x.arc(a+r,b+h-r,r,1.5708,3.1416);x.arc(a+r,b+r,r,3.1416,4.7124);x.close_path()
# ---- ECG: T aplanada, onda U y extrasístoles según baja el potasio
FS=400;PRE=3;NS=int((D+PRE+2)*FS);tt=np.arange(NS)/FS-PRE;ecg=np.zeros(NS);beats=[]
def g(tc,sg,a):
  i0=max(0,int((tc-5*sg+PRE)*FS));i1=min(NS,int((tc+5*sg+PRE)*FS));ecg[i0:i1]+=a*np.exp(-((tt[i0:i1]-tc)**2)/(2*sg*sg))
def grav(t):   # 0 normal, 1 hipopotasemia
  if t<q('por')+1.2:return sm((t-t0[1]-.2)/.9)
  return 1.0 if q('arr')-.6<=t<q('antes') else .0
t=-2.8;k=0
pv=[t0[1]+1.45,t0[1]+1.8]; a_=q('arr'); pv+=[a_+.1,a_+.8,a_+1.1]
while t<D+1:
  m=grav(t);rrv=.6
  n=[p for p in pv if t<p<=t+rrv]
  beats.append((t,False));g(t-.155,.022,.14);g(t-.026,.008,-.11);g(t,.0105,1.1);g(t+.028,.01,-.26)
  g(t+.11,.045,-.13*m);g(t+.235,.04,.3*(1-.82*m));g(t+.365,.035,.2*m)
  if n:
    for p in n:
      beats.append((p,True));g(p,.04,1.25);g(p+.1,.04,-.35);g(p+.24,.065,-.5)
    t=n[-1]+.82
  else:t+=rrv
def trace(t,y,h,col,x0=40,x1=1040,span=4.2,lw=6):
  w=x1-x0;pos=(t%span)/span;x.set_line_width(lw);x.set_source_rgb(*col);x.set_line_join(c.LINE_JOIN_ROUND);on=False
  for i in range(0,w,2):
    d=(pos-i/w)*span
    if d<0:d+=span
    if d>span*.95:on=False;continue
    k=int((t-d+PRE)*FS)
    if k<0:on=False;continue
    sg=ecg[max(0,k-3):k+1];v=y-sg[np.argmax(np.abs(sg))]*h;(x.line_to if on else x.move_to)(x0+i,v);on=True
  x.stroke()
def grid(y0,y1):
  x.set_source_rgba(1,1,1,.045);x.set_line_width(1)
  for gx in range(0,W,60):x.move_to(gx,y0);x.line_to(gx,y1)
  for gy in range(y0,y1+1,60):x.move_to(0,gy);x.line_to(W,gy)
  x.stroke()
def cab(txt,col,der):
  x.set_source_rgb(*col);x.rectangle(0,340,W,74);x.fill();T(txt,40,394,44,WH,'Inter',b=True,mx=700);T(der,1040,392,30,WH,'Inter','r',.9,True)
def kval(t):   # K en sangre mostrado
  if t<q('por')+1.3:return 4.6-1.7*sm((t-t0[1]-.05)/1.3)
  if t<q('bomba')+1:return 4.6
  return 4.6-1.7*sm((t-q('bomba')-.45)/2.0)
nf=lambda v:f"{v:.1f}".replace('.',',')
def monitor(t,t_ini,arr=False):
  kv=kval(t) if not arr else 2.9;bad=kv<3.5
  cab('POTASIO BAJO' if bad else 'CETOACIDOSIS',(R if (t*1.6)%1<.6 else (.55,.07,.09)) if bad else (.12,.3,.5),'SIMULACIÓN')
  grid(420,1140);trace(t,640,165,G);T('ECG',40,478,34,G,'Inter',b=True)
  x.set_source_rgba(1,1,1,.14);x.set_line_width(2);x.move_to(40,800);x.line_to(1040,800);x.stroke()
  T('POTASIO',40,880,44,Y,'Inter',b=True);T('en sangre, mmol/l',40,926,32,GR,'Inter',b=True)
  T(nf(kv),1040,1095,290,R if bad else Y,al='r')
  h=0 if t<t0[1]+.05 else 24*sm((t-t0[1]-.05)/1.3)
  if arr:h=24
  T('TRAS LA INSULINA',40,1030,32,GR,'Inter',b=True);T(f'{int(round(h))} h',40,1112,80,WH)
# ---- esquema
CEL=(70,500,940,360);VY0,VY1=930,1085;ORX=880
rnd=random.Random(7)
P=[]
for i in range(20):
  cx=CEL[0]+80+(i%7)*130+rnd.uniform(-18,18);cy=CEL[1]+95+(i//7)*92+rnd.uniform(-10,10)
  P.append(dict(c=(cx,cy),b=(rnd.uniform(110,790),rnd.uniform(VY0+42,VY1-42)),ph=rnd.uniform(0,6.28),tipo='cel'))
for i in range(5):P.append(dict(c=(150+i*190,CEL[1]+280),b=(150+i*165+rnd.uniform(-15,15),(VY0+VY1)/2+rnd.choice((-22,20))),ph=rnd.uniform(0,6.28),tipo='san'))
sal=[i for i in range(20)];rnd.shuffle(sal);SAL=sal[:13];PIS=SAL[:12]      # 13 salen de la célula; 12 acaban en la orina
VUEL=[20,21,22,23]                                                        # los que mete la insulina
def pos(i,t):
  p=P[i];bx,by=p['b'];cx,cy=p['c']
  wx=7*math.sin(t*1.7+p['ph']);wy=6*math.cos(t*1.3+p['ph']);a=1
  X,Yy=(cx,cy) if p['tipo']=='cel' else (bx,by)
  if i in SAL:
    n=SAL.index(i);u=sm((t-q('sale')-.1-n*.11)/.6);X=cx+(bx-cx)*u;Yy=cy+(by-cy)*u
    if i in PIS:
      n=PIS.index(i);v=(t-q('orina')-.0-n*.14)/.85
      if v>0:
        u=sm(v/.55);X=bx+(ORX-bx)*u;Yy=by+((VY0+VY1)/2-by)*u
        if v>.55:Yy+=(1235-Yy)*sm((v-.55)/.45)
        a=1-cl((v-.9)/.15)
  if i in VUEL:
    n=VUEL.index(i);u=sm((t-q('bomba')-.5-n*.28)/.6);X=bx+(540-bx)*sm(u*1.6)+(cx-540)*sm((u-.5)*2);Yy=by+(cy-by)*u
  return X+wx,Yy+wy,a
def ion(X,Yy,a,r=33):
  if a<=.01:return
  x.set_source_rgba(*Y,a);x.arc(X,Yy,r,0,6.2832);x.fill();T('K+',X,Yy+12,32,K,'Inter','c',a,True)
def esquema(t):
  cab('CETOACIDOSIS, POR DENTRO',(.12,.3,.5),'ESQUEMA')
  a=ease((t-q('engana'))/.5)
  ins=sm((t-q('bomba')-.1)/.35)
  # célula
  x.set_source_rgba(.16,.27,.42,a);rr(*CEL,120);x.fill_preserve();x.set_source_rgba(.45,.68,.95,a);x.set_line_width(9);x.stroke()
  T('CÉLULA',CEL[0]+70,CEL[1]-14,40,(.6,.8,1),'Inter',b=True,a=a)
  # vaso
  x.set_source_rgba(.42,.06,.09,a);x.rectangle(0,VY0,W,VY1-VY0);x.fill()
  x.set_source_rgba(.85,.2,.22,a);x.rectangle(0,VY0-9,W,9);x.rectangle(0,VY1,ORX-55,9);x.rectangle(ORX+55,VY1,W,9);x.fill()
  T('SANGRE',40,VY1+58,40,(1,.55,.55),'Inter',b=True,a=a)
  # riñón -> orina
  x.set_source_rgba(.36,.3,.05,a);x.rectangle(ORX-50,VY1,100,150);x.fill();x.set_source_rgba(.85,.72,.2,a);x.rectangle(ORX-59,VY1,9,150);x.rectangle(ORX+50,VY1,9,150);x.fill()
  T('ORINA',ORX-85,VY1+58,40,(.95,.82,.3),'Inter','r',b=True,a=a)
  # bomba
  col=(.2,.95,.45) if ins>.5 else (.4,.44,.5)
  x.set_source_rgba(*col,a);rr(540-62,CEL[1]+CEL[3]-34,124,84,20);x.fill();T('BOMBA',540,CEL[1]+CEL[3]+18,30,K,'Inter','c',a,True)
  if ins>0:
    X=1180+(700-1180)*ease((t-q('bomba'))/.35);yy=CEL[1]+CEL[3]+6
    x.set_source_rgba(1,1,1,1);rr(X,yy-31,230,62,31);x.fill();T('INSULINA',X+115,yy+12,34,(.05,.35,.17),'Inter','c',1,True)
  for i in range(len(P)):
    X,Yy,al=pos(i,t);ion(X,Yy,al*ease((t-q('celula')+.9-(i%5)*.06)/.4) if P[i]['tipo']=='cel' else al*a)
  # marcadores: lo que ves y lo que hay
  kv=kval(t);bad=kv<3.5
  f1=cl((t-q('vacia')+.1)/.4)
  if f1>0:
    u=ease(f1);tot=1-.52*sm((t-q('vacia')+.1)/1.1);yb=1262
    x.set_source_rgba(.02,.025,.03,.96*u);x.rectangle(0,1172,W,178);x.fill()
    for j,(lab,val,col,frac) in enumerate((('EN TODO EL CUERPO','',Y,tot),('EN LA ANALÍTICA',nf(kv),R if bad else G,kv/5.6))):
      bx=40+j*510
      T(lab,bx,1218,34,WH,'Inter',b=True,a=u,mx=480 if j==0 else 340);T(val,bx+490,1222,52 if j else 40,col,'Anton','r',u)
      x.set_source_rgba(1,1,1,.14*u);rr(bx,1246,490,56,14);x.fill();x.set_source_rgba(*(Y if j==0 else col),u);rr(bx,1246,max(28,490*frac),56,14);x.fill()
def decide(t):
  cab('ANTES DE LA INSULINA',(.05,.35,.17),'MIRA EL POTASIO')
  for i,(k,h,a1,a2,col) in enumerate((('bajo','K BAJO','LA INSULINA ESPERA','Primero repones',R),('normal','K NORMAL','INSULINA Y REPONES','Si orina y sin fallo renal. K alto: insulina sola',Y),('rep','SIEMPRE','REPITE A LAS 2 H','Con la insulina puesta, baja',C))):
    a=ease((t-q(k)+.1)/.22);yy=470+i*272+40*(1-a)
    x.set_source_rgba(1,1,1,.08*a);rr(40,yy,1000,240,24);x.fill();x.set_source_rgba(*col,a);rr(40,yy,20,240,10);x.fill()
    T(h,100,yy+66,48,col,'Inter',b=True,a=a);T(a1,100,yy+160,92,WH,a=a,mx=900);T(a2,100,yy+213,38,GR,'Inter',b=True,a=a,mx=900)
  a=1-ease((t-q('bajo')+.1)/.3)
  if a>0:T('K+',540,930,420,Y,al='c',a=a*ease((t-q('antes'))/.4))
def cierre(t):
  cab('CETOACIDOSIS DIABÉTICA',(.12,.3,.5),'FICHA 15')
  e=t-q('cifras')
  im=FI;a=ease(e/.5);sc=.60;w,h=im.get_width()*sc,1235*sc
  x.save();x.translate(540,470+h/2+60*(1-a));x.rotate(-.035*a);rr(-w/2,-h/2,w,h,18);x.clip();x.scale(sc,sc);x.set_source_surface(im,-im.get_width()/2,-1235/2);x.paint_with_alpha(a);x.restore()
  if t>=q('cta')-.05:
    a=ease((t-q('cta'))/.3);T('ENVÍASELO A QUIEN VAYA A PONER',540,1400,84,WH,al='c',a=a,mx=1000);T('LA INSULINA SIN VER EL POTASIO',540,1510,84,Y,al='c',a=a,mx=1000)
b=subprocess.run(['ffmpeg','-v','error','-i',os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'cetoacidosis/urgenciasen60-cetoacidosis-7.jpg'),'-pix_fmt','bgra','-f','rawvideo','-'],capture_output=True,check=True).stdout
FI=c.ImageSurface.create_for_data(bytearray(b),c.FORMAT_RGB24,1080,1350,4320)
# ---- subtítulos: palabra activa en amarillo
import re
def trozos(i):
  ws=TXT[i].split();L=[[]];
  for w in ws:
    if L[-1] and (len(' '.join(L[-1]+[w]))>17 or L[-1][-1][-1] in '.,?'):L.append([])
    L[-1].append(w)
  P2=[[l] for l in L if l];return P2
SUB=[]
for i in range(len(TXT)):
  ws=TXT[i].split();pe=[len(w)+1.5+(3 if w[-1] in '.,' else 0) for w in ws];tot=sum(pe);d=fin[i]-t0[i]-.07;tw=[];a=t0[i]
  for p_ in pe:tw.append(a);a+=p_/tot*d
  n=0
  for par in trozos(i):
    m=sum(len(l) for l in par);SUB.append((tw[n],par,tw[n:n+m]));n+=m
def subt(t):
  cur=[z for z in SUB if z[0]<=t]
  if not cur:cur=SUB[:1]
  a0,par,tw=cur[-1];n=0;base=1455
  big=t>=q('cta')
  for j,l in enumerate(par):
    f('Inter',True);sz=88;x.set_font_size(sz);w=x.text_extents(' '.join(l))[4]
    if w>1000:sz*=1000/w;x.set_font_size(sz);w=1000
    X=540-w/2;sp=x.text_extents(' ')[4]
    for wd in l:
      on=tw[n]<=t and (n+1==len(tw) or t<tw[n+1]);T(wd,X,base+j*78,sz,Y if on else WH,'Inter',b=True);X+=x.text_extents(wd)[4]+sp;n+=1
CLAVE=dict(era='normal.',esto='esto.',engana='engaña.',celula='célula.',sale='sale.',orina='orina.',vacia='normal.',bomba='célula.',apenas='apenas',arr='arritmia.',cifras='15')
I2={v:k for k,v in I.items()};I2[0]='era'
def subq(t):
  i=max(j for j in range(len(t0)) if t0[j]<=t+1e-6);k=I2[i]
  if k not in CLAVE:return
  ws=TXT[i].split();L=[ws]
  if len(TXT[i])>24:
    j=min(range(1,len(ws)),key=lambda j:abs(len(' '.join(ws[:j]))-len(' '.join(ws[j:]))));L=[ws[:j],ws[j:]]
  a=ease((t-t0[i])/.12) if i else 1
  f('Inter',True);sz=74;x.set_font_size(sz);m=max(x.text_extents(' '.join(l))[4] for l in L);sz*=min(1,1000/m);x.set_font_size(sz);sp=x.text_extents(' ')[4] or sz*.28
  for j,l in enumerate(L):
    w=x.text_extents(' '.join(l))[4];X=540-w/2
    for wd in l:T(wd,X,(1415 if len(L)==2 else 1460)+j*92,sz,Y if wd==CLAVE[k] else WH,'Inter',a=a,b=True);X+=x.text_extents(wd)[4]+sp
def frame(t):
  x.set_source_rgb(.02,.025,.03);x.paint()
  if t<q('engana')-.05:monitor(t,0)
  elif q('arr')-.05<=t<q('antes')-.05:monitor(t,0,True)
  elif t<q('antes')-.05:esquema(t)
  elif t<q('cifras')-.05:decide(t)
  else:cierre(t)
  if q('por')-.05<=t<q('engana')-.05:
    a=ease((t-q('por'))/.25);x.set_source_rgba(.02,.025,.03,.6*a);x.rectangle(0,416,W,740);x.fill();T('¿POR QUÉ?',540,860,250,Y,al='c',a=a,mx=980)
  if q('peligro')-.05<=t<q('bomba')-.05:
    a=ease((t-q('peligro'))/.25);x.set_source_rgba(.02,.025,.03,.72*a);x.rectangle(0,416,W,934);x.fill();T('EL PELIGRO',540,760,170,WH,al='c',a=a,mx=960);T('VIENE AHORA',540,940,170,R,al='c',a=a,mx=960)
  if t<q('cta')-.05:(subq if MUDO else subt)(t)
  x.set_source_rgb(*Y);rr(330,1565,420,62,8);x.fill();T('@urgenciasen60',540,1608,38,K,'Inter','c',1,True);s.flush()
if len(sys.argv)>3:
  for v in sys.argv[3].split(','):frame(float(v));s.write_to_png(f"{out}-{float(v):05.1f}.png")
  sys.exit()
tmp=tempfile.mkdtemp();v_=f'{tmp}/v.mp4'
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',v_],stdin=subprocess.PIPE)
for n in range(int(F*D)):frame(n/F);ff.stdin.write(bytes(s.get_data()))
ff.stdin.close();ff.wait()
if MUDO:   # pista de silencio: la música la pone Eduardo en la app
  subprocess.run(['ffmpeg','-v','error','-y','-i',v_,'-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-c:v','copy','-c:a','aac','-shortest','-movflags','+faststart',out],check=True);sys.exit()
# ---- audio: voz, pitido solo con el monitor en pantalla y música del canal muy baja
sr=44100;N=int(D*sr);A=np.zeros(N);vz=np.interp(np.arange(int(DV*sr))/sr,np.arange(len(A0))/sr0,A0);A[:len(vz)]+=vz[:N]/np.abs(vz).max()*.85
def tono(b,fr,dur,v):
  k=int(b*sr);m=int(dur*sr);u=np.arange(m)/sr
  if k>=0 and k+m<N:A[k:k+m]+=v*np.sin(2*np.pi*fr*u)*np.minimum(1,np.minimum(u/.004,(dur-u)/.012))
for b_,ex in beats:
  if 0<=b_<q('engana')-.3 or q('arr')-.05<=b_<q('antes')-.1:tono(b_,620 if ex else 880,.07,.13)
for b_ in (t0[1]+2.3,q('arr')+.2):
  for j in range(3):tono(b_+j*.16,520,.1,.09)
mus=f'{tmp}/m.wav';subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'musica.py'),mus,str(D)],check=True,stdout=subprocess.DEVNULL)
m,ms=sf.read(mus);m=m.mean(axis=1) if m.ndim>1 else m;m=m[:N];A[:len(m)]+=m/np.abs(m).max()*.075
sf.write(f'{tmp}/a.wav',np.clip(A,-1,1),sr)
subprocess.run(['ffmpeg','-v','error','-y','-i',v_,'-i',f'{tmp}/a.wav','-c:v','copy','-c:a','aac','-b:a','160k','-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-shortest','-movflags','+faststart',out],check=True)
