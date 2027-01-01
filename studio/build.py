#!/usr/bin/env python3
"""python3 build.py stories/x.json            -> out/x.mp4
   python3 build.py stories/x.json --still    -> out/x.jpg (one picture per scene, look at it before rendering)"""
import sys,json,os,hashlib,subprocess,numpy as np,soundfile as sf,shutil
HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
FPS=24; SR=44100
# YouTube Shorts (ids that start with y) are saved in higher quality: YouTube compresses them again
def quality(id): return dict(jpg=98,preset='slow',crf='15',audio='256k') if id.startswith('y') else dict(jpg=92,preset='medium',crf='21',audio='160k')
# voice: {voice id: weight} (see tts.py: 0-4 women, 5-9 men), speed, pitch in semitones
VOICE={'narrator':({9:1},1.01,0),'promo':({2:1},1.01,0),'rahul':({5:.5,1:.5},1.01,1.5),'vicky':({8:.6,3:.4},1.01,1.2),'golu':({5:.7,4:.3},0.97,-.5),'bobby':({1:.6,8:.4},1.01,2.5),
 'simran':({4:1},1.01,1.5),'anu':({0:1},1.01,1.8),'aunty':({3:.6,0:.4},0.98,-1),'priya':({1:1},0.99,0),
 'uncle':({7:.6,5:.4},0.95,-.8),'papa':({8:1},0.95,-1),'harjeet':({5:1},0.97,-.5),'sir':({7:1},0.93,-.5),'boss':({6:1},0.95,0)}
def tts(who,text,speed=1.0,pitch=0):
    from tts import say,ENGINE,SR as VR
    sp,s,semi=VOICE[who]; semi+=pitch; key=hashlib.md5(json.dumps([ENGINE,sorted(sp.items()),s,semi,text,speed]).encode()).hexdigest()[:16]; f=f'cache/{key}.wav'; os.makedirs('cache',exist_ok=True)
    if not os.path.exists(f):
        a,_=say(text,sp,s*speed); nz=np.where(np.abs(a)>.012)[0]; a=a[max(0,nz[0]-1100):nz[-1]+3100]; a=a/np.abs(a).max()*.9; sf.write(f+'.tmp.wav',a,VR)
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f+'.tmp.wav','-af',f'rubberband=pitch={2**(semi/12):.4f}:formant=shifted,aresample={SR}',f],check=True); os.remove(f+'.tmp.wav')
    return f
def plan(st):
    t=0; lines=[]
    for i,s in enumerate(st['scenes']):
        s['t0']=round(t,3); c=t+s.get('pre',.12 if i else .2)
        ls=s.get('lines') or ([s['line']] if s.get('line') else [])
        for l in ls:
            f=tts(l['who'],l['text'],l.get('speed',1),l.get('pitch',0)); x,_=sf.read(f); n=SR//FPS; e=np.array([np.sqrt((x[k:k+n]**2).mean()) for k in range(0,len(x),n)]); e=e/np.percentile(e,95)
            c+=l.get('gap',0); lines.append(dict(who=l['who'],cap=l.get('cap',''),t0=round(c,3),t1=round(c+len(x)/SR,3),env=[round(float(min(1.15,v)),2) for v in e],file=f,scene=i,fx=l.get('fx'))); c+=len(x)/SR+.1
        t=max(c+s.get('post',.1),s['t0']+s.get('min',1.2)); t=round(round(t*FPS)/FPS,4); s['t1']=t
        o=s.get('overlay') or {}
        if o.get('type')=='clip':
            d=f"cf/{o['clip']}"; 
            if not os.path.isdir(d): os.makedirs(d); subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f"clips/{o['clip']}.mp4",'-vf','fps=12,scale=716:-2','-q:v','4',d+'/%03d.jpg'],check=True)
            o['frames']=len(os.listdir(d))
    st['lines']=lines; st['dur']=t; return st
def film(st,a,b,o):
    from playwright.sync_api import sync_playwright
    q=quality(os.path.basename(o))
    with sync_playwright() as p:
        br=launch(p); pg=page(br); ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r',str(FPS),'-i','-','-c:v','libx264','-preset',q['preset'],'-crf',q['crf'],'-pix_fmt','yuv420p','-r',str(FPS),o+'.tmp.mp4'],stdin=subprocess.PIPE)
        for f in range(a,b): pg.evaluate(f'seek({f/FPS+.0005})'); ff.stdin.write(pg.screenshot(type='jpeg',quality=q['jpg']))
        ff.stdin.close(); assert ff.wait()==0; os.replace(o+'.tmp.mp4',o); br.close()
def launch(p):
    exe=next((x for x in('/usr/bin/google-chrome','/usr/bin/chromium','/usr/bin/chromium-browser') if os.path.exists(x)),None)
    return p.chromium.launch(executable_path=exe,args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files','--hide-scrollbars'])
def page(br):
    pg=br.new_page(viewport={'width':1080,'height':1920}); pg.on('pageerror',lambda e:print('PAGE ERROR',e,flush=True)); pg.goto(f'file://{HERE}/stage.html'); pg.evaluate('ready()'); pg.wait_for_timeout(300); pg.reload(); pg.evaluate('ready()'); return pg
def main():
    f=sys.argv[1]; st=json.load(open(f)); id=os.path.splitext(os.path.basename(f))[0]; plan(st); os.makedirs('out',exist_ok=True)
    open('story_data.js','w').write('window.STORY='+json.dumps(st,ensure_ascii=False))
    print(id,'length',st['dur'],'s,',len(st['scenes']),'scenes',flush=True)
    if '--still' in sys.argv:
        from playwright.sync_api import sync_playwright; from PIL import Image; import io
        with sync_playwright() as p:
            br=launch(p); pg=page(br); k=[]
            for s in st['scenes']:
                pg.evaluate(f"seek({L(s['t0'],s['t1'],.72)})"); k.append(Image.open(io.BytesIO(pg.screenshot())).convert('RGB').resize((248,441)))
            br.close()
        c=8; S=Image.new('RGB',(c*252,-(-len(k)//c)*445),'#888')
        for i,x in enumerate(k): S.paste(x,((i%c)*252,(i//c)*445))
        S.save(f'out/{id}.jpg',quality=86); print('look at',f'out/{id}.jpg'); return
    n=round(st['dur']*FPS); m=n//2
    if '--part' in sys.argv: k=int(sys.argv[-1]); film(st,0 if k==0 else m,m if k==0 else n,f'out/{id}.{k}.mp4'); return
    ps=[subprocess.Popen([sys.executable,'build.py',f,'--part',str(k)]) for k in(0,1)]
    import mixer; mixer.mix(st,f'out/{id}.wav')
    assert all(p.wait()==0 for p in ps); open(f'out/{id}.txt','w').write(f"file '{id}.0.mp4'\nfile '{id}.1.mp4'\n")
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i',f'out/{id}.txt','-i',f'out/{id}.wav','-map','0:v','-map','1:a','-c:v','copy','-af','alimiter=limit=0.75:attack=2:release=80:level=0','-c:a','aac','-b:a',quality(id)['audio'],'-movflags','+faststart','-shortest',f'out/{id}.mp4'],check=True)
    for x in('0.mp4','1.mp4','txt','wav'): os.remove(f'out/{id}.{x}')
    print('done',f'out/{id}.mp4',round(os.path.getsize(f'out/{id}.mp4')/1e6,1),'MB')
L=lambda a,b,t:a+(b-a)*t
if __name__=='__main__': main()
