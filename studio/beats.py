"""Original beats for the showcase reels. style: phonk, house, trap, lofi, bhangra. key: semitones up or down. seed changes the tune."""
import numpy as np,soundfile as sf
from mixer import *
def bell808(m,d=.22): t=T(d);f=hz(m);x=np.sign(np.sin(2*np.pi*f*t))+np.sign(np.sin(2*np.pi*f*1.504*t));return filt(x,500,5200)*np.exp(-t*13)*np.minimum(1,t/.002)*.5
def b808(m,d,dr=2.6): t=T(d);f=hz(m)*(1+.9*np.exp(-t*38));return np.tanh(dr*np.sin(2*np.pi*np.cumsum(f)/sr))*np.exp(-t*2.6)*np.minimum(1,(d-t)/.03)
def saw(m,d,cut=2600): t=T(d);f=hz(m);x=sum(((t*f*q)%1)*2-1 for q in(1,1.006,.994));return filt(x,120,cut)*np.exp(-t*3)*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.02)/3
def tumbi(m,d=.2): t=T(d);f=hz(m);return filt(np.sign(np.sin(2*np.pi*f*t))*.4+np.sin(4*np.pi*f*t)*.6,300,6500)*np.exp(-t*17)*np.minimum(1,t/.002)
def dhol(low): t=T(.26);return np.tanh(2*np.sin(2*np.pi*((72 if low else 210)*t+(3 if low else 1)*(1-np.exp(-30*t))))*np.exp(-t*(11 if low else 20)))+(.0 if low else .35)*filt(rng.standard_normal(len(t)),1500,8000)*np.exp(-t*60)
def make(d,out):
    B=60/d['bpm']; D=d['dur']; N=int(D*sr); m=np.zeros((N,2)); f=np.zeros((N,2)); st=d.get('style','house'); k=d.get('key',0); r=np.random.default_rng(d.get('seed',1)); drop=d['hookEnd']; end=d['endAt']
    S=[0,3,5,7,10,12,15]; mel=[int(r.choice(S)) if r.random()<.72 else None for _ in range(16)]; mel[0]=0; mel[8]=mel[8] or 7; root=[[45,45,41,43],[45,48,43,41],[45,41,48,43]][d.get('seed',1)%3]
    n=int(D/(B/4))+1
    for i in range(n):
        x=i*B/4; q=i%16; bar=(i//16)%4; R=root[bar]+k; go=x>=drop-.001; last=x>D-B*1.5
        if last: continue
        g=1 if go else .55; s=mel[(i//2)%16] if i%2==0 else None
        if st=='phonk':
            if go and q in(0,6,10): add(m,kick,x,.75); add(m,b808(R-12,B*.9),x,.5)
            if go and q in(4,12): add(m,clap,x,.55)
            if go: add(m,hat,x,.2 if i%2==0 else .1,.3)
            if i%2==0 and s is not None: add(m,bell808(69+k+s),x,.3*g,.25*(-1)**(i//2))
        elif st=='trap':
            if go and q in(0,7,10): add(m,b808(R-12,B*1.1),x,.62); add(m,kick,x,.55)
            if go and q==8: add(m,clap,x,.6)
            if go: add(m,hat,x,.17,.3); (q in(14,15,6)) and add(m,hat,x+B/8,.12,-.3)
            if s is not None: add(m,pluck(69+k+s,.45),x,.2*g,.3*(-1)**(i//2)); add(m,bell(81+k+s,.6),x,.05*g)
        elif st=='lofi':
            if q in(0,7,10) : add(m,kick,x,.5*g)
            if q in(4,12): add(m,clap,x,.28*g)
            if i%2==0: add(m,hat,x+(B*.06 if i%4==2 else 0),.12,.3)
            if q==0: add(m,pad([R+12,R+15,R+19,R+22],B*4,.3),x)
            if s is not None and i%4==0: add(m,pluck(69+k+s,.6),x,.2,.3*(-1)**(i//4))
            if q in(0,8): t=T(B*1.6);add(m,np.sin(2*np.pi*hz(R-12)*t)*np.exp(-t*2),x,.3*g)
        elif st=='bhangra':
            if go: (q in(0,3,6,8,11,14)) and add(m,dhol(True),x,.62); (q in(2,5,7,10,13,15)) and add(m,dhol(False),x,.42,.25)
            if go and q in(4,12): add(m,clap,x,.4)
            if go and q in(0,6,8): add(m,b808(R-12,B*.6,1.8),x,.3)
            z=[0,0,3,0,5,3,0,None,0,0,3,5,7,5,3,None][q]; 
            if z is not None: add(m,tumbi(69+k+z+(0 if bar%2==0 else (5 if q>7 else 0))),x,.26*g,.2)
        else:
            if go and q%4==0: add(m,kick,x,.75)
            if go and q in(4,12): add(m,clap,x,.42)
            if go and q%4==2: add(m,hat,x,.32,.2)
            if go and q%4!=0: t=T(B/4);add(m,np.tanh(2*np.sin(2*np.pi*hz(R-12)*t))*np.minimum(1,(B/4-t)/.02),x,.26)
            if q in(0,3,6,10,13): [add(m,saw(R+12+c,B*.45,3200 if go else 1400),x,.17*g,p) for c,p in((0,0),(3 if bar in(0,) else 4,-.5),(7,.5))]
            if s is not None and go: add(m,pluck(81+k+s,.25),x,.12,.4*(-1)**(i//2))
    t=T(drop); u=t/drop; add(f,filt(r.standard_normal(len(t)),1500)*u**2.6*.3+np.sin(2*np.pi*np.cumsum(180*2**(u*2.3))/sr)*u**2*.16,0,.8); add(f,boom(46,1.2),drop,.7)
    for s in d['shots'][1:]: add(f,whoosh(.38),s['t0']-.22,.35)
    add(f,whoosh(.4),end-.24,.4); add(f,boom(44,1.2),end+.42,.7); fxs(f,'sparkle',end+.5); fxs(f,'pop',end+.92); fxs(f,'pop',end+1.27); [add(f,bell(q+k,1.4),D-B*1.5,.14) for q in(57,64,69,76)]
    o=np.tanh((m*.8+f*.7)*1.15); x=np.arange(N)/sr; o*=.9/np.abs(o).max(); o*=np.clip((D-x)/.3,0,1)[:,None]; sf.write(out,o,sr)
