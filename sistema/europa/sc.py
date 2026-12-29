import sys;sys.path[:0]=['/home/claude']
from cm import *
J=json.load(open('/home/claude/eu/tl.json'));TL=J['tl'];T=J['T'];ct_=ctf(J)
WH=(1,1,1);RD=hx('e8443a');ICE=hx('eae3d2');CRK=hx('a0603a');OC=hx('2f7fd8');OC2=hx('1c4f9a');ROCK=hx('8a6a52');HOT=hx('ff8a3d')
def _eu(c):
    R=400;c.translate(R,R)
    g=C.RadialGradient(-140,-140,40,0,0,R);g.add_color_stop_rgb(0,*hx('f6f0e2'));g.add_color_stop_rgb(1,*hx('c9b89a'));c.new_path();c.arc(0,0,R-4,0,2*pi);c.set_source(g);c.fill()
    c.save();c.new_path();c.arc(0,0,R-4,0,2*pi);c.clip()
    random.seed(21)
    for k in range(70):
        a=random.uniform(0,2*pi);r0=random.uniform(0,R);x,y=r0*cos(a),r0*sin(a);an=random.uniform(0,pi);L=random.uniform(150,700);pts=[]
        for j in range(12): u=j/11-.5;pts.append((x+cos(an)*L*u+25*sin(u*6+k),y+sin(an)*L*u+25*cos(u*5+k)))
        line(c,pts,random.uniform(3,9),(*CRK,random.uniform(.35,.8)))
    for k in range(25):
        ell(c,random.uniform(-R,R),random.uniform(-R,R),random.uniform(20,70),random.uniform(15,50),(*hx('b08a62'),.25),0)
    g=C.RadialGradient(-150,-150,R*.3,0,0,R);g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(.75,0,0,0,.05);g.add_color_stop_rgba(1,0,0,.05,.6);c.set_source(g);c.paint()
    c.restore();c.new_path();c.arc(0,0,R-4,0,2*pi);c.set_source_rgb(*INK);c.set_line_width(8);c.stroke()
def europa(c,x,y,r,al=1,rot=0):
    s=cache('eu',lambda:surf(800,800,_eu));c.save();c.translate(x,y);c.rotate(rot);c.scale(r/400,r/400);blit(c,s,-400,-400,al);c.restore()
def cutaway(c,x,y,r,t,open_=1):
    europa(c,x,y,r)
    if open_<=0: return
    a0=-pi/2-.75*open_;a1=-pi/2+.0
    for rr_,col in((r,ICE),(r*.9,OC),(r*.62,ROCK),(r*.3,hx('c84a2a'))):
        c.new_path();c.move_to(x,y);c.arc(x,y,rr_,a0,a1);c.close_path();c.set_source_rgb(*col);c.fill()
    for rr_ in(r,r*.9,r*.62,r*.3): c.new_path();c.arc(x,y,rr_,a0,a1);c.set_source_rgb(*INK);c.set_line_width(4);c.stroke()
    line(c,[(x,y),(x+r*cos(a0),y+r*sin(a0))],5,INK);line(c,[(x,y),(x+r*cos(a1),y+r*sin(a1))],5,INK)
    for k in range(6):
        u=(t*.3+k/6)%1;aa=lerp(a0+.1,a1-.1,(k*.37)%1);rr2=lerp(r*.64,r*.88,u);ell(c,x+rr2*cos(aa),y+rr2*sin(aa),5,5,(1,1,1,.6*(1-u)),0)
def jupiter(c,x,y,r,al=1):
    c.save();c.new_path();c.arc(x,y,r,0,2*pi);c.clip()
    cols=['d9b48a','f0dcc0','b8845a','efd8b4','a8704a','f2e2c8','c89a6a','e8d0aa','b07a50','f0dcc0']
    for k,cc in enumerate(cols):
        y0=y-r+k*2*r/len(cols);c.new_path();c.rectangle(x-r,y0,2*r,2*r/len(cols)+2);c.set_source_rgba(*hx(cc),al);c.fill()
    ell(c,x+r*.3,y+r*.35,r*.16,r*.09,(*hx('c8553a'),al),0)
    g=C.RadialGradient(x-r*.4,y-r*.4,r*.2,x,y,r);g.add_color_stop_rgba(0,1,1,1,.1);g.add_color_stop_rgba(.6,0,0,0,0);g.add_color_stop_rgba(1,0,0,.05,.7*al);c.set_source(g);c.paint();c.restore()
