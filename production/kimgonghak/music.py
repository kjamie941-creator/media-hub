# 피아노+패드 합성. make(파일명, 5초짜리 화음 6개[(베이스,3음)], 멜로디[(초,MIDI음)], fx=None 또는 (좌,우) 30초 배열)
import numpy as np,scipy.signal as sg,wave,sys
sr=48000;N=30*sr;rng=np.random.default_rng(5)
hz=lambda m:440*2**((m-69)/12)
def piano(m,v,d=6):
    t=np.arange(int(d*sr))/sr;f=hz(m);o=0
    for k in range(1,9):
        fk=f*k*np.sqrt(1+.0004*k*k)
        if fk<9000:o=o+np.sin(2*np.pi*fk*t+k)*np.exp(-t*(.55+.32*k)*(f/260)**.5)/k**(1.75)
    a=np.minimum(t/.006,1);n=sg.lfilter([.06],[1,-.94],rng.normal(0,1,len(t)))*np.exp(-t*60)*.25
    return v*(o*a+n)*np.minimum(1,(d-t)/.5)
def pad(ms,d,v):
    t=np.arange(int(d*sr))/sr;o=0
    for m in ms:
        for c in(-.05,.05):o=o+np.sin(2*np.pi*hz(m+c)*t)+.25*np.sin(4*np.pi*hz(m+c)*t)
    return v*o*np.minimum(1,t/2)*np.minimum(1,(d-t)/2)
def noise(lo,hi):return sg.sosfilt(sg.butter(2,[lo,hi],'band',fs=sr,output='sos'),rng.normal(0,1,N))
def make(name,ch,mel,fx):
    L=np.zeros(N+8*sr);R=L.copy()
    def add(x,t,p=.5):
        i=int(t*sr);n=min(len(x),len(L)-i);L[i:i+n]+=x[:n]*np.cos(p*np.pi/2);R[i:i+n]+=x[:n]*np.sin(p*np.pi/2)
    for i,c in enumerate(ch):
        t=i*5.;add(pad(c[1:],7,.018),t)
        add(piano(c[0],.30,7),t,.4)
        for j,m in enumerate([c[1],c[2],c[3],c[2]]):add(piano(m,.13+.02*(j==2)),t+.62+j*1.25/1.25*.98+rng.uniform(-.015,.015),.35+.1*j)
    for t,m in mel:add(piano(m,.24),t,.6)
    if fx is not None:
        a,b=fx;L[:N]+=a;R[:N]+=b
    ir=rng.normal(0,1,(2,int(3.2*sr)))*np.exp(-np.arange(int(3.2*sr))/sr*2.1);ir=sg.sosfilt(sg.butter(1,3200,fs=sr,output='sos'),ir);ir/=np.sqrt((ir**2).sum(1,keepdims=True))
    o=np.stack([x+.5*sg.fftconvolve(x,r)[:len(x)] for x,r in zip((L,R),ir)])[:,:N]
    e=np.ones(N);e[:int(.03*sr)]=np.linspace(0,1,int(.03*sr));e[-int(1.4*sr):]*=np.linspace(1,0,int(1.4*sr))**1.5;o*=e;o*=.7/np.abs(o).max()
    with wave.open(name+'.wav','wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((o.T*32767).astype('<i2').tobytes())
