import sys;sys.path[:0]=['/home/claude']
from cm import *
from ship import pers
J=json.load(open('/home/claude/hy/tl.json'));TL=J['tl'];T=J['T'];ct_=ctf(J)
WH=(1,1,1);RD=hx('e8443a');BARK=hx('8a3b22');BARK2=hx('b2552f');LEAF=hx('2f5e3a');LEAF2=hx('4a8a55');SOIL=hx('6b4a2e');WAT=hx('5ab8ff');CU=hx('6fb8a0')
def sky(c,warm=0):
    vg(c,[(0,'8fc7e8' if not warm else 'f0a868'),(.55,'d9eef5' if not warm else 'f6d6a0'),(1,'e9f3ee')])
def hills(c,y,col,seed,amp=60):
    random.seed(seed);c.new_path();c.move_to(-40,1920);c.line_to(-40,y)
    for x in range(-40,1121,30):
        c.line_to(x,y-amp*(.5+.5*sin(x/170+seed))-random.uniform(0,18))
    c.line_to(1120,1920);c.close_path();c.set_source_rgb(*col);c.fill()
def farforest(c,y,col,seed,h=140,al=1):
    random.seed(seed)
    for k in range(26):
        x=-40+k*45+random.uniform(-10,10);hh=h*random.uniform(.7,1.3)
        P(c,[(x,y-hh),(x-26,y),(x+26,y)],(*col,al))
def ground(c,y=1200,col=hx('3d5a2c')):
    c.new_path();c.move_to(-20,y)
    for x in range(0,1121,40): c.line_to(x,y-8*sin(x/90))
    c.line_to(1100,1920);c.line_to(-20,1920);c.close_path();c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
    c.new_path();c.rectangle(-20,y+60,1120,1920);c.set_source_rgb(*SOIL);c.fill()
def tree(c,x,yb,h,t,seed=1,al=1,bw=None,hl=False):
    if h<=4: return
    random.seed(seed);bw=bw or max(10,h*.075)
    if al<1: c.push_group()
    if hl: glow(c,x,yb-h*.6,h*.45,(1,.95,.6),.35)
    sw=lambda y:3*sin(t*.8+seed)*(yb-y)/max(h,1)
    c.new_path();c.move_to(x-bw/2,yb);c.line_to(x-2+sw(yb-h),yb-h);c.line_to(x+2+sw(yb-h),yb-h);c.line_to(x+bw/2,yb);c.close_path();c.set_source_rgb(*BARK);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(max(2,min(5,h/120)));c.stroke()
    line(c,[(x-bw*.12,yb-4),(x-1+sw(yb-h*.7),yb-h*.7)],max(1.5,bw*.12),BARK2)
    n=int(18+h/10);cl_=[]
    for k in range(n):
        u=random.uniform(.38,1.0);y=yb-h*u;w=h*.11*(1-u)**.6+h*.015
        side=random.choice((-1,1));xx=x+sw(y)+side*random.uniform(.15,1)*w
        cl_.append((xx,y,w*.6+h*.01,h*.013+w*.12))
    for k,(xx,y,rx,ry) in enumerate(cl_):
        ell(c,xx,y,rx,ry,LEAF,max(1.5,min(4,h/200)))
        ell(c,xx-rx*.15,y-ry*.3,rx*.6,ry*.45,LEAF2,0)
    ell(c,x+sw(yb-h),yb-h+h*.012,h*.02+3,h*.03+4,LEAF2,max(1.5,min(4,h/200)))
    if al<1: c.pop_group_to_source();c.paint_with_alpha(al)
def statue(c,x,yb,h,al=1):
    s=h/950;c.save();c.translate(x,yb);c.scale(s,s);w=7/s**.5
    STO=hx('c9b99a');DK=hx('a89878')
    poly(c,[(-190,0),(190,0),(150,-120),(-150,-120)],STO,w)
    poly(c,[(-110,-120),(110,-120),(95,-430),(-95,-430)],STO,w)
    rr(c,-120,-470,240,45,8,DK,w)
    poly(c,[(-80,-470),(80,-470),(62,-640),(70,-760),(-55,-760),(-70,-640)],CU,w,True)
    for k in range(7):
        a=-pi/2+(k-3)*.32;line(c,[(5+40*cos(a),-800+46*sin(a)),(5+82*cos(a),-800+86*sin(a))],10,CU)
    ell(c,5,-800,40,46,CU,w)
    limb(c,[(45,-740),(80,-840),(92,-900)],22,CU)
    poly(c,[(72,-900),(112,-900),(104,-925),(80,-925)],CU,w)
    ell(c,92,-948,18,28,hx('ffc23a'),w)
    poly(c,[(-60,-700),(-110,-690),(-100,-610),(-55,-620)],DK,w)
    c.restore()
