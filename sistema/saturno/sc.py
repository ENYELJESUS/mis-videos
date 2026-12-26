import sys;sys.path[:0]=['/home/claude']
from cm import *
J=json.load(open('/home/claude/sa/tl.json'));TL=J['tl'];T=J['T'];ct_=ctf(J)
SB=['e9d3a2','d8b97c','efdcb2','c9a468','e6cc96','d2ae72','ecd7a8','bf9a60']
RB=[(1.25,1.52,'8f7a5a',.55),(1.53,1.95,'e8d6ae',.95),(1.95,2.03,'000000',0),(2.03,2.3,'cdb88e',.85)]
def sbody(c,X,Y,R,t):
    c.save();c.new_path();c.arc(X,Y,R,0,2*pi);c.clip();n=len(SB)
    for i,b in enumerate(SB):
        y0=Y-R+2*R*i/n;c.new_path();c.move_to(X-R,y0)
        for k in range(31): c.line_to(X-R+2*R*k/30,y0+R*.01*sin(k*.5+t*.5+i))
        c.line_to(X+R,Y+R);c.line_to(X-R,Y+R);c.close_path();c.set_source_rgb(*hx(b));c.fill()
    g=C.RadialGradient(X-R*.35,Y-R*.4,R*.2,X,Y,R*1.05);g.add_color_stop_rgba(0,1,1,1,.2);g.add_color_stop_rgba(.6,0,0,0,0);g.add_color_stop_rgba(1,0,0,0,.7);c.set_source(g);c.paint();c.restore()
    c.new_path();c.arc(X,Y,R,0,2*pi);c.set_source_rgb(*INK);c.set_line_width(max(3,R*.02));c.stroke()
def rings(c,X,Y,R,tilt,rot,half):
    # half: -1 parte de atrás (arriba), 1 delante (abajo)
    c.save();c.translate(X,Y);c.rotate(rot);c.new_path();c.rectangle(-4000,0 if half>0 else -4000,8000,4000);c.clip()
    c.scale(1,tilt)
    for a,b,col,al in RB:
        if al<=0:continue
        c.new_path();c.arc(0,0,R*b,0,2*pi);c.new_sub_path();c.arc_negative(0,0,R*a,2*pi,0);c.set_source_rgba(*hx(col),al);c.fill()
    for k in range(14):
        r=R*(1.3+k*.07);c.new_path();c.arc(0,0,r,0,2*pi);c.set_source_rgba(0,0,0,.08 if k%2 else .03);c.set_line_width(R*.02);c.stroke()
    c.restore()
    if half>0:
        # sombra del planeta sobre el anillo delantero no; borde
        pass
def saturn(c,X,Y,R,t,tilt=.28,rot=-.18,moons=0,mal=1,seed=5):
    M=[]
    if moons:
        random.seed(seed)
        for k in range(int(moons)):
            r=R*random.uniform(2.5,6.5);w=random.uniform(.05,.3)*(1 if random.random()<.3 else -1)/(r/R)**1.2;ph=random.uniform(0,2*pi);inc=random.uniform(-.5,.5)
            a=ph+t*w;x=r*cos(a);y=r*sin(a)*tilt+r*sin(a)*inc*.3+r*cos(a)*inc*.25
            M.append((X+x*cos(rot)-y*sin(rot),Y+x*sin(rot)+y*cos(rot),sin(a)>0,random.uniform(2.5,5.5)))
    for x,y,f,s in M:
        if not f: ell(c,x,y,s,s,(.85,.9,1,.8*mal),0)
    rings(c,X,Y,R,tilt,rot,-1);sbody(c,X,Y,R,t);rings(c,X,Y,R,tilt,rot,1)
    for x,y,f,s in M:
        if f: glow(c,x,y,s*3,(.8,.9,1),.35*mal);ell(c,x,y,s,s,(.92,.95,1,mal),0)
def space(c,t,seed=3):starbg(c,t,seed,dr=6)
def count(c,v,x,y,z,col=YE,al=1):
    tx(c,f'{int(v)}',x,y,z,col,al)
def s0(t,l,D):
    a,c=canvas();space(c,t);k=ease(.25+l/1.6);z=lerp(1.12,1,ease(l/4))
    saturn(c,540,800,205*z,t,moons=293*k+0.5)
    count(c,293*k,540,300,150);tx(c,'LUNAS',540,380,60,(1,1,1),1)
    f=ease((l-TL[0]['s'][1])/.3)
    if f>0: lab(c,'Y SIGUEN APARECIENDO',540,1170,48,(1,1,1),f)
    return a
