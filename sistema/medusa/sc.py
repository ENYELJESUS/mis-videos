import sys;sys.path[:0]=['/home/claude']
from cm import *
J=json.load(open('/home/claude/me/tl.json'));TL=J['tl'];T=J['T'];ct_=ctf(J)
WH=(1,1,1);RD=hx('ff4a3a');OR=hx('ff8a3d');SAND=hx('c9a874');ROCK=hx('5a6170');PO=hx('f0d6c0')
def sea(c,t,deep=0):
    vg(c,[(0,'1a6fa8' if not deep else '0d3a66'),(.6,'0b3d6e' if not deep else '06203f'),(1,'051a33')])
    c.save()
    for k in range(5):
        x=120+k*230+40*sin(t*.4+k);c.new_path();c.move_to(x-30,0);c.line_to(x+30,0);c.line_to(x+180,1500);c.line_to(x+60,1500);c.close_path()
        g=C.LinearGradient(0,0,0,1500);g.add_color_stop_rgba(0,1,1,1,.10);g.add_color_stop_rgba(1,1,1,1,0);c.set_source(g);c.fill()
    random.seed(7)
    for k in range(70):
        x=random.uniform(0,1080);y=(random.uniform(0,1920)+t*random.uniform(8,25))%1920;r=random.uniform(1.5,4)
        ell(c,x,y,r,r,(1,1,1,.25),0)
    c.restore()
def floor(c,y=1180):
    c.new_path();c.move_to(-20,y)
    for x in range(0,1121,40): c.line_to(x,y-18*sin(x/130)-10*sin(x/47))
    c.line_to(1100,1920);c.line_to(-20,1920);c.close_path();c.set_source_rgb(*SAND);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
    for x,yy,r in((140,y-10,26),(900,y-5,18),(620,y+40,14)): ell(c,x,yy,r,r*.6,hx('a88a5a'),0)
def jelly(c,x,y,s,t,tent=1.0,al=1,pulse=1,glowc=True,rot=0):
    if s<=0: return
    p=1+.06*sin(t*4)*pulse;q=1-.05*sin(t*4)*pulse
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.push_group()
    if glowc: glow(c,0,0,230,(.7,.9,1),.35)
    if tent>0:
        n=24
        for k in range(n):
            u=(k/(n-1)-.5)*2;bx=u*92*p
            L=(160+40*((k*7)%5)/4)*tent
            pts=[(bx+12*sin(t*2.5+k+j*.6)*j/8+u*20*j/8,6+L*j/8) for j in range(9)]
            line(c,pts,5,(1,1,1,.75))
    # bell
    c.new_path();c.move_to(-100*p,8);c.curve_to(-105*p,-120*q,105*p,-120*q,100*p,8);c.curve_to(60*p,22,-60*p,22,-100*p,8);c.close_path()
    g=C.RadialGradient(-20,-60,10,0,-20,130);g.add_color_stop_rgba(0,.95,.98,1,.85);g.add_color_stop_rgba(1,.55,.8,.95,.55);c.set_source(g);c.fill_preserve();c.set_source_rgba(1,1,1,.9);c.set_line_width(5);c.stroke()
    # red stomach
    c.new_path();c.move_to(-34*p,0);c.curve_to(-40*p,-70*q,40*p,-70*q,34*p,0);c.close_path();c.set_source_rgb(*RD);c.fill_preserve();c.set_source_rgb(*hx('a81e1e'));c.set_line_width(4);c.stroke()
    for k in range(4): line(c,[(-20+k*13,-40),(-26+k*17,-4)],4,(1,.7,.6,.6))
    ell(c,-45,-62,22,12,(1,1,1,.55),0,-.5)
    c.pop_group_to_source();c.paint_with_alpha(al);c.restore()
def polyp(c,x,y,s,t,heads=3,grow=1):
    c.save();c.translate(x,y);c.scale(s,s)
    ell(c,0,10,120,40,ROCK,5)
    H=[(-60,-200),(10,-260),(70,-180),(-20,-150),(40,-300)][:heads]
    for k,(hx_,hy) in enumerate(H):
        hy=hy*grow;sw=8*sin(t*1.5+k)
        line(c,[(0,-10),(hx_*.4,hy*.5),(hx_+sw,hy)],14,INK);line(c,[(0,-10),(hx_*.4,hy*.5),(hx_+sw,hy)],8,PO)
        if grow>.3:
            for j in range(9):
                a=-pi/2+(j-4)*.32;line(c,[(hx_+sw,hy),(hx_+sw+38*cos(a)*grow,hy+38*sin(a)*grow)],4,(1,.95,.9))
            ell(c,hx_+sw,hy+6,16*grow,22*grow,hx('ff7a5a'),4)
    c.restore()