def ruler(c,x,yb,ppm,mx,al=1,step=20):
    line(c,[(x,yb),(x,yb-ppm*mx)],6,(*WH,al))
    for m in range(0,mx+1,10):
        L=26 if m%step==0 else 14;line(c,[(x,yb-ppm*m),(x+L,yb-ppm*m)],5,(*WH,al))
        if m%step==0 and m: tx(c,f'{m}',x-50,yb-ppm*m+12,30,WH,al,sh=True)
def pin(c,x,y,s,al=1):
    if s<=0: return
    c.save();c.translate(x,y);c.scale(s,s);c.push_group()
    c.new_path();c.move_to(0,0);c.curve_to(-70,-80,-80,-120,-80,-150);c.arc(0,-150,80,pi,2*pi);c.curve_to(80,-120,70,-80,0,0);c.close_path();fs(c,RD,7)
    ell(c,0,-150,48,48,WH,0);tx(c,'?',0,-127,72,INK,1,sh=False)
    c.pop_group_to_source();c.paint_with_alpha(al);c.restore()
def ilu(c): tx(c,'(ilustración)',890,1235,32,WH,.7,sh=True)
def forest_bg(c,t,warm=0):
    sky(c,warm);hills(c,1000,hx('9fb8b0'),3,80);farforest(c,1040,hx('7f9c90'),5,170);farforest(c,1120,hx('5f7f6c'),8,230)
def s0(t,l,D):
    a,c=canvas();forest_bg(c,t);ground(c);tb=TL[0]['s'][1];ppm=7.0
    f=ease(l/.6)
    tree(c,700,1200,116*ppm*lerp(.85,1,f),t,4)
    statue(c,330,1200,93*ppm)
    line(c,[(130,1200-116*ppm),(950,1200-116*ppm)],4,(*YE,.8*f))
    for xx,yy,v in((330,1200-93*ppm-50,'93 m'),(700,1200-116*ppm-50,'116 m')): lab(c,v,xx,yy,44,YE,max(.01,f))
    if l>tb-.1:
        g=back((l-tb+.1)/.4);pin(c,700,1200-116*ppm*.55,1.1*g,1)
    lab(c,'¿MÁS ALTO?' if l<tb else 'UBICACIÓN SECRETA',540,250,64,YE,1)
    return a
def medal(c,x,y,s,al=1):
    if s<=0: return
    c.save();c.translate(x,y);c.scale(s,s)
    P(c,[(-40,-120),(-10,-120),(20,-20),(-10,-20)],(*hx('3b82e0'),al));P(c,[(40,-120),(10,-120),(-20,-20),(10,-20)],(*hx('e8443a'),al))
    ell(c,0,30,70,70,hx('ffcc33'),7);ell(c,0,30,48,48,hx('ffdd66'),4);tx(c,'1',0,56,70,INK,1,sh=False);c.restore()
def s1(t,l,D):
    a,c=canvas();forest_bg(c,t);ground(c);ppm=7.0;tm=ct_(1,'El árbol vivo')
    g=ease(l/2.6);h=116*g
    ruler(c,200,1200,ppm,120)
    tree(c,620,1200,max(8,h*ppm),t,4)
    line(c,[(220,1200-h*ppm),(560,1200-h*ppm)],4,YE)
    lab(c,f'{h:.0f} m',380,1200-h*ppm-40,52,YE,1)
    if l>tm: medal(c,860,520,back((l-tm)/.4))
    lab(c,'HYPERION',540,250,72,YE,1);ilu(c)
    return a
def seed(c,x,y,s):
    if s<=.01: return
    c.save();c.translate(x,y);c.scale(s,s);ell(c,0,0,40,24,hx('8a5a32'),6,.3);ell(c,-10,-6,14,6,(1,1,1,.4),0,.3);c.restore()
