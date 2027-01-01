#!/usr/bin/env python3
"""Films the "Try it" part of alphaff.in template demos, one step at a time, so the clip is smooth.
The studio computer cannot open alphaff.in, so run this in the Composio remote bash tool:
  mkdir -p /mnt/files/clips; cd /mnt/files; curl -sO https://raw.githubusercontent.com/brarr7734-sudo/alphaff-reels/main/studio/record_demo.py
  pip install -q playwright imageio-ffmpeg pillow; python3 -m playwright install --with-deps chromium
  nohup python3 record_demo.py > rec.log 2>&1 &        (all in T that are not filmed yet; or give names)
Every tool call may take 3 minutes at most, so look at rec.log again until it says ALLDONE. sheet.jpg shows 5 frames of each clip.
Bring the clips here with:  base64 -w0 clips/NAME-play.mp4   (at most 38,000 letters per call, with _save_result_to_file true).
A new template: open https://alphaff.in/demo/NAME/, find the buttons inside #play, add a line to T."""
import sys,time,subprocess,os,glob,math
FPS=12
STEP="""(ms)=>{for(const a of document.getAnimations()){try{if(a.playState==='finished'||a.playState==='idle')continue;if(!a.__p){a.__p=1;a.pause();a.currentTime=0;continue}a.currentTime=(a.currentTime||0)+ms;const e=a.effect&&a.effect.getComputedTiming().endTime;if(e!==undefined&&isFinite(e)&&a.currentTime>=e)a.finish()}catch(e){}}const r=window.__r;if(r){r.t+=ms;const k=Math.min(1,r.t/420);r.e.style.opacity=k>=1?0:(1-k)*.95;r.e.style.transform=`translate(-50%,-50%) scale(${.35+k*1.1})`}}"""
RIP="""([x,y])=>{let e=document.getElementById('__rp');if(!e){e=document.createElement('div');e.id='__rp';for(const[k,v]of Object.entries({position:'fixed',width:'92px',height:'92px',borderRadius:'50%',border:'6px solid #fff',boxShadow:'0 0 18px rgba(0,0,0,.55)',zIndex:99999,pointerEvents:'none'}))e.style[k]=v;document.documentElement.append(e)}e.style.left=x+'px';e.style.top=y+'px';window.__r={e,t:0}}"""
# name: (seconds, [(time, tap, hold or drag (the finger swings across the box), selector inside #play, which one, seconds held)], optional page height: 700 when picture and buttons do not fit in 640)
T={
'gold-jewellery-boutique':(3.6,[(.4,'tap','.turn',0),(1.5,'tap','.lamp-btn',0),(2.5,'tap','.turn',0)],700),
'football-store':(3.2,[(.5,'tap','.go',0),(1.9,'tap','.go',0)]),
'nail-art-studio':(3.4,[(.5,'tap','.sw',3),(1.3,'tap','.sw',1),(2.1,'tap','.sw',4)]),
'makeup-studio':(3.4,[(.5,'tap','.sw',2),(1.3,'tap','.sw',4),(2.1,'tap','.sw',1)]),
'motorcycle-showroom':(3.6,[(.4,'hold','.start',0,2.4)]),
'bakery-showroom':(3.4,[(.5,'hold','.hold',0,2.2)]),
'ice-cream-world':(3.4,[(.4,'tap','.go',0),(1.1,'tap','.go',0),(1.8,'tap','.go',0)]),
'fitness-brand':(3.4,[(.4,'tap','.go',0),(1.0,'tap','.go',0),(1.6,'tap','.go',0),(2.2,'tap','.go',0)]),
'smartphone-store':(3.4,[(.5,'tap','.sw',1),(1.3,'tap','.sw',4),(2.1,'tap','.sw',3)]),
'kitchen-studio':(3.4,[(.5,'tap','.sw',1),(1.3,'tap','.sw',4),(2.1,'tap','.sw',2)]),
'ethnic-fashion-store':(3.4,[(.9,'tap','.lights',0)]),
'sneaker-universe':(3.4,[(.5,'tap','.go',0),(1.3,'tap','.go',0),(2.1,'tap','.go',0)]),
'travel-adventure':(3.6,[(.4,'tap','.go',0),(2.0,'tap','.go',0)]),
'luxury-watch-showroom':(3.2,[(.9,'tap','.go',0)],700),
'perfume-boutique':(3.2,[(.5,'tap','.go',0),(1.7,'tap','.go',0)]),
'chocolate-boutique':(3.0,[(.6,'tap','.go',0)]),
'pizza-experience':(3.2,[(.5,'tap','.go',0)]),
'electric-car-experience':(3.6,[(.2,'tap','.start',0),(1.1,'hold','.start',0,2.3)],740),
'music-studio':(3.4,[(.5,'tap','.go',0)]),
'womens-fashion-boutique':(3.0,[(.8,'tap','.switch',0)]),
'gaming-universe':(3.4,[(.5,'tap','.mode',1),(1.6,'tap','.mode',0)]),
'space-explorer':(3.6,[(.4,'tap','.go',0)]),
'sunglasses-studio':(3.5,[(.2,'drag','.play-box',0,3.2)]),
'denim-collection':(3.4,[(.5,'tap','.sw',1),(1.3,'tap','.sw',2),(2.1,'tap','.sw',3)],740),
'haircare-store':(3.6,[(.4,'tap','.go',0),(1.5,'tap','.go',0),(2.5,'tap','.go',0)],820),
}
def rec(b,n,FF):
    secs,acts=T[n][:2]; vh=(T[n]+(640,))[2]; t0=time.time(); c=b.new_context(viewport={'width':round(vh*.5625),'height':vh},device_scale_factor=1280/vh,has_touch=True,is_mobile=True); pg=c.new_page(); pg.clock.install()
    pg.goto(f'https://alphaff.in/demo/{n}/',wait_until='load',timeout=60000)
    adv=lambda ms,k:[(pg.clock.run_for(ms),pg.evaluate(STEP,ms)) for _ in range(k)]
    adv(100,25)
    pg.evaluate("()=>{for(const e of document.querySelectorAll('body *'))if(getComputedStyle(e).position==='fixed'&&/Buy this template/.test(e.textContent||''))e.style.display='none'}")
    y=pg.evaluate("""(q)=>{const r=document.querySelector('#play').getBoundingClientRect();let y=r.top+scrollY+Math.max(0,(r.height-innerHeight)/2);const b=[...document.querySelectorAll(q)].map(e=>e.getBoundingClientRect().bottom+scrollY);return Math.round(Math.max(y,Math.max(...b)+26-innerHeight))}""",','.join('#play '+a[2] for a in acts))
    pg.evaluate(f"window.scrollTo({{top:{y},behavior:'instant'}})"); pg.wait_for_timeout(1300); adv(100,25); pg.wait_for_timeout(500)
    ev=[(round(a[0]*FPS),1,a[2],a[3]) for a in acts]+[(round((a[0]+(.08 if a[1]=='tap' else a[4]))*FPS)+(a[1]=='tap'),0,a[2],a[3]) for a in acts]
    d=f'fr/{n}'; os.makedirs(d,exist_ok=True); N=round(secs*FPS)
    for f in range(N):
        for q in ev:
            if q[0]!=f: continue
            if q[1]:
                bx=pg.locator('#play '+q[2]).nth(q[3]).bounding_box(); x,yy=bx['x']+bx['width']/2,bx['y']+bx['height']/2; pg.mouse.move(x,yy); pg.evaluate(RIP,[x,yy]); pg.mouse.down()
            else: pg.mouse.up()
        for a in acts:
            u=(f/FPS-a[0])/a[4] if a[1]=='drag' else -1
            if 0<=u<=1: bx=pg.locator('#play '+a[2]).nth(a[3]).bounding_box(); pg.mouse.move(bx['x']+bx['width']*(.5-.3*math.cos(u*7)),bx['y']+bx['height']*(.5+.12*math.sin(u*9)))
        pg.clock.run_for(83); pg.evaluate(STEP,1000/FPS); pg.screenshot(type='jpeg',quality=93,path=f'{d}/{f:03d}.jpg')
    c.close(); o=f'clips/{n}-play.mp4'
    subprocess.run([FF,'-y','-loglevel','error','-framerate','12','-i',d+'/%03d.jpg','-vf','scale=720:1280','-c:v','libx265','-preset','fast','-crf','33','-tag:v','hvc1','-x265-params','log-level=error:keyint=240:pools=1:frame-threads=1','-pix_fmt','yuv420p',o],check=True)
    print(n,N,'frames',round(time.time()-t0,1),'s',os.path.getsize(o),flush=True)
