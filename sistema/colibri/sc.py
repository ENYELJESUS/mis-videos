import sys;sys.path[:0]=['/home/claude']
from cm import *
J=json.load(open('/home/claude/co/tl.json'));TL=J['tl'];T=J['T'];ct_=ctf(J)
GR=hx('2fbf7a');GR2=hx('1d8a5a');RD=hx('e8344a');WH=(1,1,1);PK=hx('ff5fa2');OR=hx('ff9a3d')
def sky(c,t,night=False):
    if night: vg(c,[(0,'070b24'),(1,'15204a')]);c.save();blit(c,stars(5,300,1300),0,0);c.restore();return
    vg(c,[(0,'5fc4f0'),(.7,'bfe9f7'),(1,'e8f7d8')])
    for k,(x,y,s) in enumerate(((180,420,1),(820,560,.8),(560,330,.6))):
        x=(x+t*12*s)%1300-120
        for dx,dy,r in((0,0,60),(55,-25,50),(100,5,45),(-50,10,40)): ell(c,x+dx*s,y+dy*s,r*s,r*s*.8,(1,1,1,.85),0)
def hills(c,y=1190):
    for k,(col,yy,a) in enumerate((('7fcf6a',y-60,90),('4fae55',y,60))):
        c.new_path();c.move_to(-20,yy)
        for x in range(0,1121,30): c.line_to(x,yy-a*.5*(1+sin(x/170+k*2)))
        c.line_to(1100,1920);c.line_to(-20,1920);c.close_path();c.set_source_rgb(*hx(col));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
def flower(c,x,y,s,col=PK,sway=0,stem=300):
    line(c,[(x,y+stem*s),(x+sway*20,y+stem*s*.5),(x,y)],10*s+2,GR2)
    ell(c,x-40*s,y+stem*s*.55,40*s,14*s,GR,4,-.5)
    c.save();c.translate(x,y);c.scale(s,s)
    for k in range(6):
        c.save();c.rotate(k*pi/3+.2);ell(c,0,-42,24,42,col,5);c.restore()
    ell(c,0,0,22,22,hx('ffd34a'),5);c.restore()
def bird(c,x,y,s,t,f=9,rot=0,flip=False,amp=1,closed=False,wing=True,roll=1):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(-s if flip else s,s*roll)
    poly(c,[(-55,10),(-140,30),(-150,55),(-120,52),(-135,75),(-95,52),(-50,32)],GR2,5)
    if wing and amp>0:
        for k in range(7):
            a=-2.6+k*.27*amp
            c.save();c.translate(0,-12);c.rotate(a);ell(c,70,0,75,16,(.85,1,.95,.10),0);c.restore()
    ell(c,0,10,72,40,GR,5,-.25);ell(c,10,28,48,20,hx('d8f0c8'),0,-.25)
    ell(c,62,-26,36,33,GR,5);ell(c,52,2,28,16,RD,0,-.2)
    line(c,[(92,-30),(205,-20)],7,INK)
    if closed: line(c,[(62,-32),(80,-32)],4,INK)
    else: ell(c,72,-33,7,7,INK,0);ell(c,74,-35,2.5,2.5,WH,0)
    if wing:
        a=(-1.8+amp*.8*sin(2*pi*f*t)) if amp>0 else -.2
        c.save();c.translate(0,-12);c.rotate(a);ell(c,70,0,72,18,hx('5fdc9a'),5);line(c,[(20,0),(130,0)],3,(0,0,0,.25));c.restore()
    c.restore()
def heart(c,x,y,s,col=RD):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(0,60)
    c.curve_to(-120,-20,-70,-110,0,-50);c.curve_to(70,-110,120,-20,0,60);c.close_path()
    c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(6/s);c.stroke()
    ell(c,-40,-40,16,10,(1,1,1,.5),0,-.6);c.restore()
def beat(l,hz=5): q=(l*hz)%1;return 1+.12*math.exp(-q*12)
def s0(t,l,D):
    a,c=canvas();vg(c,[(0,'2a0b1e'),(1,'120614')])
    tb=TL[0]['s'][1];b=beat(l,5.5)
    for k in range(3):
        q=((l*5.5)%1+k/3)%1;c.new_path();c.arc(540,700,230+q*260,0,2*pi);c.set_source_rgba(1,.3,.4,.5*(1-q));c.set_line_width(10);c.stroke()
    heart(c,540,720,2.6*b)
    n=1200
    lab(c,f'{n:,} latidos/min'.replace(',','.'),540,250,62,YE,1)
    f=back((l-tb)/.5)
    if f>0: bird(c,830,1060,.75*f,t,amp=1)
    return a
