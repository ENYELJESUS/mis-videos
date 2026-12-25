import sys;sys.path[:0]=['/home/claude']
from cm import *
J=json.load(open('/home/claude/lu/tl.json'));TL=J['tl'];T=J['T'];ct_=ctf(J)
GR=hx('c9c6c0');DK=hx('8d8a86');RED=hx('ff4a3c');CY_=hx('5fe0ff')
CR=[(-.35,-.3,.18),(.3,-.1,.22),(-.1,.35,.15),(.42,.4,.1),(-.5,.2,.09),(.05,-.55,.11),(.15,.05,.08)]
def moon(c,X,Y,R,al=1,ph=0):
    c.push_group();ell(c,X,Y,R,R,GR,0)
    c.save();c.new_path();c.arc(X,Y,R,0,2*pi);c.clip()
    for a,b,r in CR: ell(c,X+a*R,Y+b*R,r*R,r*R*.92,DK,0);ell(c,X+a*R+r*R*.15,Y+b*R+r*R*.15,r*R*.75,r*R*.7,(*hx('a8a49f'),.9),0)
    g=C.RadialGradient(X-R*.4,Y-R*.4,R*.2,X,Y,R*1.05);g.add_color_stop_rgba(0,1,1,1,.25);g.add_color_stop_rgba(.55,0,0,0,0);g.add_color_stop_rgba(1,0,0,.05,.6);c.set_source(g);c.paint();c.restore()
    c.new_path();c.arc(X,Y,R,0,2*pi);c.set_source_rgb(*INK);c.set_line_width(max(3,min(6,R*.03)));c.stroke()
    c.pop_group_to_source();c.paint_with_alpha(al)
def dash(c,p,w,col,d=18):
    c.set_dash([d,d]);line(c,p,w,col);c.set_dash([])
def sun(c,x,y,r,t=0,al=1):
    glow(c,x,y,r*2.4,(1,.75,.3),.5*al);ell(c,x,y,r,r,(*hx('ffcf3d'),al),0)
def s0(t,l,D):
    a,c=canvas();starbg(c,t,4,-4);tb=TL[0]['s'][1]
    globe(c,260,1080,190,1+t*.3)
    k=ease(l/D);mx=lerp(640,800,k);my=lerp(640,520,k)
    moon(c,mx,my,95)
    for j in range(3):
        f=((l*1.4+j/3)%1);arrow(c,mx+110+f*60,my-40-f*40,mx+170+f*60,my-80-f*40,10,(1,1,1),(1-f)*.9)
    lab(c,'LA LUNA SE ESCAPA',540,260,78,YE,1)
    f=ease((l-tb)/.3)
    if f>0:
        dash(c,[(380,970),(mx-70,my+60)],6,(*CY_,f))
        d=384400+int(k*40000) if 0 else 384400
        lab(c,'385.000 km',(380+mx)/2+70,(970+my)/2+40,52,(1,1,1),f)
    return a
def s1(t,l,D):
    a,c=canvas();vg(c,[(0,'0b1030'),(1,'1a2350')]);tn=ct_(1,'Lo mismo')
    f=back(l/.4);c.save();c.translate(540,400);c.scale(f,f);tx(c,'3,8 cm',0,40,200,YE);c.restore()
    tx(c,'cada año',540,560,64,(1,1,1),ease((l-.3)/.3))
    # regla
    x0,y0=140,660;w=800;rr(c,x0,y0,w,110,14,hx('f2d48a'),6)
    for i in range(11):
        xx=x0+40+i*72;line(c,[(xx,y0),(xx,y0+(50 if i%5==0 else 30))],5,INK)
        if i%5==0: tx(c,str(i),xx,y0+90,34,INK,1,sh=False)
    p=ease((l-.3)/1.2)*3.8/10;rr(c,x0+40,y0+64,max(4,720*p),20,8,RED,0)
    g=ease((l-tn)/.4)
    if g>0:
        c.save();c.translate(400,930);c.scale(lerp(.6,.85,g),lerp(.6,.85,g))
        rr(c,-120,-40,240,320,110,(*hx('e8b48e'),g),6)
        gr=ease((l-tn-.2)/2)*30;rr(c,-80,-20-gr,160,170+gr,70,(*hx('f7d9cf'),g),5)
        line(c,[(-70,-20-gr),(70,-20-gr)],6,(1,1,1,g));c.restore()
        tx(c,'= una uña',720,1000,64,YE,g)
    return a