def cyst(c,x,y,s):
    ell(c,x,y,60*s,44*s,hx('ff7a5a'),5);ell(c,x-18*s,y-14*s,14*s,8*s,(1,1,1,.5),0)
def fish(c,x,y,s,col=hx('ffb43a'),flip=False,t=0):
    c.save();c.translate(x,y);c.scale(-s if flip else s,s)
    w=10*sin(t*8);poly(c,[(-90,0),(-150,-50+w),(-140,0),(-150,50+w)],col,5)
    ell(c,0,0,110,60,col,5);ell(c,60,-14,14,14,WH,4);ell(c,64,-14,7,7,INK,0);line(c,[(-20,-50),(-20,50)],4,(0,0,0,.2));c.restore()
def turtle(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);f=.3*sin(t*2)
    for sx,sy,a in((-1,-1,-.6),(1,-1,.6),(-1,1,.4),(1,1,-.4)):
        c.save();c.translate(sx*80,sy*50);c.rotate(a+sy*f);ell(c,sx*50,0,70,26,hx('6fbf73'),5);c.restore()
    ell(c,150,0,46,36,hx('6fbf73'),5);ell(c,168,-10,7,7,INK,0)
    ell(c,0,0,130,95,hx('7a5a2e'),6)
    for a,b in((0,0),(-60,-35),(60,-35),(-60,35),(60,35)): ell(c,a,b,34,26,hx('a07a3e'),4)
    c.restore()
def cycle(c,x,y,r,al,t):
    c.save();c.translate(x,y);c.rotate(t*1.2);c.new_path();c.arc(0,0,r,0.2,2*pi-.6);c.set_source_rgba(*YE,al);c.set_line_width(14);c.set_line_cap(1);c.stroke()
    a=2*pi-.6;P(c,[(r*cos(a)+40*cos(a+pi/2-1.2),r*sin(a)+40*sin(a+pi/2-1.2)),((r-36)*cos(a-.25),(r-36)*sin(a-.25)),((r+36)*cos(a-.25),(r+36)*sin(a-.25))],(*YE,al));c.restore()
def ilu(c): tx(c,'(ilustración)',880,1250,34,WH,.6,sh=False)
def s0(t,l,D):
    a,c=canvas();sea(c,t);tb=TL[0]['s'][1]
    jelly(c,540,720,2.3,t)
    f=ease((l-tb+.2)/.4)
    if f>0: cycle(c,540,700,420,f,t)
    lab(c,'¿VOLVER A SER BEBÉ?',540,250,64,YE,1)
    return a
def s1(t,l,D):
    a,c=canvas();sea(c,t)
    jelly(c,540+40*sin(t*.7),760+30*sin(t*1.1),1.9,t)
    lab(c,'MEDUSA INMORTAL',540,250,70,YE,back(l/.4));ilu(c)
    return a
def s2(t,l,D):
    a,c=canvas();sea(c,t,1);tm=ct_(2,'Menos')
    rr(c,140,1040,800,110,10,hx('f2e2a0'),6)
    for k in range(0,41):
        x=170+k*18.5;h=50 if k%10==0 else (34 if k%5==0 else 20);line(c,[(x,1040),(x,1040+h)],4,INK)
    for k in range(5): tx(c,str(k),170+k*185,1130,30,INK,1,sh=False)
    f=ease((l-.2)/.6)
    if l>tm-.2:
        g=ease((l-tm+.2)/.5);c.save();c.translate(lerp(1300,740,g),800)
        rr(c,-130,-200,260,420,125,hx('e9b48f'),6);rr(c,-95,-160,190,230,90,hx('f6d6c6'),5);ell(c,-50,-110,26,14,(1,1,1,.6),0,-.4);c.restore()
        tx(c,'uña del meñique',740,540,42,WH,g,sh=False)
    jelly(c,330,930,.42*f,t,glowc=False)
    line(c,[(330-42,1000),(330+42,1000)],6,YE)
    lab(c,'4,5 mm',540,250,76,YE,ease(l/.3));tx(c,'regla en centímetros',540,1200,34,WH,.75,sh=False)
    return a
