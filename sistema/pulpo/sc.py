import sys;sys.path[:0]=['/home/claude']
from cm import *
J=json.load(open('/home/claude/pu/tl.json'));TL=J['tl'];T=J['T'];ct_=ctf(J)
OC=hx('e0674f');BL=hx('3d8bff');CY_=hx('5fe0ff');RED=hx('ff4a3c')
def sea_bg(c,t,deep=False):
    vg(c,[(0,'0d4f7a' if not deep else '06253f'),(.6,'072f52' if not deep else '03142a'),(1,'041a33' if not deep else '020a18')])
    for i in range(7):
        x=(i*170+t*25)%1300-110;c.new_path();c.move_to(x,0);c.line_to(x+90,0);c.line_to(x+260,1500);c.line_to(x+150,1500);c.close_path();c.set_source_rgba(1,1,1,.035);c.fill()
    random.seed(3)
    for i in range(30):
        x=random.uniform(0,1080);y=(random.uniform(0,1900)-t*random.uniform(20,60))%1900;ell(c,x,y,3,3,(1,1,1,.25),0)
def sand(c,y):
    c.new_path();c.move_to(-20,y)
    for x in range(0,1121,40): c.line_to(x,y+18*sin(x/120))
    c.line_to(1100,1920);c.line_to(-20,1920);c.close_path();g=C.LinearGradient(0,y,0,1920);g.add_color_stop_rgb(0,*hx('d8c08a'));g.add_color_stop_rgb(1,*hx('8a7448'));c.set_source(g);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
    random.seed(8)
    for k in range(8): x=random.uniform(0,1080);ell(c,x,y+90+random.uniform(0,300),random.uniform(30,60),random.uniform(14,26),hx('8d8a86'),4)
def arm(c,X,Y,a0,L,w,t,ph,col,amp=1,suck=True):
    pts=[]
    for k in range(25):
        q=k/24;a=a0+amp*.9*q*sin(t*2.2+ph+q*3.2)+.6*q*q*sin(ph*3)
        if k==0: x,y=X,Y
        else: x+=L/24*cos(a);y+=L/24*sin(a)
        pts.append((x,y,a,w*(1-q*.85)))
    L1=[(x+ww*cos(a+pi/2),y+ww*sin(a+pi/2)) for x,y,a,ww in pts];L2=[(x-ww*cos(a+pi/2),y-ww*sin(a+pi/2)) for x,y,a,ww in pts]
    c.new_path();c.move_to(*L1[0]);[c.line_to(*p) for p in L1[1:]];[c.line_to(*p) for p in L2[::-1]];c.close_path()
    c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
    if suck:
        for x,y,a,ww in pts[2:22:2]: ell(c,x-ww*.45*cos(a+pi/2),y-ww*.45*sin(a+pi/2),ww*.32,ww*.32,hx('f7d2b8'),2)
    return pts
def octo(c,X,Y,s,t,col=OC,amp=1,dots=0):
    c.save();c.translate(X,Y);c.scale(s,s);P=[]
    for i in range(8):
        a0=pi*(.12+.76*i/7);P.append(arm(c,-90+180*i/7,60,a0+.0,330,34,t,i*1.7,tuple(v*.92 for v in col),amp))
    ell(c,0,-60,150,190,col,6)
    ell(c,-40,-150,40,55,tuple(min(1,v*1.15) for v in col),0)
    for k in(-1,1):
        ell(c,k*70,40,34,30,hx('f4e6c8'),5);rr(c,k*70-20,32,40,14,7,INK,0)
    if dots>0:
        random.seed(1)
        for p in P:
            for x,y,a,ww in p[3:24:3]: glow(c,x,y,26,(1,.95,.4),.8*dots);ell(c,x,y,7,7,(1,.95,.5,dots),0)
        for k in range(14): glow(c,random.uniform(-60,60),random.uniform(-40,60),18,(1,.95,.4),.6*dots)
    c.restore()