def s2(t,l,D):
    a,c=canvas();forest_bg(c,t,0);ground(c);ts=ct_(2,'Nació');ty=ct_(2,'hace entre')
    if l<ts:
        f=ease(l/.5)
        rr(c,200,450,680,640,30,(0.03,.04,.09,.6),0)
        poly(c,[(420,500),(540,500),(545,690),(700,860),(720,1010),(640,1020),(600,960),(470,800),(430,700)],hx('49b265'),6,True)
        tree(c,452,650,90*f,t,2);ell(c,452,650,10,10,RD,4)
        tx(c,'CALIFORNIA',680,600,40,WH,f,sh=False);tx(c,'Océano',320,960,30,WH,.8*f,sh=False);tx(c,'Pacífico',320,995,30,WH,.8*f,sh=False)
        W='UN GIGANTE'
    else:
        k=l-ts;g=ease((k-.6)/(D-ts-1.5))
        if g<.03:
            ell(c,540,800,190,190,(1,1,1,.85),8);seed(c,540,800,2.6);line(c,[(675,935),(800,1060)],22,INK);line(c,[(675,935),(800,1060)],12,hx('d0d0d8'))
            tx(c,'semilla',540,1060,44,INK,1,sh=False)
        else:
            seed(c,540,1192,.6*(1-g));tree(c,540,1200,lerp(30,760,g),t,6)
        if l>ty:
            yr=int(lerp(0,700,ease((l-ty)/1.4)));lab(c,'600 – 800 AÑOS' if l>ty+1.4 else f'{yr} AÑOS',540,400,54,WH,1)
        W='DE UNA SEMILLA'
    lab(c,W,540,250,66,YE,1);ilu(c)
    return a
def drop(c,x,y,s,col=WAT,al=1):
    if al<=0: return
    c.new_path();c.move_to(x,y-22*s);c.curve_to(x+16*s,y-2*s,x+14*s,y+14*s,x,y+14*s);c.curve_to(x-14*s,y+14*s,x-16*s,y-2*s,x,y-22*s);c.close_path();c.set_source_rgba(*col,al);c.fill_preserve();c.set_source_rgba(*INK,al);c.set_line_width(3);c.stroke()
def roots(c,x,y,s=1,col=BARK,dmg=0):
    random.seed(11)
    for k in range(9):
        a=pi*(.12+.76*k/8);L=random.uniform(160,260)*s;pts=[(x,y)]
        for j in range(1,5): u=j/4;pts.append((x-cos(a)*L*u+10*sin(j*2+k),y+sin(a)*L*u*.45+6*j))
        line(c,pts,14*s,INK);line(c,pts,8*s,col)
        if dmg>0 and k%2==0:
            px,py=pts[3];line(c,[(px-14,py-14),(px+14,py+14)],7,(*RD,dmg));line(c,[(px-14,py+14),(px+14,py-14)],7,(*RD,dmg))
def s3(t,l,D):
    a,c=canvas();forest_bg(c,t);ground(c,1100);tb=ct_(3,'bomba');tm=ct_(3,'Más de')
    tree(c,540,1100,720,t,4,bw=64)
    roots(c,540,1100)
    for k in range(9):
        u=((l*.45+k/9)%1);y=lerp(1220,400,u);drop(c,540+10*sin(u*12+k),y,1.0,al=min(1,u*6,(1-u)*6))
    arrow(c,850,1050,850,420,16,WAT,ease(l/.5))
    if l>tm: lab(c,'+100 m',880,760,50,YE,back((l-tm)/.4))
    if l>tb-.2:
        g=back((l-tb+.2)/.35);c.save();c.translate(220,700);c.scale(g,g)
        rr(c,-70,-60,140,120,18,hx('9aa4b0'),6);rr(c,-20,-110,40,50,8,hx('7a8490'),5)
        c.new_path();c.arc(0,0,115,0,2*pi);c.set_source_rgb(*RD);c.set_line_width(16);c.stroke();line(c,[(-80,80),(80,-80)],16,RD);c.restore()
        tx(c,'sin bomba',220,880,38,INK,min(1,g),sh=False)
    lab(c,'DE LAS RAÍCES A LA COPA',540,250,58,YE,1)
    return a
def fog(c,x0,y,t,al=1,n=11):
    for k in range(n):
        xx=x0+k*150+30*sin(t*.5+k);ell(c,xx,y+18*sin(k*1.7),170,58,(1,1,1,.55*al),0)
def pie(c,x,y,r,p,al=1):
    ell(c,x,y,r,r,hx('c8d4dc'),7)
    if p>0: c.new_path();c.move_to(x,y);c.arc(x,y,r,-pi/2,-pi/2+2*pi*p);c.close_path();c.set_source_rgb(*WAT);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(7);c.stroke()