def s1(t,l,D):
    a,c=canvas();space(c,t,5);f=ease((l-ct_(1,'Júpiter'))/.5)
    X=lerp(540,290,f);saturn(c,X,640,lerp(230,115,f),t,moons=293*(1-f)+60*f)
    lab(c,'SATURNO',X,260,64,YE,1)
    if f>0:
        # Júpiter
        R=150*f;J0,Y0=790,660
        c.save();c.new_path();c.arc(J0,Y0,R,0,2*pi);c.clip()
        for i,b in enumerate(['f1e2c6','c9915e','efd7b0','b9784a','f5e6cc','d9a878','e9cfa6','a8693f']):
            c.rectangle(J0-R,Y0-R+2*R*i/8,2*R,2*R/8+1);c.set_source_rgb(*hx(b));c.fill()
        c.restore();c.new_path();c.arc(J0,Y0,R,0,2*pi);c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
        random.seed(9)
        for k in range(100):
            r=random.uniform(175,235);an=random.uniform(0,2*pi)+t*random.uniform(-.2,.2);ell(c,J0+r*cos(an)*f,Y0+r*sin(an)*.45*f,3,3,(.9,.92,1,.8*f),0)
        lab(c,'JÚPITER',J0,260,64,(1,1,1),f)
        # barras
        h1=ease((l-ct_(1,'Júpiter')-.3)/.8)
        rr(c,180,1000,720*h1,60,30,YE,4)
        if h1>.3: tx(c,'293',180+720*h1-70,1048,46,(0,0,0),h1,sh=False)
        rr(c,180,1090,720*100/293*h1,60,30,hx('c9915e'),4)
        tx(c,'~100',180+720*100/293*h1+80,1140,50,(1,1,1),h1)
    return a
def s2(t,l,D):
    a,c=canvas();space(c,t,7);t2=TL[2]['s'][1]
    p=ease((l-.6)/1.6);v=146+128*p
    if l>t2: v=274+19*ease((l-t2-.3)/1.2)
    saturn(c,540,760,170,t,moons=v)
    count(c,v,540,320,140)
    if l<t2:
        lab(c,'2025',540,170,70,(1,1,1),ease(l/.3))
        g=back((l-.9)/.4)
        if g>0: lab(c,'+128',860,470,80,YE,g)
    else:
        lab(c,'2026',540,170,70,(1,1,1),ease((l-t2)/.3))
        lab(c,'+19',860,470,80,YE,back((l-t2-.2)/.4))
    return a
def rock(c,x,y,r,seed,rot,col=hx('9a9488'),w=4):
    random.seed(seed);n=11;p=[]
    for k in range(n): a=2*pi*k/n+rot;rr_=r*random.uniform(.65,1.15);p.append((x+rr_*cos(a),y+rr_*sin(a)))
    poly(c,p,col,w,sm=True)
    random.seed(seed+50)
    for k in range(3): ell(c,x+random.uniform(-.4,.4)*r,y+random.uniform(-.4,.4)*r,r*.16,r*.12,(0,0,0,.18),0)
    ell(c,x-r*.3,y-r*.35,r*.25,r*.12,(1,1,1,.25),0)
def s3(t,l,D):
    a,c=canvas();space(c,t,9);tc=ct_(3,'Seguramente')
    if l<tc:
        rock(c,540,720,230,3,t*.2,hx('a8a294'),6)
        for i,(x,y,r) in enumerate([(220,500,40),(870,560,55),(250,1020,60),(860,1010,35)]): rock(c,x+10*sin(t+i),y,r,i+10,t*.4*(1+i%2))
        f=ease((l-ct_(3,'pocos'))/.4)
        if f>0:
            line(c,[(310,1060),(770,1060)],8,YE);[line(c,[(x,1035),(x,1085)],8,YE) for x in(310,770)]
            lab(c,'POCOS KM',540,1000,54,YE,f)
        lab(c,'DIMINUTAS',540,250,72,YE,ease(l/.3))
        return a
    k=l-tc;hit=1.0
    if k<hit:
        q=ease(k/hit);rock(c,lerp(150,470,q),lerp(620,720,q),130,4,k);rock(c,lerp(930,610,q),lerp(820,720,q),110,6,-k)
    else:
        e=k-hit;random.seed(21)
        glow(c,540,720,400*max(0,1-e/.8),(1,.8,.5),.9*max(0,1-e/.8))
        for j in range(26):
            an=random.uniform(0,2*pi);sp=random.uniform(80,320);rock(c,540+cos(an)*sp*e,720+sin(an)*sp*e,random.uniform(14,44),j+30,e*random.uniform(-2,2))
    lab(c,'CHOQUES',540,250,72,YE,ease(k/.3))
    return a
