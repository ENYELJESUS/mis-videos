import sys;sys.path[:0]=['/home/claude']
from cm import *
J=json.load(open('/home/claude/ne/tl.json'));TL=J['tl'];T=J['T'];ct_=ctf(J)
BL=hx('7fc8ff');WH=(1,1,1);OR=hx('ff8a3d');RD=hx('e8443a');PU=hx('a77bff')
def bgs(c,t,seed=3):
    starbg(c,t,seed,8)
    g=C.RadialGradient(800,500,50,800,500,900);g.add_color_stop_rgba(0,.35,.2,.6,.18);g.add_color_stop_rgba(1,0,0,0,0);c.set_source(g);c.paint()
def nstar(c,x,y,r,t,spin=.6,al=1,gl=1):
    if gl>0: glow(c,x,y,r*3.2,(.55,.8,1),.55*gl*al)
    c.save();c.new_path();c.arc(x,y,r,0,2*pi);c.clip()
    g=C.RadialGradient(x-r*.35,y-r*.35,r*.1,x,y,r*1.05);g.add_color_stop_rgba(0,1,1,1,al);g.add_color_stop_rgba(.55,.7,.88,1,al);g.add_color_stop_rgba(1,.25,.45,.95,al);c.set_source(g);c.paint()
    random.seed(7)
    for k in range(14):
        lat=random.uniform(-1.2,1.2);lon=random.uniform(0,2*pi)+spin*t
        z=cos(lat)*cos(lon)
        if z>0: ell(c,x+r*cos(lat)*sin(lon),y-r*sin(lat),r*.13*z+1,r*.09+1,(.35,.55,1,.45*al*z),0)
    c.restore()
    c.new_path();c.arc(x,y,r,0,2*pi);c.set_source_rgba(1,1,1,.6*al);c.set_line_width(4);c.stroke()
def cube(c,x,y,s,col=(.85,.93,1),al=1):
    c.save();c.translate(x,y);c.scale(s,s)
    P(c,[(-60,-30),(0,-60),(60,-30),(0,0)],(*[min(1,v*1.05) for v in col],al));P(c,[(-60,-30),(0,0),(0,70),(-60,40)],(*[v*.8 for v in col],al));P(c,[(60,-30),(0,0),(0,70),(60,40)],(*[v*.62 for v in col],al))
    for p in([(-60,-30),(0,-60),(60,-30),(60,40),(0,70),(-60,40),(-60,-30)],[(-60,-30),(0,0),(60,-30)],[(0,0),(0,70)]): line(c,p,5/s,(*INK,al))
    c.restore()
def mountain(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s)
    poly(c,[(-200,0),(-70,-230),(-20,-180),(40,-260),(200,0)],hx('6c7a8f'),6);poly(c,[(-70,-230),(-40,-190),(-20,-180),(10,-215),(40,-260),(70,-215),(35,-200),(5,-170),(-30,-175),(-55,-200)],(1,1,1),0)
    c.restore()
def s0(t,l,D):
    a,c=canvas();bgs(c,t)
    ang=.12*math.exp(-l*1.6)*sin(l*7)
    c.save();c.translate(540,820);rr(c,-18,0,36,330,10,hx('5a6478'),5);P(c,[(-120,360),(120,360),(60,320),(-60,320)],(*hx('5a6478'),1))
    c.rotate(ang);rr(c,-380,-14,760,28,12,hx('9aa6bd'),5)
    for sx in(-1,1):
        line(c,[(sx*360,0),(sx*360-90,180)],4,(1,1,1,.6));line(c,[(sx*360,0),(sx*360+90,180)],4,(1,1,1,.6))
    c.restore()
    for sx,obj in((-1,'cube'),(1,'mtn')):
        px=540+sx*360*cos(ang);py=820+sx*360*sin(ang)+180
        rr(c,px-130,py-8,260,22,10,hx('c8d0e0'),5)
        if obj=='cube':
            glow(c,px,py-60,150,(.55,.8,1),.7);cube(c,px,py-55,.85)
        else: mountain(c,px,py-8,.6)
    lab(c,'1 TERRÓN = 1 MONTAÑA',540,250,60,YE,1)
    tx(c,'(ilustración)',880,1220,34,WH,.7,sh=False)
    return a
def s1(t,l,D):
    a,c=canvas();bgs(c,t,4);s=back(l/.6)
    nstar(c,540,720,230*s+1,t,.8)
    lab(c,'ESTRELLA DE NEUTRONES',540,250,58,YE,ease(l/.3))
    tx(c,'(ilustración)',880,1220,34,WH,.7,sh=False)
    return a