def main():
    import imageio_ffmpeg; from playwright.sync_api import sync_playwright; from PIL import Image,ImageDraw
    os.makedirs('clips',exist_ok=True); names=sys.argv[1:] or [n for n in T if not os.path.exists(f'clips/{n}-play.mp4')]
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-dev-shm-usage','--hide-scrollbars'])
        for n in names:
            try: rec(b,n,imageio_ffmpeg.get_ffmpeg_exe())
            except Exception as e: print(n,'ERR',str(e)[:300],flush=True)
        b.close()
    ok=sorted(x.split('/')[1] for x in glob.glob('fr/*/000.jpg')); W,H=150,267; S=Image.new('RGB',(10*W,-(-len(ok)//2)*(H+14)),'white'); dr=ImageDraw.Draw(S)
    for i,n in enumerate(ok):
        fs=sorted(glob.glob(f'fr/{n}/*.jpg'))
        for j in range(5): S.paste(Image.open(fs[int(j*(len(fs)-1)/4)]).resize((W-3,H)),(((i%2)*5+j)*W,(i//2)*(H+14)+13))
        dr.text(((i%2)*5*W+2,(i//2)*(H+14)+1),n,fill='black')
    S.save('sheet.jpg',quality=80); print('ALLDONE',flush=True)
if __name__=='__main__': main()
