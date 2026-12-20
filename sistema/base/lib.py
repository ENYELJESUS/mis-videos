import cairocffi as C, math, random, numpy as np, soundfile as sf
from math import sin,cos,pi
W,H,FPS=1080,1920,30
INK=(.13,.08,.11)
def hx(s): return tuple(int(s[i:i+2],16)/255 for i in(0,2,4))
def cl(x,a=0,b=1): return max(a,min(b,x))
def ease(x): x=cl(x); return x*x*(3-2*x)
def lerp(a,b,k): return a+(b-a)*k
def lp(p,q,k): return (lerp(p[0],q[0],k),lerp(p[1],q[1],k))
def back(x): x=cl(x); return 1+2.7*(x-1)**3+1.7*(x-1)**2
def fs(c,col,w=7):
    c.set_source_rgba(*col)if len(col)==4 else c.set_source_rgb(*col)
    if w: c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(w); c.set_line_join(1); c.stroke()
    else: c.fill()
def ell(c,x,y,rx,ry,col,w=7,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(rx,ry); c.new_path(); c.arc(0,0,1,0,2*pi); c.restore(); fs(c,col,w)
def poly(c,p,col,w=7,sm=False):
    c.new_path(); n=len(p)
    if sm:
        m=[((p[i][0]+p[(i+1)%n][0])/2,(p[i][1]+p[(i+1)%n][1])/2) for i in range(n)]
        c.move_to(*m[-1]); cur=m[-1]
        for i in range(n):
            q=p[i];e=m[i]
            c.curve_to(cur[0]+2/3*(q[0]-cur[0]),cur[1]+2/3*(q[1]-cur[1]),e[0]+2/3*(q[0]-e[0]),e[1]+2/3*(q[1]-e[1]),*e); cur=e
    else:
        c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]
    c.close_path(); fs(c,col,w)
def rr(c,x,y,w,h,r,col,lw=7):
    c.new_path(); c.arc(x+w-r,y+r,r,-pi/2,0); c.arc(x+w-r,y+h-r,r,0,pi/2); c.arc(x+r,y+h-r,r,pi/2,pi); c.arc(x+r,y+r,r,pi,1.5*pi); c.close_path(); fs(c,col,lw)
def line(c,p,w,col):
    c.new_path(); c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]
    c.set_line_width(w); c.set_line_cap(1); c.set_line_join(1); c.set_source_rgba(*col)if len(col)==4 else c.set_source_rgb(*col); c.stroke()
def limb(c,p,w,col): line(c,p,w+14,INK); line(c,p,w,col)
def ik(a,b,l1,l2,bend):
    dx,dy=b[0]-a[0],b[1]-a[1]; d=max(1,math.hypot(dx,dy)); k=min(d,(l1+l2)*.999)
    b=(a[0]+dx/d*k,a[1]+dy/d*k); A=math.acos(cl((l1*l1+k*k-l2*l2)/(2*l1*k),-1,1)); g=math.atan2(dy,dx)+bend*A
    return (a[0]+cos(g)*l1,a[1]+sin(g)*l1),b
def text(c,s,x,y,size,col,out=None,ow=10,fam='Inter Display Black'):
    c.select_font_face(fam,0,1); c.set_font_size(size); e=c.text_extents(s); c.new_path(); c.move_to(x-e[2]/2-e[0],y); c.text_path(s)
    if out: c.set_source_rgb(*out); c.set_line_width(ow); c.set_line_join(1); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill()
def grad(c,x,y,w,h,a,b):
    g=C.LinearGradient(0,y,0,y+h); g.add_color_stop_rgb(0,*a); g.add_color_stop_rgb(1,*b); c.set_source(g); c.rectangle(x,y,w,h); c.fill()
def glow(c,x,y,r,col,a):
    g=C.RadialGradient(x,y,0,x,y,r); g.add_color_stop_rgba(0,*col,a); g.add_color_stop_rgba(1,*col,0); c.set_source(g); c.rectangle(x-r,y-r,2*r,2*r); c.fill()
