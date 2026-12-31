import sys;sys.path[:0]=['/home/claude']
from cm import *
J=json.load(open('/home/claude/eve/tl.json'));TL=J['tl'];T=J['T'];ct_=ctf(J)
WH=(1,1,1);ROCK=hx('6f6a78');ROCK2=hx('4c4858');SNOW=hx('f4f7ff');LIME=hx('b9b2a2');SEA=hx('1d6fa8');SEA2=hx('0b3a66');SAND=hx('d9c08a');OR=hx('ff9a4a')
def ilu(c): tx(c,'(ilustración)',890,1235,32,WH,.7,sh=True)
def sky(c,t,night=0):
    if night: starbg(c,t,4)
    else: vg(c,[(0,'2a5fa8'),(.6,'8fc0e8'),(1,'d8ecf6')],0,1250);c.new_path();c.rectangle(0,1250,1080,670);c.set_source_rgb(*hx('3e4a3c'));c.fill();line(c,[(0,1250),(1080,1250)],6,INK)
PK=[(-1,0),(-.78,-.35),(-.62,-.28),(-.4,-.62),(-.28,-.55),(0,-1),(.18,-.78),(.3,-.84),(.52,-.5),(.7,-.56),(1,0)]
def mount(c,x,y,w,h,al=1,snow=.32):
    c.push_group();pts=[(x+a*w,y+b*h) for a,b in PK];poly(c,pts,ROCK,7)
    c.save();c.new_path();c.move_to(*pts[0]);[c.line_to(*p) for p in pts[1:]];c.close_path();c.clip()
    P(c,[(x,y-h),(x+.18*w,y-.78*h),(x+.3*w,y),(x-.05*w,y)],(*ROCK2,1))
    sy=y-h*(1-snow)
    for a,b in PK:
        pass
    c.new_path();c.move_to(x-w,sy)
    for j in range(13): c.line_to(x-w+j*2*w/12,sy+(25 if j%2 else -5)*h/600)
    c.line_to(x+w,y-h*1.1);c.line_to(x-w,y-h*1.1);c.close_path();c.set_source_rgb(*SNOW);c.fill()
    c.restore();c.new_path();c.move_to(*pts[0]);[c.line_to(*p) for p in pts[1:]];c.close_path();c.set_source_rgb(*INK);c.set_line_width(7);c.set_line_join(1);c.stroke()
    c.pop_group_to_source();c.paint_with_alpha(al)
def trilo(c,x,y,s,rot=0,col=hx('8a6f4f')):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    ell(c,0,-62,62,34,col,6);ell(c,0,10,48,62,col,6);P(c,[(-40,60),(40,60),(0,105)],(*col,1));line(c,[(-40,60),(0,105),(40,60)],6,INK)
    for j in range(6): line(c,[(-46,-30+j*15),(46,-30+j*15)],4,INK)
    line(c,[(-16,-80),(-16,90)],4,INK);line(c,[(16,-80),(16,90)],4,INK);ell(c,-30,-66,8,6,INK,0);ell(c,30,-66,8,6,INK,0);c.restore()
def crin(c,x,y,s,t=0,col=hx('c97a8a')):
    c.save();c.translate(x,y);c.scale(s,s)
    for j in range(12): ell(c,4*sin(j*.6+t),-j*14,12,7,col,4)
    for k in range(-3,4):
        a=-pi/2+k*.32+.05*sin(t*2+k);pts=[(4*sin(t),-170)];
        for m in range(1,7): pts.append((pts[0][0]+cos(a)*m*24,-170+sin(a)*m*24+m*m*1.5))
        line(c,pts,12,INK);line(c,pts,6,col)
    ell(c,4*sin(t),-170,26,20,col,5);c.restore()
def brach(c,x,y,s,col=hx('e8d6b0')):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(0,40);c.curve_to(-90,10,-80,-70,0,-70);c.curve_to(80,-70,90,10,0,40);c.close_path();fs(c,col,6)
    for k in range(-4,5): line(c,[(0,34),(k*17,-62+abs(k)*4)],3,(*INK,.7))
    c.restore()
