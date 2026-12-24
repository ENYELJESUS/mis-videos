import sys;sys.path[:0]=['/home/claude']
from cm import *
J=json.load(open('/home/claude/ve/tl.json'));TL=J['tl'];T=J['T'];ct_=ctf(J)
VB=['f3dca0','e8c27a','f6e4b5','dcae63','efd090','e3b870','f5e0ad','d6a55a','eccb8a']
OR=hx('ff9a3c')
def venus(c,X,Y,R,t,al=1):
    c.push_group();c.save();c.new_path();c.arc(X,Y,R,0,2*pi);c.clip();n=len(VB)
    ell(c,X,Y,R,R,hx(VB[0]),0)
    for i,b in enumerate(VB):
        y0=Y-R+2*R*i/n;c.new_path();c.move_to(X-R,y0)
        for k in range(41): xx=X-R+2*R*k/40;c.line_to(xx,y0+R*.05*sin(k*.35-t*.5+i*1.3)+R*.03*sin(k*.9+i))
        c.line_to(X+R,Y+R);c.line_to(X-R,Y+R);c.close_path();c.set_source_rgba(*hx(b),.9);c.fill()
    for i in range(6):
        a0=-t*.25+i*1.05;c.save();c.translate(X,Y+R*(i-2.5)*.22);c.scale(R*.9,R*.12);c.new_path();c.arc(0,0,1,a0,a0+1.2);c.restore()
        c.set_source_rgba(1,.98,.9,.35);c.set_line_width(max(2,R*.03));c.set_line_cap(1);c.stroke()
    g=C.RadialGradient(X-R*.35,Y-R*.35,R*.2,X,Y,R*1.05);g.add_color_stop_rgba(0,1,1,1,.25);g.add_color_stop_rgba(.6,0,0,0,0);g.add_color_stop_rgba(1,.2,.05,0,.7);c.set_source(g);c.paint();c.restore()
    c.new_path();c.arc(X,Y,R,0,2*pi);c.set_source_rgb(*INK);c.set_line_width(max(3,min(6,R*.03)));c.stroke()
    c.pop_group_to_source();c.paint_with_alpha(al)
def sun(c,x,y,r,t=0,al=1):
    glow(c,x,y,r*2.6,(1,.75,.3),.55*al);c.push_group()
    for k in range(12):
        a=k*pi/6+t*.3;line(c,[(x+r*1.15*cos(a),y+r*1.15*sin(a)),(x+r*1.45*cos(a),y+r*1.45*sin(a))],max(4,r*.09),hx('ffd24a'))
    ell(c,x,y,r,r,hx('ffcf3d'),max(3,min(6,r*.05)));ell(c,x-r*.25,y-r*.25,r*.45,r*.45,(1,.93,.6,.6),0)
    c.pop_group_to_source();c.paint_with_alpha(al)
def ring(c,x,y,r,col,w=6,al=1,a0=0,a1=2*pi):
    c.new_path();c.arc(x,y,r,a0,a1);c.set_source_rgba(*col,al);c.set_line_width(w);c.stroke()
def bar(c,x,y,w,h,f,col,txt,val):
    rr(c,x,y,w,h,h/2,(1,1,1,.12),0)
    if f>0.02: rr(c,x,y,max(h,w*f),h,h/2,col,5)
    tx(c,txt,x,y-22,46,(1,1,1),1,sh=False);c.select_font_face(F,0,1);c.set_font_size(54)
    tx(c,val,x+w-90,y-22,54,col,1,sh=False)
def hazebg(c,t):
    vg(c,[(0,'3a1a0a'),(.5,'7a3a12'),(1,'2a1208')])
    for i in range(8):
        y=i*260-60;c.new_path();c.move_to(-50,y)
        for k in range(30): c.line_to(-50+k*42,y+34*sin(k*.45+t*.5+i))
        c.line_to(1130,y+180);c.line_to(-50,y+180);c.close_path();c.set_source_rgba(1,.75,.35,.08);c.fill()
def ground(c,y,t=0):
    c.new_path();c.move_to(-20,y)
    random.seed(4)
    for k in range(23): c.line_to(k*50,y+random.uniform(-25,25))
    c.line_to(1100,1920);c.line_to(-20,1920);c.close_path();g=C.LinearGradient(0,y,0,1920);g.add_color_stop_rgb(0,*hx('b4561e'));g.add_color_stop_rgb(1,*hx('4a1c08'));c.set_source(g);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
    random.seed(7)
    for k in range(14): x=random.uniform(0,1080);yy=y+60+random.uniform(0,500);ell(c,x,yy,random.uniform(30,70),random.uniform(10,22),hx('7e3410'),0)