def s4(t,l,D):
    a,c=canvas();sky(c);t2=TL[4]['s'][1]
    c.new_path();c.rectangle(-20,980,1120,300);c.set_source_rgb(*hx('2f7fb8'));c.fill()
    hills(c,1000,hx('7f9c90'),3,60);ground(c,1200)
    for k,(xx,hh) in enumerate(((300,520),(520,700),(760,600),(940,480))): tree(c,xx,1200,hh,t,k+2)
    sun=1-ease((l-.5)/1.2);ell(c,880,430,70,70,(1,.85,.3,sun),0)
    g=ease((l-.6)/2.2);fog(c,lerp(-1600,-100,g),760,t,1);fog(c,lerp(-1800,-200,g),920,t,.8)
    if g>.6:
        for k in range(10):
            u=(l*.9+k/10)%1;xx=[300,520,760,940][k%4]+(k*37%60-30);drop(c,xx,lerp(720,1180,u),.7,al=(1-u))
    if l>t2-.2:
        f=ease((l-t2+.2)/.9);c.save();c.translate(540,640);rr(c,-230,-200,460,420,40,(0.03,.04,.09,.75*min(1,f*2)),0);pie(c,0,-20,140,.4*f);tx(c,f'{int(round(40*f))} %',0,175,60,YE,1,sh=False);c.restore()
    lab(c,'BEBE NIEBLA',540,250,70,YE,1);ilu(c)
    return a
def flame(c,x,y,s,t,k=0):
    if s<=0: return
    w=1+.12*sin(t*14+k);c.save();c.translate(x,y);c.scale(s,s*w)
    for col,sc in((hx('e8443a'),1),(hx('ff8a3d'),.72),(hx('ffd23a'),.42)):
        c.new_path();c.move_to(0,-150*sc);c.curve_to(60*sc,-70*sc,70*sc,0,0,10*sc);c.curve_to(-70*sc,0,-60*sc,-70*sc,0,-150*sc);c.close_path();c.set_source_rgb(*col);c.fill()
    c.restore()
def s5(t,l,D):
    a,c=canvas();vg(c,[(0,'3a2a26'),(1,'1a1210')]);tf=ct_(5,'de casi todos')
    c.save();c.translate(540,760)
    ell(c,0,0,330,330,hx('7a3418'),8)
    ell(c,0,0,250,250,hx('d9a873'),6)
    for r in range(40,250,28): c.new_path();c.arc(0,0,r,0,2*pi);c.set_source_rgb(*hx('a87a4a'));c.set_line_width(3);c.stroke()
    random.seed(4)
    for k in range(40):
        an=random.uniform(0,2*pi);line(c,[(255*cos(an),255*sin(an)),(328*cos(an+.03),328*sin(an+.03))],4,hx('5a2410'))
    f=ease((l-.3)/.6);c.restore()
    arrow(c,860,420,800,520,12,YE,f);tx(c,'corteza gruesa',760,400,40,YE,f,sh=False)
    if l>tf-.6:
        g=ease((l-tf+.6)/.8)
        for k in range(7):
            an=k/7*2*pi+.3;flame(c,540+400*cos(an),760+400*sin(an)+40,.55*g,t,k)
        c.new_path();c.arc(540,760,345,0,2*pi);c.set_source_rgba(*WAT,.8*g);c.set_line_width(14);c.stroke()
    lab(c,'ESCUDO CONTRA EL FUEGO',540,250,58,YE,1)
    return a
def s6(t,l,D):
    a,c=canvas();sky(c);hills(c,980,hx('9fb8b0'),2,70);ground(c,1200,hx('2f4a24'))
    random.seed(9);hs=[(x,random.uniform(380,600)) for x in range(-40,1121,70)]
    for k,(x,h) in enumerate(hs):
        if abs(x-550)>40: tree(c,x,1200,h,t,k+20)
    g=ease((l-1.0)/1.2);tree(c,550,1200,820,t,4,hl=g>0)
    if g>0: arrow(c,880,600,640,600,14,YE,g)
    yr=int(lerp(1990,2006,ease(l/1.2)));lab(c,str(yr),540,430,90,WH,1)
    lab(c,'SIN CAMINOS',540,250,70,YE,1);ilu(c)
    return a
