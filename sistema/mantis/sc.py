import sys;sys.path[:0]=['/home/claude']
from cm import *
J=json.load(open('/home/claude/ma/tl.json'));TL=J['tl'];T=J['T'];ct_=ctf(J)
GR=hx('2fa36b');GR2=hx('1f7a52');OR=hx('ff7a2e');RD=hx('e8344a');BL=hx('3d8bff');CY_=hx('5fe0ff')
def reef(c,t,dark=False):
    vg(c,[(0,'0b5f7e' if not dark else '073248'),(.6,'06405e' if not dark else '041e30'),(1,'032438' if not dark else '020e1a')])
    for i in range(6):
        x=(i*190+t*20)%1300-110;c.new_path();c.move_to(x,0);c.line_to(x+80,0);c.line_to(x+240,1500);c.line_to(x+140,1500);c.close_path();c.set_source_rgba(1,1,1,.03);c.fill()
    random.seed(3)
    for i in range(26):
        x=random.uniform(0,1080);y=(random.uniform(0,1900)-t*random.uniform(20,50))%1900;ell(c,x,y,3,3,(1,1,1,.22),0)
def floor(c,y):
    c.new_path();c.move_to(-20,y)
    for x in range(0,1121,40): c.line_to(x,y+14*sin(x/110))
    c.line_to(1100,1920);c.line_to(-20,1920);c.close_path();g=C.LinearGradient(0,y,0,1920);g.add_color_stop_rgb(0,*hx('cdb689'));g.add_color_stop_rgb(1,*hx('7c6844'));c.set_source(g);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
    random.seed(5)
    for k in range(5):
        x=random.uniform(0,1080);cx=x;
        for j in range(4): line(c,[(cx,y+10),(cx+40*sin(j*1.7+t if 0 else j*1.7),y-90-j*30)],14,hx(['e86a8a','f0a04a','b07ad8','e86a8a','f0a04a'][k]))
def shrimp(c,X,Y,s,t,strike=0,flip=False,eyes=0):
    # strike: 0 plegado, 1 extendido
    c.save();c.translate(X,Y);c.scale(-s if flip else s,s)
    # cola y segmentos (de atrás a delante)
    segs=[(-330,10,60,48),(-270,0,62,58),(-205,-6,66,66),(-138,-10,70,72),(-70,-12,72,76),(0,-12,76,80)]
    # abanico de cola
    for k,a in enumerate((-.6,-.2,.2,.6)):
        c.save();c.translate(-370,14);c.rotate(pi+a+.08*sin(t*3+k));ell(c,60,0,62,22,OR if k%2 else hx('3db0e0'),5);c.restore()
    # patas
    for k in range(5):
        x=-60-k*55;line(c,[(x,50),(x-10,110+6*sin(t*6+k)),(x-20,140)],14,INK);line(c,[(x,50),(x-10,110+6*sin(t*6+k)),(x-20,140)],8,OR)
    for i,(x,y,rx,ry) in enumerate(segs):
        ell(c,x,y,rx,ry,GR if i%2 else GR2,5)
        line(c,[(x-rx*.3,y-ry*.85),(x+rx*.2,y-ry*.9)],5,(1,1,1,.25))
    # cabeza
    ell(c,90,-20,80,70,hx('3cbf7a'),5)
    # antenas
    for k,(ax,ay) in enumerate(((150,-60),(160,-40))):
        line(c,[(ax,ay),(250,ay-120+10*sin(t*4+k)),(330,ay-200+15*sin(t*3+k))],5,OR)
    ell(c,170,-58,30,12,OR,4,-.4)
    # ojos en pedúnculo
    for k,(ex,ey) in enumerate(((120,-95),(150,-100))):
        a=eyes*sin(t*2.3+k*2.1)*.6
        ox=ex+40*sin(a);oy=ey-55*cos(a);line(c,[(ex,ey+20),(ox,oy)],16,INK);line(c,[(ex,ey+20),(ox,oy)],9,hx('3cbf7a'))
        c.save();c.translate(ox,oy);c.rotate(a);ell(c,0,0,22,30,hx('2b5aa8'),4);rr(c,-22,-5,44,10,4,hx('f4d35e'),0);c.restore()
    # brazo martillo
    sp=strike;sh=(150,30)
    a1=lerp(2.2,0.15,sp);a2=lerp(-2.6,0.0,sp)
    e=(sh[0]+95*cos(a1),sh[1]+95*sin(a1));h=(e[0]+110*cos(a1+a2),e[1]+110*sin(a1+a2))
    limb(c,[sh,e],30,RD);limb(c,[e,h],26,RD)
    ell(c,h[0],h[1],34,30,hx('ff4f6a'),5,a1+a2)
    c.restore()
    return (X+(h[0] if not flip else -h[0])*s,Y+h[1]*s)