def titan(c,x,y,r,t,al=1):
    ell(c,x,y,r*1.06,r*1.06,(*hx('f0b45a'),.35*al),0);ell(c,x,y,r,r,(*hx('d9902f'),al),6)
    c.save();c.new_path();c.arc(x,y,r,0,2*pi);c.clip()
    for k in range(5): ell(c,x+r*(.2*sin(k*2.1)),y-r*.6+k*r*.3,r*1.1,r*.09,(*hx('e8a94a'),.6*al),0)
    g=C.RadialGradient(x-r*.3,y-r*.3,r*.1,x,y,r);g.add_color_stop_rgba(0,1,1,1,.15);g.add_color_stop_rgba(1,0,0,0,.55);c.set_source(g);c.paint();c.restore()
def s4(t,l,D):
    a,c=canvas();space(c,t,11);tm=ct_(4,'que el planeta')
    titan(c,lerp(540,330,ease((l-tm)/.6)),720,lerp(300,215,ease((l-tm)/.6)),t)
    lab(c,'TITÁN',lerp(540,330,ease((l-tm)/.6)),250,72,YE,1)
    f=ease((l-tm)/.6)
    if f>0:
        x=790;r=215*4879/5150*f;ell(c,x,720,r,r,hx('9a948e'),6)
        random.seed(2)
        for k in range(16): ell(c,x+random.uniform(-.6,.6)*r,720+random.uniform(-.6,.6)*r,r*.1,r*.1,(0,0,0,.18),2)
        lab(c,'MERCURIO',x,250,60,(1,1,1),f)
        tx(c,'5.150 km',330,1040,52,YE,f);tx(c,'4.880 km',790,1040,52,(1,1,1),f)
        tx(c,'diámetro aprox.',540,1110,36,(1,1,1),f*.8)
    return a
def s5(t,l,D):
    a,c=canvas();vg(c,[(0,'b5651e'),(.45,'e39a4a'),(.62,'f0bf7a'),(1,'5a3a20')])
    # nubes
    for i in range(6): ell(c,(i*260+t*15)%1500-200,180+i*70,260,40,(1,.85,.6,.18),0)
    # suelo
    c.new_path();c.move_to(0,820)
    for x in range(0,1081,30): c.line_to(x,820-50*sin(x/170)-30*sin(x/60))
    c.line_to(1080,1920);c.line_to(0,1920);c.close_path();c.set_source_rgb(*hx('6e4a2a'));c.fill()
    f=ease((l-ct_(5,'Pero no'))/.5)
    # mar
    c.new_path();c.move_to(-20,960);c.curve_to(300,880,800,900,1100,970);c.line_to(1100,1250);c.curve_to(700,1290,300,1280,-20,1240);c.close_path()
    g=C.LinearGradient(0,900,0,1280);g.add_color_stop_rgb(0,*hx('2b2a3a'));g.add_color_stop_rgb(1,*hx('12121c'));c.set_source(g);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
    for k in range(9):
        y=980+k*30;x0=(k*130+t*40)%900;line(c,[(x0,y),(x0+120,y)],4,(1,.8,.5,.35))
    lab(c,'MARES',540,300,72,YE,ease(l/.3))
    if f>0:
        lab(c,'METANO LÍQUIDO',540,560,62,(1,1,1),f)
        tx(c,'CH₄',540,1150,90,YE,f)
    tx(c,'(ilustración)',880,1250,34,(1,1,1),.7,sh=False)
    return a