def s3(t,l,D):
    a,c=canvas();sea(c,t);floor(c);tb=TL[3]['s'][1]
    polyp(c,540,1170,1.6,t)
    k=l-tb
    if k>-.3:
        g=ease((k+.3)/1.6);jelly(c,lerp(600,700,g),lerp(720,460,g),lerp(.2,.9,g),t,tent=g,glowc=False)
    lab(c,'PÓLIPO' if k<0 else 'NACE LA MEDUSA',540,250,70,YE,1);ilu(c)
    return a
def s4(t,l,D):
    a,c=canvas();sea(c,t,1);th=ct_(4,'o pasa');ti=ct_(4,'hace algo')
    sh=6*sin(t*40)*ease((l-.3)/.2) if l<ti else 0
    jelly(c,540+sh,760,1.8,t,tent=.8)
    if l>.3:
        f=back((l-.3)/.3);c.save();c.translate(270,560);c.scale(f,f);P(c,[(0,-80),(80,60),(-80,60)],hx('ffd23a'),6);tx(c,'!',0,45,90,INK,1,sh=False);c.restore();tx(c,'DAÑO',270,700,46,WH,f,sh=False)
    if l>th:
        f=back((l-th)/.3);c.save();c.translate(820,560);c.scale(f,f);ell(c,0,0,80,80,hx('ffd23a'),6);rr(c,-40,-10,80,20,6,INK,0);c.restore();tx(c,'HAMBRE',820,700,46,WH,f,sh=False)
    lab(c,'¿QUÉ HACE?' if l>ti else 'EN APUROS',540,250,70,YE,1)
    return a
def s5(t,l,D):
    a,c=canvas();sea(c,t);floor(c)
    t1=ct_(5,'cae al fondo');t2=ct_(5,'1 o 2');t3=ct_(5,'vuelve a ser')
    if l<t1:
        jelly(c,540,560,1.6,t,tent=1-ease(l/t1),pulse=.3);W='RECOGE LOS TENTÁCULOS'
    elif l<t2:
        g=ease((l-t1)/(t2-t1));jelly(c,540,lerp(560,1120,g),lerp(1.6,.5,g),t,tent=0,pulse=0,al=1-g*.6);cyst(c,540,lerp(560,1140,g),g);W='CAE COMO UNA BOLITA'
    elif l<t3:
        cyst(c,540,1140,1);g=(l-t2)/(t3-t2);clock(c,540,700,140,g);W='1 O 2 DÍAS'
    else:
        polyp(c,540,1170,1.4,t,grow=ease((l-t3)/.8));W='¡OTRA VEZ PÓLIPO!'
    lab(c,W,540,250,62,YE,1);ilu(c)
    return a
def clock(c,x,y,r,p,back_=False):
    ell(c,x,y,r,r,WH,6)
    for k in range(12): a=k*pi/6;line(c,[(x+r*.82*cos(a),y+r*.82*sin(a)),(x+r*.92*cos(a),y+r*.92*sin(a))],5,INK)
    a=-pi/2+(-1 if back_ else 1)*2*pi*p*3
    line(c,[(x,y),(x+r*.75*cos(a),y+r*.75*sin(a))],9,INK);b=-pi/2+(-1 if back_ else 1)*2*pi*p*.25;line(c,[(x,y),(x+r*.5*cos(b),y+r*.5*sin(b))],12,INK);ell(c,x,y,12,12,RD,0)
def s6(t,l,D):
    a,c=canvas();sea(c,t,1);tc=ct_(6,'Es como si')
    if l<tc:
        g=ease((l-.3)/1.4)
        for i in range(5):
            for j in range(4):
                x=200+i*170;y=520+j*170;k=cl(g*1.6-(i+j)*.08)
                col=tuple(lerp(u,v,k) for u,v in zip(hx('ff6a5a'),hx('7ad0ff')))
                r=lerp(62,50,k);ell(c,x,y,r*(1+.25*(1-k)),r,col,5);ell(c,x,y,14,14,(*INK,.6),0)
        lab(c,'CÉLULAS QUE CAMBIAN',540,250,62,YE,1)
    else:
        clock(c,540,760,230,ease((l-tc)/2.5),True)
        k=l-tc;arrow(c,840,1060,620,1060,16,YE,ease(k/.3))
        lab(c,'COMO VOLVER ATRÁS',540,250,64,YE,1)
    return a
def helix(c,x,y,h,t,al=1):
    for k in range(18):
        yy=y-h/2+k*h/17;ph=t*2+k*.6;dx=50*sin(ph)
        line(c,[(x-dx,yy),(x+dx,yy)],5,(1,1,1,.5*al));ell(c,x-dx,yy,9,9,(*hx('ff6a5a'),al),0);ell(c,x+dx,yy,9,9,(*hx('7ad0ff'),al),0)
