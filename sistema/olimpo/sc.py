import sys;sys.path[:0]=['/home/claude']
from cm import *
J=json.load(open('/home/claude/om/tl.json'));TL=J['tl'];T=J['T'];ct_=ctf(J)
RD=hx('c4572e');RL=hx('e08a55');RK=hx('7a2e18')
def marsbg(c,t):
    vg(c,[(0,'3a1a2a'),(.45,'c86a3e'),(.62,'e8a36a')]);glow(c,880,600,260,(1,.9,.7),.35);ell(c,880,600,46,46,(1,.95,.85),0)
def volc(c,cx,base,w,h,t,grow=1,layers=0,smoke=0):
    """volcán escudo: perfil ancho y suave"""
    h=h*grow;pts=[]
    for i in range(81):
        u=i/80*2-1;y=base-h*(1-abs(u)**1.7)**1.6;pts.append((cx+u*w/2,y))
    # caldera
    c.new_path();c.move_to(cx-w/2-20,base+2)
    for p in pts: c.line_to(*p)
    c.line_to(cx+w/2+20,base+2);c.close_path();g=C.LinearGradient(0,base-h,0,base);g.add_color_stop_rgb(0,*RL);g.add_color_stop_rgb(1,*RD);c.set_source(g);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(7);c.stroke()
    if layers:
        for k in range(1,layers+1):
            hh=h*k/(layers+1);c.new_path();first=True
            for p in pts:
                y=base-(base-p[1])*k/(layers+1)
                if first:c.move_to(p[0],y);first=False
                else:c.line_to(p[0],y)
            c.set_source_rgba(*RK,.5);c.set_line_width(4);c.stroke()
    ell(c,cx,base-h+8,w*.05,10,RK,5)
    if smoke: glow(c,cx,base-h,90,(1,.5,.1),smoke)
def planet(c,X,Y,R,rot,mark=0):
    ell(c,X,Y,R,R,RD,0);c.save();c.new_path();c.arc(X,Y,R,0,2*pi);c.clip();random.seed(4)
    for i in range(26):
        lo=random.uniform(0,2*pi);la=random.uniform(-1.2,1.2);a=lo-rot;z=cos(la)*cos(a)
        if z>0: ell(c,X+R*cos(la)*sin(a),Y-R*sin(la),R*random.uniform(.08,.22)*z**.5,R*random.uniform(.05,.12),(*RK,.55),0)
    ell(c,X,Y-R*.93,R*.4,R*.1,(1,.95,.95,.85),0)
    a=-.6-rot+2*pi*round((rot+.6)/(2*pi));la=.3;z=cos(la)*cos(-.6-rot)
    vx,vy=X+R*cos(la)*sin(-.6-rot),Y-R*sin(la)
    if z>0: ell(c,vx,vy,R*.07*z**.5,R*.07,(*RL,1),4);ell(c,vx,vy,R*.02*z**.5,R*.02,RK,0)
    g=C.RadialGradient(X-R*.4,Y-R*.4,R*.2,X,Y,R*1.05);g.add_color_stop_rgba(0,1,1,1,.2);g.add_color_stop_rgba(.55,0,0,0,0);g.add_color_stop_rgba(1,0,0,0,.8);c.set_source(g);c.paint();c.restore()
    return (vx,vy,z)
def s0(t,l,D):
    a,c=canvas();marsbg(c,t);z=lerp(1.25,1.0,ease(l/2.5));c.save();c.translate(540,1250);c.scale(z,z);c.translate(-540,-1250)
    volc(c,540,1250,1500,640,t,1,0,.0);Rc(c,-200,1245,1500,900,(*RD,1));c.restore()
    for i in range(8): random.seed(i);ell(c,random.uniform(0,1080),1300+random.uniform(0,200),random.uniform(20,60),random.uniform(6,14),(*RK,.6),0)
    lab(c,'EL MÁS GRANDE',540,330,70,YE,ease(l/.25)*(1-ease((l-TL[0]['s'][1]+.1)/.3)))
    q=l-TL[0]['s'][1]
    if q>0:
        f=back(q/.3);c.save();c.translate(540,330);c.scale(f,f);globe(c,0,0,95,1.5+t*.3);c.restore()
        g=ease((q-.25)/.25)
        if g>0:
            for d in(1,-1): line(c,[(540-110*g,330-110*g*d),(540+110*g,330+110*g*d)],24,hx('ff3b3b'))
    return a