def s0(t,l,D):
    a,c=canvas();starbg(c,t,4,-4);tb=TL[0]['s'][1]
    k=ease((l-tb+.2)/.6);R=lerp(400,330,k);Y=lerp(820,700,k)
    venus(c,540,Y,R,t)
    lab(c,'1 DÍA  >  1 AÑO',540,250,92,YE,1)
    f=ease((l-tb+.1)/.4)
    if f>0:
        Rc(c,0,1060,1080,200,(.05,.02,.02,.0))
        sy=lerp(1230,1110,ease((l-tb)/1.3));c.save();c.rectangle(0,0,1080,1185);c.clip();sun(c,250,sy,70,t,f);c.restore()
        line(c,[(60,1185),(1020,1185)],8,(1,1,1,f));lab(c,'OESTE',250,1110-150+0,50,YE,f) if 0 else tx(c,'OESTE ←',250,1250,52,YE,f)
    return a
def s1(t,l,D):
    a,c=canvas();starbg(c,t,6,-5);k=back(l/.5);S=.032
    rv=12104*S/2;re=12756*S/2
    c.save();c.translate(300,760);c.scale(k,k);venus(c,0,0,rv,t);c.restore()
    g=back((l-ct_(1,'Casi'))/.5)
    if g>0: c.save();c.translate(790,760);c.scale(g,g);globe(c,0,0,re,1.6+t*.25);c.restore()
    lab(c,'VENUS',300,300,62,YE,ease(l/.3))
    if g>0: lab(c,'TIERRA',790,300,62,(1,1,1),g)
    tx(c,'12.104 km',300,1120,48,(1,1,1),ease((l-.4)/.3));tx(c,'12.756 km',790,1120,48,(1,1,1),ease(g))
    return a
def s2(t,l,D):
    a,c=canvas();starbg(c,t,8,-3);tb=TL[2]['s'][1];X,Y=540,680;Ro=330
    ring(c,X,Y,Ro,(1,1,1),3,.35);sun(c,X,Y,70,t)
    p=ease((l-.2)/(tb-.2));an=-pi/2+2*pi*p
    ring(c,X,Y,Ro,YE,9,.9,-pi/2,an) if p>0.01 else None
    vx,vy=X+Ro*cos(an),Y+Ro*sin(an)
    # rotacion propia: marca en el planeta, apenas gira
    sp=ease((l-tb)/(D-tb-.5))*2*pi*(225/243) if l>tb else (p*2*pi*225/243)
    venus(c,vx,vy,62,t);mx=vx+50*cos(-pi/2-sp);my=vy+50*sin(-pi/2-sp)
    ell(c,mx,my,13,13,hx('e8323c'),4)
    bar(c,140,1120,800,46,p,YE,'1 AÑO',f'{int(225*p)} d')
    f=ease((l-tb)/.4)
    if f>0:
        q=ease((l-ct_(2,'243')-.0)/.7)
        bar(c,140,1250,800,46,q*243/243,OR,'1 DÍA',f'{int(243*q)} d') if q>0 else bar(c,140,1250,800,46,0,OR,'1 DÍA','? d')
    return a
def spinv(c,x,y,r,t,d,col,txt):
    venus(c,x,y,r,t*0) if txt=='VENUS' else globe(c,x,y,r,1+t*.3*d)
    a0=t*1.6*d
    for k in range(2):
        aa=a0+k*pi;c.new_path();c.arc(x,y,r+40,aa,aa+1.6);c.set_source_rgb(*col);c.set_line_width(12);c.stroke()
        e=aa+1.6 if d>0 else aa;ex,ey=x+(r+40)*cos(e),y+(r+40)*sin(e);tg=e+pi/2*(1 if d>0 else -1)
        P(c,[(ex+30*cos(tg),ey+30*sin(tg)),(ex+18*cos(tg+2.2),ey+18*sin(tg+2.2)),(ex+18*cos(tg-2.2),ey+18*sin(tg-2.2))],(*col,1))
    tx(c,txt,x,y+r+120,54,col)