def s7(t,l,D):
    a,c=canvas();sea(c,t);floor(c);tn=ct_(7,'mismo ADN')
    polyp(c,540,1170,1.4,t,heads=5)
    for k in range(4):
        g=cl((l-.4-k*.5)/2.2);
        if g>0: jelly(c,lerp(540+[-60,40,90,-20][k],[220,440,660,860][k],ease(g)),lerp(800,560,ease(g)),lerp(.15,.6,ease(g)),t+k,tent=ease(g),glowc=False)
    if l>tn: helix(c,540,880,240,t,ease((l-tn)/.4))
    lab(c,'MISMO ADN' if l>tn else 'MEDUSAS NUEVAS',540,250,70,YE,1);ilu(c)
    return a
def s8(t,l,D):
    a,c=canvas();vg(c,[(0,'1d2b3a'),(1,'0c141e')]);tv=ct_(8,'10 veces')
    rr(c,90,1080,900,60,10,hx('7a5a3e'),6)
    rr(c,240,440,600,640,30,(.55,.8,.95,.25),8)
    c.save();c.new_path();c.rectangle(250,520,580,550);c.clip();vg(c,[(0,'2a7ab8'),(1,'0b3d6e')],520,1080);c.restore()
    line(c,[(240,520),(840,520)],5,(1,1,1,.6))
    jelly(c,540,760+20*sin(t),1.1,t,glowc=False)
    n=int(10*ease((l-tv+.6)/1.2))
    rr(c,390,320,300,0,1,WH,0)
    lab(c,f'× {n} EN 2 AÑOS' if n else 'LABORATORIO',540,250,72,YE,1)
    return a
def s9(t,l,D):
    a,c=canvas();sea(c,t,1);tt=ct_(9,'Peces')
    jelly(c,620,760,1.1,t)
    if l>tt-.3:
        g=ease((l-tt+.3)/1.2);fish(c,lerp(-200,330,g),720,1.1,t=t)
        g2=ease((l-tt-.4)/1.4);turtle(c,lerp(1300,860,g2),1060,.9,t)
    lab(c,'NO ES INVENCIBLE',540,250,66,YE,ease(l/.3));ilu(c)
    return a
def boat(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s)
    for k,col in enumerate(('e8443a','3b82e0','ffcc33','2fb573')): rr(c,-70+k*36,-40,34,30,3,hx(col),3)
    poly(c,[(-90,-10),(90,-10),(70,25),(-80,25)],hx('2a2a30'),4);rr(c,60,-62,22,52,3,WH,3);c.restore()
def s10(t,l,D):
    a,c=canvas();starbg(c,t,4)
    rot=-.5+l*.12;globe(c,540,760,380,rot,.3)
    def pj(lo,la):
        aa=lo*pi/180-rot;b=la*pi/180;z=cos(b)*cos(aa);x=cos(b)*sin(aa);yy=sin(b);yy,z=yy*cos(.3)-z*sin(.3),yy*sin(.3)+z*cos(.3);return 540+380*x,760-380*yy,z
    R=[(10,40),(-10,30),(-40,25),(-70,20)];g=ease((l-.4)/2.6)
    c.set_dash([16,12])
    for j in range(len(R)-1):
        pts=[]
        for u in range(21):
            k=u/20;lo=lerp(R[j][0],R[j+1][0],k);la=lerp(R[j][1],R[j+1][1],k)
            if (j+k)/3<=g: x,y,z=pj(lo,la);pts.append((x,y))
        if len(pts)>1: line(c,pts,7,YE)
    c.set_dash([])
    j=min(2.999,g*3);i=int(j);k=j-i;x,y,z=pj(lerp(R[i][0],R[i+1][0],k),lerp(R[i][1],R[i+1][1],k));boat(c,x,y-20,1)
    lab(c,'VIAJA EN BARCOS',540,250,70,YE,ease(l/.3))
    return a
def s11(t,l,D):
    a,c=canvas();sea(c,t);tq=TL[11]['s'][1]
    jelly(c,540,720,2.1,t);cycle(c,540,700,420,1,t)
    lab(c,'¿LO HARÍAS?' if l>tq-.1 else 'VOLVER A EMPEZAR',540,250,70,YE,1)
    return a
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11];CY=[1400]*12
frame=mkframe(J,SC,CY)