def surface(c,y):
    c.new_path();c.move_to(-20,y);random.seed(5)
    for k in range(23): c.line_to(k*50,y+random.uniform(-14,14))
    c.line_to(1100,1920);c.line_to(-20,1920);c.close_path();g=C.LinearGradient(0,y,0,1920);g.add_color_stop_rgb(0,*hx('b8b4ae'));g.add_color_stop_rgb(1,*hx('55524e'));c.set_source(g);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
    random.seed(9)
    for k in range(12): x=random.uniform(0,1080);yy=y+80+random.uniform(0,600);r=random.uniform(30,80);ell(c,x,yy,r,r*.3,hx('8d8a86'),3)
def panel(c,x,y,s,al=1):
    c.save();c.translate(x,y);c.scale(s,s)
    line(c,[(-120,40),(-140,150)],10,INK);line(c,[(120,40),(140,150)],10,INK)
    c.save();c.transform(C.Matrix(1,0,-.35,.6,0,0));rr(c,-190,-200,380,300,16,hx('6f7780'),6)
    for i in range(10):
        for j in range(8): ell(c,-165+i*37,-175+j*35,14,14,hx('cfe9ff'),2)
    c.restore();c.restore()
def s2(t,l,D):
    a,c=canvas();starbg(c,t,6,-3);globe(c,830,330,90,1+t*.3);surface(c,1000)
    d=back((l-.2)/.6);panel(c,520,950,1.1*d)
    lab(c,'1969',540,240,90,YE,ease(l/.3))
    f=ease((l-ct_(2,'Apolo'))/.3)
    lab(c,'APOLO 11',300,560,60,(1,1,1),f)
    if f>0:
        for k in range(4): ell(c,430+k*70,830+ 10*sin(t*3+k),6,6,(1,1,1,f*(.5+.5*sin(t*5+k))),0)
    tx(c,'(ilustración)',880,1250,34,(1,1,1),.7,sh=False)
    return a
def s3(t,l,D):
    a,c=canvas();starbg(c,t,8,-2);tb=TL[3]['s'][1]
    EX,EY,MX,MY=230,1060,850,420
    globe(c,EX,EY,170,1+t*.2);moon(c,MX,MY,90)
    k=l-.3;per=2.5;f=ease(k/.3)
    if k>0:
        p=(k%per)/per*2;q=p if p<1 else 2-p
        line(c,[(EX+90,EY-120),(MX-55,MY+60)],4,(*RED,.3*f))
        px=lerp(EX+90,MX-55,q);py=lerp(EY-120,MY+60,q);glow(c,px,py,50,(1,.3,.25),.9);ell(c,px,py,14,14,RED,0)
        tm=min(k,per) if l<tb else per
        rr(c,60,200,440,150,30,(.03,.04,.09,.85),5);tx(c,f'{tm:.1f} s'.replace('.',','),280,310,100,YE)
        tx(c,'ida y vuelta',280,410,44,(1,1,1),1)
    g=ease((l-ct_(3,'con un error'))/.3)
    if g>0: lab(c,'± mm',760,1180,80,YE,g)
    return a
def s4(t,l,D):
    a,c=canvas();starbg(c,t,10,-2);tb=TL[4]['s'][1];X,Y=540,720
    fwd=ease((l-ct_(4,'y adelanta'))/.8);an=-.25-.35*fwd
    mo=-.3+l*.06;Ro=430;mx,my=X+Ro*cos(mo),Y+Ro*sin(mo)
    b=ease((l-ct_(4,'La Luna'))/.8)
    c.save();c.translate(X,Y);c.rotate(mo+(-.55*fwd));ell(c,0,0,170+70*b,170-5*b,(*hx('3a8ee0'),.75),4);c.restore()
    globe(c,X,Y,160,1+t*.4)
    moon(c,mx,my,70)
    ring(c,X,Y,Ro,(1,1,1),3,.3)
    if b>0: lab(c,'MAREA',X-330,Y-260,48,CY_,b)
    g=ease((l-ct_(4,'La Tierra gira'))/.3)
    if g>0:
        for k in range(2):
            aa=t*1.5+k*pi;c.new_path();c.arc(X,Y,215,aa,aa+1.4);c.set_source_rgba(*YE,g);c.set_line_width(10);c.stroke()
    h=ease((l-ct_(4,'que tira'))/.4)
    if h>0:
        bx,by=X+240*cos(mo-.55*fwd),Y+240*sin(mo-.55*fwd)
        dash(c,[(bx,by),(mx,my)],6,(*CY_,h),14)
        tg=mo+pi/2;arrow(c,mx,my,mx+150*cos(tg),my+150*sin(tg),14,YE,h)
    return a
def ring(c,x,y,r,col,w=6,al=1,a0=0,a1=2*pi):
    c.new_path();c.arc(x,y,r,a0,a1);c.set_source_rgba(*col,al);c.set_line_width(w);c.stroke()