def s1(t,l,D):
    a,c=canvas();sky(c,t);hills(c);flower(c,700,800,1.3,PK,sin(t))
    bird(c,lerp(-200,440,ease(l/.9)),780+8*sin(t*3),1.3,t)
    lab(c,'COLIBRÍ',540,250,76,YE,back(l/.4))
    tx(c,'(ilustración)',880,1240,34,INK,.7,sh=False)
    return a
def s2(t,l,D):
    a,c=canvas();sky(c,t);hills(c);tp=ct_(2,'Y en picado')
    if l<tp:
        bird(c,500,760,1.9,t,f=11);v=int(70*ease((l-.3)/.8))
        lab(c,f'{v} aleteos/s',540,250,64,YE,ease(l/.3))
        return a
    k=l-tp;x=lerp(200,760,ease(k/1.4));y=lerp(420,980,ease(k/1.4))
    for j in range(5): ell(c,x-(j+1)*50,y-(j+1)*45,30-j*5,8,(1,1,1,.5-j*.08),0,.8)
    bird(c,x,y,1.1,t,f=13,rot=.75)
    lab(c,'EN PICADO: +200/s',540,250,62,YE,back(k/.4))
    return a
def s3(t,l,D):
    a,c=canvas();sky(c,t);hills(c);flower(c,770,760,1.3,hx('b07ad8'),.3*sin(t))
    bx,by=470,750
    bird(c,bx,by,1.45,t,f=10)
    f=ease((l-.6)/.4)
    if f>0:
        c.set_dash([18,14]);line(c,[(bx-260,by),(bx+260,by)],4,(*INK,f*.6));line(c,[(bx,by-260),(bx,by+260)],4,(*INK,f*.6));c.set_dash([])
        c.new_path();c.arc(bx,by,180,0,2*pi);c.set_source_rgba(*INK,f*.6);c.set_line_width(4);c.stroke()
    lab(c,'QUIETO EN EL AIRE',540,250,64,YE,ease(l/.3))
    return a
def s4(t,l,D):
    a,c=canvas();sky(c,t);hills(c)
    t1=ct_(4,'hacia atrás');t2=ct_(4,'de lado');t3=ct_(4,'boca abajo')
    if l<t2:
        x=lerp(700,420,ease((l-t1)/1.0));bird(c,x,760,1.4,t);arrow(c,x-80,1020,x-300,1020,16,YE,ease((l-t1)/.3));W='HACIA ATRÁS'
    elif l<t3:
        y=760+90*sin((l-t2)*5);x=540+60*sin((l-t2)*2.5);bird(c,x,y,1.4,t);arrow(c,860,620,860,900,14,YE,1);arrow(c,860,900,860,620,14,YE,1);W='DE LADO'
    else:
        r=cos(pi*ease((l-t3)/.5));bird(c,540,760,1.4,t,roll=r if abs(r)>.05 else .05);W='¡BOCA ABAJO!'
    lab(c,W,540,250,70,YE,1)
    return a
def clock(c,x,y,r,p):
    ell(c,x,y,r,r,WH,6)
    c.new_path();c.move_to(x,y);c.arc(x,y,r-10,-pi/2,-pi/2+2*pi*p);c.close_path();c.set_source_rgba(*YE,.8);c.fill()
    line(c,[(x,y),(x,y-r*.7)],8,INK);line(c,[(x,y),(x+r*.5*cos(-pi/2+2*pi*p),y+r*.5*sin(-pi/2+2*pi*p))],8,INK);ell(c,x,y,10,10,INK,0)
def s5(t,l,D):
    a,c=canvas();sky(c,t);hills(c);tb=ct_(5,'Necesita')
    bird(c,330,700,1.0,t)
    e=1-ease(l/2.2)*.8
    rr(c,560,620,360,110,24,WH,6);rr(c,575,635,330*e,80,16,hx('ff5a4a') if e<.4 else hx('5fd86a'),0);rr(c,920,655,24,40,6,WH,5)
    tx(c,'energía',740,800,44,INK,1,sh=False)
    f=ease((l-tb)/.4)
    if f>0: clock(c,540,1020,110,.25*ease((l-tb)/.8));lab(c,'cada 15 min',540,1200,48,YE,f)
    lab(c,'GASTA MUCHO',540,250,70,YE,ease(l/.3))
    return a
