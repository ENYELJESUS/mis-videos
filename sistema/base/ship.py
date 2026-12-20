import sys; sys.path.append('/home/claude/v')
from lib import *
import json
import os as _os
_p='/home/claude/ti/tl.json'
J=json.load(open(_p)) if _os.path.exists(_p) else dict(tl=[],cap=[],T=0)
TL=J['tl']; T=J['T']
F='Inter Display Black'; SE='Lora'
def surf(w,h,fn,a=True):
    s=C.ImageSurface(C.FORMAT_ARGB32 if a else C.FORMAT_RGB24,w,h); fn(C.Context(s)); return s
_c={}
def cache(k,f):
    if k not in _c: _c[k]=f()
    return _c[k]
def blit(c,s,x=0,y=0,al=1):
    c.set_source_surface(s,x,y); c.get_source().set_filter(C.FILTER_BILINEAR); c.paint_with_alpha(al) if al<1 else c.paint()
def vg(c,stops,y0=0,y1=1920):
    g=C.LinearGradient(0,y0,0,y1); [g.add_color_stop_rgb(o,*hx(h)) for o,h in stops]; c.set_source(g); c.rectangle(-400,y0-400,1900,y1-y0+800); c.fill()
def P(c,p,col,w=0,sc=None):
    c.new_path(); c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.set_source_rgba(*col); c.fill()
def Rc(c,x,y,w,h,col): c.rectangle(x,y,w,h); c.set_source_rgba(*col); c.fill()
# barco: unidades 1000=eslora, proa +x, flotacion y=0. Superficie 2.2x
S0=2.2; OX,OY=560,340
def draw_ship(c,mode):
    day=mode=='day'; lit=mode=='lit'
    k={'day':1,'lit':.42,'dark':.2,'sil':.0}[mode]; tint=(1,1,1) if day else (.75,.85,1.15)
    def q(h,a=1): v=hx(h); return tuple(min(1,v[i]*k*tint[i]) for i in range(3))+(a,)
    hull=[(-505,-80),(-496,-48),(-474,-6),(-462,6),(-452,50),(462,50),(478,30),(488,0),(503,-98),(400,-86),(250,-80),(-300,-78)]
    c.save(); c.new_path(); c.move_to(*hull[0]); [c.line_to(*p) for p in hull[1:]]; c.close_path(); c.clip()
    g=C.LinearGradient(0,-98,0,10); a,b=q('2c3038'),q('101216'); g.add_color_stop_rgb(0,*a[:3]); g.add_color_stop_rgb(1,*b[:3]); c.set_source(g); c.paint()
    Rc(c,-520,6,1040,60,q('8e2f2a')); Rc(c,-520,3,1040,3,q('d8d8d8'))
    P(c,[(-510,-82),(-300,-79),(250,-81),(400,-87),(510,-100),(510,-88),(400,-76),(250,-70),(-300,-68),(-510,-71)],q('f0ece2')); line(c,[(-510,-69),(-300,-66),(250,-68),(400,-74),(510,-86)],1.6,q('d2a23c')[:3])
    for x in range(-460,470,40): line(c,[(x,-66),(x,50)],.5,(0,0,0,.35))
    c.restore()
    W=(1,.86,.5) if lit else (q('20242c')[:3] if day else (.03,.04,.06))
    for y,st in((-54,13),(-38,13),(-22,17)):
        x=-455
        while x<450: ell(c,x,y,1.9,1.9,W,0); x+=st
    # superestructura
    Rc(c,-310,-110,580,32,q('f4f0e6')); Rc(c,-285,-136,520,26,q('faf6ec')); Rc(c,222,-146,26,12,q('faf6ec')); Rc(c,-420,-98,70,20,q('f4f0e6')); Rc(c,-316,-112,592,3,q('c9b48a')); Rc(c,-291,-138,532,3,q('c9b48a'))
    for x in range(-302,262,11): Rc(c,x,-103,6,12,W+(1,))
    for x in range(-276,228,9): Rc(c,x,-129,5,10,W+(1,))
    for x in range(-412,-356,10): Rc(c,x,-93,5,8,W+(1,))
    Rc(c,225,-143,20,5,W+(1,))
    for x in list(range(-268,-180,24))+list(range(120,212,24)): P(c,[(x,-146),(x+19,-146),(x+16,-139),(x+3,-139)],q('ffffff')); line(c,[(x,-150),(x,-139)],1,q('888888')[:3])
    # chimeneas
    for x in(-215,-95,25,145):
        P(c,[(x-20,-138),(x+20,-138),(x+10,-252),(x-30,-252)],q('d99a3e')); P(c,[(x-28,-232),(x+12,-232),(x+10,-252),(x-30,-252)],q('17181c')); P(c,[(x+6,-138),(x+20,-138),(x+10,-252),(x-2,-252)],(0,0,0,.18))
        ell(c,x-10,-252,20,4,q('2a2b30')[:3],0); line(c,[(x-24,-250),(x-60,-138)],.7,(0,0,0,.4)); line(c,[(x+8,-250),(x+44,-138)],.7,(0,0,0,.4))
    m=q('a07040')[:3]; line(c,[(345,-84),(332,-305)],4,m); line(c,[(-385,-80),(-398,-300)],4,m); ell(c,338,-190,7,8,m,0)
    for a,b in(((332,-305),(-398,-300)),((332,-303),(498,-98)),((332,-303),(240,-138)),((-398,-298),(-500,-80)),((-398,-298),(-300,-112))): line(c,[a,b],.8,(0,0,0,.55) if day else (.5,.55,.65,.35))
    line(c,[(-503,-82),(-510,-125)],2,m)