import os as _o
_a,_sr=sf.read('/home/claude/a.wav') if _o.path.exists('/home/claude/a.wav') else (np.zeros(16000),16000)
def env(t):
    i=int(t*_sr); s=_a[max(0,i-400):i+400]; return float(np.sqrt((s**2).mean())) if len(s) else 0
# ---------- personajes
K={
'chema':dict(skin=hx('9c8778'),lite=hx('e2cdb5'),hip=-350,sh=-630,sw=58,lw=50,aw=32,al=150,hy=-775,hs=1.0,pant=hx('5b86b5'),shoe=hx('26262e')),
'abue':dict(skin=hx('a8988c'),lite=hx('e6d3bf'),hip=-190,sh=-430,sw=85,lw=44,aw=44,al=115,hy=-570,hs=.98,pant=hx('a8988c'),shoe=hx('6b3a4a')),
'pig':dict(skin=hx('f29a93'),lite=hx('ffbdb2'),hip=-210,sh=-450,sw=120,lw=92,aw=58,al=112,hy=-570,hs=1.05,pant=hx('6b4630'),shoe=hx('3c241a')),
'deer':dict(skin=hx('d9803c'),lite=hx('fbe3c4'),hip=-330,sh=-580,sw=72,lw=56,aw=42,al=135,hy=-720,hs=.92,pant=hx('2b3044'),shoe=hx('1b1b22')),
'hippo':dict(skin=hx('b08a94'),lite=hx('d9aeb0'),hip=-310,sh=-690,sw=190,lw=120,aw=108,al=165,hy=-825,hs=1.12,pant=hx('7a2bb5'),shoe=hx('3a1a55')),
'ram':dict(skin=hx('efe2cf'),lite=hx('fff6e6'),hip=-370,sh=-660,sw=100,lw=66,aw=62,al=150,hy=-800,hs=.98,pant=hx('23212b'),shoe=hx('111116'))}
def eye(c,x,y,rx,ry,look,lid,skin,blink):
    ell(c,x,y,rx,ry,(1,1,1),6)
    c.save(); c.translate(x,y); c.scale(rx-2,ry-2); c.new_path(); c.arc(0,0,1,0,2*pi); c.restore(); c.save(); c.clip()
    ell(c,x+look[0]*rx*.4,y+look[1]*ry*.4,rx*.42,ry*.42,(.1,.07,.1),0); ell(c,x+look[0]*rx*.4+4,y+look[1]*ry*.4-6,5,5,(1,1,1),0)
    L=1 if blink else lid
    if L>0:
        yy=y-ry+2*ry*L; c.rectangle(x-rx,y-ry-4,2*rx,yy-y+ry+4); c.set_source_rgb(*[v*.85 for v in skin]); c.fill(); line(c,[(x-rx,yy),(x+rx,yy)],6,INK)
    c.restore()