def layers(c,x,y,w,h,n,cols,off=None):
    for j in range(n):
        yy=y+j*h/n;c.new_path();c.rectangle(x,yy,w,h/n+1);c.set_source_rgb(*cols[j%len(cols)]);c.fill()
def seafloor(c,t,y0=380,y1=1220):
    vg(c,[(0,'2a86c4'),(1,'0a2f55')],y0,y1)
    for j in range(9):
        u=(t*.25+j/9)%1;bx=120+j*105;by=y1-u*(y1-y0);ell(c,bx+12*sin(t*2+j),by,6,6,(1,1,1,.35*(1-u)),0)
    for j in range(6): line(c,[(0,y0+40+j*16+10*sin(t+j)),(1080,y0+40+j*16+10*sin(t+j+2))],3,(1,1,1,.06))
def s0(t,l,D):
    a,c=canvas();sky(c,t)
    z=lerp(1,1.6,ease(l/3));c.save();c.translate(540,600);c.scale(z,z);c.translate(-540,-600)
    mount(c,540,1250,560,720);c.restore()
    tyy=1250-720*z+(600-1250)*0+0;px,py=540,600+(530-600)*z
    f=back((l-.4)/.5);glow(c,px,py-40,180*f,(1,.9,.5),.7)
    c.save();c.translate(px,py-40);c.scale(f*1.2,f*1.2);c.rotate(.25);trilo(c,0,0,.9);c.restore()
    lab(c,'FÓSILES MARINOS',540,250,70,YE,1);tx(c,'en la cima del Everest',540,345,44,WH,1,sh=True);ilu(c)
    return a
def s1(t,l,D):
    a,c=canvas();sky(c,t);th=ct_(1,'8.849')
    for k,(x,s) in enumerate(((180,.45),(900,.5))): mount(c,x,1250,300*s/.5,420*s/.5,.85)
    mount(c,540,1250,470,820)
    k=ease((l-th+.3)/1.4) if l>th-.3 else 0;yy=1250-820*k
    line(c,[(130,1250),(130,430)],8,(*INK,.6))
    for j in range(10): line(c,[(115,1250-j*82),(145,1250-j*82)],5,(*INK,.6))
    line(c,[(130,yy),(540,yy)],5,(*YE,k>0 and 1 or 0));ell(c,130,yy,14,14,YE,5)
    lab(c,f'{int(round(8849*k)):,}'.replace(',','.')+' m' if k>0 else 'LA MÁS ALTA',540,250,80,YE,1)
    return a
def s2(t,l,D):
    a,c=canvas();tf=ct_(2,'fondo de un mar')
    if l<tf-.2:
        sky(c,t);mount(c,540,1700,900,1250,1,.2)
        c.save();c.translate(540,560);f=ease(l/.8);rr(c,-210,-120,420,240,20,LIME,7)
        for j in range(5): line(c,[(-190,-80+j*42),(190,-80+j*42+6*sin(j))],4,(*INK,.4))
        c.restore();lab(c,'CALIZA',540,770,56,WH,f);lab(c,'LA ROCA DE LA CIMA',540,250,66,YE,1)
    else:
        seafloor(c,t);u=l-tf+.2
        c.new_path();c.rectangle(0,1220,1080,700);c.set_source_rgb(*hx('a99c80'));c.fill()
        n=min(9,int(u*2.2)+1);layers(c,0,1220-n*40,1080,n*40,n,[SAND,LIME,hx('cbbf9e')])
        for j in range(18):
            v=(u*.5+j/18)%1;ell(c,(j*61)%1080,lerp(420,1220-n*40,v),5,5,(*SAND,.8),0)
        brach(c,300,1220-n*40-10,.6);trilo(c,760,1220-n*40-20,.45,.3)
        lab(c,'HACE 470 MILLONES DE AÑOS',540,250,58,YE,1);ilu(c)
    return a
