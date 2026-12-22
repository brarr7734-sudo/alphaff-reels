#!/usr/bin/env python3
"""python3 show.py shows/x.json [--still]  -> out/x.mp4   Plan B: template showcase cut to an original beat."""
import sys,json,os,subprocess,io
from build import launch,HERE
os.chdir(HERE); FPS=30
def plan(d):
    B=60/d['bpm']; t=0; d['hookEnd']=round(d.get('hookBeats',4)*B,4)
    for i,s in enumerate(d['shots']):
        f=f"cf30/{s['clip']}"
        if not os.path.isdir(f): os.makedirs(f); subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f"clips/{s['clip']}.mp4",'-vf','fps=30','-q:v','3',f+'/%03d.jpg'],check=True)
        s['frames']=len(os.listdir(f)); s['t0']=t; t=round(t+s['beats']*B+(d['hookEnd'] if i==0 else 0),4); s['t1']=t
        if i==0: s['lead']=-d['hookEnd']+.1
    d['endAt']=t; d['dur']=round(t+d.get('endBeats',6)*B,3); return d
def page(br):
    pg=br.new_page(viewport={'width':1080,'height':1920}); pg.on('pageerror',lambda e:print('PAGE ERROR',e,flush=True)); pg.goto(f'file://{HERE}/show.html'); pg.evaluate('ready()'); return pg
def main():
    f=sys.argv[1]; id=os.path.splitext(os.path.basename(f))[0]; d=plan(json.load(open(f))); os.makedirs('out',exist_ok=True); open('show_data.js','w').write('window.SHOW='+json.dumps(d,ensure_ascii=False)); print(id,d['dur'],'s',flush=True)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br=launch(p); pg=page(br)
        if '--still' in sys.argv:
            from PIL import Image
            ts=[d['hookEnd']*.7]+[s['t0']+(s['t1']-s['t0'])*(.8 if i==0 else .6) for i,s in enumerate(d['shots'])]+[d['dur']-.3]; k=[]
            for t in ts: pg.evaluate(f'seek({t})'); k.append(Image.open(io.BytesIO(pg.screenshot())).convert('RGB').resize((248,441)))
            S=Image.new('RGB',(252*len(k),441),'#888'); [S.paste(x,(i*252,0)) for i,x in enumerate(k)]; S.save(f'out/{id}.jpg',quality=86); br.close(); return
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-r',str(FPS),f'out/{id}.v.mp4'],stdin=subprocess.PIPE)
        for i in range(round(d['dur']*FPS)): pg.evaluate(f'seek({i/FPS+.0005})'); ff.stdin.write(pg.screenshot(type='jpeg',quality=92))
        ff.stdin.close(); assert ff.wait()==0; br.close()
    import beats; beats.make(d,f'out/{id}.wav')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'out/{id}.v.mp4','-i',f'out/{id}.wav','-map','0:v','-map','1:a','-c:v','copy','-af','alimiter=limit=0.75:attack=2:release=80:level=0','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',f'out/{id}.mp4'],check=True); os.remove(f'out/{id}.v.mp4'); os.remove(f'out/{id}.wav'); print('done',f'out/{id}.mp4',round(os.path.getsize(f'out/{id}.mp4')/1e6,1),'MB')
if __name__=='__main__': main()