def head(c,k,m,blink,brow,look,lid,ear,t):
    d=K[k]; s,l=d['skin'],d['lite']; hair=hx('2e2226')
    def ea(x,y,a,L=185,w=34,inn=hx('d98f8c')):
        c.save(); c.translate(x,y); c.rotate(a); poly(c,[(-w*.6,10),(-w*1.3,-L*.5),(0,-L*1.12),(w*1.3,-L*.5),(w*.6,10)],s,7,True); poly(c,[(-w*.2,-15),(-w*.6,-L*.5),(0,-L*.9),(w*.6,-L*.5),(w*.2,-15)],inn,0,True); c.restore()
    by=-82-max(0,brow)*8
    if k in('chema','abue'):
        e=ear+.05*sin(t*5); ea(-48,-62,lerp(-.35,-2.5,e)); ea(0,-74,lerp(.1,-2.0,e) if k=='chema' else lerp(.1,-2.2,e))
        if k=='chema': poly(c,[(-88,10),(-118,-20),(-88,-35),(-108,-75),(-66,-70),(-70,-128),(-28,-88),(-12,-142),(14,-88),(48,-122),(44,-70)],hair,7)
        ell(c,0,0,88,92,s)
        ell(c,92,64+m*40,66,28,[v*.9 for v in l],7,.12+m*.2)
        if m>.06: poly(c,[(35,45),(150,48),(140,62+m*46),(60,70+m*44)],hx('5a1420'),5,True); ell(c,98,66+m*38,30,10+6*m,hx('e0606a'),0); rr(c,78,52,64,13+9*m,5,(1,1,.95),4)
        ell(c,100,22,92,52,l); ell(c,150,4,9,13,INK,0,.3); ell(c,116,0,8,12,INK,0,.3)
        eye(c,14,-34,32,38,look,lid,s,blink); eye(c,74,-38,26,34,look,lid,s,blink)
        if k=='abue':
            for a,b,r in((14,-34,44),(80,-38,38)): c.new_path(); c.arc(a,b,r,0,2*pi); c.set_source_rgb(*hx('7a2432')); c.set_line_width(9); c.stroke()
            line(c,[(-30,-38),(-80,-48)],9,hx('7a2432'))
            for x,y in((-88,-30),(-80,-82),(-38,-116),(14,-124),(62,-106)): ell(c,x,y,33,29,hx('e8439a'),6); ell(c,x,y,14,12,hx('7c1d55'),0)
    elif k=='pig':
        poly(c,[(-95,-50),(-140,-120),(-50,-100)],s); poly(c,[(60,-85),(110,-135),(112,-60)],s)
        ell(c,0,0,125,108,s); ell(c,-15,62,14,10,hx('e87f80'),0)
        if m>.06: ell(c,62,74,34,8+30*m,hx('5a1420'),6); ell(c,62,82+14*m,20,4+9*m,hx('e0606a'),0)
        else: line(c,[(30,76),(62,70),(95,74)],7,INK)
        ell(c,90,22,56,42,l); ell(c,76,22,9,14,INK,0); ell(c,108,22,9,14,INK,0)
        eye(c,12,-32,29,34,look,lid,s,blink); eye(c,76,-38,26,31,look,lid,s,blink)
        c.new_path(); c.arc(-5,-58,112,pi,0); c.close_path(); fs(c,hx('cc2a34')); rr(c,-175,-74,95,22,10,hx('9d1c26')); by-=2
    elif k=='deer':
        for q in(-1,1):
            x=-8+q*42; limb(c,[(x,-70),(x+q*34,-150),(x+q*20,-225)],13,hx('b98a5a')); limb(c,[(x+q*28,-140),(x+q*75,-185)],11,hx('b98a5a')); limb(c,[(x+q*27,-180),(x+q*62,-230)],10,hx('b98a5a'))
        ea(-62,-40,-1.25+.1*ear,110,28); ea(52,-62,.95,95,24)
        ell(c,0,0,84,90,s); ell(c,78,62+m*36,50,22,l,7,.15+m*.2)
        if m>.06: poly(c,[(35,45),(125,46),(115,60+m*42),(52,66+m*40)],hx('5a1420'),5,True); rr(c,70,50,46,10+8*m,5,(1,1,.95),4)
        ell(c,82,24,72,40,l); ell(c,140,8,19,15,hx('241a1e'),5)
        eye(c,12,-32,31,38,look,lid,s,blink); eye(c,70,-36,25,33,look,lid,s,blink)
    elif k=='hippo':
        ell(c,-62,-78,26,30,s); ell(c,50,-86,24,28,s); ell(c,0,0,105,92,s)
        ell(c,88,108+m*46,120,48,[v*.88 for v in s],7,.06+m*.15)
        if m>.06: poly(c,[(-20,80),(195,82),(185,110+m*55),(10,118+m*50)],hx('5a1420'),5,True); ell(c,92,118+m*40,52,12+9*m,hx('e0606a'),0)
        rr(c,28,92,28,24+14*m,8,(1,1,.9),5); rr(c,140,92,28,24+14*m,8,hx('ffd24a'),5)
        ell(c,95,50,142,72,s); ell(c,160,18,16,12,INK,0); ell(c,95,14,16,12,INK,0)
        for a,b in((60,60),(90,78),(130,66),(165,74)): ell(c,a,b,4,4,hx('7d5c66'),0)
        eye(c,0,-42,26,27,look,lid,s,blink); eye(c,60,-46,23,25,look,lid,s,blink); by+=4
    else:
        ea(-58,-10,-1.9,95,22)
        ell(c,0,0,80,94,s); poly(c,[(50,80+m*36),(105,84+m*40),(88,170+m*36),(60,150+m*36)],l,6,True); ell(c,70,64+m*38,50,24,l,7,.12+m*.2)
        if m>.06: poly(c,[(28,46),(118,48),(108,62+m*42),(45,68+m*42)],hx('5a1420'),5,True); rr(c,60,52,50,10+9*m,5,(1,1,.95),4)
        ell(c,72,24,70,44,l); ell(c,122,10,8,11,INK,0,.3); ell(c,96,6,7,10,INK,0,.3)
        eye(c,10,-34,28,34,look,lid,s,blink); eye(c,66,-38,23,31,look,lid,s,blink)
        for wd,co in((56,INK),(42,hx('c89a62'))):
            P=[(-30+(98-i*2.05)*cos(-1.35-i*.17)-26,-18+(98-i*2.05)*sin(-1.35-i*.17)) for i in range(33)]; line(c,P,wd,co)
        for i in range(2,31,3):
            a=-1.35-i*.17; r=98-i*2.05; q=lambda z:(-56+(r+z)*cos(a),-18+(r+z)*sin(a)); line(c,[q(-15),q(15)],5,hx('8a6236'))
    b=brow
    if k!='abue' or 1:
        o=0 if k!='abue' else -2
        line(c,[(-18,by+10+o-b*-0+(-14 if b<0 else 8*b*-1)),(42,by+12+o+(16 if b<0 else -4))],15,hair if k not in('hippo','ram') else hx('3a2a2e'))
        line(c,[(62,by+8+o+(14 if b<0 else -6)),(104,by+8+o+(-12 if b<0 else 4))],14,hair if k not in('hippo','ram') else hx('3a2a2e'))