def s6(t,l,D):
    a,c=canvas();space(c,t,13);X,Y,R=540,640,300;tj=ct_(6,'Y lanza')
    f=ease((l-ct_(6,'océano'))/.6)
    ell(c,X,Y,R,R,hx('eef4fa'),6)
    if f>0:
        c.save();c.new_path();c.arc(X,Y,R,0,2*pi);c.clip();c.new_path();c.move_to(X,Y);c.arc(X,Y,R*1.1,-pi/2+0.0,-pi/2+pi/2*f);c.close_path();c.set_source_rgb(*hx('d6e6f2'));c.fill()
        c.new_path();c.move_to(X,Y);c.arc(X,Y,R*.88,-pi/2,-pi/2+pi/2*f);c.close_path();c.set_source_rgb(*hx('2f7fc9'));c.fill()
        ell(c,X,Y,R*.62,R*.62,hx('7a6a5a'),0);c.restore();ell(c,X,Y,R,R,(0,0,0,0),6)
        lab(c,'OCÉANO',X+R*.55,Y-R*.35,44,YE,f)
    for k in range(4): line(c,[(X-180+k*110,Y+R*.75-k*5),(X-120+k*110,Y+R*.82)],5,(.45,.6,.8))
    g=ease((l-tj)/.4)
    if g>0:
        random.seed(5)
        for j in range(120):
            k=((t*.8+j/120)%1);x0=X-150+(j%4)*100;y=Y+R*.9+k*330*g;x=x0+(x0-X)*k*1.5+(j*37%60-30)*k*2
            ell(c,x,y,6+12*k,6+12*k,(.9,.95,1,(1-k)*.7*g),0)
    lab(c,'ENCÉLADO',540,230,72,YE,ease(l/.3))
    return a
def s7(t,l,D):
    a,c=canvas();space(c,t,15);th=TL[7]['s'][1];tg=ct_(7,'En general')
    if l<tg:
        saturn(c,540,760,lerp(160,200,ease(l/2)),t,tilt=lerp(.45,.12,ease(l/2.4)))
        lab(c,'GIGANTES',540,250,72,YE,ease(l/.3))
        return a
    if l<th:
        k=l-tg;z=ease(k/1.0)
        vg(c,[(0,'03040d'),(1,'0a0c22')]);blit(c,stars(15,520,1920),0,0)
        hh=lerp(10,260,z);Y0=740
        g_=C.LinearGradient(0,Y0-hh/2,0,Y0+hh/2);g_.add_color_stop_rgba(0,*hx('e8d6ae'),.25);g_.add_color_stop_rgba(.5,*hx('e8d6ae'),.55);g_.add_color_stop_rgba(1,*hx('e8d6ae'),.25)
        c.rectangle(-10,Y0-hh/2,1100,hh);c.set_source(g_);c.fill()
        random.seed(3)
        for j in range(90): x=(j*29+t*40)%1180-50;ell(c,x,Y0+random.uniform(-.45,.45)*hh,random.uniform(3,9)*(.3+.7*z),random.uniform(3,8)*(.3+.7*z),hx('f4ecd8'),0)
        g=ease((k-1.1)/.5)
        if g>0:
            bx=800;rr(c,bx-70,Y0+130-260*g,140,260*g,6,hx('6c7a8e'),5)
            for fl in range(3):
                for wx in(-35,15): rr(c,bx+wx-10,Y0+130-260*g+20+fl*82*g,40,50*g,4,(1,.9,.5,g),0)
            arrow(c,250,Y0-230,250,Y0-140,10,YE,g);arrow(c,250,Y0+230,250,Y0+140,10,YE,g)
            lab(c,'~10 m',250,Y0+330,56,YE,g);tx(c,'3 plantas',bx,Y0+200,40,(1,1,1),g)
        lab(c,'FINÍSIMOS',540,250,72,YE,ease(k/.3));tx(c,'(zoom al borde del anillo)',540,330,34,(1,1,1),ease(k/.3)*.8)
        return a
    k=l-th
    vg(c,[(0,'03040d'),(1,'0a0c22')]);blit(c,stars(17,520,1920),0,0)
    sizes=[(160,500,10,'arena'),(390,520,40,''),(640,480,90,''),(880,430,150,'montaña')]
    for i,(x,y,r,s) in enumerate(sizes):
        f=back((k-.25-i*.35)/.4)
        if f>0:
            rock(c,x,y+60,r*f,i+40,t*.2,hx('dfe9f2'),4)
            if s: tx(c,s,x,y+60+r+70 if i<3 else y+60+r+60,46,(1,1,1),ease((k-.25-i*.35)/.3))
    lab(c,'HIELO',540,250,72,YE,ease(k/.3))
    return a
def s8(t,l,D):
    a,c=canvas();space(c,t,3);saturn(c,540,780,195,t,moons=293)
    count(c,293,540,300,150);tx(c,'LUNAS',540,380,60,(1,1,1),1)
    q=ease((l-TL[8]['s'][1])/.3)
    if q>0: lab(c,'¿EN 2036?',540,1170,60,YE,q)
    return a
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8];CY=[1420]*9
frame=mkframe(J,SC,CY)
