import numpy as np,json,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;J=json.load(open('tl.json'));TL=J['tl'];T=J['T'];n=int(T*SR);v=np.load('voz.npy');v*=.88/abs(v).max();R=np.random.default_rng(2)
F=lambda x,f,k='low',o=2:sosfilt(butter(o,f,k,fs=SR,output='sos'),x);A=lambda i,j=None:TL[i]['a']+(TL[i]['s'][j] if j is not None else 0)
b=60/112;m=np.zeros(n+SR*6);fx=np.zeros(n+SR*6);hz=lambda k:440*2**((k-69)/12)
def put(buf,a,x,g=1):
    k=int(a*SR)
    if 0<=k<n: buf[k:k+len(x)][:]+=g*x[:len(buf)-k]
q=lambda L:np.arange(int(L*SR))/SR
drop=A(1);q9=A(9);q10=A(10)
prog=[33,33,29,31];CH=[[57,60,64,67],[57,60,64,71],[53,57,60,64],[55,59,62,67]]
t=0;k=0
while t<T:
    bar=k//8%4;quiet=(q9-.1<t<q10) ;intro=t<drop
    x=q(.24);f=hz(prog[bar]);s=sum(np.sin(2*np.pi*f*h*x)/h for h in range(1,9))*np.exp(-x*7)*np.minimum(x/.004,1)
    if not quiet: put(m,t,s,.16 if not intro else .1)
    if not quiet and not intro:
        c=CH[bar];nt=c[[0,2,1,3,2,0,3,1][k%8]]+12;x=q(.5);put(m,t,(np.sin(2*np.pi*hz(nt)*x)+.4*np.sin(4*np.pi*hz(nt)*x))*np.exp(-x*8)*np.minimum(x/.003,1),.06)
        if k%2==1: x=q(.05);put(m,t,F(R.standard_normal(len(x)),7000,'high')*np.exp(-x*90),.05)
        if k%4==0: x=q(.28);put(m,t,np.sin(2*np.pi*(48*x+9*(1-np.exp(-x*28))/2.8))*np.exp(-x*11),.42)
        if k%8==4: x=q(.22);put(m,t,F(R.standard_normal(len(x)),1500,'high')*np.exp(-x*22),.07)
    if k%8==0:
        x=q(8*b/2+1.5);e=np.minimum(x/.8,1)*np.minimum((x[-1]-x)/1.4,1)
        for nt in CH[bar]:
            for d in(-.07,.07): put(m,t,e*sum(np.sin(2*np.pi*hz(nt+d)*h*x+nt)/h**1.6 for h in(1,2,3)),.02 if not quiet else .012)
    t+=b/2;k+=1
def boom(g=1,L=2.6,f=70): x=q(L);return g*(np.sin(2*np.pi*(32*x+f*(1-np.exp(-x*9))/9))*np.exp(-x*1.9)+.25*F(R.standard_normal(len(x)),300)*np.exp(-x*3)*3)
def rise(L): x=q(L);y=R.standard_normal(len(x));return (F(y,2500)*.5+F(y,5000,'high')*(x/L))*(x/L)**2.4
def whoosh(L=.55): x=q(L);return F(F(R.standard_normal(len(x)),3200),500,'high')*np.sin(np.pi*x/L)**2
put(fx,0,boom(1.0),.6);put(fx,drop-1.3,rise(1.3),.28);put(fx,drop,boom(),.55)
for i in(2,3,5,6,7,8): put(fx,A(i)-.28,whoosh(),.4)
L=TL[4]['d']-.4;x=q(L);put(fx,A(4),np.sin(2*np.pi*np.cumsum(220*2**(2.2*x/L+.04*np.sin(x*38)))/SR)*(x/L)*.5*np.minimum((L-x)/.1,1),.16);put(fx,A(4)+L,boom(1,1.5,120),.4)
put(fx,q9-1.0,rise(1.0),.22);put(fx,q9,boom(1,3.4,40),.5);put(fx,A(9,1),boom(1,3,30),.45);put(fx,q10,boom(),.4);put(fx,A(10,2)-1.4,rise(1.4),.22);put(fx,A(10,2),boom(),.5);put(fx,T-1.2,rise(1.2),.22)
for j in range(7): x=q(.03);put(fx,A(6)+.3+j*.45,np.sin(2*np.pi*1900*x)*np.exp(-x*160),.16)
ir=R.standard_normal(int(1.8*SR))*np.exp(-q(1.8)*3);ir=F(ir,4500);ir/=np.sqrt((ir**2).sum());w=m*.6+fx*.5;w=fftconvolve(w,ir)[:len(w)]*.3
ev=np.clip(F(abs(v),5)/.06,0,1);mix=v+((m*1.0+fx*.9+w)[:n])*(1-.5*ev);mix*=np.minimum(1,(T-np.arange(n)/SR)/.08);mix=np.tanh(mix*1.1);mix*=.93/abs(mix).max();sf.write('mix.wav',mix,SR)
rm=lambda x:20*np.log10(np.sqrt((x**2).mean()));print('voz',rm(v),'musica',rm(m[:n]*(1-.5*ev)),'fx',rm(fx[:n]*(1-.5*ev)))