def hand(c,p,k,fist=True):
    d=K[k]; r=d['aw']*.72+6; ell(c,p[0],p[1],r,r,hx('5d4a45') if k in('chema','abue','deer') else d['skin'],7)
def ch(c,k,x,y,s=1,flip=False,t=0,m=0,hl=None,hr=None,fl=None,fr=None,sq=0,brow=0,look=(.4,0),lid=.0,ear=0,tilt=0,lean=0,hold=None,legs=True,hbend=(-1,1)):
    d=K[k]; c.save(); c.translate(x,y); c.scale(-s if flip else s,s)
    o=sum(map(ord,k)); bob=3*sin(t*3.2+o); hip=d['hip']+sq; sh=d['sh']+sq+bob; sw=d['sw']; al=d['al']
    blink=((t+o*.37)%2.9)<.12
    fl=fl or(-sw*.75,0); fr=fr or(sw*.75,0); hl=hl or(-sw-45,hip+20+bob); hr=hr or(sw+45,hip+20+bob)
    c.save(); c.translate(0,0); c.scale(1,1)
    if legs: ell(c,0,6,sw*2.1,22,(0,0,0,.25),0)
    lx=lean
    SL=(-sw+lx,sh+14); SR=(sw+lx,sh+14)
    sleeve={'pig':hx('f2c230'),'deer':hx('f4f1ea'),'ram':hx('c21f35'),'abue':hx('7b6073')}.get(k)
    def arm(S,h,b):
        e,h2=ik(S,h,al,al,b); limb(c,[S,e,h2],d['aw'],sleeve if k in('deer','ram') else d['skin'])
        if k in('pig','abue'): limb(c,[S,lp(S,e,.75)],d['aw']+14,sleeve)
        if k=='hippo': ell(c,*lp(S,e,.45),72,66,d['skin'],7); line(c,[lp(e,h2,.72),lp(e,h2,.86)],d['aw']+10,hx('1d1a22'))
        hand(c,h2,k); return h2
    if k=='chema': c.new_path(); c.move_to(-40,hip-10); c.curve_to(-120,hip,-130,hip+120,-100+12*sin(t*4),hip+170); c.set_source_rgb(*INK); c.set_line_width(14); c.set_line_cap(1); c.stroke(); ell(c,-100+12*sin(t*4),hip+185,14,30,INK,0)
    arm(SL,hl,hbend[0])
    if legs:
        L=(-d['hip']-26)/2*1.006
        for q,f in((-1,fl),(1,fr)):
            hp=(q*sw*.55,hip); kn,ft=ik(hp,(f[0],f[1]-26),L,L,-1); limb(c,[hp,kn,(ft[0],ft[1]-d['lw']/2+22)],d['lw'],d['skin'] if k=='hippo' else d['pant'])
            if k=='chema': rr(c,kn[0]-24,kn[1]-26,48,50,8,hx('3d4b5e'),5); line(c,[(kn[0]-14,kn[1]-4),(kn[0]+14,kn[1]-4)],4,hx('8a97a8'))
            rr(c,ft[0]-d['lw']*.62,ft[1]-12,d['lw']*.62+d['lw']*.5+38,36,16,d['shoe'],7); 
            if k in('chema','hippo'): rr(c,ft[0]-d['lw']*.62,ft[1]+12,d['lw']*.62+d['lw']*.5+38,14,6,(1,1,1),5)
    # torso
    if k=='chema':
        limb(c,[(lx,sh+20),(lx+14,d['hy']+sq+60+bob)],44,d['skin'])
        poly(c,[(-sw+14+lx,sh-6),(-22+lx,sh+46),(22+lx,sh+46),(sw-14+lx,sh-6),(sw+6+lx,sh+70),(50,hip-90),(62,hip+20),(30,hip+12),(8,hip+24),(-24,hip+10),(-62,hip+20),(-50,hip-90),(-sw-6+lx,sh+70)],hx('7d8a3c'),7); line(c,[(-28,hip-70),(-8,hip-58)],5,hx('5a6428')); line(c,[(18,sh+130),(36,sh+124)],5,hx('5a6428'))
    elif k=='pig':
        ell(c,0,(hip+sh)/2+20,172,172,(1,.98,.94)); 
        for q in(-1,1): poly(c,[(q*60,sh-25),(q*130,sh+10),(q*190,(hip+sh)/2+30),(q*160,hip+40),(q*88,hip+50),(q*70,sh+90)],hx('f2c230'),7)
        rr(c,-120,hip+28,240,26,8,hx('3c241a'),6); rr(c,-18,hip+26,36,30,5,hx('e0b040'),5)
    elif k=='abue':
        poly(c,[(-80,sh-10),(80,sh-10),(120,hip-60),(185,hip+110),(-185,hip+110),(-120,hip-60)],hx('7b6073')); poly(c,[(-55,sh+30),(55,sh+30),(75,hip-70),(125,hip+85),(-125,hip+85),(-75,hip-70)],hx('b14bc4'))
        for a,b in((-30,90),(35,120),(-60,220),(10,200),(70,250),(-85,300),(-15,290),(50,315)):
            for i in range(5): ell(c,a+11*cos(i*1.257),sh+b+11*sin(i*1.257),7,7,(1,1,1),0)
            ell(c,a,sh+b,6,6,hx('ffd24a'),0)
        line(c,[(-78,hip-72),(78,hip-72)],12,hx('8a2f9c'))
    elif k=='deer':
        limb(c,[(0,sh+10),(8,d['hy']+80+bob)],44,d['skin']); rr(c,-80,sh-12,160,hip-sh+40,34,hx('f4f1ea')); poly(c,[(-76,sh+4),(-30,sh),(0,sh+95),(30,sh),(76,sh+4),(74,hip+34),(-74,hip+34)],hx('27345a')); rr(c,18,sh+120,40,54,6,(1,1,1),5); ell(c,38,sh+138,9,9,hx('e08a4a'),0)
        for i in range(3): ell(c,0,sh+115+i*34,5,5,(1,1,1),0)
    elif k=='hippo':
        poly(c,[(-210,sh-20),(210,sh-20),(225,sh+110),(130,hip-40),(125,hip+70),(-125,hip+70),(-130,hip-40),(-225,sh+110)],d['skin'],7,True)
        poly(c,[(-120,sh-18),(-80,sh-22),(-50,sh+120),(50,sh+120),(80,sh-22),(120,sh-18),(150,sh+150),(112,hip-30),(128,hip+110),(14,hip+92),(0,hip+70),(-14,hip+92),(-128,hip+110),(-112,hip-30),(-150,sh+150)],d['pant'],7)
    else:
        poly(c,[(-105,sh-8),(105,sh-8),(98,hip+55),(-98,hip+55)],hx('c21f35')); poly(c,[(-38,sh-10),(38,sh-10),(20,hip+40),(-20,hip+40)],hx('1d1a22'),5)
        random.seed(4)
        for i in range(60):
            a=random.uniform(-92,92); b=random.uniform(sh+10,hip+45)
            if abs(a)>44: ell(c,a,b,3.5,3.5,(1,.75,.75,.35+.6*abs(sin(t*5+i))),0)
    hy=d['hy']+sq+bob
    c.save(); c.translate(lx+(14 if k!='hippo' else 20),hy+(0)); c.rotate(tilt+.02*sin(t*2.3+o)-m*.07); c.scale(d['hs'],d['hs']); head(c,k,m,blink,brow,look,lid,ear,t); c.restore()
    if k=='hippo':
        for i in range(15):
            a=pi*(i+.5)/15; ell(c,-112*cos(a),sh+70+96*sin(a),17,13,hx('ffcc33'),5,a)
    if hold: hold(c,hr)
    arm(SR,hr,hbend[1]); c.restore(); c.restore()