def s3(t,l,D):
    a,c=canvas();vg(c,[(0,'3a3640'),(1,'1d1b22')]);rr(c,60,420,960,800,40,LIME,8)
    for j in range(9): line(c,[(80,470+j*85),(1000,470+j*85+10*sin(j*1.7))],4,(*INK,.25))
    tt=ct_(3,'trilobites');tl_=ct_(3,'lirios de mar');tc=ct_(3,'conchas')
    if l>tt-.2: f=back((l-tt+.2)/.4);c.save();c.translate(300,640);c.scale(f,f);trilo(c,0,0,1.1,-.3);c.restore();tx(c,'trilobites',300,890,40,INK,cl(f),sh=False)
    if l>tl_-.2: f=back((l-tl_+.2)/.4);c.save();c.translate(760,880);c.scale(f,f);crin(c,0,0,1.6,l);c.restore();tx(c,'lirio de mar',760,940,40,INK,cl(f),sh=False)
    if l>tc-.2:
        f=back((l-tc+.2)/.4)
        for x,y,s in((240,1060,.7),(420,1110,.5),(560,1050,.6)): c.save();c.translate(x,y);c.scale(f,f);brach(c,0,0,s);c.restore()
    lab(c,'FÓSILES EN LA CIMA',540,250,66,YE,1);ilu(c)
    return a
def s4(t,l,D):
    a,c=canvas();vg(c,[(0,'8fc0e8'),(.45,'d8ecf6'),(.46,'2a86c4'),(1,'0a2f55')])
    mount(c,540,880,300,330,1)
    trilo(c,540,1120,.6,.2+.1*sin(l*3))
    for j in range(3):
        u=(l*.7+j/3)%1;arrow(c,700,1100-u*150,700,980-u*150,14,YE,1-u)
    f=back((l-.6)/.4);lab(c,'?',840,700,150,YE,f)
    trilo(c,540,1120,0,0) if 0 else None
    lab(c,'¿CÓMO SUBIÓ?',540,250,72,YE,1)
    return a
def land(c,pts,col,w=7): poly(c,pts,col,w,True)
ASIA=[(-40,380),(1120,380),(1120,760),(950,820),(820,760),(700,830),(560,790),(420,850),(300,800),(160,830),(-40,780)]
INDIA=[(-150,-130),(150,-140),(170,-20),(70,150),(0,260),(-60,140),(-170,-10)]
def s5(t,l,D):
    a,c=canvas();vg(c,[(0,'1d6fa8'),(1,'0b3a66')])
    for j in range(8): line(c,[(0,450+j*110+8*sin(l+j)),(1080,450+j*110+8*sin(l+j+1))],3,(1,1,1,.08))
    land(c,ASIA,hx('5fae6e'));tx(c,'ASIA',540,560,60,WH,1)
    k=ease((l-.3)/(D-.5));y=lerp(1040,900,k)
    c.save();c.translate(560,y);land(c,INDIA,hx('d8a85a'));c.restore();tx(c,'INDIA',560,y+40,52,WH,1)
    c.set_dash([16,12]);line(c,[(900,1220),(900,y-120)],6,(*YE,1));c.set_dash([])
    arrow(c,900,y+40,900,y-130,12,YE,1);lab(c,'+6.000 km',900,y-180,44,YE,1)
    lab(c,'ISLA GIGANTE',540,250,72,YE,1);ilu(c)
    return a
def s6(t,l,D):
    a,c=canvas();sky(c,t);tch=ct_(6,'chocó con Asia');ta=ct_(6,'como una alfombra')
    k=ease((l-tch+.4)/(D-tch)) if l>tch-.4 else 0
    gap=lerp(260,0,ease((l)/max(.1,tch)));amp=lerp(0,170,k)
    cols=[SAND,LIME,hx('cbbf9e'),hx('a99c80')]
    for j in range(4):
        y0=900+j*60
        top=[(x,y0-amp*max(0,sin((x-200)/680*pi))**1.5*(1-j*.12)+(0 if 200<x<880 else 0)) for x in range(200,881,20)]
        bot=[(x,y0+60-amp*max(0,sin((x-200)/680*pi))**1.5*(1-(j+1)*.12)) for x in range(880,199,-20)]
        poly(c,top+bot,cols[j],3)
    rr(c,-60-gap,780,270,560,20,hx('d8a85a'),7);tx(c,'INDIA',80-gap,1080,46,INK,1,sh=False)
    rr(c,870+gap,780,270,560,20,hx('5fae6e'),7);tx(c,'ASIA',1000+gap,1080,46,INK,1,sh=False)
    if gap<5: arrow(c,60,700,180,700,14,YE,1);arrow(c,1020,700,900,700,14,YE,1)
    lab(c,'COMO UNA ALFOMBRA' if l>ta-.1 else ('¡CHOQUE!' if l>tch-.1 else 'HACE 40-50 M. AÑOS'),540,250,66,YE,1);ilu(c)
    return a
