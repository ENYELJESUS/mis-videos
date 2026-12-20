import sherpa_onnx as S,soundfile as sf,numpy as np,glob,json
from narr import *
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve
SR=44100
d='/home/claude/tts/vits-piper-es_ES-davefx-medium'
t=S.OfflineTts(S.OfflineTtsConfig(model=S.OfflineTtsModelConfig(vits=S.OfflineTtsVitsModelConfig(model=glob.glob(d+'/*.onnx')[0],lexicon='',tokens=d+'/tokens.txt',data_dir=d+'/espeak-ng-data'),num_threads=2)))
g=glob.glob('/home/claude/m/sherpa*/')[0];gg=lambda p:glob.glob(g+p)[0]
r=S.OfflineRecognizer.from_whisper(encoder=gg('*encoder*'),decoder=gg('*decoder*'),tokens=gg('*tokens.txt'),language='es',task='transcribe',num_threads=2)
T=0;TL=[];CAP=[];V=[]
for i,sc in enumerate(N):
    l=PRE[i];st=[];en=[];txt=[]
    for say,cap in sc:
        a=t.generate(say,sid=0,speed=.92);x=np.array(a.samples,dtype=np.float32)
        k=np.where(abs(x)>.01)[0];x=x[max(0,k[0]-300):k[-1]+1200]
        z=r.create_stream();z.accept_waveform(a.sample_rate,np.pad(x,4000));r.decode_stream(z);txt.append(z.result.text.strip())
        du=len(x)/a.sample_rate;y=resample_poly(x,2,1);V.append((T+l,y));st.append(round(l,3));en.append(round(l+du,3))
        P=cap.split('/');w=np.array([len(p.replace('|',' '))+6*sum(ch.isdigit() for ch in p)+2 for p in P],float);w=np.cumsum(w)/w.sum()*du;p0=0
        for p,q in zip(P,w): CAP.append((round(T+l+p0,3),round(T+l+q+(.25 if q>=du-1e-6 else 0),3),p));p0=q
        l+=du+GAP.get(i,.35)
    D=l-GAP.get(i,.35)+POST[i];D=round(D*30)/30;TL.append(dict(a=round(T,4),d=round(D,4),s=st,e=en));T+=D;print(i,round(D,2),txt)
print('TOTAL',T)
json.dump(dict(tl=TL,cap=CAP,T=T),open('tl.json','w'))
n=int(T*SR);voz=np.zeros(n+SR*2)
for a,y in V: k=int(a*SR);voz[k:k+len(y)]+=y
voz=voz[:n];voz*=.85/abs(voz).max()
rng=np.random.default_rng(1);tt=np.arange(n)/SR
def lpf(x,f,o=2,k='low'): return sosfilt(butter(o,f,k,fs=SR,output='sos'),x)
A=lambda i:TL[i]['a']
# musica: acordes por tramos
hz=lambda m:440*2**((m-69)/12)
CH=[[45,57,60,64],[41,53,57,60],[48,55,60,64],[43,55,59,62]];DK=[[45,57,60,63],[44,56,60,63],[41,53,56,60],[40,52,56,59]]
mus=np.zeros(n+SR*8);step=4.0;hit=A(5)+TL[5]['s'][2]
k=0;p=0.
while p<T:
    c=(DK if A(5)<p<A(9)-1 else CH)[k%4];L=int((step+2.5)*SR);q=np.arange(L)/SR;env=np.minimum(q/1.6,1)*np.minimum((step+2.5-q)/2.4,1)
    for m in c:
        for dt in(-.06,.05):
            f=hz(m+dt);ph=rng.random()*6
            for h,amp in((1,1),(2,.35),(3,.16),(4,.07)): mus[int(p*SR):int(p*SR)+L]+=.028*amp*env*np.sin(2*np.pi*f*h*q+ph*h)*(1+.12*np.sin(2*np.pi*.31*q+ph))
    for j,o in enumerate([c[1]+12,c[3]+12,c[2]+12,c[3]+12] if not(A(5)<p<A(9)-1) else [c[1]+12,None,c[2]+12,None]):
        if o is None or p+j>T-3: continue
        L2=int(3.5*SR);q=np.arange(L2)/SR;f=hz(o);s=int((p+j)*SR)
        mus[s:s+L2]+=.075*sum(a*np.sin(2*np.pi*f*h*(1+.0004*h*h)*q)*np.exp(-q*(1.3+.8*h)) for h,a in((1,1),(2,.45),(3,.22),(4,.1)))*np.minimum(q/.006,1)
    p+=step;k+=1
