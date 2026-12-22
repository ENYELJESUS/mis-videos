# utilidades comunes para los vídeos de hoy
import sys;sys.path+=['/home/claude/ti','/home/claude/v']
from ship import tx,vg,P,Rc,surf,blit,cache,F,stars
from lib import *
import numpy as np,json,math,random
YE=(1,.84,.25)
def cs(a): return C.ImageSurface.create_for_data(memoryview(a).cast("B"),C.FORMAT_ARGB32,a.shape[1],a.shape[0],a.shape[1]*4)
def canvas():
    a=np.zeros((1920,1080,4),np.uint8);a[...,3]=255;return a,C.Context(cs(a))
def lab(c,s,x,y,z=46,col=(1,1,1),al=1,bg=(.03,.04,.09)):
    if al<=0:return
    c.select_font_face(F,0,1);c.set_font_size(z);w=c.text_extents(s)[4]+44;c.save();c.translate(x,y);k=.7+.3*min(1,al);c.scale(k,k);rr(c,-w/2,-z*.95,w,z*1.45,z*.35,(*bg,.85*min(1,al)),0);tx(c,s,0,z*.12,z,col,min(1,al),sh=False);c.restore()
def arrow(c,x0,y0,x1,y1,w,col,al=1):
    a=math.atan2(y1-y0,x1-x0);h=w*2.3;xe,ye=x1-h*.8*cos(a),y1-h*.8*sin(a);c.push_group()
    for e,cc in((14,INK),(0,col)):
        line(c,[(x0,y0),(xe,ye)],w+e,cc);P(c,[(x1+e*cos(a),y1+e*sin(a)),(x1-h*cos(a-.5)+e*.9*cos(a+1.6),y1-h*sin(a-.5)+e*.9*sin(a+1.6)),(x1-h*cos(a+.5)+e*.9*cos(a-1.6),y1-h*sin(a+.5)+e*.9*sin(a-1.6))],(*cc,1))
    c.pop_group_to_source();c.paint_with_alpha(al)
def starbg(c,t,seed=3,dr=0):
    vg(c,[(0,'03040d'),(1,'0a0c22')]);c.save();c.translate(-60+dr*t,0);blit(c,stars(seed,520,1920),0,0);c.restore()
def lands():
    w=json.load(open('/home/claude/ti/package/land-50m.json')); sx,sy=w['transform']['scale']; tx_,ty=w['transform']['translate']; A=[]
    for a in w['arcs']:
        x=y=0;o=[]
        for p in a: x+=p[0];y+=p[1];o.append((x*sx+tx_,y*sy+ty))
        A.append(o)
    R=[]
    for g in w['objects']['land']['geometries']:
        for pol in (g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]):
            o=[]
            for i in pol[0]: o+= A[i] if i>=0 else A[~i][::-1]
            if max(p[0] for p in o)-min(p[0] for p in o)>300: o=[(p[0]+360 if p[0]<-60 else p[0],p[1]) for p in o]
            xs=[p[0] for p in o]
            if max(xs)-min(xs)>1.2: R.append(o)
    return R
def globe(c,X,Y,R,rot,tilt=0):
    ell(c,X,Y,R,R,hx('2374c6'),0);c.save();c.new_path();c.arc(X,Y,R,0,2*pi);c.clip();c.new_path()
    for o in cache('lnd',lands):
        o=o[::max(1,int(140/max(R,1)))] if R<140 else o;pts=[];vis=False
        for a,b in o:
            a=(a*pi/180-rot);b=b*pi/180;z=cos(b)*cos(a);x=cos(b)*sin(a);y=sin(b)
            y,z=y*cos(tilt)-z*sin(tilt),y*sin(tilt)+z*cos(tilt)
            if z<0: n=math.hypot(x,y) or 1;x/=n;y/=n
            else: vis=True
            pts.append((X+R*x,Y-R*y))
        if vis and len(pts)>3: c.move_to(*pts[0]);[c.line_to(*p) for p in pts[1:]];c.close_path()
    c.set_source_rgb(*hx('49b265'));c.fill();g=C.RadialGradient(X-R*.4,Y-R*.4,R*.2,X,Y,R*1.05);g.add_color_stop_rgba(0,1,1,1,.22);g.add_color_stop_rgba(.5,0,0,0,0);g.add_color_stop_rgba(1,0,0,.08,.75);c.set_source(g);c.paint();c.restore()
class Cap:
    def __init__(s,J,CY): s.J=J;s.CY=CY;s.k={}
    def draw(s,c,t,i):
        cap=s.J['cap']
        for n,(a,b,st) in enumerate(cap):
            nx=cap[n+1][0] if n+1<len(cap) else 1e9
            if a<=t<min(b,nx):
                if n not in s.k:
                    def f(k,st=st):
                        LN=[];on=False
                        for ln in st.split('|'):
                            seg=[]
                            for j,p in enumerate(ln.split('*')):
                                if j>0:on=not on
                                if p:seg.append((p,on))
                            LN.append(seg)
                        k.select_font_face(F,0,1);k.set_font_size(100);ad=lambda p:k.text_extents(p)[4];m=max(sum(ad(p) for p,_ in g) for g in LN);z=min(100,100*940/m)
                        for j,g in enumerate(LN):
                            k.set_font_size(z);x=540-sum(ad(p) for p,_ in g)/2;y=160+(j-(len(LN)-1)/2)*z*1.14+z*.35
                            for ps in(0,1):
                                xx=x
                                for p,o in g:
                                    k.new_path();k.move_to(xx,y);k.text_path(p)
                                    if ps==0:k.set_source_rgb(.02,.02,.05);k.set_line_width(24);k.set_line_join(1);k.stroke()
                                    else:k.set_source_rgb(*(YE if o else (1,1,1)));k.fill()
                                    xx+=ad(p)
                    s.k[n]=surf(1080,320,f)
                z=.78+.22*back((t-a)/.13) if n else 1;c.save();c.translate(540,s.CY[i]);c.scale(z,z);blit(c,s.k[n],-540,-160);c.restore();return
def mkframe(J,SC,CY):
    TL=J['tl'];cp=Cap(J,CY);J['cap'][0][0]=0.0
    def frame(t):
        i=max(j for j in range(len(TL)) if TL[j]['a']<=t+1e-3);l=max(0,t-TL[i]['a']);a=SC[i](t,l,TL[i]['d']);c=C.Context(cs(a))
        if i and l<.12: c.set_source_rgba(1,1,1,.3*(1-l/.12));c.paint()
        cp.draw(c,t,i);return a
    return frame
def ctf(J):
    TL=J['tl']
    def ct_(i,w):
        for a,b,s in J['cap']:
            if a>=TL[i]['a']-.01 and w in s.replace('*',''): return a-TL[i]['a']
        raise KeyError(w)
    return ct_