def shell(c,x,y,r,crack=0):
    ell(c,x,y,r,r*.85,hx('d9c3a0'),6)
    for k in range(3): c.new_path();c.arc(x+r*.1*k,y,r*(.75-k*.22),pi*.2,pi*1.7);c.set_source_rgb(*hx('8e6f4e'));c.set_line_width(6);c.stroke()
    if crack>0:
        line(c,[(x-r*.2,y-r*.8),(x,y-r*.3),(x-r*.25,y),(x+r*.1,y+r*.4),(x-r*.1,y+r*.8*crack)],7,INK)
def bubbles(c,x,y,t0,l,seed=1,n=24,R=120,pop=None):
    random.seed(seed)
    for k in range(n):
        an=random.uniform(0,2*pi);d=random.uniform(.2,1)*R;r=random.uniform(6,20)
        g=ease((l-t0)/.25);
        if pop is not None and l>pop: g*=max(0,1-(l-pop)/.15)
        if g>0: ell(c,x+cos(an)*d,y+sin(an)*d,r*g,r*g,(.85,.95,1,.75),3)
def flash(c,x,y,l,t0,r=260):
    f=max(0,1-abs(l-t0)/.18)
    if f>0: glow(c,x,y,r,(1,1,.85),f)
def cyc(l,per=1.3,off=.4):
    q=((l+per-off)%per)/per
    return 1 if q<.12 else (1-ease((q-.12)/.6))
def s0(t,l,D):
    a,c=canvas();reef(c,t);floor(c,1150)
    sp=cyc(l,1.4,.25);q=((l+1.4-.25)%1.4)
    shell(c,860,1060,105,ease(l/2))
    shrimp(c,430,970,.95,t,sp)
    bubbles(c,750,1010,0,q,n=20,R=110,pop=.35);flash(c,750,1010,q,.38)
    lab(c,'¡AGUA HIRVIENDO!',540,240,64,YE,1)
    tx(c,'(sin fuego)',540,330,42,(1,1,1),1)
    return a
def s1(t,l,D):
    a,c=canvas();reef(c,t);floor(c,1150)
    shrimp(c,560,820,1.35,t,.0,eyes=.4)
    f=ease((l-ct_(1,'funciona'))/.4)
    if f>0:
        c.save();c.translate(830,520);c.scale(f,f);rr(c,-20,0,40,170,10,hx('8a5a3a'),5);rr(c,-80,-50,160,70,14,hx('9aa0aa'),5);c.restore()
        arrow(c,790,640,700,800,12,YE,f)
    lab(c,'CAMARÓN MANTIS',540,240,70,YE,back(l/.4))
    tx(c,'(ilustración)',880,1250,34,(1,1,1),.7,sh=False)
    return a
def gauge(c,x,y,r,v,vmax,lbl,al=1):
    c.new_path();c.arc(x,y,r,pi,2*pi);c.set_source_rgba(1,1,1,.12*al);c.set_line_width(40);c.stroke()
    c.new_path();c.arc(x,y,r,pi,pi+pi*v/vmax);c.set_source_rgba(*YE,al);c.set_line_width(40);c.stroke()
    an=pi+pi*v/vmax;line(c,[(x,y),(x+(r-30)*cos(an),y+(r-30)*sin(an))],12,(1,1,1,al));ell(c,x,y,22,22,(1,1,1,al),0)
    tx(c,lbl,x,y+90,80,YE,al)
def s2(t,l,D):
    a,c=canvas();reef(c,t,True);tg=ct_(2,'con una')
    v=80*ease((l-.2)/1.0);gauge(c,540,700,300,v,120,f'{int(v)} km/h')
    f=ease((l-tg)/.5)
    if f>0:
        tx(c,f'{int(10000*ease((l-tg)/1.2)):,}'.replace(',','.')+' g',540,1050,110,(1,1,1),f)
        tx(c,'veces la gravedad',540,1130,44,(1,1,1),f*.85)
    lab(c,'VELOCIDAD',540,240,70,YE,ease(l/.3))
    return a