def heart(c,x,y,s,col,al=1,beat=0):
    k=s*(1+.12*max(0,sin(beat)));c.save();c.translate(x,y);c.scale(k,k);c.new_path()
    c.move_to(0,30);c.curve_to(-70,-20,-40,-75,0,-40);c.curve_to(40,-75,70,-20,0,30);c.close_path()
    c.set_source_rgba(*col,al);c.fill_preserve();c.set_source_rgba(*INK,al);c.set_line_width(5/s if s else 5);c.stroke();c.restore()
def drop(c,x,y,s,col,al=1):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(0,-80);c.curve_to(30,-30,60,0,60,30);c.arc(0,30,60,0,pi);c.curve_to(-60,0,-30,-30,0,-80);c.close_path()
    c.set_source_rgba(*col,al);c.fill_preserve();c.set_source_rgba(*INK,al);c.set_line_width(6/s);c.stroke();ell(c,-22,20,12,20,(1,1,1,.4*al),0);c.restore()
def s0(t,l,D):
    a,c=canvas();sea_bg(c,t);tb=TL[0]['s'][1]
    octo(c,540,560,1.15,t)
    for k in range(3):
        f=back((l-.1-k*.25)/.4)
        if f>0: heart(c,330+k*210,1100,1.3*f,RED,1,t*7+k)
    lab(c,'3 CORAZONES',540,230,82,YE,1)
    g=ease((l-tb)/.3)
    if g>0: drop(c,880,330,.9*g,BL)
    return a
def s1(t,l,D):
    a,c=canvas();sea_bg(c,t);sand(c,1150)
    x=lerp(380,700,ease(l/D));octo(c,x,700+20*sin(t*2),.95,t)
    lab(c,'PULPO',540,230,90,YE,back(l/.4))
    tx(c,'(ilustración)',880,1250,34,(1,1,1),.7,sh=False)
    return a
def flow(c,pts,t,col,al=1,n=8):
    L=len(pts)-1
    for k in range(n):
        q=((t*.35+k/n)%1)*L;i=int(q);f=q-i;x=lerp(pts[i][0],pts[i+1][0],f);y=lerp(pts[i][1],pts[i+1][1],f);ell(c,x,y,10,10,(*col,al),2)
def s2(t,l,D):
    a,c=canvas();sea_bg(c,t,True);tb=TL[2]['s'][1]
    ell(c,540,700,330,420,(1,1,1,.06),5)
    for k in(-1,1):
        gx=540+k*200
        for j in range(6): ell(c,gx+k*(j%2)*16,520+j*45,48,20,hx('f08a9a'),3)
        heart(c,540+k*120,820,1.3,RED,1,t*8+k)
        line(c,[(540+k*120,780),(gx,640)],10,(*BL,.7))
    tx(c,'branquias',540,420,46,(1,1,1),ease((l-ct_(2,'empujan'))/.3))
    f=ease((l-tb)/.4)
    heart(c,540,1040,1.5*(1 if f>0 else .9),RED if f>0 else (.55,.3,.3),1 if f>0 else .5,t*8)
    if f>0:
        for k in(-1,1): flow(c,[(540+k*200,600),(540+k*90,950),(540,1040),(540+k*360,1220)],t,CY_,f)
        lab(c,'3.º CORAZÓN',540,1220,52,YE,f)
    lab(c,'2 CORAZONES',540,250,66,YE,ease(l/.3)*(1-f));lab(c,'TODO EL CUERPO',540,250,66,YE,f)
    return a