def mic(c,h): limb(c,[(h[0],h[1]+30),(h[0]+12,h[1]-50)],16,hx('2a2a30')); ell(c,h[0]+16,h[1]-72,27,30,hx('e9b93a'),7)
# ---------- decorado
def bg(fn,w=1300,h=2080):
    s=C.ImageSurface(C.FORMAT_RGB24,w,h); c=C.Context(s); c.translate((w-W)/2 if w<1400 else 110,80); fn(c); return s,((w-W)/2 if w<1400 else 110)
def put(c,b,dx=0): c.set_source_surface(b[0],-b[1]+dx,-80); c.get_source().set_filter(C.FILTER_BILINEAR); c.paint()
def sky(c,a='3fa4e8',b='c8ecff',w=2600): grad(c,-200,-100,w,1600,hx(a),hx(b))
def cloud(c,x,y,s=1):
    for a,b,r in((-70,10,45),(-20,-15,60),(45,-5,52),(90,14,36)): ell(c,x+a*s,y+b*s,r*s,r*s*.75,(1,1,1,.9),0)
def picado(c,y,x0=-150,x1=1250,sag=50):
    n=int((x1-x0)/95); cols=['e8439a','2fb573','ffcc33','3b82e0','f2662e']
    f=lambda x:y+sag*(1-((x-(x0+x1)/2)/((x1-x0)/2))**2)
    line(c,[(x0+i*(x1-x0)/40,f(x0+i*(x1-x0)/40)) for i in range(41)],5,hx('5a4a40'))
    for i in range(n):
        x=x0+20+i*95; yy=f(x+35); poly(c,[(x,yy),(x+72,yy),(x+72,yy+70),(x+54,yy+84),(x+36,yy+70),(x+18,yy+84),(x,yy+70)],hx(cols[i%5]),0)
        for a,b in((20,24),(52,24),(36,46)): ell(c,x+a,yy+b,7,7,(1,1,1,.75),0)