def s1(t,l,D):
    a,c=canvas();starbg(c,t,5,-5);R=lerp(380,430,ease(l/D));vx,vy,z=planet(c,540,780,R,-.6-.5+.5*ease(l/1.6))
    f=ease((l-ct_(1,'Se llama'))/.3)
    if f>0:
        c.new_path();c.arc(vx,vy,45+8*sin(t*6),0,2*pi);c.set_source_rgba(*YE,f);c.set_line_width(8);c.stroke();line(c,[(vx,vy-55),(vx,330)],5,(*YE,f));lab(c,'MONTE OLIMPO',540,300,66,YE,f)
    lab(c,'MARTE',540,1260,60,(1,1,1),ease((l-.2)/.3))
    return a
def everest(c,x,base,h,col=hx('8c95a3')):
    P(c,[(x-h*.6,base),(x-h*.15,base-h*.8),(x,base-h),(x+h*.25,base-h*.75),(x+h*.6,base)],(*col,1));line(c,[(x-h*.6,base),(x-h*.15,base-h*.8),(x,base-h),(x+h*.25,base-h*.75),(x+h*.6,base)],6,INK)
    P(c,[(x-h*.15,base-h*.8),(x,base-h),(x+h*.25,base-h*.75),(x+h*.1,base-h*.7),(x-.05*h,base-h*.78)],(1,1,1,1))
def s2(t,l,D):
    a,c=canvas();vg(c,[(0,'1a1020'),(1,'2a1418')]);base=1180;S=27 # px por km
    t25=ct_(2,'se eleva');te=TL[2]['s'][1];g=ease((l-.1)/1.8)
    volc(c,370,base,700,25*S,t,g);Rc(c,0,base,1080,700,(*hx('3a2020'),1))
    ev=ease((l-te+.2)/.5)
    if ev>0: everest(c,900,base,8.85*S*ev)
    f=ease((l-t25)/.4)
    if f>0:
        y=base-25*S*g;line(c,[(80,base),(80,y)],8,(*YE,f));line(c,[(60,y),(100,y)],8,(*YE,f));tx(c,'25 km',200,y-20,64,YE,f)
    if ev>0:
        lab(c,'EVEREST 8,8 km',870,base-8.85*S-60,44,(1,1,1),ev)
        h=ease((l-ct_(2,'Casi')-.2)/.4)
        if h>0: tx(c,'× 3',870,560,150,YE,h)
    tx(c,'(alturas a escala)',540,1255,38,(1,1,1),.6*ease(l/.5),sh=False)
    return a
def s3(t,l,D):
    a,c=canvas();vg(c,[(0,'2a1418'),(1,'1a0e12')]);X,Y=540,760;S=.95 # px por km
    k=back((l-.1)/.6);R=300*S*k;Y=700
    if R>1:
        for i in range(7,0,-1): ell(c,X,Y,R*i/7,R*i/7*.98,tuple(lerp(a,b,i/7) for a,b in zip(RL,RD)),0)
        c.new_path();c.arc(X,Y,R,0,2*pi);c.set_source_rgb(*INK);c.set_line_width(7);c.stroke();ell(c,X,Y,R*.15,R*.12,RK,5);ell(c,X+R*.04,Y-R*.03,R*.06,R*.05,hx('5a1e10'),0)
    f=ease((l-ct_(3,'unos'))/.4)
    if f>0: line(c,[(X-R,Y+R+60),(X-R+2*R*f,Y+R+60)],14,(*YE,1));[line(c,[(x,Y+R+35),(x,Y+R+85)],10,YE) for x in(X-R,X-R+2*R*f)];lab(c,'600 km',X,Y+R+125,56,YE,f)
    p=ease((l-TL[3]['s'][1]+.1)/.5)
    if p>0:
        L=560*S;y=Y+R+190;line(c,[(X-L/2,y),(X-L/2+L*p,y)],14,hx('7fd0ff'));[line(c,[(x,y-25),(x,y+25)],10,hx('7fd0ff')) for x in(X-L/2,X-L/2+L*p)]
        lab(c,'PORTUGAL: 560 km',X,y+75,50,hx('7fd0ff'),p)
    return a