ir=rng.standard_normal(int(2.6*SR))*np.exp(-np.arange(int(2.6*SR))/SR*2.4);ir=lpf(ir,3500);ir/=np.sqrt((ir**2).sum())
mus=mus+.35*fftconvolve(mus,ir)[:len(mus)];mus=mus[:n]
fx=np.zeros(n+SR*8)
def add(a,x,v): k=int(a*SR);fx[k:k+len(x)]+=v*x
w=lpf(lpf(rng.standard_normal(n),700),90,2,'high');w*=(.6+.4*np.sin(2*np.pi*.13*tt));w/=abs(w).max()
pw=np.interp(tt,[0,A(1)-.3,A(1)+.3,A(2)-.2,A(2)+.5,A(3),A(4),A(5),A(8),A(9),A(10),A(10)+1,A(11),T],[.3,.3,.03,.03,.16,.03,.22,.3,.34,.28,.1,.03,.02,.02]);
def horn(L=2.6):
    q=np.arange(int(L*SR))/SR;x=sum(np.sin(2*np.pi*f*h*q)/h for f in(98,123.5,147) for h in range(1,8));x=lpf(x,900);e=np.minimum(q/.15,1)*np.minimum((L-q)/.5,1);x=x*e;x=np.pad(x,(0,SR*2));x=x+.5*fftconvolve(x,ir)[:len(x)];return x/abs(x).max()
add(.1,horn(2.2),.16);add(A(9)+.2,horn(2.0),.08)
def bell():
    q=np.arange(int(2.5*SR))/SR;return sum(a*np.sin(2*np.pi*f*q)*np.exp(-q*dd) for f,a,dd in((880,1,2.2),(1770,.6,3),(2490,.4,4.5),(3600,.2,7)))/2
for j in range(3): add(A(5)+TL[5]['s'][0]+2.1+j*.42,bell(),.13)
q=np.arange(int(4.5*SR))/SR;rum=lpf(rng.standard_normal(len(q)),140,3);rum/=abs(rum).max();scr=lpf(lpf(rng.standard_normal(len(q)),1800),350,2,'high');scr/=abs(scr).max()
add(hit+.35,(rum*np.exp(-q*.8)+.28*scr*np.exp(-q*1.3)*(.6+.4*np.sin(2*np.pi*7*q)))*np.minimum(q/.05,1),.75)
add(A(6)+TL[6]['s'][0],rum*np.exp(-q*.7),.25)
brk=A(8)+TL[8]['s'][0]+1.7;add(brk,(rum*np.exp(-q*.7)+.2*scr*np.exp(-q*2.2)),.7)
for j in range(5): # flashes tipo morse
    for m,ln in enumerate((.06,.06,.16,.06)):
        q=np.arange(int(ln*SR))/SR;add(A(4)+.5+j*.75+m*.19,np.sin(2*np.pi*720*q)*np.minimum(1,np.minimum(q,ln-q)/.006),.05)
fx=fx[:n]+w*pw
ev=lpf(abs(voz),4);ev=np.clip(ev/.06,0,1);duck=1-.5*ev
mix=voz+(mus*1.15+fx*.9)*duck
mix*=np.minimum(1,np.minimum(tt/.4,(T-tt)/2.5));mix=np.tanh(mix*1.05);mix*=.93/abs(mix).max()
sf.write('mix.wav',mix,SR);rm=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('voz',rm(voz),'mus',rm(mus*duck),'fx',rm(fx*duck))
