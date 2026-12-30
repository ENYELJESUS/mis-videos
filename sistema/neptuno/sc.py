import sys;sys.path[:0]=['/home/claude']
from cm import *
J=json.load(open('/home/claude/nep/tl.json'));TL=J['tl'];T=J['T'];ct_=ctf(J)
WH=(1,1,1);NB=hx('3d6fd6');NB2=hx('1f3f8f');UR=hx('9fe0e4');PAPER=hx('f3ead4');PEN=hx('2a2f4a');SUN=hx('ffcf4a');CY_=hx('9fdcff')
def _nep(c):
    R=400;c.translate(R,R)
    g=C.RadialGradient(-130,-150,30,0,0,R);g.add_color_stop_rgb(0,*hx('7fa8f0'));g.add_color_stop_rgb(.6,*NB);g.add_color_stop_rgb(1,*NB2)
    c.new_path();c.arc(0,0,R-4,0,2*pi);c.set_source(g);c.fill()
    c.save();c.new_path();c.arc(0,0,R-4,0,2*pi);c.clip()
    for y,h,a in((-260,40,.12),(-150,26,.1),(-40,60,.08),(90,30,.12),(200,50,.1),(300,24,.14)):
        c.new_path();c.rectangle(-R,y,2*R,h);c.set_source_rgba(1,1,1,a);c.fill()
    for y,w in((-200,180),(130,140),(250,90)):
        ell(c,random.Random(y).uniform(-150,150),y,w,9,(1,1,1,.55),0)
    g=C.RadialGradient(-150,-150,R*.3,0,0,R);g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(.75,0,0,0,.08);g.add_color_stop_rgba(1,0,0,.05,.65);c.set_source(g);c.paint()
    c.restore();c.new_path();c.arc(0,0,R-4,0,2*pi);c.set_source_rgb(*INK);c.set_line_width(8);c.stroke()
def nep(c,x,y,r,al=1):
    s=cache('nep',lambda:surf(800,800,_nep));c.save();c.translate(x,y);c.scale(r/400,r/400);blit(c,s,-400,-400,al);c.restore()
def planet(c,x,y,r,col,al=1):
    c.push_group();ell(c,x,y,r,r,col,max(2,r/25))
    g=C.RadialGradient(x-r*.4,y-r*.4,r*.2,x,y,r);g.add_color_stop_rgba(0,1,1,1,.25);g.add_color_stop_rgba(.6,0,0,0,0);g.add_color_stop_rgba(1,0,0,.05,.6)
    c.new_path();c.arc(x,y,r,0,2*pi);c.set_source(g);c.fill();c.pop_group_to_source();c.paint_with_alpha(al)
def sun(c,x,y,r):
    glow(c,x,y,r*3,(1,.75,.2),.6);ell(c,x,y,r,r,SUN,6)
def earth(c,x,y,r): globe(c,x,y,r,1.2,.3) if r>30 else planet(c,x,y,r,hx('3b82e0'))
EQ=['F = G·M·m / r²','Δx = 0,0081°','a = 19,2 UA','r ≈ 36 UA ?','x ≈ 326°']
def paper(c,x,y,w,h,rot,k,seed=1):
    c.save();c.translate(x,y);c.rotate(rot)
    rr(c,-w/2+10,-h/2+14,w,h,10,(0,0,0,.35),0);rr(c,-w/2,-h/2,w,h,10,PAPER,6)
    for j in range(1,9): line(c,[(-w/2+30,-h/2+j*h/9),(w/2-30,-h/2+j*h/9)],2,(*hx('a8c0d8'),.6))
    n=len(EQ)
    for j,e in enumerate(EQ):
        f=cl(k*n-j)
        if f<=0: break
        by_=-h/2+(j+1)*h/(n+1);c.save();c.new_path();c.rectangle(-w/2,by_-h/(n+1)*.85,30+(w-40)*f,h/(n+1));c.clip()
        tx(c,e,0,-h/2+(j+1)*h/(n+1),w/11,PEN,1,fam='Lora',sh=False,bold=0);c.restore()
    c.restore()
def pencil(c,x,y,rot=-.6):
    c.save();c.translate(x,y);c.rotate(rot)
    P(c,[(0,0),(26,-14),(26,14)],(*hx('e8c89a'),1));P(c,[(0,0),(9,-5),(9,5)],(*INK,1))
    rr(c,26,-14,260,28,4,hx('ffcc33'),5);rr(c,286,-14,34,28,6,hx('e88a9a'),5);c.restore()
