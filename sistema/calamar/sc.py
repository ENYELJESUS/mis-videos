import sys;sys.path[:0]=['/home/claude']
from cm import *
from ship import pers
J=json.load(open('/home/claude/cal/tl.json'));TL=J['tl'];T=J['T'];ct_=ctf(J)
WH=(1,1,1);RED=hx('b8322a');RED2=hx('7a1c1a');LT=(.55,.85,1);OR=hx('ff9a2a')
def ilu(c): tx(c,'(ilustración)',890,1235,32,WH,.7,sh=True)
def deep(c,t,top='0a2a4a',bot='01050c'):
    vg(c,[(0,top),(1,bot)])
    r=random.Random(5)
    for j in range(70):
        x=r.uniform(0,1080);y=(r.uniform(0,1920)+t*r.uniform(8,25))%1920;s=r.uniform(1.5,4)
        ell(c,x+6*sin(t*.7+j),y,s,s,(1,1,1,r.uniform(.15,.45)),0)
def eye(c,x,y,R,t,look=0,lightp=0):
    ell(c,x,y,R*1.25,R*1.18,RED2,max(4,R/25))
    ell(c,x,y,R,R,hx('d8d0c0'),max(3,R/30))
    g=C.RadialGradient(x,y,R*.1,x,y,R*.75);g.add_color_stop_rgb(0,*hx('3a5a7a'));g.add_color_stop_rgb(1,*hx('152535'))
    c.new_path();c.arc(x+look*R*.1,y,R*.72,0,2*pi);c.set_source(g);c.fill()
    ell(c,x+look*R*.1,y,R*.4,R*.4,(0,0,0),0);ell(c,x-R*.25,y-R*.28,R*.12,R*.09,(1,1,1,.8),0)
    if lightp:
        glow(c,x+R*.95,y,R*.6,LT,.7*lightp);rr(c,x+R*.88,y-R*.4,R*.14,R*.8,R*.07,(*LT,1),max(2,R/40))