def ship(mode):
    def f(c): c.scale(S0,S0); c.translate(OX,OY); draw_ship(c,mode)
    return cache('ship'+mode,lambda:surf(int(1120*S0),int(420*S0),f))
def put_ship(c,mode,x,y,s,rot=0,al=1,clip=None,px=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.translate(-px,0)
    if clip: # (x0,x1) con borde roto
        a,b=clip; c.new_path(); j=[(0,-400),(0,-140),(9,-118),(-6,-98),(8,-76),(-8,-50),(10,-25),(-5,5),(7,30),(0,90)]
        if b is None: c.move_to(600,-400); [c.line_to(a+u,v) for u,v in j]; c.line_to(600,90)
        else: c.move_to(-600,-400); [c.line_to(b+u,v) for u,v in j]; c.line_to(-600,90)
        c.close_path(); c.clip()
    c.scale(1/S0,1/S0); blit(c,ship(mode),-OX*S0,-OY*S0,al); c.restore()
def sea(c,y,t,cols,amp=9,al=1,sp=1,n=5,h=1400):
    for i in range(n):
        yy=y+i*i*13+i*16; c.new_path(); c.move_to(-60,yy+h); A=amp*(1+.35*i)
        for x in range(-60,1150,30): c.line_to(x,yy+A*sin(x*.011/(1+.25*i)+t*(1.1+.2*i)*sp+i*2)+A*.45*sin(x*.027+t*1.7*sp+i))
        c.line_to(1140,yy+h); c.close_path(); c.set_source_rgba(*hx(cols[min(i,len(cols)-1)]),al); c.fill()
def smoke(c,x,y,t,s=1,col=(.25,.22,.22),n=16,wind=-1):
    for i in range(n):
        k=((t*.22+i/n)%1); ell(c,x+wind*k*420*s+12*sin(i*3+t),y-k*110*s-20*s*sin(k*3),(12+58*k)*s,(10+40*k)*s,(*col,.34*(1-k)),0)
def stars(seed=3,n=420,h=1200):
    def f(c):
        random.seed(seed)
        for i in range(n): r=random.choice((1.2,1.2,1.8,2.6)); ell(c,random.uniform(0,1300),random.uniform(0,h)**1,r,r,(1,1,1,random.uniform(.25,.95)),0)
    return cache(f'st{seed}{n}',lambda:surf(1300,h,f))
def vign():
    def f(c):
        g=C.RadialGradient(540,900,500,540,960,1250); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,.42); c.set_source(g); c.paint()
        g=C.LinearGradient(0,1350,0,1920); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,.45); c.set_source(g); c.paint()
    return cache('vg',lambda:surf(W,H,f))
def tx(c,s,x,y,z,col=(1,1,1),al=1,fam=F,sh=True,bold=1):
    c.select_font_face(fam,0,bold); c.set_font_size(z); e=c.text_extents(s)
    for d,cc in(((4,(0,0,0,.55*al)),) if sh else ())+((0,(*col,al)),): c.new_path(); c.move_to(x-e[2]/2-e[0]+d,y+d); c.text_path(s); c.set_source_rgba(*cc); c.fill()
def pers(c,x,y,s,col=(.05,.06,.09),hat=0,w=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    if w: P(c,[(-9,-44),(9,-44),(20,0),(-20,0)],(*col,1))
    else: rr(c,-11,-46,22,34,8,col,0); Rc(c,-10,-18,8,18,(*col,1)); Rc(c,2,-18,8,18,(*col,1))
    ell(c,0,-56,9,10,col,0)
    if hat==1: Rc(c,-8,-80,16,18,(*col,1)); Rc(c,-14,-65,28,4,(*col,1))
    if hat==2: ell(c,0,-64,17,6,col,0)
    if hat==3: ell(c,2,-63,11,5,col,0)
    c.restore()
def bote(c,x,y,s,n,seed=1,rot=0,col=(.93,.9,.84),dk=(.07,.08,.12)):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); random.seed(seed)
    for i in range(n): xx=-72+144*(i+.5)/n; ell(c,xx,-21+random.uniform(-3,3),8,9,dk,0); rr(c,xx-11,-13,22,24,7,dk,0)
    P(c,[(-100,-10),(100,-10),(78,26),(-78,26)],(*col,1)); line(c,[(-96,-2),(96,-2)],3,(0,0,0,.3)); line(c,[(-88,10),(88,10)],2,(0,0,0,.25)); c.restore()