def s3(t,l,D):
    a,c=canvas();sea_bg(c,t);tp=ct_(3,'Por eso')
    if l<tp:
        k=l/tp;y=lerp(950,500,ease(k));c.save();c.translate(540,y);c.rotate(0);octo(c,0,0,.8,t*2.5,amp=.4);c.restore()
        for j in range(5): ell(c,540+30*sin(j*2),y+380+j*60,14-j*2,14-j*2,(1,1,1,.4),0)
        f=ease((l-.3)/.3);heart(c,860,300,.9,(.55,.55,.6),f,0);lab(c,'PAUSA',860,420,52,YE,f)
        lab(c,'NADANDO',300,260,60,(1,1,1),ease(l/.3))
        return a
    sand(c,1050);k=l-tp;octo(c,lerp(250,760,k/(D-tp)),830,.75,t*1.2,amp=1.2)
    heart(c,860,300,.9,RED,1,t*8);lab(c,'ARRASTRARSE',400,260,60,YE,ease(k/.3))
    return a
def atom(c,x,y,r,col,s,al=1):
    for k in range(3):
        c.save();c.translate(x,y);c.rotate(k*pi/3);c.scale(1,.35);c.new_path();c.arc(0,0,r*1.6,0,2*pi);c.restore();c.set_source_rgba(1,1,1,.5*al);c.set_line_width(4);c.stroke()
    ell(c,x,y,r,r,(*col,al),6);tx(c,s,x,y+r*.35,r,(1,1,1),al,sh=False)
def s4(t,l,D):
    a,c=canvas();sea_bg(c,t,True)
    f=back(l/.4);drop(c,300,560,1.6*f,BL);tx(c,'PULPO',300,800,54,(1,1,1),ease(l/.3))
    g=ease((l-ct_(4,'con cobre'))/.4)
    if g>0: atom(c,300,1060,70,hx('c8763a'),'Cu',g);tx(c,'cobre',300,1220,46,(1,1,1),g)
    h=ease((l-ct_(4,'no con'))/.4)
    if h>0: drop(c,780,560,1.6*h,RED);tx(c,'NOSOTROS',780,800,54,(1,1,1),h);atom(c,780,1060,70,hx('8a8f99'),'Fe',h);tx(c,'hierro',780,1220,46,(1,1,1),h)
    return a
def s5(t,l,D):
    a,c=canvas();sea_bg(c,t,True);tb=ct_(5,'dos tercios')
    d=ease((l-tb)/.6);octo(c,540,560,1.0,t*.6,dots=d)
    tx(c,'500.000.000',540,260,96,YE,ease(l/.3))
    tx(c,'neuronas',540,350,50,(1,1,1),ease(l/.3))
    if d>0:
        rr(c,140,1130,800,46,23,(1,1,1,.15),0);rr(c,140,1130,800*2/3*d,46,23,YE,4);rr(c,140+800*2/3,1130,800/3*d,46,23,hx('f08a9a'),4) if d>.98 else None
        tx(c,'brazos 2/3',330,1240,44,YE,d);tx(c,'cabeza 1/3',820,1240,44,hx('f08a9a'),d)
    return a
def s6(t,l,D):
    a,c=canvas();sea_bg(c,t);sand(c,1180)
    W=['TOCAR','SABOREAR','POR SU CUENTA'];T0=[ct_(6,'tocar'),ct_(6,'saborear'),ct_(6,'y moverse')]
    for i in range(3):
        f=ease((l-T0[i])/.3);x=200+i*340
        arm(c,x,1180,-pi/2,500,52,t*(1+.6*i),i*2.1,hx('d85c45'),amp=1.3 if i==2 else .6)
        if f>0: lab(c,W[i],540,250+i*95,56,YE,f)
    return a