def s6(t,l,D):
    a,c=canvas();sky(c,t);hills(c)
    ang=.08*math.exp(-l*1.6)*sin(l*7)
    c.save();c.translate(540,760);rr(c,-16,0,32,300,10,hx('6a5a48'),5);c.rotate(ang);rr(c,-340,-12,680,24,10,hx('a08a6a'),5);c.restore()
    for sx in(-1,1):
        px=540+sx*320*cos(ang);py=760+sx*320*sin(ang)+120
        line(c,[(px-90,py),(px,py-120),(px+90,py)],4,(*INK,.7));rr(c,px-120,py-6,240,20,10,hx('d8c8a8'),5)
        if sx<0: bird(c,px,py-70,.55,t,amp=0,wing=True)
        else:
            for k,(dx,dy) in enumerate(((-30,-30),(20,-30),(-5,-70))):
                c.save();c.translate(px+dx,py+dy);c.new_path();c.move_to(0,-36);c.curve_to(26,0,22,24,0,24);c.curve_to(-22,24,-26,0,0,-36);c.set_source_rgb(*hx('ffb84a'));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(4);c.stroke();c.restore()
    f=ease((l-.6)/.4)
    tx(c,'pájaro',220,1060,42,INK,1,sh=False);tx(c,'néctar e insectos',860,1060,40,INK,1,sh=False)
    lab(c,'≥ ½ DE SU PESO',540,250,66,YE,ease(l/.3))
    return a
def s7(t,l,D):
    a,c=canvas();vg(c,[(0,'2b1650'),(1,'120a28')]);tg=ct_(7,'150.000')
    v=int(150000*ease((l-tg+.2)/1.2))
    tx(c,f'{v:,}'.replace(',','.'),540,800,140,YE,ease((l-.3)/.3));tx(c,'calorías al día',540,890,52,WH,ease((l-.3)/.3))
    random.seed(4);n=int(60*ease((l-tg)/1.5))
    for k in range(n):
        x=random.uniform(120,960);y=random.uniform(980,1210);r=random.uniform(18,30)
        ell(c,x,y,r,r*.8,hx(random.choice(['ff9a3d','ffd34a','e8344a','5fd86a'])),4)
    lab(c,'SI TÚ FUERAS COLIBRÍ',540,250,62,YE,ease(l/.3))
    return a
def s8(t,l,D):
    a,c=canvas();sky(c,t,True)
    glow(c,840,420,200,(1,1,.85),.4);ell(c,840,420,80,80,hx('f4f0d8'),0);ell(c,870,400,70,70,hx('15204a'),0)
    line(c,[(80,940),(500,900),(1000,950)],26,hx('5a3a28'))
    for k in range(3): ell(c,200+k*300,920+(k%2)*20,50,18,GR2,4,.3*(k-1))
    bird(c,540,840,1.1,t,closed=True,wing=False)
    c.save();c.translate(540,840);c.scale(1.1,1.1);ell(c,0,-5,60,22,hx('1d8a5a'),4,-.25);c.restore()
    for k in range(3):
        q=((l*.6)+k/3)%1;tx(c,'z',640+q*120,720-q*160,40+20*q,WH,1-q,sh=False)
    hb=beat(l,1.2);heart(c,260,1150,.5*hb)
    tx(c,'más lento',420,1170,42,WH,ease((l-.8)/.4),sh=False)
    lab(c,'DE NOCHE: AHORRA',540,250,64,YE,ease(l/.3))
    return a
def s9(t,l,D):
    a,c=canvas();sky(c,t);hills(c);tg=ct_(9,'2 gramos')
    rr(c,300,980,480,160,30,hx('dfe5ee'),6);rr(c,360,1030,360,80,14,hx('1a2a2a'),5)
    v=2 if l>tg+.6 else 0
    tx(c,f'{v} g',540,1088,62,hx('7dff9a'),1,sh=False)
    rr(c,380,955,320,30,14,hx('c0c8d4'),5)
    bird(c,540,880,.55,t)
    f=ease((l-.3)/.4)
    lab(c,'COLIBRÍ ABEJA · CUBA',540,250,60,YE,f)
    tx(c,'(ilustración)',880,1240,34,INK,.7,sh=False)
    return a
def s10(t,l,D):
    a,c=canvas();sky(c,t);hills(c);flower(c,760,820,1.2,PK,sin(t))
    bird(c,450,800+6*sin(t*3),1.3,t)
    heart(c,240,560,.7*beat(l,5.5))
    q=ease((l-TL[10]['s'][1])/.3)
    lab(c,'¿SEGUIRÍAS SU RITMO?' if q>0 else '2 g · 1.200 latidos',540,250,62,YE,1)
    return a
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10];CY=[1420]*11
frame=mkframe(J,SC,CY)
