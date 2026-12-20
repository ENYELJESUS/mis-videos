import ctypes as ct,numpy as np,cv2,os,random
L=ct.CDLL('/home/claude/bh/bh.so');f=ct.c_float;P=np.ctypeslib.ndpointer(np.float32)
L.trace.argtypes=[ct.c_int,ct.c_int]+[f]*8+[P];L.shade.argtypes=[ct.c_int,P,P,f,f,f,f,P]
RI,RO=2.7,9.5;cv2.setNumThreads(1)
VW={'A':(1080,1920,26,np.radians(7),np.radians(-17),1680,540,800),'B':(1080,1920,26,np.radians(11),0,2900,540,1390)}
def env():
    p='env.npy'
    if os.path.exists(p): return np.load(p)
    r=np.random.default_rng(4);h,w=2048,4096;a=np.zeros((h,w,3),np.float32)
    
    def per(a,b):
        z=r.random((a,b)+((3,) if a<40 else ())).astype(np.float32);z=np.concatenate([z[:,-4:],z,z[:,:4]],1);k=w//b;z=cv2.resize(z,((b+8)*k,h),interpolation=cv2.INTER_CUBIC);return z[:,4*k:4*k+w]
    n=per(16,32);n2=per(64,128)
    y=np.linspace(-1,1,h)[:,None];x=np.linspace(0,2*np.pi,w)[None];b=np.exp(-((y-.35*np.sin(x+1))/.16)**2)
    a+=(b*(.35+.65*n2))[...,None]*np.array([.20,.10,.13])*.8+n*np.array([.035,.012,.022])
    for k,(m,s) in enumerate(((9000,.5),(2200,.9),(260,1.6))):
        for _ in range(m):
            X,Y=int(r.integers(4,w-4)),int(r.integers(4,h-4));c=np.array([1,.92,.85]) if r.random()<.6 else np.array([.75,.9,1]);v=(.35,.8,1.6)[k]*r.uniform(.4,1)
            a[Y,X]+=c*v
            if k: 
                for d,e in((1,.5),(-1,.5)): a[Y+d,X]+=c*v*e;a[Y,X+d]+=c*v*e
    a=a.astype(np.float32);np.save(p,a);return a
def view(k):
    p=f'v{k}.npz'
    if not os.path.exists(p):
        W,H,D,el,ro,fo,cx,cy=VW[k];m=np.zeros(W*H*8,np.float32);L.trace(W,H,D,el,ro,fo,cx,cy,RI,RO,m);m=m.reshape(H,W,8)
        bg=cv2.remap(env(),(m[...,6]*4095).astype(np.float32),(np.clip(m[...,7],0,1)*2047).astype(np.float32),cv2.INTER_LINEAR);bg[m[...,7]<0]=0
        np.savez(p,m=m,bg=bg)
    z=np.load(p);m,bg=z['m'],z['bg'].copy();hit=np.flatnonzero(m[...,0].ravel()>0);return dict(m=np.ascontiguousarray(m.reshape(-1,8)[hit]),b=np.ascontiguousarray(bg.reshape(-1,3)[hit]),hit=hit,bg=bg)
_v={}
def hole(k,t,zoom=1,dx=0,dy=0,br=1,bloom=1,c=None):
    if k not in _v:_v[k]=view(k)
    v=_v[k];o=np.empty_like(v['b']);L.shade(len(v['hit']),v['m'],v['b'],t,RI,RO,br,o);im=v['bg'].copy();im.reshape(-1,3)[v['hit']]=o
    if zoom!=1 or dx or dy:
        X,Y=c or VW[k][6:8];im=cv2.warpAffine(im,np.float32([[zoom,0,X-zoom*X+dx],[0,zoom,Y-zoom*Y+dy]]),(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    s=cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA);b=cv2.GaussianBlur(np.minimum(s,3),(0,0),5)*.22+cv2.GaussianBlur(s,(0,0),22)*.2;im+=cv2.resize(b,(1080,1920))*bloom
    im=1-np.exp(-im*1.35) if 0 else im/(1+im*.42);out=np.empty((1920,1080,4),np.uint8);out[...,:3]=np.clip(im*255,0,255);out[...,3]=255;return out
if __name__=='__main__':
    import time
    for k in 'AB':
        z=time.time();a=hole(k,1);print(k,time.time()-z);z=time.time();hole(k,1.03);print(time.time()-z);cv2.imwrite(f't{k}.jpg',cv2.resize(a[...,:3],(540,960)))
    cv2.imwrite('t.jpg',np.hstack([cv2.imread('tA.jpg'),cv2.imread('tB.jpg')]))
