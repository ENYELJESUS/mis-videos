import sherpa_onnx as S,soundfile as sf,numpy as np,glob,json
from narr import *
from scipy.signal import resample_poly
d='/home/claude/tts/vits-piper-es_ES-davefx-medium'
t=S.OfflineTts(S.OfflineTtsConfig(model=S.OfflineTtsModelConfig(vits=S.OfflineTtsVitsModelConfig(model=glob.glob(d+'/*.onnx')[0],lexicon='',tokens=d+'/tokens.txt',data_dir=d+'/espeak-ng-data'),num_threads=2)))
g=glob.glob('/home/claude/m/sherpa*/')[0];q=lambda p:glob.glob(g+p)[0]
r=S.OfflineRecognizer.from_whisper(encoder=q('*encoder*'),decoder=q('*decoder*'),tokens=q('*tokens.txt'),language='es',task='transcribe',num_threads=2)
T=0;TL=[];CAP=[];V=[]
for i,sc in enumerate(N):
    l=PRE[i];st=[];en=[];tx=[]
    for say,cap in sc:
        a=t.generate(say,sid=0,speed=1.06);x=np.array(a.samples,dtype=np.float32);k=np.where(abs(x)>.012)[0];x=x[max(0,k[0]-150):k[-1]+900]
        z=r.create_stream();z.accept_waveform(a.sample_rate,np.pad(x,4000));r.decode_stream(z);tx.append(z.result.text.strip())
        du=len(x)/a.sample_rate;V.append((T+l,resample_poly(x,2,1)));st.append(l);en.append(l+du);P=cap.split('/')
        w=np.array([len(p.replace('|',' ').replace('*','').replace('aaa',''))+8*sum(c.isdigit() for c in p)+3 for p in P],float);w=np.cumsum(w)/w.sum()*du;p0=0
        for p,e in zip(P,w): CAP.append((T+l+p0,T+l+e+(.22 if e>=du-1e-6 else 0),p));p0=e
        l+=du+GAP.get(i,.2)
    D=round((l-GAP.get(i,.2)+POST[i])*30)/30;TL.append(dict(a=T,d=D,s=st,e=en));print(i,round(T,2),round(D,2),[round(x,2) for x in st],[round(x,2) for x in en],tx);T+=D
print('T',T,[ (round(a,2),p) for a,b,p in CAP[:3]]);json.dump(dict(tl=TL,cap=CAP,T=T),open('tl.json','w'))
v=np.zeros(int(T*44100)+44100)
for a,y in V: k=int(a*44100);v[k:k+len(y)]+=y
np.save('voz.npy',v[:int(T*44100)])
