import sys;sys.path[:0]=['/home/claude']
from cm import *
J=json.load(open('/home/claude/io/tl.json'));TL=J['tl'];T=J['T']
WH=(1,1,1);OR=hx('ff7a1a');RD=hx('e8401c');LV=hx('ffb020')
def ilu(c): tx(c,'(ilustración)',880,1240,32,WH,.7,sh=True)
def capi(i,w):
    for a,b,s in J['cap']:
        if a>=TL[i]['a']-.01 and w in s.replace('*',''): return a-TL[i]['a']
    return 0
def mkspots():
    r=random.Random(7);S=[]
    cols=[hx('c8641e'),hx('8a3a14'),hx('2a1a10'),hx('f4f0d8'),hx('d8a03a'),hx('b84a1a'),hx('f0e070')]
    for j in range(170):
        a=r.uniform(0,2*pi);b=math.asin(r.uniform(-1,1));S.append((a,b,r.uniform(.03,.13),r.choice(cols),r.uniform(.5,.95)))
    return S
SP=mkspots()
def mkhot(n=400):
    r=random.Random(11);return [(r.uniform(0,2*pi),math.asin(r.uniform(-.95,.95))) for j in range(n)]
HOT=mkhot()
def proj(a,b,rot):
    a=a-rot;return cos(b)*sin(a),sin(b),cos(b)*cos(a)
def io(c,X,Y,R,rot,t=0,hot=0,lit=1):
    glow(c,X,Y,R*1.25,(1,.8,.3),.18*lit)
    ell(c,X,Y,R,R,hx('e6cc48'),0);c.save();c.new_path();c.arc(X,Y,R,0,2*pi);c.clip()
    for a,b,s,col,al in SP:
        x,y,z=proj(a,b,rot)
        if z>-.05: ell(c,X+R*x,Y-R*y,R*s*max(z,.05),R*s*.8,(*col,al),0,rot=0)
    if hot:
        for j,(a,b) in enumerate(HOT[:int(hot)]):
            x,y,z=proj(a,b,rot)
            if z>.05: ell(c,X+R*x,Y-R*y,max(2,R*.016),max(2,R*.016),(1,.25+.3*sin(t*5+j),.05,.95),0)
    g=C.RadialGradient(X-R*.45,Y-R*.4,R*.1,X,Y,R*1.02);g.add_color_stop_rgba(0,1,1,.9,.25);g.add_color_stop_rgba(.55,0,0,0,0);g.add_color_stop_rgba(1,.1,0,0,.8);c.set_source(g);c.paint();c.restore()
def plume(c,X,Y,R,ang,h,t,al=1,seed=0):
    # columna en el borde del disco, en ángulo ang (pantalla), altura h en px
    if al<=0 or h<=1: return
    c.save();c.translate(X+R*cos(ang),Y+R*sin(ang));c.rotate(ang+pi/2);c.push_group()
    w=h*.55;c.new_path();c.move_to(-8,4);c.curve_to(-w*.2,-h*.5,-w*1.1,-h*.75,-w,-h*.9);c.curve_to(-w*.6,-h*1.08,w*.6,-h*1.08,w,-h*.9);c.curve_to(w*1.1,-h*.75,w*.2,-h*.5,8,4);c.close_path()
    g=C.LinearGradient(0,0,0,-h);g.add_color_stop_rgba(0,1,.85,.5,.9);g.add_color_stop_rgba(.5,.85,.9,1,.55);g.add_color_stop_rgba(1,.75,.85,1,.25);c.set_source(g);c.fill()
    r=random.Random(seed)
    for j in range(26):
        k=(t*.35+r.random())%1;s=r.uniform(-1,1)
        x=s*w*k*1.0;y=-h*(1-(1-k)**2)*.95
        ell(c,x,y,3+4*(1-k),3+4*(1-k),(1,.95,.8,.8*(1-k)),0)
    c.pop_group_to_source();c.paint_with_alpha(al);c.restore()