def s7(t,l,D):
    a,c=canvas();sky(c);hills(c,1000,hx('9fb8b0'),3,70);g=ease((l-.3)/2.5)
    col=tuple(lerp(u,v,g) for u,v in zip(hx('3d5a2c'),hx('8a6a44')));ground(c,1100,col)
    tree(c,540,1100,760,t,4,bw=64);roots(c,540,1100,1,dmg=ease((l-2.4)/.4))
    for k in range(int(30*g)):
        random.seed(100+k);x=540+random.uniform(-330,330);y=1130+random.uniform(0,60);ell(c,x,y,10,5,(0,0,0,.35),0,.4)
    random.seed(3)
    for k in range(14):
        sx=1 if k%2 else -1;x0=540+sx*random.uniform(450,700);u=cl(l*.35-k*.06);x=lerp(x0,540+sx*random.uniform(110,300),ease(u))
        pers(c,x,1100+random.uniform(-6,14),1.5+random.uniform(-.15,.15),col=hx('2a2a36'))
    lab(c,'DEMASIADAS VISITAS',540,250,62,YE,1);ilu(c)
    return a
def s8(t,l,D):
    a,c=canvas();vg(c,[(0,'2a1a1a'),(1,'120a0a')]);tm=ct_(8,'5.000');tc=ct_(8,'6 meses')
    f=back(l/.4);c.save();c.translate(540,640);c.scale(f,f)
    ell(c,0,0,250,250,WH,0);pers(c,0,150,4.2,col=INK)
    c.new_path();c.arc(0,0,225,0,2*pi);c.set_source_rgb(*RD);c.set_line_width(44);c.stroke()
    line(c,[(-160,160),(160,-160)],44,RD);c.restore()
    if l>tm-.1:
        g=back((l-tm+.1)/.35);c.save();c.translate(290,1060);c.scale(g,g);rr(c,-200,-70,400,140,30,hx('2fb573'),7);tx(c,'$5.000',0,26,72,WH,1,sh=False);c.restore()
    if l>tc-.1:
        g=back((l-tc+.1)/.35);c.save();c.translate(790,1060);c.scale(g,g);rr(c,-200,-70,400,140,30,hx('3a3a48'),7)
        for k in range(5): line(c,[(-150+k*75,-70),(-150+k*75,70)],10,hx('9aa4b0'))
        tx(c,'6 MESES',0,26,64,YE,1,sh=True);c.restore()
    lab(c,'ZONA CERRADA · 2022',540,250,62,YE,1)
    return a
def s9(t,l,D):
    a,c=canvas();forest_bg(c,t);ground(c);ppm=6.4;tl_=ct_(9,'calculan')
    ruler(c,200,1200,ppm,130)
    g=ease((l-.2)/1.8);h=116+6*g
    tree(c,600,1200,h*ppm,t,4)
    line(c,[(220,1200-116*ppm),(960,1200-116*ppm)],4,(*WH,.8));tx(c,'hoy: 116 m',850,1200-116*ppm+44,34,WH,1,sh=True)
    if l>tl_-.3:
        k=ease((l-tl_+.3)/.5);c.set_dash([22,14]);line(c,[(220,1200-130*ppm),(960,1200-130*ppm)],7,(*RD,k));c.set_dash([])
        lab(c,'LÍMITE ≈ 130 m',760,1200-130*ppm-44,44,WH,max(.01,k),bg=hx('a81e1e'))
    lab(c,'¿SEGUIRÁ CRECIENDO?',540,250,62,YE,1);ilu(c)
    return a
def s10(t,l,D):
    a,c=canvas();forest_bg(c,t,1);ground(c,1200,hx('2f4a24'));tq=TL[10]['s'][1];ppm=7.0
    fog(c,-100,1120,t,.9);tree(c,540,1200,116*ppm,t,4,hl=True);fog(c,-200,1180,t,.7)
    top=1200-116*ppm
    if l>tq-.2:
        k=ease((l-tq+.2)/.6);c.set_dash([20,14]);line(c,[(540,top-30),(540,top-30-110*k)],8,(*YE,k));c.set_dash([])
        P(c,[(540,top-170*k-15),(512,top-140*k),(568,top-140*k)],(*YE,k))
    lab(c,'¿HASTA DÓNDE?' if l>tq-.1 else 'EL MÁS ALTO',540,250,70,YE,1)
    return a
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10];CY=[1400]*11
frame=mkframe(J,SC,CY)