def hiker(c,x,y,s,t,ang=0):
    c.save();c.translate(x,y);c.rotate(ang);c.scale(s,s);w=sin(t*6)*20
    limb(c,[(0,-90),(-w,-45),(-w*1.2,0)],16,hx('3b4a6b'));limb(c,[(0,-90),(w,-45),(w*1.2,0)],16,hx('3b4a6b'))
    rr(c,-22,-170,44,86,16,hx('e6ebf2'),7);rr(c,-46,-160,26,60,8,hx('ff8a3d'),6);ell(c,0,-200,30,30,hx('e6ebf2'),7);ell(c,6,-200,18,15,hx('203a66'),0)
    limb(c,[(0,-150),(-w*.8+10,-110)],12,hx('e6ebf2'));c.restore()
def s4(t,l,D):
    a,c=canvas();marsbg(c,t);ang=-math.atan(.05);c.save();c.translate(540,1150);c.rotate(ang)
    Rc(c,-900,0,1800,900,(*RD,1));line(c,[(-900,0),(900,0)],7,INK)
    for i in range(14): random.seed(i);ell(c,random.uniform(-900,900)-l*60%200,random.uniform(30,300),random.uniform(20,50),random.uniform(5,12),(*RK,.5),0)
    c.restore();hiker(c,540,1150+0,1.2,t,ang)
    f=ease((l-ct_(4,'son tan'))/.4)
    if f>0:
        c.set_dash([16,12]);line(c,[(140,1150+400*math.tan(-ang)),(940,1150-400*math.tan(-ang))],5,(1,1,1,.8*f));line(c,[(140,1170+20),(940,1170+20)],5,(1,1,1,0));c.set_dash([])
        lab(c,'PENDIENTE: ~5 %',540,330,58,YE,f)
    h=ease((l-ct_(4,'parecería'))/.4)
    if h>0: lab(c,'¡PARECE LLANO!',540,450,58,(1,1,1),h)
    return a
def scale_(c,x,y,v,label,col,al):
    if al<=0:return
    c.push_group();rr(c,x-150,y,300,90,20,(.85,.87,.9),7);ell(c,x,y+45,52,32,(1,1,1),5);an=-2.4+2.0*v;line(c,[(x,y+60),(x+40*cos(an),y+60+40*sin(an))],6,hx('e8323c'))
    hiker(c,x,y,1.0,0);tx(c,label,x,y+160,58,col);c.pop_group_to_source();c.paint_with_alpha(al)
def s5(t,l,D):
    a,c=canvas();vg(c,[(0,'1a1020'),(1,'20121a')]);q=l-TL[5]['s'][1]
    if q<0:
        k=back(l/.3);c.save();c.translate(540,760);c.scale(k,k);tx(c,'¿POR QUÉ?',0,40,150,YE);c.restore();return a
    f1=ease(q/.4);lab(c,'1. GRAVEDAD',540,300,66,YE,f1)
    tp=ct_(5,'Pesarías')
    planet(c,780,560,130,-1.0+l*.2);globe(c,300,560,130,1.4+l*.2)
    tx(c,'Tierra',300,760,52,(1,1,1),f1);tx(c,'Marte',780,760,52,(1,1,1),f1)
    f2=ease((l-tp)/.4)
    if f2>0:
        scale_(c,300,1060,1,'100 %',(1,1,1),f2);scale_(c,780,1060,.38*ease((l-tp-.2)/.8)+0.001,'38 %',YE,f2)
    return a