def s7(t,l,D):
    a,c=canvas();sky(c,t);k=ease(l/2.2)
    for x,w,h in((150,240,360),(360,260,480),(800,260,500),(980,220,380)): mount(c,x,1250,w,h*k,1)
    mount(c,560,1250,330,700*k,1);tx(c,'Everest',560,1250-700*k-30,40,INK,cl(k*2-1),sh=False)
    for j in range(3):
        u=(l*.8+j/3)%1;arrow(c,30+u*40,1180,110+u*40,1180,12,YE,1-u);arrow(c,1050-u*40,1180,970-u*40,1180,12,YE,1-u)
    lab(c,'EL HIMALAYA',540,250,74,YE,1);ilu(c)
    return a
def s8(t,l,D):
    a,c=canvas();sky(c,t);mount(c,540,1700,620,1180,1,.38)
    c.save();c.translate(780,700);rr(c,-30,-200,60,400,10,(1,1,1,.9),6)
    for j in range(11): line(c,[(-30,-180+j*36),(0 if j%5 else 10,-180+j*36)],4,INK)
    f=cl((l%1.6)/1.2);rr(c,-26,180-f*130,52,f*130,6,(*YE,.9),0);c.restore()
    arrow(c,540,600,540,460,16,YE,.6+.4*sin(l*4)**2)
    lab(c,'+2 mm AL AÑO',540,250,74,YE,1);ilu(c)
    return a
def s9(t,l,D):
    a,c=canvas();sky(c,t);tr=ct_(9,'empujón extra')
    k=ease((l-tr+.2)/1.2) if l>tr-.2 else 0
    mount(c,500,1250,420,620+80*k,1)
    pts=[(1080,1210),(960,1150),(1010,1080),(900,1020),(980,960),(870,900)]
    line(c,pts,30,INK);line(c,pts,20,hx('4aa8e8'))
    for j in range(6):
        u=(l*.6+j/6)%1;i=min(4,int(u*5));q=lp(pts[i],pts[i+1],u*5-i);ell(c,q[0],q[1],6,6,(1,1,1,.8),0)
    tx(c,'río Arun',880,850,44,WH,1)
    if k>0:
        for j in range(2): arrow(c,500+j*0,1180,500,1180-120*k,14,YE,k)
        lab(c,'+15 a 50 m',540,420,64,YE,k)
    lab(c,'EL RÍO ARUN',540,250,72,YE,1);ilu(c)
    return a
def s10(t,l,D):
    a,c=canvas();tq=TL[10]['s'][1];sky(c,t)
    c.save();c.new_path();c.rectangle(0,0,1080,1300);c.clip()
    mount(c,540,1300,600,820,1)
    c.restore()
    c.save();c.new_path();c.rectangle(0,1050,1080,870);c.clip();vg(c,[(0,'2a86c4'),(1,'0a2f55')],1050,1920)
    for j in range(5): line(c,[(0,1080+j*40+8*sin(l*2+j)),(1080,1080+j*40+8*sin(l*2+j+2))],4,(1,1,1,.25))
    c.restore()
    f=back((l-.3)/.5);glow(c,540,470,150,(1,.9,.5),.6*f);c.save();c.translate(540,470);c.scale(f,f);brach(c,0,0,.9);c.restore()
    if l>tq-.2: lab(c,'?',860,560,130,YE,back((l-tq+.2)/.4))
    lab(c,'¿TE LO IMAGINAS?' if l>tq-.1 else 'TECHO = FONDO DEL MAR',540,250,62,YE,1);ilu(c)
    return a
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10];CY=[1400]*11
frame=mkframe(J,SC,CY)
