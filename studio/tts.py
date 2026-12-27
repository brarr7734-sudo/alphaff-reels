"""The Hindi voices: Supertonic 3 (44.1 kHz, free, open weights under OpenRAIL-M). Karan asked on 27 December 2026 not to use the old Kokoro voice any more.
Voice ids: 0-4 women, 5-9 men. A voice can be a mix, {id: weight}, so every character has a voice of its own."""
import numpy as np, sherpa_onnx, struct, tempfile, os
HERE=os.path.dirname(os.path.abspath(__file__)); D=os.environ.get('SUPERTONIC',os.path.join(HERE,'supertonic3'))+'/'; SR=44100; ENGINE='supertonic3'
_T=None; _IDS=[]
key=lambda spec:tuple(sorted((int(i),float(w)) for i,w in spec.items()))
def load(specs):
    """Write one voice file with every mixed voice in it, then start the engine."""
    global _T,_IDS
    raw=open(D+'voice.bin','rb').read(); n,a,b,m,c,d=struct.unpack('<6q',raw[:48]); x=np.frombuffer(raw[48:],np.float32); assert n==m==10 and x.size==n*(a*b+c*d),'voice.bin looks different'
    ttl=x[:n*a*b].reshape(n,-1); dp=x[n*a*b:].reshape(n,-1); _IDS=sorted(set(map(key,specs)))
    mix=lambda M:np.stack([sum(M[i]*w for i,w in s)/sum(w for _,w in s) for s in _IDS]).astype(np.float32)
    f=tempfile.NamedTemporaryFile(suffix='.bin',delete=False); f.write(struct.pack('<6q',len(_IDS),a,b,len(_IDS),c,d)+mix(ttl).tobytes()+mix(dp).tobytes()); f.close()
    s=sherpa_onnx.OfflineTtsSupertonicModelConfig(duration_predictor=D+'duration_predictor.int8.onnx',text_encoder=D+'text_encoder.int8.onnx',vector_estimator=D+'vector_estimator.int8.onnx',vocoder=D+'vocoder.int8.onnx',tts_json=D+'tts.json',unicode_indexer=D+'unicode_indexer.bin',voice_style=f.name)
    _T=sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(supertonic=s,num_threads=2))); os.remove(f.name); assert _T.num_speakers==len(_IDS)
def say(text,spec,speed=1.0):
    if _T is None or key(spec) not in _IDS:
        from build import VOICE
        load([v[0] for v in VOICE.values()]+[spec])
    g=sherpa_onnx.GenerationConfig(); g.sid=_IDS.index(key(spec)); g.speed=speed; g.extra={'lang':'hi'}; best=None
    for steps in (16,20,12):   # a line that is far too short or too long lost or repeated words: say it again
        g.num_steps=steps; a=np.array(_T.generate(text.strip(),g).samples,np.float32); r=len(a)/SR*speed/(len(text)+6)
        if best is None or abs(r-.085)<abs(best[1]-.085): best=(a,r)
        if .045<r<.15: break
    return best[0],SR