def s3(t,l,D):
    a,c=canvas();tb=TL[3]['s'][1]
    if l<tb+.15:
        starbg(c,t,9,-3);spinv(c,280,700,150,t,1,(1,1,1),'TIERRA');spinv(c,800,700,150,t,-1,YE,'VENUS')
        lab(c,'GIRA AL REVÉS',540,280,70,YE,ease(l/.3))
        return a
    k=l-tb;vg(c,[(0,'5a2a10'),(.6,'c46a2a'),(1,'f0a25a')],0,1100)
    p=ease(k/(D-tb-.3))
    sx=lerp(200,880,p);sy=1000-560*sin(pi*p);sun(c,sx,sy,80,t)
    c.new_path();c.move_to(200,1000)
    for i in range(41): q=i/40;c.line_to(lerp(200,880,q),1000-560*sin(pi*q))
    c.set_source_rgba(1,1,1,.35);c.set_dash([18,18]);c.set_line_width(6);c.stroke();c.set_dash([])
    ground(c,1000,t)
    lab(c,'SALE',200,1080,46,YE,1);lab(c,'OESTE',200,1160,58,YE,1)
    f=ease((k-ct_(3,'y se pone')+tb)/.3)
    lab(c,'SE PONE',880,1080,46,(1,1,1),f);lab(c,'ESTE',880,1160,58,(1,1,1),f)
    lab(c,'EN VENUS',540,260,64,(1,1,1),1)
    return a
def thermo(c,x,y,h,f,col):
    rr(c,x-34,y-h,68,h+20,34,(1,1,1,.9),6);ell(c,x,y+40,62,62,(1,1,1,.9),6)
    hh=(h-40)*f;rr(c,x-18,y-hh,36,hh+30,18,col,0);ell(c,x,y+40,46,46,col,0)
def s4(t,l,D):
    a,c=canvas();tb=TL[4]['s'][1];tm=ct_(4,'Es el planeta')
    if l<tm-.1:
        hazebg(c,t);ground(c,1180,t);v=ease((l-.15)/1.6);top=1080;h=800
        thermo(c,300,top,h,v,hx('ff4a2a'))
        for val,nm in((100,'agua hierve'),(327,'plomo se funde')):
            yy=top-(h-40)*val/467;line(c,[(345,yy),(400,yy)],6,(1,1,1));tx(c,f'{val} °C',520,yy+16,44,(1,1,1),ease((l-.4)/.3),sh=True);tx(c,nm,780,yy+16,38,(1,1,1),ease((l-.4)/.3)*.8)
        tx(c,f'{int(467*v)} °C',700,330,110,YE)
        f=ease((l-tb)/.5)
        if f>0:
            # lingote de plomo derritiendose
            m=ease((l-tb-.3)/1.5);x0,y0=740,1170;c.new_path();c.move_to(x0-120-60*m,y0);c.line_to(x0-120+30*m,y0-90*(1-m)-12);c.curve_to(x0-40,y0-100*(1-m)-30*m,x0+40,y0-100*(1-m)-30*m,x0+120-30*m,y0-90*(1-m)-12);c.line_to(x0+120+60*m,y0);c.close_path()
            fs(c,(*hx('9aa3ad'),f),6);tx(c,'PLOMO',x0,y0+70,44,(1,1,1),f)
        return a
    k=l-tm;starbg(c,t,10,-3);sun(c,60,720,170,t)
    xm,xv,xe=370,620,890
    ell(c,xm,720,40,40,hx('a8a29a'),5);venus(c,xv,720,95,t);globe(c,xe,720,100,1+t*.3)
    tx(c,'Mercurio',xm,900,46,(1,1,1));tx(c,'Venus',xv,900,54,YE);tx(c,'Tierra',xe,900,46,(1,1,1))
    f=back(k/.5);c.save();c.translate(xv,440);c.scale(f,f);lab(c,'MÁS CALIENTE',0,0,64,YE,1);c.restore()
    line(c,[(xv,490),(xv,600)],8,(*YE,ease(k/.4)))
    g=ease((k-ct_(4,'Mercurio')+tm)/.3);arrow(c,xm,1080,xm,800,14,(1,1,1),g) if 0 else None
    lab(c,'más cerca del Sol',xm+20,1060,46,(1,1,1),g);line(c,[(xm,1005),(xm,930)],6,(1,1,1,g))
    return a
