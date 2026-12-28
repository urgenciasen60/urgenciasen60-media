import os, sys, subprocess; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel import *
# Reel del Paper 01 (PRESC1SE-MI): sin voz, música y textos; gancho que remite al carrusel, sin cifras ni dosis.
# Uso: python3 tools/reel_paper_presc1se.py <carpeta de trabajo>
ROOT=os.path.dirname(HERE); V="#962AF5"
THEME[V]=(W,Y,"#EBDDFD",W,V)
sp=lambda h: f'<div style="height:{h}px"></div>'
def esc(bg,k,t,size,color,sub=None,d=3.6,kc=None,sc=62):
    head=kicker(k,kc)+sp(20)+big(t,size,color)
    if not sub: return (bg,[head],[(1,d)])
    return (bg,[head,txt(sub,sc)],[(1,1.2),(2,d-1.2)])
portada="file://"+os.path.join(ROOT,"borradores","paper-presc1se","urgenciasen60-paper-presc1se-7.jpg")
S=[
 (V,[kicker("DOLOR TORÁCICO")+sp(10)+big("¿SEGUNDA<br>TROPONINA<br>A LA HORA?",190,"#FFF"),big("¿SALES<br>ANTES?",150,Y)],[(2,3.0)]),
 esc(W,"EL ENSAYO","0/1 H<br>FRENTE A<br>0/3 H",200,V,"Un ensayo internacional en Urgencias",3.8,G),
 esc(K,"¿ES SEGURO?","SÍ",420,Y,"En este ensayo, sin peor pronóstico a 30 días",3.8),
 esc(W,"¿ACORTA LA ESTANCIA?","MIRA EL<br>RESULTADO",180,V,"Está en el carrusel",3.6,G,64),
 esc(V,"LA LETRA PEQUEÑA","UNA SEÑAL<br>QUE<br>VIGILAR",190,Y,"También está en el carrusel",3.8),
 (K,[big("PAPER 01",130,Y),f'<img src="{portada}" style="width:500px;display:block;box-shadow:0 24px 70px rgba(0,0,0,.6)">',txt("La ficha, en el carrusel. Guárdalo para tu próxima guardia",46)],[(3,4.0)]),
]
out=os.path.abspath(sys.argv[1])
v,T=build(S,"PAPER 01 · TROPONINA",out,"sinmusica.mp4",xf=0.4)
wav=os.path.join(out,"m.wav"); subprocess.run([sys.executable,os.path.join(HERE,"musica.py"),wav,str(T)],check=True)
dest=os.path.join(ROOT,"borradores","paper-presc1se","urgenciasen60-paper-presc1se-reel.mp4")
subprocess.run(["ffmpeg","-y","-v","error","-i",v,"-i",wav,"-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","160k","-af","loudnorm=I=-16:TP=-1.5","-ar","44100","-shortest",dest],check=True)
print(dest,T)