def jup(c,X,Y,R,ph=0):
    c.save();c.new_path();c.arc(X,Y,R,0,2*pi);c.clip()
    B=['d8b890','c48a5a','efe0c4','b8764a','e8d2b0','a86a40','f0e4cc','c89a6a','e4cca8','b07a50','ead8b8']
    for j in range(len(B)):
        y0=Y-R+j*2*R/len(B);c.rectangle(X-R,y0,2*R,2*R/len(B)+2);c.set_source_rgb(*hx(B[j]));c.fill()
    for j in range(40):
        y=Y-R+(j*53%int(2*R));x=X-R+((j*97+ph*40)%(2*R));ell(c,x,y,R*.12,R*.012,(1,1,1,.15),0)
    ell(c,X+R*.3*cos(ph*.3),Y+R*.38,R*.2,R*.11,hx('c0502a'),0);ell(c,X+R*.3*cos(ph*.3),Y+R*.38,R*.13,R*.06,hx('d87048'),0)
    g=C.RadialGradient(X-R*.4,Y-R*.4,R*.1,X,Y,R*1.02);g.add_color_stop_rgba(0,1,1,1,.2);g.add_color_stop_rgba(.6,0,0,0,0);g.add_color_stop_rgba(1,0,0,.05,.8);c.set_source(g);c.paint();c.restore()
def moon(c,X,Y,R):
    ell(c,X,Y,R,R,hx('b8b8b8'),0);c.save();c.new_path();c.arc(X,Y,R,0,2*pi);c.clip()
    r=random.Random(5)
    for j in range(22): ell(c,X+r.uniform(-R,R),Y+r.uniform(-R,R),R*r.uniform(.05,.22),R*r.uniform(.05,.2),(.4,.4,.42,.55),0)
    g=C.RadialGradient(X-R*.45,Y-R*.4,R*.1,X,Y,R*1.02);g.add_color_stop_rgba(0,1,1,1,.2);g.add_color_stop_rgba(.6,0,0,0,0);g.add_color_stop_rgba(1,0,0,0,.8);c.set_source(g);c.paint();c.restore()
def bgs(c,t,seed=3): starbg(c,t,seed,6)
def ground(c,y0,t,lava=0):
    g=C.LinearGradient(0,y0,0,1920);g.add_color_stop_rgb(0,*hx('e0c040'));g.add_color_stop_rgb(.3,*hx('b07a28'));g.add_color_stop_rgb(1,*hx('3a2410'));c.rectangle(0,y0,1080,1920-y0);c.set_source(g);c.fill()
    r=random.Random(4)
    for j in range(30): ell(c,r.uniform(0,1080),y0+r.uniform(20,300),r.uniform(30,110),r.uniform(6,20),(*r.choice([hx('c8641e'),hx('f4f0d8'),hx('8a3a14')]),.6),0)
def s0(t,l,D):
    a,c=canvas();bgs(c,t);z=lerp(1.12,1,ease(l/2.5));c.save();c.translate(540,800);c.scale(z,z);c.translate(-540,-800)
    jup(c,1040,260,330,t);R=380;io(c,540,820,R,t*.15,t,lit=1.2)
    for j,(an,h) in enumerate([(-2.2,230),(-1.1,170),(.2,200),(2.6,150),(-3.0,120)]):
        plume(c,540,820,R,an,h*ease((l-j*.15)/.6),t,1,j)
    c.restore();lab(c,'400 VOLCANES',540,250,80,YE,1);ilu(c);return a
