import sys;sys.path[:0]=['/home/claude']
from cm import *
J=json.load(open('/home/claude/sah/tl.json'));TL=J['tl'];T=J['T'];ct_=ctf(J)
WH=(1,1,1);SAND=hx('e8b86a');SAND2=hx('c98a42');DUST=hx('d9a05a');GR=hx('2f8a3e');GR2=hx('1d5e2a');GR3=hx('4fb35a');SOIL=hx('7a5232');SKY=hx('8fc8f0');PH=hx('ff8a3d');CYAN=hx('9fdcff')
def ilu(c): tx(c,'(ilustración)',890,1235,32,WH,.7,sh=True)
def proj(lon,lat,X,Y,R,rot,tilt):
    a=lon*pi/180-rot;b=lat*pi/180;z=cos(b)*cos(a);x=cos(b)*sin(a);y=sin(b)
    y,z=y*cos(tilt)-z*sin(tilt),y*sin(tilt)+z*cos(tilt);return X+R*x,Y-R*y
def space(c,t): starbg(c,t,4)
def dunes(c,t,y0=900,h=1300):
    vg(c,[(0,'f6c27a'),(1,'ffe8b8')],0,y0)
    glow(c,820,300,260,(1,.95,.7),.9);ell(c,820,300,80,80,hx('fff3c8'),0)
    for k,(yy,col,amp) in enumerate(((y0,'e0a85a',60),(y0+120,'d29448',80),(y0+260,'c27e38',90))):
        pts=[(-20,1930)]+[(x,yy-amp*abs(sin(x/260+k*1.7))) for x in range(-20,1120,20)]+[(1100,1930)]
        poly(c,pts,hx(col),0)
def jungle(c,t,y0=900,seed=3,sc=1):
    vg(c,[(0,'9fd4f2'),(1,'e6f6ff')],0,y0+100)
    r=random.Random(seed)
    for row,(col,yy) in enumerate(((GR2,y0),(GR,y0+110),(GR3,y0+230))):
        for j in range(14):
            x=j*90-40+r.uniform(-30,30);w=r.uniform(90,150)*sc;yh=yy+r.uniform(-40,40)
            c.new_path();c.rectangle(x-8,yh,16,500);c.set_source_rgb(*hx('5a3a24'));c.fill()
            for q in range(3): ell(c,x+r.uniform(-40,40)*sc,yh-q*35*sc,w*(1-q*.2),w*.55*(1-q*.2),[v*(1+.12*q) for v in col],0)
    c.new_path();c.rectangle(-20,y0+330,1120,900);c.set_source_rgb(*GR2);c.fill()
def dust(c,t,x0,y0,x1,y1,n=60,spread=80,al=.7,speed=.25,r0=10,seed=1):
    r=random.Random(seed)
    for j in range(n):
        u=(t*speed+r.random())%1;ox=r.uniform(-1,1)*spread;oy=r.uniform(-1,1)*spread*.6;rr_=r0*r.uniform(.5,1.6)
        x=lerp(x0,x1,u)+ox;y=lerp(y0,y1,u)+oy-120*sin(pi*u)+12*sin(t*2+j)
        ell(c,x,y,rr_*2.2,rr_*1.6,(*DUST,al*sin(pi*u)**.6),0)
def counter(c,v,s,y=1150,col=YE): lab(c,s.format(v),540,y,72,col,1)
def path_pts(pts,X,Y,R,rot,tilt):
    return [proj(lo,la,X,Y,R,rot,tilt) for lo,la in pts]
ROUTE=[(18,16.5),(5,17),(-10,16),(-25,12),(-38,7),(-50,1),(-60,-3)]
ROUTE2=[(-38,7),(-50,11),(-62,14),(-70,17)]
def trail(c,P,k,col=DUST,w=26,al=.85):
    n=len(P)-1;m=k*n;pts=[P[0]]
    for i in range(n):
        if m<=i: break
        f=min(1,m-i);pts.append(lp(P[i],P[i+1],f))
    if len(pts)>1: line(c,pts,w+10,(*INK,al*.5));line(c,pts,w,(*col,al))
    return pts[-1]
def s0(t,l,D):
    a,c=canvas();c.save();c.new_path();c.move_to(0,0);c.line_to(1080,0);c.line_to(1080,0);c.line_to(0,1920);c.close_path()
    c.save();c.new_path();c.rectangle(0,0,1080,1920);c.clip();dunes(c,t,1000);c.restore()
    c.restore()
    c.save();c.new_path();c.move_to(1080,0);c.line_to(1080,1920);c.line_to(0,1920);c.close_path();c.clip();jungle(c,t,820);c.restore()
    line(c,[(1080,0),(0,1920)],10,INK)
    dust(c,l,60,820,1000,560,90,90,.9,.35,14,2)
    lab(c,'Sáhara',220,1150,48,WH,1);lab(c,'Amazonas',840,640,48,WH,1)
    lab(c,'POLVO DEL DESIERTO',540,250,64,YE,1);ilu(c)
    return a