def moon(c,x,y,r):
    ell(c,x,y,r,r,hx('b8b8b8'),6);random.seed(5)
    for k in range(14):
        a=random.uniform(0,2*pi);d=random.uniform(0,r*.75);cr=random.uniform(.06,.18)*r;ell(c,x+d*cos(a),y+d*sin(a),cr,cr,hx('9a9a9a'),0)
def therm(c,x,y,f):
    rr(c,x-28,y-260,56,300,28,WH,6);ell(c,x,y+60,52,52,hx('5ab8ff'),6);rr(c,x-14,y-240+220*(1-f)*0+190,28,110,12,hx('5ab8ff'),0)
    for k in range(6): line(c,[(x+30,y-230+k*40),(x+48,y-230+k*40)],4,WH)
def craft(c,x,y,s,rot=0,kind=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    if kind==0: # Juno-like: 3 panels
        for a in(0,2*pi/3,4*pi/3):
            c.save();c.rotate(a);rr(c,40,-22,190,44,6,hx('2a4a8a'),5)
            for k in range(1,4): line(c,[(40+k*47,-22),(40+k*47,22)],3,hx('6a8acf'))
            c.restore()
        ell(c,0,0,50,50,hx('d0d0d8'),5);ell(c,0,0,22,22,hx('ffcc33'),4)
    else: # Clipper-like: 2 long wings + dish
        for sx in(-1,1):
            rr(c,sx*60 if sx>0 else -460,-40,400,80,6,hx('2a4a8a'),5)
            for k in range(1,6): xx=(60+k*67)*sx;line(c,[(xx,-40),(xx,40)],3,hx('6a8acf'))
        line(c,[(-60,0),(60,0)],12,INK);rr(c,-55,-80,110,160,14,hx('d0d0d8'),5);ell(c,0,-105,90,30,WH,5);ell(c,0,-105,14,8,INK,0)
    c.restore()
def ilu(c): tx(c,'(ilustración)',890,1235,32,WH,.7,sh=True)
def bg(c,t,s=3): starbg(c,t,s)
def s0(t,l,D):
    a,c=canvas();bg(c,t);tb=TL[0]['s'][1]
    if l<tb-.15:
        z=lerp(1.12,1,ease(l/2));cutaway(c,540,780,420*z,t,ease((l-.25)/.7))
        lab(c,'BAJO EL HIELO',540,250,70,YE,1)
    else:
        k=ease((l-tb+.15)/.5)
        ell(c,330,800,150,150,OC,6);ell(c,300,770,40,26,(1,1,1,.4),0)
        r2=150*2**(1/3);ell(c,750,800,r2*k,r2*k,OC,6) if k>0 else None
        tx(c,'Tierra',330,1030,44,WH,1,sh=False);tx(c,'Europa',750,1060,44,WH,k,sh=False)
        tx(c,'(toda el agua)',540,1130,34,WH,.7,sh=False)
        lab(c,'MÁS DEL DOBLE',540,250,70,YE,1)
    return a
def s1(t,l,D):
    a,c=canvas();bg(c,t);tm=ct_(1,'Un poco')
    if l<tm:
        jupiter(c,1050,760,520);an=l*.5+2.6;europa(c,540+60*cos(an),760+40*sin(an),150)
        tx(c,'Júpiter',900,1180,44,WH,1,sh=True);lab(c,'EUROPA',540,250,72,YE,1)
    else:
        k=ease((l-tm)/.6);europa(c,330,780,0.9*200);moon(c,770,780,200*k) if k>0 else None
        tx(c,'Europa',330,1040,44,WH,1,sh=False);tx(c,'Nuestra Luna',770,1040,44,WH,k,sh=False);tx(c,'3.100 km',330,1095,36,YE,1,sh=False)
        lab(c,'90 % DE LA LUNA',540,250,66,YE,1)
    return a
def s2(t,l,D):
    a,c=canvas();vg(c,[(0,'05060f'),(.5,'121830'),(1,'2a2f40')]);tg=ct_(2,'130')
    z=lerp(1,1.15,l/D);c.save();c.translate(540,1250);c.scale(z,z);c.translate(-540,-1250)
    europa(c,540,2400,1650)
    c.restore()
    if l>tg-.2:
        f=ease((l-tg+.2)/.8);therm(c,860,700,f);lab(c,'−130 °C',860,450,56,hx('9fdcff'),f)
    lab(c,'HIELO Y GRIETAS',540,250,68,YE,1);ilu(c)
    return a
def s3(t,l,D):
    a,c=canvas();bg(c,t);tc=ct_(3,'calor')
    jupiter(c,-80,780,420)
    sq=.13*sin(l*3.2);rx=230*(1+sq);ry=230*(1-sq)
    c.save();c.translate(700,780);c.scale(rx/230,ry/230)
    if l>tc-.3: glow(c,0,0,260,(1,.45,.15),.8*ease((l-tc+.3)/.6))
    europa(c,0,0,230,.92 if l>tc-.3 else 1);c.restore()
    arrow(c,940,780,1000+60*sq,780,12,YE,1);arrow(c,460,780,400-60*sq,780,12,YE,1)
    arrow(c,700,520,700,560+60*sq,12,hx('9fdcff'),1);arrow(c,700,1040,700,1000-60*sq,12,hx('9fdcff'),1)
    lab(c,'CALOR' if l>tc-.2 else 'ESTIRA Y APRIETA',540,250,66,YE,1);ilu(c)
    return a
def s4(t,l,D):
    a,c=canvas();vg(c,[(0,'05060f'),(1,'0a0c22')]);tk=ct_(4,'60 a 150')
    Y0=420;rr_=lambda y,h,col:(c.new_path(),c.rectangle(-10,y,1100,h),c.set_source_rgb(*col),c.fill())
    rr_(Y0,150,ICE);line(c,[(-10,Y0+150),(1100,Y0+150)],6,INK)
    g=C.LinearGradient(0,Y0+150,0,1180);g.add_color_stop_rgb(0,*OC);g.add_color_stop_rgb(1,*OC2);c.new_path();c.rectangle(-10,Y0+150,1100,1180-Y0-150);c.set_source(g);c.fill()
    rr_(1180,80,ROCK);line(c,[(-10,1180),(1100,1180)],6,INK)
    for k in range(14):
        u=(l*.25+k/14)%1;ell(c,(k*97)%1080,lerp(1170,Y0+160,u),6+k%3*3,6+k%3*3,(1,1,1,.4*(1-u)),0)
    tx(c,'HIELO',540,Y0+95,56,INK,1,sh=False);tx(c,'AGUA LÍQUIDA',540,800,60,WH,ease(l/.5),sh=True)
    if l>tk-.2:
        f=ease((l-tk+.2)/.5);line(c,[(880,Y0+170),(880,1160)],8,(*YE,f));P(c,[(880,Y0+160),(860,Y0+200),(900,Y0+200)],(*YE,f));P(c,[(880,1170),(860,1130),(900,1130)],(*YE,f))
        lab(c,'60–150 km',880,980,46,YE,f)
    lab(c,'UN OCÉANO OCULTO',540,250,66,YE,1);ilu(c)
    return a
def s5(t,l,D):
    a,c=canvas();bg(c,t);tj=ct_(5,'Juno');tk=ct_(5,'29 km')
    europa(c,540,2050,1250)
    if True:
        k=cl(l/D);x=lerp(-100,1180,k);craft(c,x,560,.8,l*.6)
        for j in range(4):
            u=(l*1.5+j/4)%1;c.new_path();c.arc(x,560,40+u*300,pi*.3,pi*.7);c.set_source_rgba(*hx('9fdcff'),.7*(1-u));c.set_line_width(6);c.stroke()
    if l>tk-.2:
        f=back((l-tk+.2)/.4);lab(c,'≈ 29 km DE HIELO',540,1000,56,YE,min(1,f))
    lab(c,'MEDICIÓN DE JUNO',540,250,64,YE,1);ilu(c)
    return a
def mount(c,x,yb,h,w):
    poly(c,[(x-w/2,yb),(x-w*.1,yb-h*.85),(x,yb-h),(x+w*.12,yb-h*.8),(x+w/2,yb)],hx('7a7f8f'),5)
    poly(c,[(x-w*.1,yb-h*.85),(x,yb-h),(x+w*.12,yb-h*.8),(x+w*.04,yb-h*.74),(x-w*.03,yb-h*.8)],WH,4)
def s6(t,l,D):
    a,c=canvas();bg(c,t);yb=1180;ppk=25.5
    c.new_path();c.rectangle(170,yb-29*ppk,260,29*ppk);c.set_source_rgb(*hx('d8eef8'));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
    tx(c,'29 km',300,yb-29*ppk-30,48,YE,1,sh=False);tx(c,'hielo',300,yb+60,40,WH,1,sh=False)
    for k in range(3):
        f=back((l-.2-k*.35)/.35)
        if f>0: c.save();c.translate(780,yb-k*8.85*ppk);c.scale(f,f);mount(c,0,0,8.85*ppk,300);c.restore()
    tx(c,'3 × Everest',780,yb+60,40,WH,1,sh=False)
    lab(c,'MÁS QUE 3 EVEREST',540,250,64,YE,1)
    return a
def s7(t,l,D):
    a,c=canvas();vg(c,[(0,'0a2a5a'),(1,'030a1a')]);tv=ct_(7,'vida')
    poly(c,[(-20,1250),(-20,1100),(200,1080),(380,1120),(520,1060),(700,1110),(900,1070),(1100,1100),(1100,1250)],ROCK,6)
    for x,h in((300,230),(700,300)):
        poly(c,[(x-60,1110),(x-25,1110-h),(x+25,1110-h),(x+60,1110)],hx('4a3a32'),6)
        for k in range(10):
            u=(l*.5+k/10)%1;r=20+u*70;ell(c,x+20*sin(u*8+k),1110-h-u*420,r,r*.8,(1,.6,.3,.35*(1-u)),0)
        glow(c,x,1110-h,140,(1,.5,.2),.5)
    for k in range(20):
        u=(l*.3+k/20)%1;ell(c,(k*131)%1080,lerp(1100,330,u),4,4,(1,1,1,.4*(1-u)),0)
    if l>tv-.3:
        f=back((l-tv+.3)/.4);lab(c,'?',540,560,150,YE,min(1,f))
    lab(c,'¿VIDA?' if l>tv-.2 else 'FONDO DEL OCÉANO',540,250,66,YE,1);ilu(c)
    return a
def s8(t,l,D):
    a,c=canvas();bg(c,t);tm=ct_(8,'30 metros');tn=ct_(8,'Europa Clipper')
    if l<tn-.2:
        y=lerp(1150,300,ease(l/2.2)**2);c.save();c.translate(540,y)
        for k in range(8): ell(c,0,260+k*40,40-k*3,40-k*3,(1,.6+.04*k,.2,.7-.08*k),0)
        rr(c,-45,-180,90,420,30,WH,6);P(c,[(-45,-170),(45,-170),(0,-280)],(*WH,1));line(c,[(-45,-170),(0,-280),(45,-170)],6,INK)
        c.restore();lab(c,'2024',540,420,90,WH,1)
    else:
        f=ease((l-tn+.2)/.6);craft(c,540,760,lerp(.5,1.05,f),-.05,1)
        if l>tm-.3:
            k=ease((l-tm+.3)/.5);line(c,[(60,920),(1020,920)],6,(*YE,k));P(c,[(50,920),(90,900),(90,940)],(*YE,k));P(c,[(1030,920),(990,900),(990,940)],(*YE,k));lab(c,'+30 m',540,1000,56,YE,max(.01,k))
    lab(c,'EUROPA CLIPPER',540,250,66,YE,1);ilu(c)
    return a
def s9(t,l,D):
    a,c=canvas();bg(c,t);tc=ct_(9,'50');tk=ct_(9,'25 km')
    jupiter(c,540,780,170)
    c.set_dash([10,12])
    for k in range(5): c.save();c.translate(540,780);c.rotate(k*.6);c.scale(1,.42);c.new_path();c.arc(0,0,400,0,2*pi);c.restore();c.set_source_rgba(1,1,1,.3);c.set_line_width(3);c.stroke()
    c.set_dash([])
    an=l*.9;ex,ey=540+330*cos(an),780+150*sin(an);europa(c,ex,ey,55)
    ca=l*1.4;cx,cy=540+400*cos(ca)*cos(.6)-170*sin(ca)*sin(.6),780+400*cos(ca)*sin(.6)+170*sin(ca)*cos(.6);craft(c,cx,cy,.12,0,1)
    n=int(50*ease((l-tc+.3)/1.6)) if l>tc-.3 else 0
    lab(c,'2030',540,430,80,WH,1)
    if n: lab(c,f'{n} PASADAS',540,1130,56,YE,1)
    lab(c,'LLEGADA',540,250,70,YE,1);ilu(c)
    return a
def s10(t,l,D):
    a,c=canvas();bg(c,t);tq=TL[10]['s'][1]
    glow(c,540,780,600,(.3,.6,1),.35);cutaway(c,540,780,400,t,1)
    if l>tq-.2: lab(c,'?',780,520,120,YE,back((l-tq+.2)/.4))
    lab(c,'¿QUÉ HAY AHÍ ABAJO?' if l>tq-.1 else 'UN OCÉANO ESCONDIDO',540,250,62,YE,1)
    return a
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10];CY=[1400]*11
frame=mkframe(J,SC,CY)
