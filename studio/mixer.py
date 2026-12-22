"""Makes the whole sound track: voices, original music for each scene's mood, and effects. No outside music is used."""
import numpy as np,soundfile as sf,subprocess,os
sr=44100; rng=np.random.default_rng(4); T=lambda d:np.arange(max(1,int(d*sr)))/sr; hz=lambda m:440*2**((m-69)/12)
def filt(x,lo=None,hi=None):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/sr)
    if hi: X=X/(1+(f/hi)**4)
    if lo: X=X*(1-1/(1+(f/lo)**4))
    return np.fft.irfft(X,len(x))
def add(b,sig,at,g=1.,pan=0.):
    N=len(b); s=int(at*sr); s0=max(0,-s); s=max(0,s); e=min(N,s+len(sig)-s0)
    if e>s: b[s:e,0]+=sig[s0:s0+e-s]*g*np.sqrt((1-pan)/2)*1.41; b[s:e,1]+=sig[s0:s0+e-s]*g*np.sqrt((1+pan)/2)*1.41
def pluck(m,d=.35,b=.35): t=T(d);f=hz(m);return (np.sin(2*np.pi*f*t)+b*np.sin(4*np.pi*f*t)*np.exp(-t*12)+.15*np.sin(6*np.pi*f*t)*np.exp(-t*20))*np.exp(-t*11)*np.minimum(1,t/.003)
def bell(m,d=1.4): t=T(d);f=hz(m);return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.01*t)*np.exp(-t*4)+.15*np.sin(2*np.pi*f*4.1*t)*np.exp(-t*9))*np.exp(-t*3.6)*np.minimum(1,t/.004)
def pad(ms,d,g=1): t=T(d);e=np.minimum(1,t/.25)*np.minimum(1,np.maximum(0,(d-t)/.25));return sum(np.sin(2*np.pi*hz(m)*k*t)/h for m in ms for k,h in((1,1),(1.004,1.3),(2,5)))*e*g/len(ms)
t=T(.34);kick=np.tanh(1.5*np.sin(2*np.pi*(50*t+4*(1-np.exp(-26*t))))*np.exp(-t*9))
t=T(.18);clap=filt(rng.standard_normal(len(t)),900,7000)*np.exp(-t*26)*.6
t=T(.05);hat=filt(rng.standard_normal(len(t)),7000)*np.exp(-t*80)
t=T(.09);wood=np.sin(2*np.pi*820*t)*np.exp(-t*60)
def boom(f=44,d=1.0): t=T(d);return np.tanh(2*np.sin(2*np.pi*(f*t+6*(1-np.exp(-14*t))))*np.exp(-t*4))
def whoosh(d=.4,pk=.65,hi=4200): t=T(d);u=t/d;return filt(rng.standard_normal(len(t)),260,hi)*np.where(u<pk,(u/pk)**2.2,((1-u)/(1-pk))**1.6)
def pop(m): t=T(.15);return np.sin(2*np.pi*(hz(m)*t+3*(1-np.exp(-40*t))))*np.exp(-t*26)
def thud(): t=T(.4);return np.tanh(2.2*np.sin(2*np.pi*(62*t+4*(1-np.exp(-30*t))))*np.exp(-t*11))+.4*filt(rng.standard_normal(len(t)),None,1500)*np.exp(-t*30)
def comic(m,a,b,key=60,g=1,seq=(0,None,3,7,None,6,7,None,0,None,3,8,None,7,3,None)):
    i=0
    while a+i*.25<b:
        x=a+i*.25; s=seq[i%16]
        if s is not None: add(m,pluck(key+s,.3),x,.16*g,.25*(-1)**i)
        if i%4==0: add(m,pluck(key-24+[0,0,-4,-5][(i//16)%4],.4,.6),x,.32*g)
        if i%4==2: add(m,wood,x,.1*g,.4)
        i+=1
PROG={0:[(57,(57,60,64,67)),(53,(57,60,65,69)),(48,(55,60,64,67)),(55,(55,59,62,67))],1:[(60,(60,64,67,71)),(57,(57,60,64,67)),(53,(57,60,65,69)),(55,(55,59,62,65))],2:[(50,(57,62,65,69)),(58,(58,62,65,69)),(53,(57,60,65,69)),(48,(55,60,64,67))]}
def beat(m,a,b,g=1,root=0,bt=.25,prog=0,style=0):
    pr=PROG[prog%3]; i=0
    while a+i*bt<b:
        x=a+i*bt; r,ch=pr[(i//8)%4]; r+=root; q=i%8
        if (q%2==0 if style%3!=1 else q in(0,3,6)): add(m,kick,x,.6*g)
        if q%4==2: add(m,clap,x,.32*g)
        if q%2==1 or style%3==2: add(m,hat,x,.14*g,.3)
        add(m,pluck(ch[((0,2,1,3,2,0,3,1),(3,2,1,0,3,2,1,2),(0,1,2,3,0,1,3,2))[style%3][q]]+12+root,.28),x,.1*g,.4*(-1)**i)
        if q in((0,3,4,6),(0,3,6),(0,2,5,6))[style%3]: t=T(.22);add(m,np.tanh(1.7*np.sin(2*np.pi*hz(r-12)*t))*np.exp(-t*6)*np.minimum(1,t/.004),x,.3*g)
        if q==0: add(m,pad([c+root for c in ch],min(8*bt,max(.3,b-x)),.16*g),x)
        i+=1
def mood(m,k,a,b,n):
    if k=='comic': comic(m,a,b,60+n%3)
    elif k=='tense':
        add(m,pad([45,52,57],b-a,.3),a); i=0
        while a+i*.5<b: add(m,kick,a+i*.5,.35); i+=1
    elif k=='sad':
        i=0; add(m,pad([45,52,60,64],b-a,.22),a)
        while a+i*.6<b: add(m,bell([69,72,76,74,72,71,69,67][i%8],1.2),a+i*.6,.08,.3*(-1)**i); i+=1
    elif k=='lullaby':
        i=0; add(m,pad([48,55,64],b-a,.16),a)
        while a+i*.34<b: add(m,bell([72,76,79,76,74,77,81,77][i%8],1.0),a+i*.34,.09,.3*(-1)**i); i+=1
    elif k=='panic':
        i=0; add(m,pad([44,50,56],b-a,.26),a)
        while a+i*.22<b: add(m,pluck([56,57][i%2],.2,.7),a+i*.22,.2); i+=1
    elif k=='beat': beat(m,a,b,.8,0,.25,n,n)
    elif k=='win': beat(m,a,b,1,2,.25,n,n)
    elif k=='filmy':
        add(m,pad([50,57,62,65],b-a,.3),a); i=0
        while a+i*.75<b: add(m,boom(52,.7),a+i*.75,.28); add(m,pluck([62,65,69,68][i%4],.5,.7),a+i*.75+.375,.16); i+=1
def fxs(b,k,a,t=0):
    if k=='boom': add(b,boom(44,1.1),a,.65)
    elif k=='thud': add(b,thud(),a,.9)
    elif k=='pop': add(b,pop(80),a,.4)
    elif k=='ding': add(b,bell(88,.9),a,.2); add(b,bell(93,.9),a+.09,.16)
    elif k=='sparkle': [add(b,bell(m,1.2),a+i*.06,.17) for i,m in enumerate((81,85,88,93))]
    elif k=='buzz':
        t=T(.28); z=filt(np.sign(np.sin(2*np.pi*155*t))*np.minimum(1,(.28-t)/.03)*.3,None,900); add(b,z,a,.4); add(b,z,a+.36,.4); add(b,bell(88,.7),a+.1,.2)
    elif k=='whoosh': add(b,whoosh(),a,.4)
    elif k=='scratch': t=T(.6); add(b,np.sin(2*np.pi*np.cumsum(1400*np.exp(-t*3)+500*np.sin(t*60))/sr)*np.exp(-t*2.4)*.5+filt(rng.standard_normal(len(t)),900,5000)*np.exp(-t*4)*.4,a,.33)
    elif k=='wrong': t=T(.55); add(b,(np.sign(np.sin(2*np.pi*hz(45)*t))+np.sign(np.sin(2*np.pi*hz(46)*t)))*np.exp(-t*5),a,.1)
    elif k=='tick': [add(b,wood,a+i*.13,.2,.4*(-1)**i) for i in range(8)]
    elif k=='laugh':
        from build import tts
        for i,(w,tx,d,p) in enumerate([('vicky','हा हा हा हा हा!',0,-.6),('golu','हो हो हो हो!',.08,.6),('simran','ही ही ही ही!',.15,.2),('narrator','हा हा हा हा!',.05,-.2),('vicky','हा हा हा हा हा!',.6,.4),('golu','हो हो हो हो!',.68,-.5)]): x,_=sf.read(tts(w,tx)); add(b,x,a+d,.38,p)
def mix(st,out):
    D=st['dur']; N=int(D*sr); mus=np.zeros((N,2)); fx=np.zeros((N,2)); vo=np.zeros((N,2)); e=np.zeros(N); os.makedirs('cache',exist_ok=True)
    for l in st['lines']:
        af='highpass=f=85,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.1:g=3,acompressor=threshold=-20dB:ratio=3.5:attack=6:release=90:makeup=2'
        if l.get('fx')=='phone': af+=',highpass=f=380,lowpass=f=3600'
        w=l['file'].replace('.wav','_m%s.wav'%(l.get('fx')or'')); 
        if not os.path.exists(w): subprocess.run(['ffmpeg','-y','-loglevel','error','-i',l['file'],'-af',af+',loudnorm=I=-16:TP=-2:LRA=7','-ar',str(sr),'-ac','1',w],check=True)
        x,_=sf.read(w); add(vo,x,l['t0'],1.0); e[max(0,int((l['t0']-.06)*sr)):int((l['t1']+.1)*sr)]=1
    n=st.get('tune',sum(map(ord,st.get('title','a')))); i=0; S=st['scenes']
    while i<len(S):   # one stretch of music while the mood stays the same
        k=S[i].get('music','comic'); j=i
        while j+1<len(S) and S[j+1].get('music',k)==k: j+=1
        if k!='none': mood(mus,k,S[i]['t0'],S[j]['t1']-(.9 if j==len(S)-1 else .05),n+i)
        i=j+1
    for i,s in enumerate(S):
        if i and not s.get('cut')=='silent': add(fx,whoosh(.36),s['t0']-.2,.24)
        for q in s.get('fx',[]): k,a=(q if isinstance(q,list) else (q,.05)); fxs(fx,k,s['t0']+a)
        for j,_ in enumerate(s.get('words',[])): add(fx,pop(70+j*3),s['t0']+s.get('wordsAt',.1)+j*.17,.25,(-.5,.5,0,-.4,.4)[j%5])
        o=s.get('overlay') or {}; y=o.get('type'); d=s['t1']-s['t0']
        if y=='msg': [fxs(fx,'buzz',s['t0']+.35+k*o.get('gap',.9)) for k in range(len(o.get('msgs',[1])))]
        if y=='site': fxs(fx,'pop',s['t0']+d-.53)
        if y=='ok': fxs(fx,'sparkle',s['t0']+.12)
        if y=='result': fxs(fx,'ding',s['t0']+o.get('at',.5)+.1)
        if y in('title','cta'): fxs(fx,'boom',s['t0']+.05); fxs(fx,'pop',s['t0']+.65); 
        if y=='cta': fxs(fx,'pop',s['t0']+1.05)
    [add(mus,bell(m,1.3),D-.95,.13) for m in(59,66,71,74)]
    K=int(.12*sr); cs=np.cumsum(np.concatenate([np.zeros(K),e,np.zeros(K)])); e=(cs[2*K:]-cs[:-2*K])/(2*K); e=np.pad(e,(0,max(0,N-len(e))))[:N]
    o=vo+fx*(.62-.16*e)[:,None]+mus*(.62-.33*e)[:,None]; o=np.tanh(o*1.05); o*=.9/np.abs(o).max(); x=np.arange(N)/sr; o*=np.clip((D-x)/.3,0,1)[:,None]; sf.write(out,o,sr)