def s1(t,l,D):
    a,c=canvas();dunes(c,t,1000);tn=ct_(1,'182 millones')
    for j in range(5):
        u=(l*.5+j/5)%1;line(c,[(-50+u*1200,560+j*90),(80+u*1200,560+j*90)],8,(1,1,1,.7*sin(pi*u)))
    dust(c,l,100,1000,1000,520,120,140,.75,.25,16,3)
    if l>tn-.3:
        v=int(182*ease((l-tn+.3)/1.2));lab(c,f'{v} MILLONES DE T',540,1180,62,YE,1)
    lab(c,'CADA AÑO',540,250,72,YE,1);ilu(c)
    return a
def s2(t,l,D):
    a,c=canvas();tl_=ct_(2,'lago seco')
    if l<1.9:
        space(c,t);z=lerp(.75,.95,ease(l/1.9));R=780*z;rot=15*pi/180;tilt=-.25;X,Y=540,820+R*.0
        globe(c,X,Y,R,rot,tilt);bx,by=proj(17.5,16.5,X,Y,R,rot,tilt)
        f=back((l-.4)/.5);ell(c,bx,by,22*f,22*f,hx('e8443a'),5) if f>0 else None
        lab(c,'CHAD',bx,by-60,50,WH,min(1,max(0,f)))
        lab(c,'ÁFRICA',540,250,72,YE,1)
    else:
        vg(c,[(0,'f6c27a'),(1,'ffe0a8')],0,700);c.new_path();c.rectangle(-20,700,1120,1300);c.set_source_rgb(*hx('ece0c4'));c.fill()
        r=random.Random(9)
        for j in range(60):
            x=r.uniform(-50,1130);y=r.uniform(720,1250);pts=[(x,y)]
            for q in range(4): x+=r.uniform(-90,90);y+=r.uniform(-30,30)*(1+(y-700)/500);pts.append((x,y))
            line(c,pts,4+(y-700)/120,hx('b8a07a'))
        dust(c,l,100,760,1000,480,80,120,.6,.3,14,4)
        lab(c,'BODÉLÉ (CHAD)',540,250,68,YE,1);tx(c,'antiguo lago seco',540,345,40,INK,.85,sh=False)
    ilu(c);return a
def s3(t,l,D):
    a,c=canvas();space(c,t);tk=ct_(3,'2.500')
    X,Y,R,rot,tilt=540,780,500,-22*pi/180,-.1;globe(c,X,Y,R,rot,tilt)
    P=path_pts(ROUTE,X,Y,R,rot,tilt);k=ease((l-.2)/3.2);e=trail(c,P,k)
    glow(c,*e,60,(1,.75,.4),.8)
    if l>tk-.2: lab(c,'+2.500 km',540,1180,64,YE,ease((l-tk+.2)/.4))
    lab(c,'CRUZA EL ATLÁNTICO',540,250,64,YE,1);ilu(c)
    return a
def s4(t,l,D):
    a,c=canvas();space(c,t);ty=ct_(4,'7 años')
    globe(c,540,2050,1250,-22*pi/180+l*.03,-.1)
    c.new_path();c.arc(540,2050,1250+80,pi*1.1,pi*1.9);c.set_source_rgba(*DUST,.45);c.set_line_width(70);c.stroke()
    x=lerp(150,930,cl(l/D));y=2050-sqrt_(1500**2-(x-540)**2)
    for j in range(5):
        u=(l*2+j/5)%1;line(c,[(x,y+40),(x,y+40+u*330)],6,(.3,1,.4,.9*(1-u)))
    c.save();c.translate(x,y);rr(c,-40,-30,80,60,8,hx('d0d0d8'),5)
    for s_ in(-1,1): rr(c,(50 if s_>0 else -190),-22,140,44,5,hx('2a4a8a'),5)
    c.restore()
    if l>ty-.3: lab(c,'2007 – 2013',540,520,60,WH,ease((l-ty+.3)/.4))
    lab(c,'SATÉLITE CALIPSO',540,250,64,YE,1);ilu(c)
    return a
def sqrt_(v): return math.sqrt(max(0,v))
def s5(t,l,D):
    a,c=canvas();jungle(c,t,820,5);tn=ct_(5,'27 millones')
    for j in range(70):
        r=random.Random(j);u=(l*.18+r.random())%1;x=r.uniform(0,1080)+30*sin(l+j);y=lerp(380,1000,u)
        ell(c,x,y,9,7,(*DUST,.85*(1-u**3)),0)
    if l>tn-.3: v=int(27*ease((l-tn+.3)/1.0));lab(c,f'{v} MILLONES DE T',540,1180,62,YE,1)
    lab(c,'SOBRE EL AMAZONAS',540,250,66,YE,1);ilu(c)
    return a
