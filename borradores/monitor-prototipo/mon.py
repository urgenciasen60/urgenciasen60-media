import cairocffi as c, numpy as np, subprocess, wave, math
W,H,F,D=1080,1920,30,15
Y=(1,.839,.039);R=(.92,.12,.14);G=(.2,.95,.45);C=(.25,.8,1);WH=(1,1,1);GR=(.55,.58,.6)
def hr(t):return 112+min(t,9)*1.4
def sp(t):return 86-min(t,8.5)*.85 if t<9.5 else 78.8+min(t-9.5,3.5)*3.1
# fase cardiaca
N=int((D+4)*400);tt=np.arange(N)/400-3;ph=np.cumsum([hr(max(x,0))/60/400 for x in tt])
def g(x,m,s,a):return a*np.exp(-((x-m)**2)/(2*s*s))
p=ph%1
ecg=g(p,.14,.028,.16)+g(p,.268,.009,-.12)+g(p,.295,.011,1.15)+g(p,.325,.011,-.28)+g(p,.56,.055,.3)
q=(p-.42)%1
ple=np.where(q<.18,np.sin(q/.18*np.pi/2),np.exp(-(q-.18)*3.2))+g(q,.42,.05,.13)
res=.5-.5*np.cos(2*np.pi*np.cumsum(np.full(N,33/60/400)))
beats=[tt[i] for i in range(1,N) if p[i-1]<.295<=p[i]]
s=c.ImageSurface(c.FORMAT_RGB24,W,H);x=c.Context(s)
def f(n,b=False):x.select_font_face(n,c.FONT_SLANT_NORMAL,c.FONT_WEIGHT_BOLD if b else c.FONT_WEIGHT_NORMAL)
def T(t,px,py,sz,col,font='Anton',al='l',a=1,b=False):
  f(font,b);x.set_font_size(sz);e=x.text_extents(t);w=e[4]
  x.move_to(px-(w if al=='r' else w/2 if al=='c' else 0),py);x.set_source_rgba(*col,a);x.show_text(t);return w
def rr(a,b,w,h,r):
  x.new_sub_path();x.arc(a+w-r,b+r,r,-1.57,0);x.arc(a+w-r,b+h-r,r,0,1.57);x.arc(a+r,b+h-r,r,1.57,3.14);x.arc(a+r,b+r,r,3.14,4.71);x.close_path()
def trace(sig,t,y,h,col,x0=40,x1=690,span=3.6):
  # barrido de monitor con hueco
  w=x1-x0;pos=(t%span)/span
  x.set_line_width(5);x.set_source_rgb(*col);x.set_line_join(c.LINE_JOIN_ROUND);on=False
  for i in range(0,w,1):
    u=i/w;d=(pos-u)*span
    if d<0:d+=span
    if d>span*.95:on=False;continue
    k=int((t-d+3)*400)
    if k<0:on=False;continue
    k2=max(1,int(span*400/w)+1);seg=sig[max(0,k-k2):k+1];v=y-seg[np.argmax(np.abs(seg))]*h
    (x.line_to if on else x.move_to)(x0+i,v);on=True
  x.stroke()
