#!/usr/bin/env python3
"""python3 publish.py plan.json   Checks the plan, then replaces the 'queue' branch with the reels still to be posted."""
import json,sys,os,subprocess,shutil,datetime,tempfile
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(H); g=lambda *a,cwd=R,**k:subprocess.run(['git',*a],cwd=cwd,check=True,capture_output=True,text=True,**k).stdout.strip()
new=json.load(open(sys.argv[1])); today=(datetime.datetime.utcnow()+datetime.timedelta(hours=5,minutes=30)).strftime('%Y-%m-%d'); old=[]; tmp=tempfile.mkdtemp()
try:
    g('fetch','-q','--depth','1','origin','queue'); g('worktree','add','-q','--detach',tmp+'/old','FETCH_HEAD'); old=[e for e in json.load(open(tmp+'/old/queue.json')) if e['date']>=today]
except subprocess.CalledProcessError: pass
key=lambda e:(e['date'],e['hour']); q={key(e):e for e in old}; d=tmp+'/new'; os.makedirs(d)
for e in new:
    f=f"{H}/out/{e['id']}.mp4"; assert os.path.exists(f),f'missing {f}'; assert 6<=e['hour']<=23 and e['caption'].strip() and len(e['caption'])<2100,e['id']
    i=json.loads(subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height:format=duration','-of','json',f],capture_output=True,text=True).stdout); v=[s for s in i['streams'] if s.get('width')]
    assert v and v[0]['height']==1920 and len(i['streams'])==2 and 5<float(i['format']['duration'])<90,f'bad video {f}'; e['file']=e['id']+'.mp4'; q[key(e)]=e; shutil.copy(f,d)
q=[q[k] for k in sorted(q)]; first=[e['caption'].split('\n')[0] for e in q]; assert len(set(first))==len(first),'two captions start with the same line'
for e in q:
    if not os.path.exists(f"{d}/{e['file']}"): shutil.copy(f"{tmp}/old/{e['file']}",d)
json.dump(q,open(d+'/queue.json','w'),ensure_ascii=False,indent=1); url=g('remote','get-url','origin')
if os.path.isdir(tmp+'/old'): g('worktree','remove','--force',tmp+'/old')
b='q'+datetime.datetime.utcnow().strftime('%H%M%S'); g('worktree','add','-q','--detach',tmp+'/w'); g('checkout','-q','--orphan',b,cwd=tmp+'/w'); g('rm','-rfq','.',cwd=tmp+'/w')
for x in os.listdir(d): shutil.move(f'{d}/{x}',f'{tmp}/w/{x}')
g('add','-A',cwd=tmp+'/w'); g('commit','-qm','Reels waiting to be posted',cwd=tmp+'/w'); print(subprocess.run(['git','push','--force','origin',f'{b}:queue'],cwd=tmp+'/w',capture_output=True,text=True).stderr[-300:]); r=g('ls-remote','origin','refs/heads/queue').split()[0]; assert r==g('rev-parse','HEAD',cwd=tmp+'/w'),'push failed'
g('worktree','remove','--force',tmp+'/w'); g('branch','-D',b); print('queue ready:',[(e['date'],e['hour'],e['id']) for e in q])