def ilu(c): tx(c,'(ilustración)',890,1235,32,WH,.7,sh=True)
def bg(c,t,s=3): starbg(c,t,s)
def s0(t,l,D):
    a,c=canvas();bg(c,t);tp=ct_(0,'Solo con')
    k=ease(l/3.3);paper(c,540,800,700,560,-.05,k)
    j=min(len(EQ)-1,int(k*len(EQ)));pencil(c,540+lerp(-200,200,(k*len(EQ))%1),800-280+(j+1)*560/6+10+6*sin(l*30))
    f=back((l-1.2)/.5)
    if f>0: c.save();c.translate(860,420);c.scale(f,f);glow(c,0,0,260,(.3,.5,1),.6);nep(c,0,0,150);c.restore()
    lab(c,'CON LÁPIZ Y PAPEL' if l>tp-.1 else 'SIN MIRARLO',540,250,68,YE,1);ilu(c)
    return a
def s1(t,l,D):
    a,c=canvas();bg(c,t,5);td=ct_(1,'30 veces')
    sun(c,90,780,70)
    if l<td-.2:
        z=lerp(1.15,1,ease(l/2));nep(c,620,780,300*z);tx(c,'Neptuno',620,1180,48,WH,1)
    else:
        f=ease((l-td+.2)/.8);earth(c,200,780,14);tx(c,'Tierra',200,850,32,WH,f,sh=False)
        x=lerp(300,950,f);nep(c,x,780,lerp(120,55,f))
        line(c,[(90,960),(x,960)],6,(*YE,f));tx(c,'Sol',90,1030,34,WH,1,sh=False);tx(c,'30 ×',(90+x)/2,1040,64,YE,f,sh=False)
    lab(c,'NEPTUNO',540,250,72,YE,1)
    return a
def s2(t,l,D):
    a,c=canvas();bg(c,t,7);tn=ct_(2,'no cuadraba');tr=ct_(2,'rápido');tl_=ct_(2,'lento')
    sun(c,540,760,55);c.set_dash([12,14]);c.new_path();c.arc(540,760,330,0,2*pi);c.set_source_rgba(1,1,1,.35);c.set_line_width(4);c.stroke();c.set_dash([])
    an=l*.35-1.2;dev=.22*sin((l-tn)*1.3) if l>tn-.2 else 0
    ex,ey=540+330*cos(an),760+330*sin(an);planet(c,ex,ey,40,UR,.35);c.set_dash([6,8]);c.new_path();c.arc(ex,ey,48,0,2*pi);c.set_source_rgba(1,1,1,.5);c.set_line_width(3);c.stroke();c.set_dash([])
    ux,uy=540+330*cos(an+dev),760+330*sin(an+dev);planet(c,ux,uy,48,UR)
    tx(c,'Urano',ux,uy+95,40,WH,1)
    if l>tr-.2:
        s='MÁS RÁPIDO' if l<tl_-.2 else 'MÁS LENTO';lab(c,s,540,1160,52,CY_ if l<tl_-.2 else hx('ff9a6a'),1)
    lab(c,'NO CUADRABA' if l>tn-.1 else 'URANO',540,250,70,YE,1);ilu(c)
    return a
def s3(t,l,D):
    a,c=canvas();bg(c,t,9);tq=TL[3]['s'][1]
    planet(c,300,780,110,UR);tx(c,'Urano',300,960,42,WH,1)
    for j in range(3):
        u=(l*.8+j/3)%1;arrow(c,440+u*80,780,560+u*120,780,14,YE,1-u)
    if l>tq-.2:
        f=ease((l-tq+.2)/.6);c.set_dash([14,12]);c.new_path();c.arc(820,780,140,0,2*pi);c.set_source_rgba(1,1,1,.7*f);c.set_line_width(6);c.stroke();c.set_dash([])
        lab(c,'?',820,800,150,YE,back((l-tq)/.4))
    lab(c,'¿OTRO PLANETA?' if l>tq-.1 else 'ALGO INVISIBLE',540,250,66,YE,1);ilu(c)
    return a