def s6(t,l,D):
    a,c=canvas();vg(c,[(0,'1a1020'),(1,'20121a')]);lab(c,'2. SUELO QUIETO',540,300,66,YE,ease(l/.3))
    X,Y=540,820;c.save();c.new_path();c.arc(X,Y,420,pi,2*pi);c.close_path();c.clip();ell(c,X,Y,420,420,RD,0);ell(c,X,Y,300,300,hx('d9792e'),0);ell(c,X,Y,150,150,hx('ffcc55'),0);c.restore()
    c.new_path();c.arc(X,Y,420,pi,2*pi);c.set_source_rgb(*INK);c.set_line_width(8);c.stroke();line(c,[(100,Y),(980,Y)],8,INK)
    volc(c,X,Y-415,300,80,t,1)
    g=ease((l-ct_(6,'casi no'))/.3)
    if g>0:
        c.save();c.translate(X,Y+150);c.scale(back(g),back(g));rr(c,-90,-30,180,140,20,YE,8);c.new_path();c.arc(0,-30,60,pi,2*pi);c.set_source_rgb(*INK);c.set_line_width(22);c.stroke();ell(c,0,40,16,16,INK,0);c.restore()
    return a
def s7(t,l,D):
    a,c=canvas();vg(c,[(0,'0b1a33'),(1,'0e2440')]);sea=900;ho=ct_(7,'Por eso')
    pl=-260*ease(l/(D-.4))
    lab(c,'EN LA TIERRA',540,300,66,(1,1,1),ease(l/.3))
    Rc(c,0,sea,1080,1000,(*hx('1f5f9e'),1))
    c.save();c.translate(pl,0);rr(c,-400,sea+60,2200,110,10,hx('6b5a4a'),7)
    for j,x in enumerate([1100-260*i for i in range(6)]): pass
    c.restore()
    for i in range(-5,7):
        born=i*1.1;age=l-born
        if age<0: continue
        x=540-120*age
        if x<-120: continue
        h=min(1,age/.8)*max(30,110-10*age)
        P(c,[(x-80,sea+60),(x-28,sea-h),(x+28,sea-h),(x+80,sea+60)],(*hx('4f8f3a'),1));line(c,[(x-80,sea+60),(x-28,sea-h),(x+28,sea-h),(x+80,sea+60)],5,INK)
    glow(c,540,1220,200,(1,.45,.1),.8+.1*sin(t*5));tx(c,'PUNTO CALIENTE',540,1285,44,(1,.8,.5),ease(l/.4))
    line(c,[(540,1180),(540,sea+170)],18,(1,.5,.1,.8))
    arrow(c,760,sea+115,600,sea+115,18,(1,1,1),ease((l-.4)/.3))
    h=ease((l-ho)/.3)
    if h>0: lab(c,'HAWÁI',330,sea-200,64,YE,h)
    return a
def s8(t,l,D):
    a,c=canvas();marsbg(c,t);n=int(cl((l-.3)/(D-1.0))*9);gr=cl((l-.3)/(D-1.0))
    lab(c,'EN MARTE',540,300,66,(1,1,1),ease(l/.3))
    volc(c,540,1250,1200*(.4+.6*gr),620*max(.05,gr),t,1,n,.4);Rc(c,-50,1245,1200,700,(*RD,1));line(c,[(-50,1248),(1200,1248)],7,INK)
    glow(c,540,1300,160,(1,.45,.1),.7);line(c,[(540,1300),(540,1250-620*max(.05,gr)+20)],12,(1,.5,.1,.6))
    f=ease((l-ct_(8,'mismo'))/.3)
    if f>0: lab(c,'MISMO SITIO',800,1150,46,YE,f*(1-ease((l-ct_(8,'apilando'))/.3)))
    return a
def s9(t,l,D):
    a,c=canvas();marsbg(c,t);z=lerp(1.0,1.15,ease(l/D));c.save();c.translate(540,1250);c.scale(z,z);c.translate(-540,-1250);volc(c,540,1250,1500,640,t,1,6);Rc(c,-200,1245,1500,900,(*RD,1));c.restore()
    glow(c,540,1250-640*z,140,(1,.9,.6),.5)
    f=ease((l-TL[9]['s'][1])/.4)
    if f>0: hiker(c,540,1250-640*z+20,.6*back(f),t*.3);lab(c,'25 km',540,330,90,YE,f)
    return a
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9];CY=[1440]*10
frame=mkframe(J,SC,CY)