def clock(c,x,y,r,an,al=1):
    ell(c,x,y,r,r,(1,1,1,al),8)
    for i in range(12): a=i*pi/6;line(c,[(x+r*.8*cos(a),y+r*.8*sin(a)),(x+r*.92*cos(a),y+r*.92*sin(a))],6,(*INK,al))
    line(c,[(x,y),(x+r*.5*cos(an/12-pi/2),y+r*.5*sin(an/12-pi/2))],14,(*INK,al));line(c,[(x,y),(x+r*.8*cos(an-pi/2),y+r*.8*sin(an-pi/2))],8,(*RED,al));ell(c,x,y,14,14,(*INK,al),0)
def s5(t,l,D):
    a,c=canvas();starbg(c,t,12,-2)
    sp=lerp(.9,.15,ease(l/1.5));globe(c,540,560,230,1+t*sp)
    for k in(-1,1):
        f=ease((l-.3)/.4);x=540+k*300;lab(c,'FRENA',540,230,70,YE,f) if k<0 else None
        arrow(c,x,560-k*120,x,560+k*60,14,RED,f)
    g=ease((l-ct_(5,'Cada siglo'))/.4)
    if g>0:
        clock(c,300,1020,150,t*4,g);tx(c,'+0,0017 s',720,1000,86,YE,g);tx(c,'por siglo',720,1100,52,(1,1,1),g)
    return a
def dbar(c,y,f,col,txt,val,al=1):
    rr(c,120,y,840,70,35,(1,1,1,.12*al),0)
    if f>.02: rr(c,120,y,max(70,840*f),70,35,(*col,al),5)
    tx(c,txt,120+10,y-30,46,(1,1,1),al,sh=False) if 0 else None
    c.select_font_face(F,0,1);tx(c,txt,330,y-36,46,(1,1,1),al,sh=False);tx(c,val,850,y-36,54,col,al,sh=False)
def s6(t,l,D):
    a,c=canvas();vg(c,[(0,'0b1030'),(1,'2a1a40')]);tb=ct_(6,'Hace')
    f=back(l/.4);c.save();c.translate(540,420);c.scale(f,f);lab(c,'PARECE POCO...',0,0,70,(1,1,1),1);c.restore()
    p=ease((l-.3)/1)
    dbar(c,700,p,YE,'DÍA HOY','24 h')
    g=ease((l-tb)/.4)
    if g>0:
        q=ease((l-ct_(6,'un día'))/1)*22/24
        dbar(c,920,q,CY_,'HACE 620 M AÑOS',f'{q*24:.0f} h' if q>0 else '? h',g)
    return a
def s7(t,l,D):
    a,c=canvas();starbg(c,t,14,-2);X,Y=540,700;R=230
    fu=ease((l-ct_(7,'la Luna'))/1.2)
    sun(c,X,Y,R,t)
    # corona
    for k in range(18):
        aa=k*pi/9+t*.1;line(c,[(X+R*1.02*cos(aa),Y+R*1.02*sin(aa)),(X+R*(1.25+.1*sin(k*3+t))*cos(aa),Y+R*(1.25+.1*sin(k*3+t))*sin(aa))],6,(1,.95,.8,.5*(1-fu)))
    mr=lerp(R*1.02,R*.86,fu);moon(c,X,Y,mr,1)
    c.new_path();c.arc(X,Y,mr,0,2*pi);c.set_source_rgba(0,0,0,.85);c.fill()
    lab(c,'HOY' if fu<.5 else '+600 M AÑOS',540,260,74,YE,1)
    g=ease((l-ct_(7,'los'))/.3)
    if g>0: lab(c,'ADIÓS ECLIPSE TOTAL',540,1110,58,(1,1,1),g)
    return a
def s8(t,l,D):
    a,c=canvas();vg(c,[(0,'05071a'),(.7,'141c45'),(1,'2a3266')]);c.save();blit(c,stars(15,520,1300),-60+t*-2,0);c.restore()
    k=ease(l/D);moon(c,lerp(560,600,k),lerp(520,480,k),lerp(130,118,k));glow(c,560,520,240,(.8,.85,1),.12)
    # colinas
    for j,(col,y0) in enumerate((('1c2448',1000),('0f1530',1080))):
        c.new_path();c.move_to(-20,y0)
        for x in range(0,1121,40): c.line_to(x,y0+40*sin(x/180+j*2))
        c.line_to(1100,1920);c.line_to(-20,1920);c.close_path();c.set_source_rgb(*hx(col));c.fill()
    lab(c,'ESTA NOCHE: + LEJOS',540,240,64,YE,ease(l/.3))
    q=ease((l-TL[8]['s'][1])/.3)
    if q>0: lab(c,'¿LO SABÍAS?',540,800,80,YE,q)
    return a
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8];CY=[1420]*9
frame=mkframe(J,SC,CY)