def s3(t,l,D):
    a,c=canvas();reef(c,t,True);tb=TL[3]['s'][1]
    tx(c,'< 0,003 s',540,520,130,YE,ease(l/.3))
    tx(c,'todo el golpe',540,620,48,(1,1,1),ease(l/.3))
    f=ease((l-tb)/.4)
    if f>0:
        rr(c,140,860,800,70,35,(1,1,1,.12),0);rr(c,140,860,800*f,70,35,hx('9aa0aa'),4);tx(c,'parpadeo',540,1000,50,(1,1,1),f)
        rr(c,140,1060,max(18,800*.015),70,9,YE,4);tx(c,'golpe',300,1110,50,YE,f)
    lab(c,'RAPIDÍSIMO',540,240,70,YE,ease(l/.3))
    return a
def saddle(c,x,y,s,sq,col):
    c.save();c.translate(x,y);c.scale(s,s*(1-.45*sq))
    c.new_path();c.move_to(-180,-40);c.curve_to(-90,40,90,40,180,-40);c.curve_to(150,40,150,90,180,140);c.curve_to(90,70,-90,70,-180,140);c.curve_to(-150,90,-150,40,-180,-40);c.close_path()
    c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(6/s);c.stroke()
    for k in range(4): c.new_path();c.move_to(-170+k*10,-20+k*40);c.curve_to(-90,50+k*35,90,50+k*35,170-k*10,-20+k*40);c.set_source_rgba(0,0,0,.2);c.set_line_width(4/s);c.stroke()
    c.restore()
def s4(t,l,D):
    a,c=canvas();reef(c,t,True);t1=ct_(4,'carga');t2=ct_(4,'traba');t3=ct_(4,'suelta')
    sq=ease((l-t1)/.5)*(1-ease((l-t3)/.15))
    saddle(c,540,680,1.6,sq,hx('ff6a52'))
    if l>t1 and l<t3+.3:
        arrow(c,540,380,540,500+60*sq,14,YE,1);arrow(c,540,1000,540,880-60*sq,14,YE,1)
    g=ease((l-t2)/.3)*(1-ease((l-t3)/.2))
    if g>0:
        rr(c,800,600,110,90,16,hx('f4d35e'),5);c.new_path();c.arc(855,600,38,pi,2*pi);c.set_source_rgb(*INK);c.set_line_width(14);c.stroke()
    h=ease((l-t3)/.25)
    if h>0:
        for k in range(8):
            an=k*pi/4;line(c,[(540+cos(an)*260,680+sin(an)*190),(540+cos(an)*(260+120*h),680+sin(an)*(190+90*h))],10,(*YE,1-h*.3))
    W=['CARGA','TRABA','¡SUELTA!'];i=2 if l>t3 else (1 if l>t2 else 0)
    lab(c,'MUELLE' if l<t1 else W[i],540,240,72,YE,1)
    tx(c,'(esquema)',880,1060,34,(1,1,1),.7,sh=False)
    return a
def s5(t,l,D):
    a,c=canvas();reef(c,t,True);tb=TL[5]['s'][1]
    if l<tb:
        sp=ease((l-.2)/.15);p=shrimp(c,400,900,.9,t,sp)
        bubbles(c,680,890,.4,l,seed=4,n=34,R=170)
        f=ease((l-ct_(5,'en burbujas'))/.3)
        lab(c,'BURBUJAS',540,240,72,YE,ease(l/.3))
        if f>0: lab(c,'SIN CALOR',540,340,52,(1,1,1),f)
        tx(c,'(ilustración)',880,1250,34,(1,1,1),.7,sh=False)
        return a
    k=l-tb;shrimp(c,400,720,.9,t,1)
    bubbles(c,680,710,-1,k+1,seed=4,n=34,R=150,pop=1.4);flash(c,680,710,k+1,1.5,320)
    # gráfica dos picos
    g=ease((k-.8)/.6)
    if g>0:
        x0,y0=160,1200;pts=[]
        for i in range(101):
            u=i/100;v=exp_peak(u,.3,.03)+.6*exp_peak(u,.62,.03);pts.append((x0+760*u,y0-200*v*g))
        line(c,pts,8,YE);tx(c,'1',x0+760*.3,y0-230,44,(1,1,1),g);tx(c,'2',x0+760*.62,y0-160,44,(1,1,1),g)
        line(c,[(x0,y0),(x0+760,y0)],4,(1,1,1,.5))
    lab(c,'¡2.º GOLPE!',540,240,72,YE,back(k/.4))
    return a