def s7(t,l,D):
    a,c=canvas();sea_bg(c,t);sand(c,1150);tt=TL[7]['s'][1]
    random.seed(4)
    for k in range(9): ell(c,random.uniform(0,1080),1160+random.uniform(0,60),random.uniform(60,140),random.uniform(30,60),hx('7a7a70'),5)
    cols=[OC,hx('c9b37a'),hx('7d6a5a'),hx('b0453a'),hx('d8c08a')];p=(max(0,l-1.2))*1.1;i=int(p)%5;f=ease((p%1)/.3)
    col=tuple(lerp(cols[(i-1)%5][j],cols[i][j],f) for j in range(3)) if l>1.2 else OC
    octo(c,540,700,.9,t*.7,col=col)
    if l>.4:
        random.seed(6)
        for k in range(40):
            x=random.uniform(360,720);y=random.uniform(440,820)
            if (x-540)**2/170**2+(y-640)**2/220**2<1: ell(c,x,y,6+4*sin(t*6+k),6+4*sin(t*6+k),(*hx('5a2a1a'),.5),0)
    g=ease((l-tt)/.4)
    if g>0:
        random.seed(11)
        for k in range(26):
            x=random.uniform(400,680);y=random.uniform(450,820)
            if (x-540)**2/150**2+(y-640)**2/200**2<1: ell(c,x,y,14*g,10*g,tuple(v*.85 for v in col),3)
    lab(c,'CAMUFLAJE' if g<.5 else 'TEXTURA',540,250,72,YE,1)
    return a
MZ=[(0,0,1,0),(1,0,1,1),(1,1,2,1),(2,1,2,0),(2,0,3,0),(3,0,3,2),(3,2,2,2),(2,2,2,3),(2,3,3,3)]
def s8(t,l,D):
    a,c=canvas();sea_bg(c,t,True);te=ct_(8,'y se ha')
    if l<te:
        x0,y0,s=210,420,220;rr(c,x0-40,y0-40,4*s-120,4*s-120+40,30,(1,1,1,.06),5)
        for x in range(4):
            line(c,[(x0+x*s*.73,y0),(x0+x*s*.73,y0+3*s*.73)],8,(1,1,1,.5)) if x in(0,3) else None
        for y in range(4): line(c,[(x0,y0+y*s*.73),(x0+3*s*.73,y0+y*s*.73)],8,(1,1,1,.5)) if y in(0,3) else None
        for (ax,ay,bx,by) in [(1,0,1,2),(2,1,2,3),(0,2,1,2)]: line(c,[(x0+ax*s*.73,y0+ay*s*.73),(x0+bx*s*.73,y0+by*s*.73)],8,(1,1,1,.5))
        path=[(.5,.5),(.5,2.5),(1.5,2.5),(1.5,.5),(2.5,.5),(2.5,2.5)];L=len(path)-1;q=ease((l-.6)/(te-.9))*L;i=min(int(q),L-1);f=q-i
        pts=[(x0+px*s*.73,y0+py*s*.73) for px,py in path];x=lerp(pts[i][0],pts[i+1][0],f);y=lerp(pts[i][1],pts[i+1][1],f)
        line(c,pts[:i+1]+[(x,y)],10,(*YE,.6));octo(c,x,y-30,.22,t*2)
        lab(c,'LISTO',540,260,80,YE,back(l/.4))
        return a
    k=l-te;rr(c,350,600,380,520,40,(.8,.95,1,.18),6)
    lid=ease((k-.3)/.6);c.save();c.translate(540-lid*120,580-lid*200);c.rotate(-lid*.6);rr(c,-210,-30,420,60,20,hx('b8bcc4'),6);c.restore()
    oy=lerp(900,560,ease((k-.6)/1.2));octo(c,540,oy,.6,t*2)
    lab(c,'ESCAPA',540,260,80,YE,ease(k/.3))
    return a
def s9(t,l,D):
    a,c=canvas();sea_bg(c,t);octo(c,540,620,1.05,t)
    for k in range(3): heart(c,330+k*210,1120,1.1,RED,ease((l-.1-k*.15)/.3),t*7+k)
    drop(c,880,320,.8,BL,ease(l/.3))
    q=ease((l-TL[9]['s'][1])/.3)
    if q>0: lab(c,'¿CUÁL ELIGES?',400,260,68,YE,q)
    return a
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9];CY=[1420]*10
frame=mkframe(J,SC,CY)