def squid(c,x,y,s,t,rot=0,al=1,col=RED,trans=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.push_group()
    fc=(*col,.25) if trans else col;lw=0 if trans else 7
    for k in range(8):
        a=(k-3.5)*.13;pts=[]
        for m in range(13):
            u=m/12;pts.append((sin(a)*80+u*sin(a)*260+28*sin(t*2+k+u*5)*u,170+u*420))
        line(c,pts,30-12*0,INK if not trans else (*LT,.6));line(c,pts,20,fc if trans else col)
        if not trans:
            for m in range(5,12,2): ell(c,pts[m][0],pts[m][1],5,5,hx('f0e0c0'),2)
    for sd in(-1,1):
        pts=[(sd*30+sd*u*140+40*sin(t*1.5+sd+u*4)*u,170+u*560) for u in [m/14 for m in range(15)]]
        line(c,pts,14,INK if not trans else (*LT,.6));line(c,pts,8,fc if trans else col);ell(c,pts[-1][0],pts[-1][1],16,30,fc,3 if not trans else 0)
    ell(c,0,120,95,85,fc,lw)
    c.new_path();c.move_to(-110,80);c.curve_to(-130,-200,-60,-420,0,-470);c.curve_to(60,-420,130,-200,110,80);c.close_path();fs(c,fc,lw)
    for sd in(-1,1): poly(c,[(0,-470),(sd*150,-380),(sd*80,-250),(0,-300)],fc,lw,True)
    if trans:
        c.new_path();c.move_to(-110,80);c.curve_to(-130,-200,-60,-420,0,-470);c.curve_to(60,-420,130,-200,110,80);c.close_path();c.set_source_rgba(*LT,.8);c.set_line_width(5);c.stroke()
        ell(c,0,120,95,85,(0,0,0,0),0)
        c.new_path();c.arc(0,120,85,0,2*pi);c.set_source_rgba(*LT,.8);c.set_line_width(5);c.stroke()
    for sd in(-1,1): eye(c,sd*62,115,40,t)
    c.pop_group_to_source();c.paint_with_alpha(al);c.restore()
def ball(c,x,y,R):
    ell(c,x,y,R,R,(1,1,1),max(3,R/22))
    c.save();c.new_path();c.arc(x,y,R,0,2*pi);c.clip()
    for a,b in((0,0),(.62,.0),(-.62,0),(0,.66),(.32,-.62),(-.32,-.62),(.36,.7)):
        cx,cy=x+a*R,y+b*R;P(c,[(cx+R*.2*cos(k*2*pi/5-pi/2),cy+R*.2*sin(k*2*pi/5-pi/2)) for k in range(5)],(*INK,1))
    c.restore()
def whale(c,x,y,s,al=1,flip=1):
    c.save();c.translate(x,y);c.scale(s*flip,s);c.push_group()
    col=hx('4a4f5c')
    c.new_path();c.move_to(-420,-40);c.curve_to(-430,-160,-200,-170,60,-130);c.curve_to(240,-100,360,-40,470,-10);c.line_to(560,-80);c.line_to(540,10);c.line_to(570,90);c.line_to(470,30);c.curve_to(300,90,0,110,-300,90);c.curve_to(-400,80,-420,40,-420,-40);c.close_path();fs(c,col,8)
    line(c,[(-415,40),(-260,60)],6,INK);ell(c,-250,-20,9,9,INK,0);poly(c,[(-120,80),(-60,170),(-20,90)],col,6)
    c.pop_group_to_source();c.paint_with_alpha(al);c.restore()
def beak(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-30,30);c.curve_to(-30,-20,0,-40,30,-40);c.curve_to(10,-20,10,0,30,30);c.close_path();fs(c,hx('2a1a10'),4);c.restore()
def s0(t,l,D):
    a,c=canvas();deep(c,t);tb=ct_(0,'balón de fútbol')
    z=lerp(1.08,1,ease(l/2));eye(c,540,780,330*z,t,.3*sin(l))
    if l>tb-.3:
        f=back((l-tb+.3)/.5);c.save();c.translate(220,1110);c.scale(f,f);ball(c,0,0,100);c.restore();tx(c,'=',390,1140,90,YE,cl(f),sh=True)
    lab(c,'EL OJO MÁS GRANDE',540,250,68,YE,1);ilu(c)
    return a
def s1(t,l,D):
    a,c=canvas();deep(c,t);x=lerp(540,540,0);y=lerp(950,700,ease(l/2.5))
    squid(c,x,y,.75,t,.05*sin(l))
    lab(c,'CALAMAR COLOSAL',540,250,70,YE,1);ilu(c)
    return a
def s2(t,l,D):
    a,c=canvas();deep(c,t);tk=ct_(2,'500 kilos')
    squid(c,520,720,.65,t,-pi/2+.05*sin(l))
    line(c,[(120,1120),(990,1120)],8,YE);line(c,[(120,1095),(120,1145)],8,YE);line(c,[(990,1095),(990,1145)],8,YE)
    lab(c,'≈ 7 m',555,1060,52,YE,ease((l-.3)/.5))
    pers(c,170,1100,4.6,(.85,.9,1));tx(c,'1,7 m',170,770,34,WH,1,sh=False)
    k=ease((l-tk+.3)/1) if l>tk-.3 else 0
    lab(c,f'{int(500*k)} kg' if k>0 else 'HASTA 7 METROS',540,250,74,YE,1);ilu(c)
    return a
def s3(t,l,D):
    a,c=canvas();vg(c,[(0,'2a2a34'),(1,'121218')]);tk=ct_(3,'495')
    rr(c,90,480,900,560,24,hx('8fc8e0'),8);c.save();c.new_path();c.rectangle(98,488,884,544);c.clip();vg(c,[(0,'bfe6f2'),(1,'6aaecc')],488,1032)
    squid(c,540,760,.42,0,-pi/2);c.restore();line(c,[(140,520),(300,520)],8,(1,1,1,.5))
    rr(c,60,1040,960,60,10,hx('3a3a44'),6)
    k=ease((l-tk+.2)/.8) if l>tk-.2 else 0
    if k>0: lab(c,f'{int(495*k)} kg',540,420,72,YE,1)
    lab(c,'MUSEO · NUEVA ZELANDA',540,250,60,YE,1);ilu(c)
    return a
def s4(t,l,D):
    a,c=canvas();deep(c,t);tn=ct_(4,'una naranja')
    eye(c,540,760,300,t);line(c,[(240,1140),(840,1140)],8,YE);line(c,[(240,1110),(240,1170)],8,YE);line(c,[(840,1110),(840,1170)],8,YE)
    lab(c,'≈ 27 cm',540,250,80,YE,1)
    if l>tn-.3:
        f=back((l-tn+.3)/.5);c.save();c.translate(540,760);c.scale(f,f);ell(c,0,0,120,120,OR,7);ell(c,-35,-40,22,14,(1,1,1,.5),0);c.restore();tx(c,'cristalino',540,960,44,WH,cl(f))
    return a
def s5(t,l,D):
    a,c=canvas();deep(c,t,'03101e','000000');tf=ct_(5,'un faro')
    pl=.5+.5*ease((l-.4)/.6)
    c.save();c.new_path();c.move_to(700,760);c.line_to(1120,520);c.line_to(1120,1000);c.close_path()
    g=C.LinearGradient(700,0,1120,0);g.add_color_stop_rgba(0,*LT,.45*pl);g.add_color_stop_rgba(1,*LT,0);c.set_source(g);c.fill();c.restore()
    eye(c,460,760,240,t,0,pl)
    lab(c,'COMO UN FARO' if l>tf-.1 else 'LUZ EN CADA OJO',540,250,70,YE,1);ilu(c)
    return a
def s6(t,l,D):
    a,c=canvas();vg(c,[(0,'4ab0e8'),(.25,'0a4a80'),(.65,'02101e'),(1,'000004')])
    for j in range(5): P(c,[(200+j*170,380),(240+j*170,380),(120+j*170+40,800),(100+j*170,800)],(1,1,.8,.10))
    line(c,[(0,380),(1080,380)],5,(1,1,1,.6));tx(c,'0 m',90,440,36,WH,1,sh=False)
    k=ease((l-.2)/2);y=lerp(420,1080,k)
    line(c,[(90,470),(90,1180)],6,(1,1,1,.5))
    for j in range(5): line(c,[(75,470+j*175),(105,470+j*175)],5,(1,1,1,.5))
    lab(c,f'{int(1000*k)} m',230,y,44,YE,1);squid(c,640,y-60,.32,t,0,1)
    lab(c,'SIN LUZ DEL SOL',540,250,70,YE,1);ilu(c)
    return a
def s7(t,l,D):
    a,c=canvas();deep(c,t);tc=ct_(7,'cachalote')
    if l<tc-.3:
        c.save();c.translate(540,900);c.rotate(.2)
        pts=[(-420+u*840,30*sin(u*6+l*2)) for u in [m/20 for m in range(21)]]
        line(c,pts,110,INK);line(c,pts,94,RED)
        for m in range(2,20,2):
            p=pts[m];c.save();c.translate(p[0],p[1]-40);c.rotate(.6);P(c,[(-10,10),(10,10),(0,-34)],(*hx('f4ecd8'),1),4);c.restore()
        c.restore();lab(c,'GANCHOS AFILADOS',540,250,66,YE,1)
    else:
        f=ease((l-tc+.3)/1.2);whale(c,lerp(1500,600,f),820,.85);squid(c,260,880,.3,t,.4,1)
        lab(c,'EL CACHALOTE',540,250,72,YE,1)
    ilu(c);return a
def s8(t,l,D):
    a,c=canvas();deep(c,t);whale(c,540,800,.9)
    c.save();c.new_path();c.arc(500,830,170,0,2*pi);c.set_source_rgba(1,1,1,.85);c.fill_preserve();c.set_source_rgb(*YE);c.set_line_width(8);c.stroke();c.restore()
    for j,(x,y) in enumerate(((440,790),(540,770),(480,880),(580,870))):
        f=back((l-.8-j*.3)/.4)
        if f>0: beak(c,x,y,f*1.1)
    lab(c,'PICOS EN SU ESTÓMAGO',540,250,62,YE,1);ilu(c)
    return a
def s9(t,l,D):
    a,c=canvas();deep(c,t,'06223a','000308');tc=ct_(9,'Era una cría')
    c.save();c.new_path();c.move_to(-100,300);c.line_to(1180,300);c.line_to(800,1200);c.line_to(280,1200);c.close_path()
    g=C.LinearGradient(0,300,0,1200);g.add_color_stop_rgba(0,1,1,.9,.0);g.add_color_stop_rgba(1,1,1,.9,.18);c.set_source(g);c.fill();c.restore()
    squid(c,540,760+20*sin(l),.55,t,.08*sin(l*.8),1,RED,1)
    if l>tc-.2:
        f=ease((l-tc+.2)/.5);line(c,[(300,1180),(780,1180)],8,(*YE,f));lab(c,'≈ 30 cm',540,1110,48,YE,f)
    lab(c,'2025 · PRIMER VÍDEO',540,250,64,YE,1);tx(c,'a 600 m de profundidad',540,345,40,WH,1);ilu(c)
    return a
def s10(t,l,D):
    a,c=canvas();deep(c,t,'020a14','000000');tq=TL[10]['s'][1]
    al=ease(l/1.5);c.push_group();eye(c,540,780,lerp(240,300,cl(l/D)),t,.2*sin(l*.7),.6);c.pop_group_to_source();c.paint_with_alpha(al)
    if l>tq-.2: lab(c,'?',860,500,130,YE,back((l-tq+.2)/.4))
    lab(c,'¿QUÉ MÁS HAY AHÍ ABAJO?' if l>tq-.1 else 'EN LA OSCURIDAD',540,250,60,YE,1)
    return a
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10];CY=[1400]*11
frame=mkframe(J,SC,CY)