def s4(t,l,D):
    a,c=canvas();vg(c,[(0,'1a1410'),(1,'2a2018')]);tt=ct_(4,'calculó')
    c.new_path();c.rectangle(-20,1000,1120,300);c.set_source_rgb(*hx('5a3a24'));c.fill();line(c,[(-20,1000),(1100,1000)],6,INK)
    k=ease(l/3.5);paper(c,540,700,820,640,.03,k,2)
    j=min(len(EQ)-1,int(k*len(EQ)));pencil(c,540+lerp(-240,240,(k*len(EQ))%1),700-320+(j+1)*640/6+12+6*sin(l*30),-.7)
    if l>tt+1.0:
        f=back((l-tt-1)/.4);c.save();c.translate(800,1100);c.scale(f,f);c.new_path();c.arc(0,0,60,0,2*pi);c.set_source_rgb(*hx('e8443a'));c.set_line_width(10);c.stroke();line(c,[(-90,0),(90,0)],6,hx('e8443a'));line(c,[(0,-90),(0,90)],6,hx('e8443a'));c.restore()
    lab(c,'LE VERRIER',540,250,72,YE,1);tx(c,'1811–1877',540,345,38,WH,.8,sh=False);ilu(c)
    return a
def s5(t,l,D):
    a,c=canvas();vg(c,[(0,'0a1430'),(1,'14284a')])
    px,py,bx,by=230,980,850,620
    c.set_dash([16,14]);c.new_path();c.move_to(px,py);c.curve_to(400,500,700,420,bx,by);c.set_source_rgba(1,1,1,.5);c.set_line_width(5);c.stroke();c.set_dash([])
    for x,y,n in((px,py,'París'),(bx,by,'Berlín')): ell(c,x,y,22,22,YE,5);tx(c,n,x,y+80,48,WH,1)
    u=ease((l-.6)/2.8);x=(1-u)**3*px+3*(1-u)**2*u*400+3*(1-u)*u*u*700+u**3*bx;y=(1-u)**3*py+3*(1-u)**2*u*500+3*(1-u)*u*u*420+u**3*by
    c.save();c.translate(x,y-60);c.rotate(-.15+.1*sin(l*4));rr(c,-90,-58,180,116,8,PAPER,6);line(c,[(-90,-58),(0,10),(90,-58)],5,INK);ell(c,0,10,16,16,hx('c83a3a'),4);c.restore()
    lab(c,'1846',540,250,90,YE,1)
    return a
def scope(c,x,y,ang,s=1):
    c.save();c.translate(x,y);c.scale(s,s)
    line(c,[(0,0),(-90,260)],16,INK);line(c,[(0,0),(90,260)],16,INK);line(c,[(0,0),(0,270)],16,INK)
    c.rotate(ang);rr(c,-60,-40,420,80,20,hx('c8a060'),7);rr(c,350,-52,40,104,10,hx('8a6a3a'),6);rr(c,-110,-22,60,44,8,hx('5a4a3a'),5);c.restore()
def s6(t,l,D):
    a,c=canvas();tm=ct_(6,'misma noche');ta=ct_(6,'allí estaba');tg=ct_(6,'un grado')
    if l<tm-.2:
        vg(c,[(0,'6ab0e8'),(1,'ffe0a8')]);sun(c,850,520,70)
        c.save();c.translate(540,820);c.rotate(.04*sin(l*3));rr(c,-160,-110,320,220,10,PAPER,7);line(c,[(-160,-110),(0,20),(160,-110)],6,INK);ell(c,0,20,26,26,hx('c83a3a'),5);c.restore()
        lab(c,'UNA MAÑANA',540,250,70,YE,1)
    elif l<ta-.2:
        bg(c,t,11);c.new_path();c.rectangle(-20,1080,1120,200);c.set_source_rgb(*hx('1a1a26'));c.fill()
        scope(c,500,830,-1.0+.05*sin(l),1.1);lab(c,'ESA MISMA NOCHE',540,250,66,YE,1);tx(c,'Johann Galle',540,350,42,WH,.85,sh=False);ilu(c)
    else:
        c.set_source_rgb(0,0,0);c.paint();c.save();c.new_path();c.arc(540,760,420,0,2*pi);c.clip();bg(c,t,13);c.restore()
        c.new_path();c.arc(540,760,420,0,2*pi);c.set_source_rgb(*hx('5a5a6a'));c.set_line_width(18);c.stroke()
        line(c,[(120,760),(960,760)],2,(1,1,1,.3));line(c,[(540,340),(540,1180)],2,(1,1,1,.3))
        f=back((l-ta+.2)/.5);glow(c,640,690,90*f,(.4,.6,1),.8);ell(c,640,690,14*min(1,f),14*min(1,f),hx('9fc8ff'),0)
        if l>tg-.3:
            g=ease((l-tg+.3)/.5);c.set_dash([10,10]);c.new_path();c.arc(540,760,60,0,2*pi);c.set_source_rgba(1,.4,.3,g);c.set_line_width(5);c.stroke();c.set_dash([])
            line(c,[(540,760),(640,690)],5,(*YE,g));lab(c,'≈ 1°',590,620,50,YE,g)
        lab(c,'¡ALLÍ ESTABA!',540,250,70,YE,1);ilu(c)
    return a