def s6(t,l,D):
    a,c=canvas();tp=ct_(6,'fósforo');tc=ct_(6,'crecer')
    vg(c,[(0,'9fd4f2'),(1,'e6f6ff')],0,900);c.new_path();c.rectangle(-20,900,1120,1100);c.set_source_rgb(*SOIL);c.fill();line(c,[(-20,900),(1100,900)],6,INK)
    g=.72+.16*ease((l-tc+.3)/1.0) if l>tc-.3 else .72
    for ang in(-.9,-.4,.4,.9,0): line(c,[(540,900),(540+260*sin(ang),900+230*cos(ang)*.8)],10,hx('5a3a24'))
    rr(c,515,900-330*g,50,330*g,14,hx('6a4428'),5)
    for q,(dx,dy,rr_) in enumerate(((-120,-330,150),(120,-340,150),(0,-440,180),(-60,-560,120),(80,-540,120))):
        ell(c,540+dx*g,900+dy*g,rr_*g,rr_*.75*g,[v*(1+.08*q) for v in GR],6)
    if l>tp-.3:
        for j in range(14):
            r=random.Random(j);u=(l*.35+r.random())%1;x=lerp(r.uniform(100,980),540,max(0,u-.5)*2);y=lerp(420,900,min(1,u*2))+(0 if u<.5 else 150*(u-.5))
            lab(c,'P',x,y,40,PH,1)
    lab(c,'FÓSFORO',540,250,72,YE,1);ilu(c)
    return a
def s7(t,l,D):
    a,c=canvas();space(c,t,);tm=ct_(7,'lo mismo')
    tilt_=.18*cos(l*2.2)*max(0,1-ease((l-tm+.2)/1.2)) if l>tm-.2 else .18
    line(c,[(540,1150),(540,700)],18,INK);P(c,[(440,1170),(640,1170),(540,1100)],(*INK,1))
    c.save();c.translate(540,700);c.rotate(tilt_)
    line(c,[(-360,0),(360,0)],16,hx('c8a060'))
    for s_,col,txt in((-1,DUST,'+ polvo'),(1,hx('5ab8ff'),'− agua')):
        x=360*s_;c.save();c.translate(x,0);c.rotate(-tilt_);line(c,[(-80,0),(0,-0),(80,0)],3,WH);line(c,[(-90,170),(0,0),(90,170)],4,WH)
        ell(c,0,180,110,26,col,6);tx(c,txt,0,280,58,WH,1);c.restore()
    c.restore()
    lab(c,'22.000 T / AÑO',540,250,66,YE,1)
    lab(c,'≈ IGUAL' if l>tm-.1 else 'FÓSFORO',540,470,56,WH,1);ilu(c)
    return a
def s8(t,l,D):
    a,c=canvas();jungle(c,t,700,8,.8);tw=ct_(8,'agua')
    c.new_path();c.rectangle(-20,1030,1120,300);c.set_source_rgb(*SOIL);c.fill();line(c,[(-20,1030),(1100,1030)],6,INK)
    for j in range(30):
        r=random.Random(j);u=(l*.3+r.random())%1;ell(c,r.uniform(0,1080),lerp(380,1030,u),8,6,(*DUST,.9*(1-u**4)),0)
    if l>tw-.4:
        for j in range(16):
            r=random.Random(50+j);u=(l*.6+r.random())%1;ell(c,r.uniform(0,1080),lerp(1040,1260,u),6,12,(*hx('5ab8ff'),.9*(1-u)),0)
    lab(c,'EL DESIERTO DEVUELVE',540,250,62,YE,1);ilu(c)
    return a
def s9(t,l,D):
    a,c=canvas();space(c,t);X,Y,R,rot,tilt=540,780,520,-28*pi/180,-.15
    globe(c,X,Y,R,rot,tilt);P=path_pts(ROUTE,X,Y,R,rot,tilt);trail(c,P,1,al=.55)
    P2=path_pts(ROUTE2,X,Y,R,rot,tilt);k=ease((l-.8)/2.4);e=trail(c,P2,k,hx('ffb86a'))
    if k>0: glow(c,*e,60,(1,.75,.4),.8)
    cx,cy=proj(-70,17,X,Y,R,rot,tilt)
    if k>.9: lab(c,'CARIBE',cx+40,cy-70,48,WH,ease((k-.9)*10))
    lab(c,'HASTA EL CARIBE',540,250,66,YE,1);ilu(c)
    return a
def s10(t,l,D):
    a,c=canvas();tq=TL[10]['s'][1]
    c.save();c.new_path();c.rectangle(0,0,540,1920);c.clip();dunes(c,t,1000);c.restore()
    c.save();c.new_path();c.rectangle(540,0,540,1920);c.clip();jungle(c,t,900,11);c.restore()
    line(c,[(540,0),(540,1920)],10,INK)
    dust(c,l,80,900,1000,700,80,80,.9,.35,13,7)
    tx(c,'MÁS SECO',270,1160,48,INK,1,sh=False);tx(c,'MÁS VERDE',810,1160,48,WH,1)
    if l>tq-.2: lab(c,'?',540,560,130,YE,back((l-tq+.2)/.4))
    lab(c,'¿LO SABÍAS?' if l>tq-.1 else 'UNIDOS POR EL VIENTO',540,250,64,YE,1)
    return a
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10];CY=[1400]*11
frame=mkframe(J,SC,CY)