def ground(c,y,a='d8b98e',b='b08a5e',w=2600): grad(c,-200,y,w,1300,hx(a),hx(b)); line(c,[(-200,y),(w,y)],7,INK)
def window(c,x,y,w=190,h=230):
    rr(c,x,y,w,h,6,hx('33415a'))
    for i in range(1,5): line(c,[(x+i*w/5,y),(x+i*w/5,y+h)],7,INK)
    line(c,[(x,y+h/2),(x+w,y+h/2)],7,INK)
    rr(c,x-14,y+h+4,w+28,22,6,hx('a8683e'))
    for i in range(3): ell(c,x+35+i*60,y+h-34,32,26,hx('3c8a3e'),5); ell(c,x+25+i*60,y+h-46,11,11,hx('e8323c'),0); ell(c,x+48+i*60,y+h-38,11,11,hx('e8323c'),0); rr(c,x+12+i*60,y+h-22,46,30,6,hx('c8643a'),5)
def banner(c,y=110,s=1,sub='$50,000',arm=True):
    c.save(); c.translate(540,y); c.scale(s,s); poly(c,[(-430,0),(430,0),(415,330),(0,355),(-415,330)],hx('4a2382'),9); text(c,'EL MÁS FUERTE',0,108,94,(1,1,1),INK,16); text(c,'DEL RANCHO',0,202,84,hx('ffcc33'),INK,16); rr(c,-235,228,470,98,16,hx('d0202e'),8); text(c,sub,0,309,86,hx('ffe04a'),INK,12); c.restore()