def s7(t,l,D):
    a,c=canvas();bg(c,t,15);tw=ct_(7,'el viento')
    if l<tw-.2:
        sun(c,90,560,60);nep(c,880,760,170)
        for j in range(5):
            u=(l*.6+j/5)%1;line(c,[(160+u*540,560+u*200),(200+u*540,560+u*200+15)],10,(1,.85,.4,1-u))
        lab(c,'≈ 4 HORAS',540,1100,64,YE,ease((l-1)/.5))
        lab(c,'LUZ DEL SOL',540,250,70,YE,1)
    else:
        nep(c,540,780,390)
        c.save();c.new_path();c.arc(540,780,386,0,2*pi);c.clip()
        for j in range(14):
            y=430+j*50;sp=(1.6+(j%3)*.5)*(1 if j%2 else -1);x=((l*420*sp+j*177)%1300)-110
            line(c,[(x,y),(x+170,y)],7,(1,1,1,.55))
        c.restore()
        lab(c,'+2.000 km/h',540,250,74,YE,1);ilu(c)
    return a
def s8(t,l,D):
    a,c=canvas();bg(c,t,17);te=ct_(8,'la Tierra entera')
    nep(c,540,820,420);sx,sy=430,900
    ell(c,sx,sy,135,85,hx('14245a'),0);ell(c,sx+20,sy-80,70,14,(1,1,1,.7),0)
    if l>te-.3:
        f=back((l-te+.3)/.5);c.save();c.translate(sx,sy);c.scale(f,f);earth(c,0,0,72);c.restore()
    cx_=lerp(-200,1250,cl(l/D));c.save();c.translate(cx_,420);c.rotate(.2)
    rr(c,-14,-14,28,28,4,hx('d0d0d8'),4);ell(c,0,-40,40,14,WH,4);line(c,[(14,0),(140,0)],5,INK);c.restore()
    lab(c,'LA TIERRA CABRÍA' if l>te-.2 else 'TORMENTA OSCURA',540,250,66,YE,1);ilu(c)
    return a
def s9(t,l,D):
    a,c=canvas();bg(c,t,19);tv=ct_(9,'una vuelta')
    sun(c,540,780,50);c.set_dash([10,12]);c.new_path();c.arc(540,780,360,0,2*pi);c.set_source_rgba(1,1,1,.35);c.set_line_width(4);c.stroke();c.set_dash([])
    earth(c,540+90*cos(l*4),780+90*sin(l*4),12)
    k=ease((l-tv+1.4)/2.0) if l>tv-1.4 else 0
    an=-pi/2+2*pi*k
    if k>0: c.new_path();c.arc(540,780,360,-pi/2,an);c.set_source_rgb(*YE);c.set_line_width(8);c.stroke()
    nep(c,540+360*cos(an),780+360*sin(an),60)
    yr=int(round(lerp(1846,2011,k)));lab(c,str(yr),540,1210,70,WH,1)
    lab(c,'1 AÑO = 165 AÑOS',540,250,66,YE,1)
    return a
def s10(t,l,D):
    a,c=canvas();bg(c,t,21);tq=TL[10]['s'][1]
    c.push_group();paper(c,540,780,900,700,-.04,1,3);c.pop_group_to_source();c.paint_with_alpha(.35)
    glow(c,540,780,520,(.3,.5,1),.4);nep(c,540,780,lerp(260,300,cl(l/D)))
    if l>tq-.2: lab(c,'?',830,520,120,YE,back((l-tq+.2)/.4))
    lab(c,'¿QUÉ FALTA POR DESCUBRIR?' if l>tq-.1 else 'ENCONTRADO CON NÚMEROS',540,250,56,YE,1)
    return a
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10];CY=[1400]*11
frame=mkframe(J,SC,CY)