def s5(t,l,D):
    a,c=canvas();tb=TL[5]['s'][1]
    if l<tb-.1:
        hazebg(c,t);f=back(l/.4)
        c.save();c.translate(540,640);c.scale(f,f);tx(c,'93×',0,60,260,YE);c.restore()
        tx(c,'la presión de la Tierra',540,860,56,(1,1,1),ease((l-.4)/.3))
        n=ease((l-.5)/1.2)
        for i in range(9):
            x=140+i*100;yy=980+40*n;line(c,[(x,yy),(x,yy+120*n)],14,(1,1,1,.8*n));P(c,[(x-28,yy+120*n),(x+28,yy+120*n),(x,yy+160*n)],(1,1,1,.8*n))
        return a
    k=l-tb;vg(c,[(0,'2c8fd0'),(.15,'125a96'),(.7,'020a1c'),(1,'01040c')],100,1920);line(c,[(0,160),(1080,160)],6,(1,1,1,.7))
    d=ease((k-.1)/1.6);y=lerp(200,1120,d)
    for i in range(10):
        yy=160+i*100;line(c,[(900,yy),(950,yy)],5,(1,1,1,.6));tx(c,f'{i*100} m',1000-60,yy+12,28,(1,1,1),.7,sh=False) if i%3==0 else None
    rr(c,420,y-60,200,120,60,hx('ffcf3d'),6);ell(c,520,y,30,30,hx('8fd3ff'),5)
    for i in range(6): ell(c,380+i*60+20*sin(t*2+i),y-120-((t*90+i*40)%300),8,8,(1,1,1,.5),0)
    tx(c,f'{int(930*d)} m',520,y+130,64,YE)
    return a
def s6(t,l,D):
    a,c=canvas();vg(c,[(0,'d6a050'),(1,'7a4012')])
    for i in range(7):
        yy=150+i*150;x0=-200+((t*40*(1+i%3))+i*170)%400
        for j in range(4): ell(c,x0+j*330,yy,200,70,(1,.9,.6,.35),0)
    f=ease((l-ct_(6,'Son de'))/.3)
    random.seed(2)
    for i in range(26):
        x=random.uniform(40,1040);sp=random.uniform(300,500);yy=(random.uniform(0,1200)+t*sp)%1200
        c.save();c.translate(x,yy);P(c,[(0,-26),(14,4),(-14,4)],(.7,1,.2,.85*f));ell(c,0,6,14,14,(.7,1,.2,.85*f),0);c.restore()
    lab(c,'💧' if 0 else 'NO ES AGUA',540,300,70,(1,1,1),ease(l/.3)*(1-f))
    if f>0: lab(c,'ÁCIDO SULFÚRICO',540,300,70,YE,f);tx(c,'H2SO4',540,700,140,(.7,1,.2),f)
    return a
def lander(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s)
    rr(c,-110,-20,220,50,20,hx('9aa3ad'),6)
    for k in range(-2,3): line(c,[(k*45,30),(k*55,70)],8,INK)
    ell(c,0,-70,85,85,hx('d9dde5'),6);rr(c,-20,-200,40,90,10,hx('7a8592'),6);ell(c,0,-200,40,14,hx('7a8592'),5)
    ell(c,-40,-80,16,16,hx('2b3a55'),4);c.restore()
def s7(t,l,D):
    a,c=canvas();tb=TL[7]['s'][1];hazebg(c,t);ground(c,1080,t)
    d=ease((l-.1)/(tb*.85));y=lerp(250,1010,d)
    if d<1: line(c,[(540,y-230),(400,y-400),(680,y-400),(540,y-230)],4,(1,1,1,.7));c.new_path();c.arc(540,y-400,150,pi,2*pi);c.set_source_rgba(1,.95,.9,.85);c.fill()
    lander(c,540,y,1.2,t)
    lab(c,'VENERA 13 · 1982',540,230,60,YE,ease(l/.3)*(1-ease((l-tb)/.3)))
    tx(c,'(ilustración)',880,1250,34,(1,1,1),.7,sh=False)
    f=ease((l-tb)/.3)
    if f>0:
        m=ease((l-tb)/(D-tb-.6))*127;rr(c,260,170,560,180,30,(.03,.04,.09,.85*f),6)
        tx(c,f'{int(m)} min',540,300,110,YE if m>30 else (1,1,1),f)
        w=700;line(c,[(190,410),(190+w,410)],26,(1,1,1,.2*f));line(c,[(190,410),(190+w*min(m,127)/127,410)],26,(*OR,f))
        xx=190+w*30/127;line(c,[(xx,380),(xx,440)],6,(1,1,1,f));tx(c,'plan: 30 min',xx+40,500,46,(1,1,1),f)
    return a
def s8(t,l,D):
    a,c=canvas();starbg(c,t,7,-3);k=ease(l/D);venus(c,540,800,lerp(360,410,k),t)
    p=ease((l-.3)/(D-.6));sun(c,lerp(-40,140,p),lerp(1250,1050,p),60,t,.9)
    lab(c,'1 DÍA  >  1 AÑO',540,280,84,YE,ease(l/.3))
    q=ease((l-TL[8]['s'][1])/.3)
    if q>0: lab(c,'¿?',870,1150,90,YE,q)
    return a
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8];CY=[1420]*9
frame=mkframe(J,SC,CY)