def exp_peak(u,m,w): return math.exp(-((u-m)/w)**2)
def s6(t,l,D):
    a,c=canvas();reef(c,t);floor(c,1150)
    sp=cyc(l,1.0,.3);q=((l+1.0-.3)%1.0)
    cr=ease((l-.5)/1.6)
    shell(c,840,1050,115,cr)
    if cr>.95:
        random.seed(2)
        for k in range(10): an=random.uniform(-pi,0);d=(l-2.1)*200;ell(c,840+cos(an)*d,1000+sin(an)*d,14,10,hx('d9c3a0'),3)
    shrimp(c,410,960,.95,t,sp);flash(c,735,1010,q,.32,200)
    lab(c,'¡CRAC!',540,240,80,YE,ease((l-.6)/.3))
    return a
def s7(t,l,D):
    a,c=canvas();reef(c,t,True);tb=TL[7]['s'][1];tn=ct_(7,'Nosotros')
    if l<tb:
        # ojo grande
        X,Y=540,620
        ell(c,X,Y,190,250,hx('2b5aa8'),6)
        for k in range(6): rr(c,X-190,Y-36+k*14,380,8,4,hx(['f4d35e','ff7a2e','e8344a','b07ad8','3db0e0','2fa36b'][k]),0)
        f=ease((l-ct_(7,'12 tipos'))/.5)
        cols=['7a2bd8','4a3be8','2f7ae8','2fb0e8','2fd8b0','3fd84a','a8e02f','f0e02f','f0a02f','f0602f','e82f3a','b02f6a']
        for k in range(12):
            g=ease((l-ct_(7,'12 tipos')-k*.06)/.25)
            if g>0: ell(c,140+k*72,1000,30*g,30*g,hx(cols[k]),4)
        if f>0: tx(c,'12',100,1110,1,YE,0);tx(c,'camarón: 12',540,1100,48,YE,f)
        h=ease((l-tn)/.4)
        if h>0:
            for k,cc in enumerate(['e82f3a','3fd84a','2f7ae8']): ell(c,430+k*110,1190,30*h,30*h,hx(cc),4)
            tx(c,'tú: 3',840,1205,46,(1,1,1),h)
        lab(c,'OJOS',540,240,72,YE,ease(l/.3))
        return a
    k=l-tb
    for j,X in enumerate((330,750)):
        an=.7*sin(t*2.1+j*2.3)+.4*sin(t*3.7+j);c.save();c.translate(X,760);c.rotate(an)
        line(c,[(0,250),(0,0)],40,INK);line(c,[(0,250),(0,0)],26,hx('3cbf7a'))
        ell(c,0,-60,110,150,hx('2b5aa8'),6);rr(c,-110,-80,220,40,10,hx('f4d35e'),0);c.restore()
    lab(c,'CADA UNO A SU AIRE',540,240,64,YE,ease(k/.3))
    return a
def s8(t,l,D):
    a,c=canvas();reef(c,t,True);tp=ct_(8,'distingue')
    f=ease((l-tp)/.4)
    rr(c,180,480,330,330,30,hx('3fb04a'),6);rr(c,570,480,330,330,30,hx('4ab83f'),6)
    tx(c,'¿iguales?',540,420,50,(1,1,1),ease(l/.3))
    if f>0:
        tx(c,'TÚ',300,960,56,(1,1,1),f);tx(c,'✓ distintos',300,1040,46,hx('5fe08a'),f)
        tx(c,'CAMARÓN',780,960,56,(1,1,1),f);tx(c,'✗ le cuesta',780,1040,46,hx('ff6a6a'),f)
    lab(c,'SORPRESA',540,240,72,YE,ease(l/.3))
    return a
def s9(t,l,D):
    a,c=canvas();reef(c,t);floor(c,1150)
    sp=cyc(l,1.6,.4);q=((l+1.6-.4)%1.6)
    shell(c,830,1060,100,0);shrimp(c,380,950,1.0,t,sp,eyes=.5)
    bubbles(c,720,1010,0,q,n=18,R=100,pop=.35);flash(c,720,1010,q,.38)
    qq=ease((l-TL[9]['s'][1])/.3)
    lab(c,'¿GOLPE U OJOS?' if qq>0 else 'GOLPE + OJOS',540,240,68,YE,1)
    return a
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9];CY=[1420]*10
frame=mkframe(J,SC,CY)
