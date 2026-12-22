import numpy as np, onnxruntime as ort, soundfile as sf, os, time, re
import espeakng_loader
from phonemizer.backend.espeak.wrapper import EspeakWrapper
from phonemizer.backend import EspeakBackend
EspeakWrapper.set_library(espeakng_loader.get_library_path())
try: EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
except Exception: EspeakWrapper.data_path=espeakng_loader.get_data_path()
K=os.environ.get('KOKORO',os.path.join(os.path.dirname(os.path.abspath(__file__)),'kokoro-multi-lang-v1_0'))
TOK={}
for l in open(K+'/tokens.txt',encoding='utf8'):
    l=l.rstrip('\n'); i=l.rfind(' '); TOK[l[:i]]=int(l[i+1:])
V=np.fromfile(K+'/voices.bin',np.float32).reshape(54,510,1,256)
S=ort.InferenceSession(K+'/model.onnx',providers=['CPUExecutionProvider'])
B=EspeakBackend('hi',preserve_punctuation=True,with_stress=True,tie='^',language_switch='remove-flags')
MAP=[('t^ʃ','ʧ'),('d^ʒ','ʤ'),('t^s','ʦ'),('d^z','ʣ'),('a^ɪ','I'),('a^ʊ','W'),('e^ɪ','A'),('o^ʊ','O'),('ə^ʊ','Q'),('ɔ^ɪ','Y'),('^',''),('-',''),('।','.')]
def ph(t):
    p=B.phonemize([t.replace('।','.')])[0].strip()
    for a,b in MAP: p=p.replace(a,b)
    return p
def voice(spec):  # {id:weight}
    return sum(V[i]*w for i,w in spec.items())/sum(spec.values())
def say(text,spec,speed=1.0,phon=None):
    p=phon or ph(text); miss=set(c for c in p if c not in TOK)
    if miss: print('  dropped',miss)
    ids=[TOK[c] for c in p if c in TOK]; st=voice(spec)[min(len(ids),V.shape[1]-1)]
    n=[i.name for i in S.get_inputs()]
    a=S.run(None,{n[0]:np.array([[0,*ids,0]],np.int64),n[1]:st.astype(np.float32),n[2]:np.array([speed],np.float32)})[0].reshape(-1)
    return a,p
