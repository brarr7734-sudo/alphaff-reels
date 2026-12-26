#!/usr/bin/env python3
"""python3 yt_push.py ID [ID ...]   Checks out/ID.mp4 and replaces the 'youtube' branch with these videos."""
import sys,os,subprocess,shutil,tempfile,json
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(H); g=lambda *a,cwd=R:subprocess.run(['git',*a],cwd=cwd,check=True,capture_output=True,text=True).stdout.strip()
ids=sys.argv[1:]; assert ids; w=tempfile.mkdtemp()+'/w'
for i in ids:
    f=f'{H}/out/{i}.mp4'; p=json.loads(subprocess.run(['ffprobe','-v','error','-show_entries','stream=width,height:format=duration','-of','json',f],capture_output=True,text=True).stdout)
    assert len(p['streams'])==2 and p['streams'][0].get('height')==1920 and 10<float(p['format']['duration'])<60,f'bad video {f}'
g('worktree','add','-q','--detach',w); g('checkout','-q','--orphan','ytnew',cwd=w); g('rm','-rfq','.',cwd=w)
for i in ids: shutil.copy(f'{H}/out/{i}.mp4',w)
g('add','-A',cwd=w); g('commit','-qm','YouTube Shorts waiting to be uploaded',cwd=w); print(subprocess.run(['git','push','--force','origin','ytnew:youtube'],cwd=w,capture_output=True,text=True).stderr[-200:])
assert g('ls-remote','origin','refs/heads/youtube').split()[0]==g('rev-parse','HEAD',cwd=w),'push failed'
g('worktree','remove','--force',w); g('branch','-D','ytnew'); print('ready for upload:',ids)