def s2(t,l,D):
    a,c=canvas();bgs(c,t,5);tb=ct_(2,'Y el corazón')
    ex=ease((l-.5)/.6)
    if l<tb:
        r=lerp(330,300,ex);gl=1-ex*.7
        glow(c,540,720,r*1.6,(1,.5,.2),.6*gl)
        g=C.RadialGradient(540,720,20,540,720,r);g.add_color_stop_rgba(0,1,.9,.5,gl);g.add_color_stop_rgba(1,.85,.25,.1,gl);c.set_source(g);c.new_path();c.arc(540,720,r,0,2*pi);c.fill()
        if ex>0:
            glow(c,540,720,700,(1,.95,.8),max(0,1-abs(ex-.2)*2.2))
            for k in range(3):
                q=cl(ex*1.1-k*.12);c.new_path();c.arc(540,720,220+q*520,0,2*pi);c.set_source_rgba(1,.8-.2*k,.4,(1-q*.7));c.set_line_width(60-k*14);c.stroke()
            random.seed(9)
            for j in range(60):
                an=random.uniform(0,2*pi);d=200+ex*random.uniform(300,620);ell(c,540+cos(an)*d,720+sin(an)*d,10,10,(1,.85,.5,1-ex*.5),0)
        lab(c,'SUPERNOVA',540,250,72,YE,back(l/.4))
        return a
    k=l-tb;q=ease(k/1.6)
    for j in range(40):
        an=j*2*pi/40+.3*sin(j);d=lerp(500,120,q)+30*sin(j*3)
        ell(c,540+cos(an)*d,720+sin(an)*d,12,12,(1,.6,.3,.7*(1-q)),0)
    r=lerp(240,70,q);nstar(c,540,720,r,t,1,1,q)
    for an in(0,pi/2,pi,3*pi/2): arrow(c,540+cos(an)*lerp(420,200,q),720+sin(an)*lerp(420,200,q),540+cos(an)*(r+40),720+sin(an)*(r+40),12,YE,1-q*.6)
    lab(c,'SE APLASTA',540,250,72,YE,back(k/.4))
    return a
def city(c,y0,s=1):
    random.seed(11);x=60
    while x<1020:
        w=random.uniform(40,90);h=random.uniform(80,330)*s;rr(c,x,y0-h,w,h,3,hx('2a3150'),3)
        for yy in range(int(y0-h+18),int(y0-12),30):
            for xx in range(int(x+10),int(x+w-12),22):
                if random.random()<.55: Rc(c,xx,yy,10,14,(1,.85,.45,.8))
        x+=w+random.uniform(4,14)
def s3(t,l,D):
    a,c=canvas();bgs(c,t,6);city(c,1180)
    k=back(l/.6);nstar(c,540,760,300*k+1,t,.6,.85)
    f=ease((l-.6)/.5)
    if f>0:
        line(c,[(240,1110),(240+600*f,1110)],10,YE);line(c,[(240,1085),(240,1135)],8,YE)
        if f>.98: line(c,[(840,1085),(840,1135)],8,YE)
        tx(c,'≈ 20 km',540,1080,64,YE,f)
    lab(c,'DEL TAMAÑO DE UNA CIUDAD',540,250,54,YE,ease(l/.3))
    return a
def sun(c,x,y,r,t,al=1):
    glow(c,x,y,r*1.7,(1,.7,.2),.5*al)
    g=C.RadialGradient(x-r*.3,y-r*.3,r*.1,x,y,r);g.add_color_stop_rgba(0,1,.97,.7,al);g.add_color_stop_rgba(1,1,.6,.1,al);c.set_source(g);c.new_path();c.arc(x,y,r,0,2*pi);c.fill()
def s4(t,l,D):
    a,c=canvas();bgs(c,t,7);tb=ct_(4,'doble')
    f=ease((l-tb)/.5)
    sun(c,300,560,170,t);sun(c,300,900,170*f+1,t,f)
    tx(c,'☉',300,580,1,WH,0)
    arrow(c,520,730,700,730,16,YE,ease((l-.2)/.4))
    nstar(c,860,730,60,t,1)
    tx(c,'20 km',860,860,44,WH,ease(l/.4))
    tx(c,'× 2' if f>.5 else '× 1',300,1150,80,YE,1)
    lab(c,'MASA',540,250,72,YE,ease(l/.3))
    return a
def s5(t,l,D):
    a,c=canvas();bgs(c,t,8)
    glow(c,540,640,260,(.55,.8,1),.7);cube(c,540,640,2.2)
    tg=ct_(5,'mil millones');v=int(1e9*ease((l-tg+.3)/1.0))
    tx(c,f'{v:,}'.replace(',','.'),540,1010,110,YE,ease((l-.4)/.3))
    tx(c,'toneladas',540,1100,52,WH,ease((l-.4)/.3))
    lab(c,'UN SOLO TERRÓN',540,250,66,YE,ease(l/.3))
    return a