def s1(t,l,D):
    a,c=canvas();bgs(c,t,5);tm=capi(1,'Es un poco')
    if l<tm-.15:
        jup(c,540,760,430,t);an=lerp(pi*.9,pi*.1,ease(l/(tm-.2)));R=80
        x=540+440*cos(an);y=760+170*sin(an)
        c.save();c.new_path();c.arc(x,y,R+30,0,2*pi);c.set_source_rgba(0,0,0,0);c.restore()
        io(c,x,y,R,t*.2);lab(c,'Ío',x,y-R-40,44,WH,1)
        lab(c,'ÍO, LUNA DE JÚPITER',540,250,62,YE,1)
    else:
        f=ease((l-tm+.15)/.6)
        io(c,lerp(540,320,f),780,lerp(200,260,f),t*.2)
        if f>0:
            moon(c,lerp(1200,790,f),780+8,250*3474/3640)
            tx(c,'Ío',320,1130,56,WH,f);tx(c,'3.640 km',320,1190,40,YE,f)
            tx(c,'Luna',790,1130,56,WH,f);tx(c,'3.474 km',790,1190,40,YE,f)
        lab(c,'UN POCO MÁS GRANDE',540,250,64,YE,1)
    return a
def s2(t,l,D):
    a,c=canvas();bgs(c,t,8);k=ease((l-.2)/(D-.8));R=400
    io(c,540,800,R,t*.15,t,hot=400*k)
    lab(c,f'{int(400*k)}',540,800,110,YE,1)
    lab(c,'RÉCORD DEL SISTEMA SOLAR',540,250,56,YE,1);ilu(c);return a
def s3(t,l,D):
    a,c=canvas();bgs(c,t,9);ts=capi(3,'Su suelo')
    jup(c,-120,780,520,t);k=.5+.5*sin(l*3.2)
    sx=1+.16*k;c.save();c.translate(760,780);c.scale(sx,1/sx**.5);io(c,0,0,200,t*.1);c.restore()
    al=ease((l-.6)/.5)
    arrow(c,420,780,330,780,16,YE,al);arrow(c,1000,780,1060,780,16,YE,al*.0)
    if l>ts-.2:
        f=ease((l-ts+.2)/.4);y0=1120;hh=90*k
        c.save();c.push_group()
        c.rectangle(120,y0-hh,840,60+hh);c.set_source_rgb(*hx('d8b83a'));c.fill();line(c,[(120,y0-hh),(960,y0-hh)],6,INK)
        line(c,[(120,y0),(960,y0)],4,(1,1,1,.6))
        line(c,[(1000,y0),(1000,y0-90)],8,YE);line(c,[(980,y0-90),(1020,y0-90)],8,YE);line(c,[(980,y0),(1020,y0)],8,YE)
        c.pop_group_to_source();c.paint_with_alpha(f);lab(c,'100 m',880,y0-150,44,YE,f)
    lab(c,'JÚPITER LA ESTIRA',540,250,68,YE,1);ilu(c);return a
def s4(t,l,D):
    a,c=canvas();bgs(c,t,2);tl_=capi(4,'Su lava');X,Y,R=420,800,320
    io(c,X,Y,R,t*.1)
    f=ease((l-.3)/.8);c.save();c.new_path();c.move_to(X,Y);c.arc(X,Y,R-2,-pi/2,0);c.close_path();c.clip()
    g=C.RadialGradient(X,Y,0,X,Y,R);g.add_color_stop_rgb(0,1,.95,.6);g.add_color_stop_rgb(.35,1,.55,.1);g.add_color_stop_rgb(.8,.75,.15,.05);g.add_color_stop_rgb(1,.35,.08,.05)
    c.set_source(g);c.paint_with_alpha(f);c.restore()
    for j in range(5):
        r=R*(.3+.13*j+.03*sin(t*3+j));c.new_path();c.arc(X,Y,r,-pi/2,0);c.set_source_rgba(1,.9,.5,.25*f);c.set_line_width(4);c.stroke()
    if l>tl_-.2:
        k=ease((l-tl_+.2)/1.4);x0=870;yb=1150;yt=480
        rr(c,x0-30,yt-20,60,yb-yt+40,30,(1,1,1,.9),6);ell(c,x0,yb+30,55,55,RD,6)
        rr(c,x0-16,lerp(yb,yt+20,k),32,yb-lerp(yb,yt+20,k)+10,16,RD,0)
        lab(c,f'{int(1000*k)} °C',x0-90,lerp(yb,yt+20,k),40,YE,1)
    lab(c,'CALOR POR DENTRO',540,250,68,YE,1);ilu(c);return a