def crowd(c,y0,y1,night=False,seed=1):
    random.seed(seed); pal=['b98a6a','8a6a5a','d9a07a','7a6a7a','c98a8a','a8988c']
    y=y0
    while y<y1:
        for x in range(-140,1260,62):
            xx=x+random.uniform(-12,12); co=[v*(.55 if night else .85) for v in hx(random.choice(pal))]; sh=[v*(.5 if night else .8) for v in hx(random.choice(['e8439a','2fb573','ffcc33','3b82e0','f2662e','ffffff']))]
            ell(c,xx,y+44,30,30,sh,0); ell(c,xx,y,21,23,co,0); ell(c,xx-15,y-20,7,10,co,0); ell(c,xx+15,y-20,7,10,co,0)
        y+=58
def fence(c,y,n=3):
    for i in range(n): rr(c,-200,y+i*62,1500,26,8,hx('9a6a42'),6)
    for x in range(-120,1300,230): rr(c,x,y-25,34,n*62+30,8,hx('7e5432'),6)
def hay(c,x,y,s=1):
    rr(c,x,y,190*s,110*s,14,hx('e8bb4e'))
    for i in range(6): line(c,[(x+20*s+i*28*s,y+20*s),(x+30*s+i*28*s,y+45*s)],4,hx('b98a2a'))
    line(c,[(x+60*s,y),(x+60*s,y+110*s)],6,hx('9a6a2a')); line(c,[(x+130*s,y),(x+130*s,y+110*s)],6,hx('9a6a2a'))
def sink(c,x,y,s=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); poly(c,[(-130,-75),(130,-75),(112,85),(-112,85)],hx('b4b2ac')); poly(c,[(-150,-110),(150,-110),(135,-60),(-135,-60)],hx('cfcdc6'))
    for i in range(6): line(c,[(-90+i*36,-40),(-84+i*33,20)],7,hx('8c8a84'))
    limb(c,[(95,-112),(95,-150),(62,-150),(62,-132)],10,hx('c8a040')); line(c,[(80,-160),(112,-160)],12,hx('cc2a34')); c.restore()
def poster(c,x,y,s=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); rr(c,-130,-210,260,420,8,hx('c81f2c')); text(c,'TORNEO',0,-145,58,hx('ffe04a'),INK,10); text(c,'EL MÁS FUERTE',0,-100,30,(1,1,1),INK,6)
    rr(c,-100,-72,200,92,6,hx('7a3424'),6); text(c,'30 TON',0,-10,46,hx('ffcc33')); ell(c,-60,28,17,17,INK,0); ell(c,60,28,17,17,INK,0); text(c,'PREMIO',0,92,38,(1,1,1),INK,6); text(c,'$50,000',0,158,60,hx('ffe04a'),INK,10); c.restore()
def wagon(c,x,y,w,h):
    poly(c,[(x-w/2,y-h),(x+w/2,y-h),(x+w/2-12,y),(x-w/2+12,y)],hx('7a3a26'),9)
    for i in range(1,8): line(c,[(x-w/2+i*w/8,y-h+10),(x-w/2+i*w/8,y-8)],7,hx('5c2818'))
    rr(c,x-w/2-14,y-h-20,w+28,38,8,hx('5c2818'),8)