def s6(t,l,D):
    a,c=canvas();bgs(c,t,9)
    w=lerp(.5,40,ease((l-.3)/2.2))
    nstar(c,540,700,240,l*w if l<3 else t*40,1)
    c.new_path();c.arc(540,700,300,-.6,.6);c.set_source_rgba(*YE,.9);c.set_line_width(10);c.stroke();arrow(c,540+300*cos(.5),700+300*sin(.5),540+300*cos(.75),700+300*sin(.75),10,YE,1)
    f=ease((l-ct_(6,'716'))/.3)
    n=int(716*ease((l-ct_(6,'716'))/.8))
    tx(c,f'{n}',540,1080,130,YE,f);tx(c,'vueltas por segundo',540,1160,46,WH,f)
    lab(c,'GIRA',540,250,72,YE,ease(l/.3))
    return a
def s7(t,l,D):
    a,c=canvas();bgs(c,t,10)
    X,Y=330,760
    rr(c,X-110,Y-260,220,300,30,(.7,.85,1,.35),5)
    for k in range(3):
        an=t*30+k*2*pi/3;line(c,[(X,Y-10),(X+90*cos(an),Y-10+20*sin(an))],12,hx('c8d0e0'))
    rr(c,X-140,Y+40,280,170,24,hx('e8443a'),5);ell(c,X,Y+125,30,30,hx('f4d35e'),5)
    tx(c,'batidora',X,Y+290,46,WH,1)
    nstar(c,780,760,120,t*60,1);tx(c,'estrella',780,1050,46,WH,1)
    f=back((l-.5)/.4)
    if f>0: lab(c,'× 2',780,560,80,YE,f)
    lab(c,'MÁS RÁPIDA',540,250,72,YE,ease(l/.3))
    return a
def s8(t,l,D):
    a,c=canvas();bgs(c,t,11)
    X,Y=540,700;f=ease(l/1.2)
    for k in range(1,7):
        for sx in(-1,1):
            c.new_path();L=k*55*(1+f*.8)
            for i in range(61):
                th=.15+i/60*(pi-.3);rr_=L*sin(th)**2*3;x=X+sx*rr_*sin(th);y=Y-rr_*cos(th)
                c.move_to(x,y) if i==0 else c.line_to(x,y)
            c.set_source_rgba(.75,.55,1,.75*f);c.set_line_width(5);c.stroke()
    nstar(c,X,Y,90,t,1)
    globe(c,880,1120,40,t*.4)
    c.new_path();c.arc(880,1120,58,0,2*pi);c.set_source_rgba(.75,.55,1,.6);c.set_line_width(3);c.stroke()
    tx(c,'Tierra',880,1205,34,WH,1)
    lab(c,'MAGNETISMO',540,250,72,YE,ease(l/.3))
    return a
def beam(c,x,y,an,L,al=1):
    for sg in(1,-1):
        c.save();c.translate(x,y);c.rotate(an+(0 if sg>0 else pi))
        g=C.LinearGradient(0,0,L,0);g.add_color_stop_rgba(0,.8,.95,1,.9*al);g.add_color_stop_rgba(1,.8,.95,1,0);c.set_source(g)
        c.new_path();c.move_to(0,0);c.line_to(L,-L*.14);c.line_to(L,L*.14);c.close_path();c.fill();c.restore()
def s9(t,l,D):
    a,c=canvas();bgs(c,t,12);tp=ct_(9,'púlsares')
    an=-pi/2+l*2.2;f=ease(l/.5)
    beam(c,540,720,an,900,f)
    nstar(c,540,720,80,t*8,1)
    gx,gy=880,1150;globe(c,gx,gy,45,t*.4)
    d=math.atan2(gy-720,gx-540);hit=max(0,cos(an-d))**60+max(0,cos(an-d+pi))**60
    glow(c,gx,gy,140,(.8,.95,1),hit*.9)
    lab(c,'¡PÚLSAR!' if l>tp else 'COMO UN FARO',540,250,72,YE,1)
    tx(c,'(ilustración)',200,1220,34,WH,.7,sh=False)
    return a
def s10(t,l,D):
    a,c=canvas();bgs(c,t,3);city(c,1180,.7)
    an=-pi/2+l*2.2;beam(c,540,700,an,900,.6)
    nstar(c,540,700,170,t*3,1)
    q=ease((l-TL[10]['s'][1])/.3)
    lab(c,'¿PESO O GIRO?' if q>0 else 'CIUDAD > SOL',540,250,72,YE,1)
    return a
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10];CY=[1420]*11
frame=mkframe(J,SC,CY)