def ease(a):a=max(0,min(1,a));return 1-(1-a)**3
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','v.mp4'],stdin=subprocess.PIPE)
for n in range(F*D):
  t=n/F;al=t<9.5;bl=(t*2.2)%1<.5
  x.set_source_rgb(.02,.025,.03);x.paint()
  # rejilla
  x.set_source_rgba(1,1,1,.035);x.set_line_width(1)
  for gx in range(0,W,60):x.move_to(gx,300);x.line_to(gx,1240)
  for gy in range(300,1241,60):x.move_to(0,gy);x.line_to(W,gy)
  x.stroke()
  # barra de alarma
  if al:
    x.set_source_rgb(*(R if bl else (.35,.03,.04)));x.rectangle(0,232,W,74);x.fill();T('SpO2 BAJA',40,286,44,WH,'Inter',b=True)
  else:
    x.set_source_rgb(.05,.35,.17);x.rectangle(0,232,W,74);x.fill();T('SpO2 EN OBJETIVO' if sp(t)>=88 else 'SpO2 SUBIENDO',40,286,44,WH,'Inter',b=True)
  T('SIMULACIÓN',1040,284,30,WH,'Inter','r',.85,True)
  trace(ecg,t,500,120,G);trace(ple,t,800,120,C);trace(res,t,1080,90,Y)
  T('FC',720,392,32,G,'Inter',b=True);T(str(round(hr(t))),1040,510,150,G,al='r')
  T('SpO2',720,640,32,C,'Inter',b=True)
  v=round(sp(t));col=(R if bl else WH) if al else C
  T(str(v),1040,850,235,col,al='r')
  T('FR',720,980,32,Y,'Inter',b=True);T('33',1040,1100,150,Y,al='r')
  x.set_source_rgba(1,1,1,.12);x.set_line_width(2)
  for gy in(585,905,1180):x.move_to(40,gy);x.line_to(1040,gy);x.stroke()
  # gancho desde el fotograma 0
  if t<2.4:
    T('EPOC QUE SE AHOGA',540,1360,112,Y,al='c');T('¿OXÍGENO A TOPE?',540,1490,112,WH,al='c')
  elif t<9.5:
    a=ease((t-2.4)/.35)
    T('DECIDE',250,1290,64,Y,a=a)
    # cronómetro
    left=max(0,(9.3-t)/6.9);cx,cy,r=140,1272,58
    x.new_path();x.set_line_width(13);x.set_source_rgba(1,1,1,.2*a);x.arc(cx,cy,r,0,6.2832);x.stroke()
    x.set_source_rgba(*Y,a);x.arc(cx,cy,r,-1.5708,-1.5708+6.2832*left);x.stroke();x.rectangle(cx-12,cy-r-26,24,16);x.fill()
    T(str(math.ceil(left*6.9)),cx,cy+22,60,WH,al='c',a=a)
    for i,(k,txt) in enumerate((('A','OXÍGENO A TOPE'),('B','OXÍGENO CON OBJETIVO'))):
      b=ease((t-2.7-i*.25)/.35);yy=1350+i*122;x.set_source_rgba(1,1,1,.1*b);rr(40+60*(1-b),yy,1000,108,16);x.fill()
      T(k,76+60*(1-b),yy+82,72,Y,a=b);T(txt,160+60*(1-b),yy+80,66,WH,a=b)
  elif t<12.4:
    a=ease((t-9.5)/.35);x.set_source_rgba(*Y,a);rr(40,1250,1000,300,20);x.fill()
    T('B · CON OBJETIVO',540,1390,110,(.07,.07,.07),al='c',a=a);T('Más oxígeno no es mejor en la EPOC',540,1480,44,(.07,.07,.07),'Inter','c',a,True)
  else:
    a=ease((t-12.4)/.35);T('ENVÍASELO A TU R1',540,1370,104,Y,al='c',a=a);T('La ficha completa, en el perfil',540,1455,44,WH,'Inter','c',a,True)
  x.set_source_rgb(*Y);rr(330,1625,420,62,8);x.fill();T('@urgenciasen60',540,1668,38,(.07,.07,.07),'Inter','c',1,True)
  s.flush()
  if n in(0,30,150,320,400):s.write_to_png(f'f{n}.png')
  ff.stdin.write(bytes(s.get_data()))
ff.stdin.close();ff.wait()
sr=44100;A=np.zeros(sr*D)
for b in beats:
  if 0<=b<D-.1:
    k=int(b*sr);m=int(.07*sr);u=np.arange(m)/sr;fr=880*2**((sp(b)-97)/12*.55)
    A[k:k+m]+=.32*np.sin(2*np.pi*fr*u)*np.minimum(1,np.minimum(u/.004,(.07-u)/.012))
wave_=wave.open('a.wav','wb');wave_.setnchannels(1);wave_.setsampwidth(2);wave_.setframerate(sr);wave_.writeframes((A*32767).astype('<i2').tobytes());wave_.close()
subprocess.run('ffmpeg -v error -y -i v.mp4 -i a.wav -c:v copy -c:a aac -shortest PROTOTIPO_monitor_EPOC_no_publicar.mp4',shell=True)