def s5(t,l,D):
    a,c=canvas();bgs(c,t,4);y0=1170;k=ease((l-.2)/1.8)
    ground(c,y0,t)
    c.save();c.new_path();c.rectangle(0,0,1080,y0+4);c.clip()
    H=640*k;plume(c,480,y0+2000,2000,-pi/2,H,t,1,3);c.restore()
    poly(c,[(380,y0+4),(440,y0-40),(520,y0-40),(580,y0+4)],hx('5a3418'),5);glow(c,480,y0-40,80,(1,.6,.1),.8)
    line(c,[(900,y0),(900,y0-640*k)],8,YE);line(c,[(870,y0),(930,y0)],8,YE)
    if k>.98: line(c,[(870,y0-640),(930,y0-640)],8,YE)
    lab(c,f'{int(100*k)} km',900,y0-640*k-50,44,YE,1)
    lab(c,'HASTA EL ESPACIO',540,250,70,YE,1);ilu(c);return a
def scope(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(-.45)
    rr(c,-200,-28,400,56,14,hx('8a5a30'),6);rr(c,180,-36,50,72,10,hx('6a4020'),6);rr(c,-240,-18,50,36,8,hx('6a4020'),6)
    c.restore();line(c,[(x,y+20*s),(x-90*s,y+260*s)],10,INK);line(c,[(x,y+20*s),(x+90*s,y+260*s)],10,INK)
def voyager(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    line(c,[(0,0),(260,60)],6,hx('c0c0c0'));line(c,[(0,0),(-220,90)],6,hx('c0c0c0'));line(c,[(0,-20),(0,-300)],3,hx('c0c0c0'))
    rr(c,-50,10,100,60,8,hx('b89a50'),5);ell(c,0,-10,130,40,hx('e8e8e8'),6);ell(c,0,-14,30,10,hx('a0a0a0'),0)
    ell(c,260,60,22,22,hx('707070'),4);c.restore()
def s6(t,l,D):
    a,c=canvas();bgs(c,t,6);tp=capi(6,'Pero sus');
    if l<tp-.15:
        vg(c,[(0,'0a0c22'),(1,'1a1a3a')]);blit(c,stars(6,200,1920),0,0,.8)
        ell(c,380,560,26,26,hx('f0e0c0'),0)
        for j,(dx) in enumerate([-160,-90,110,200]): ell(c,380+dx,560+4*j-6,7,7,(1,1,.9),0)
        tx(c,'Júpiter y sus lunas, vistos como puntos',540,680,34,WH,.8)
        scope(c,620,1000,1.0);lab(c,'1610',540,250,84,YE,1);lab(c,'GALILEO',540,370,48,WH,1)
    else:
        k=cl((l-tp)/(D-tp));io(c,lerp(760,700,k),820,300,t*.1)
        plume(c,lerp(760,700,k),820,300,-2.3,170,t,ease((l-tp-.6)/.6),1)
        voyager(c,lerp(150,380,k),lerp(500,420,k),.9,.2)
        lab(c,'1979',540,250,84,YE,1);lab(c,'VOYAGER 1',540,370,48,WH,1);ilu(c)
    return a
def juno(c,x,y,s,rot):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    for j in range(3):
        c.save();c.rotate(j*2*pi/3);rr(c,40,-34,300,68,6,hx('2a3a7a'),5)
        for k in range(1,5): line(c,[(40+k*60,-30),(40+k*60,30)],3,hx('5a7ad0'))
        c.restore()
    poly(c,[(50*cos(j*pi/3),50*sin(j*pi/3)) for j in range(6)],hx('d8c070'),5);ell(c,0,0,24,24,hx('f0f0f0'),4);c.restore()
def s7(t,l,D):
    a,c=canvas();bgs(c,t,7);te=capi(7,'vio la');X,Y,R=540,900,340
    io(c,X,Y,R,1.2+t*.05,t)
    f=ease((l-te+.3)/.6)
    if f>0:
        hx_,hy=X-80,Y+40;glow(c,hx_,hy,260*f,(1,.5,.1),.9);glow(c,hx_,hy,110*f,(1,.95,.6),1)
        plume(c,X,Y,R,-2.5,200*f,t,f,8)
    juno(c,lerp(1200,-150,cl(l/D)),520+30*sin(l),.45,t*.6)
    lab(c,'DICIEMBRE 2024',540,250,70,YE,1);lab(c,'SONDA JUNO',540,370,46,WH,1);ilu(c);return a
def plant(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s)
    for dx in(-60,40):
        poly(c,[(dx-40,0),(dx-26,-70),(dx-34,-140),(dx+34,-140),(dx+26,-70),(dx+40,0)],hx('c8ccd2'),5,sm=False)
    rr(c,-110,-60,220,60,6,hx('8a94a0'),5);c.restore()
def s8(t,l,D):
    a,c=canvas();bgs(c,t,1)
    glow(c,540,600,200,(1,.5,.1),.9);glow(c,540,600,90,(1,.95,.6),1);tx(c,'1 ERUPCIÓN',540,800,52,WH,1)
    tx(c,'=',540,880,70,YE,ease((l-.6)/.3))
    for j in range(6):
        f=back((l-.9-j*.22)/.35)
        if f>0:
            row=j//3;col=j%3;c.save();c.translate(250+col*290,1030+row*150);c.scale(f,f);plant(c,0,0,.95)
            c.restore()
    lab(c,'las centrales eléctricas de la Tierra',540,375,40,WH,1)
    lab(c,'× 6',540,250,100,YE,1);ilu(c);return a
def s9(t,l,D):
    a,c=canvas();bgs(c,t,3);y0=900;ground(c,y0,t)
    tl_=capi(9,'Su lava');k=ease((l-tl_)/(D-tl_-.2))
    ell(c,540,1080,260,60,hx('6a4a2a'),6);ell(c,540,1090,200,40,hx('4a3018'),0)
    if k>0:
        c.save();c.new_path();c.move_to(-50,y0+20);w=1200*k
        for j in range(30): c.line_to(-50+w*j/29,y0+20+60*sin(j*.9+t*2)*(j/29)+j*14)
        c.line_to(-50+w,1920);c.line_to(-50,1920);c.close_path()
        g=C.LinearGradient(0,y0,0,1500);g.add_color_stop_rgb(0,1,.75,.2);g.add_color_stop_rgb(1,.8,.2,.05);c.set_source(g);c.fill();c.restore()
        glow(c,-50+1200*k,1100,200,(1,.6,.1),.5)
    poly(c,[(760,y0+2),(820,y0-80),(900,y0-80),(960,y0+2)],hx('5a3418'),5);glow(c,860,y0-80,70,(1,.6,.1),.8)
    lab(c,'SIN CRÁTERES',540,250,76,YE,1);lab(c,'la lava lo tapa todo',540,375,42,WH,1);ilu(c);return a
def s10(t,l,D):
    a,c=canvas();bgs(c,t,3);tq=TL[10]['s'][1];z=lerp(1.15,.95,ease(l/D));c.save();c.translate(540,820);c.scale(z,z);c.translate(-540,-820)
    jup(c,1040,260,330,t);R=380;io(c,540,820,R,t*.15,t,hot=400,lit=1.2)
    for j,(an,h) in enumerate([(-2.2,230),(-1.1,170),(.2,200),(2.6,150),(-3.0,120)]): plume(c,540,820,R,an,h,t,1,j)
    c.restore()
    if l>tq-.2: lab(c,'?',900,560,130,YE,back((l-tq+.2)/.4))
    lab(c,'¿CUÁL VERÍAS?' if l>tq-.1 else '400 VOLCANES',540,250,72,YE,1);ilu(c);return a
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10];CY=[1400]*11
frame=mkframe(J,SC,CY)
