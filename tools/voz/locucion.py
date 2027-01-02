"""Locución del canal con la voz es_ES-davefx-medium (Piper; datos CC0).
Uso: python3 locucion.py guion.txt salida.wav [velocidad] [pausa entre frases] [pausa larga]
Una frase por línea; una línea vacía añade una pausa larga (cambio de plano)."""
import sys, wave, io, numpy as np, soundfile as sf, os
os.environ.setdefault("HF_HUB_DISABLE_XET","1")
from huggingface_hub import hf_hub_download
from piper import PiperVoice, SynthesisConfig
N="es/es_ES/davefx/medium/es_ES-davefx-medium"
onnx=hf_hub_download("rhasspy/piper-voices",N+".onnx"); hf_hub_download("rhasspy/piper-voices",N+".onnx.json")
v=PiperVoice.load(onnx); sr=v.config.sample_rate
ls=float(sys.argv[3]) if len(sys.argv)>3 else 0.95   # «entonación 1», elegida por Eduardo
pc=float(sys.argv[4]) if len(sys.argv)>4 else 0.22; pl=float(sys.argv[5]) if len(sys.argv)>5 else 0.45
out=[]; marcas=[]; t=0.0
for linea in open(sys.argv[1],encoding="utf-8").read().split("\n"):
    linea=linea.strip()
    if not linea:
        out.append(np.zeros(int(sr*pl),dtype=np.int16)); t+=pl; continue
    b=io.BytesIO()
    with wave.open(b,"wb") as w: v.synthesize_wav(linea,w,syn_config=SynthesisConfig(length_scale=ls))
    b.seek(0); a,_=sf.read(b,dtype="int16")
    if pc<0.2:
        k=np.where(np.abs(a.astype(int))>350)[0]; a=a[max(0,k[0]-int(.03*sr)):k[-1]+int(.06*sr)]
    marcas.append((round(t,2),linea)); out+= [a,np.zeros(int(sr*pc),dtype=np.int16)]; t+=len(a)/sr+pc
sf.write(sys.argv[2],np.concatenate(out),sr)
open(sys.argv[2]+".tiempos.txt","w").write("\n".join(f"{a}\t{b}" for a,b in marcas))
print("duración",round(t,1),"s")
