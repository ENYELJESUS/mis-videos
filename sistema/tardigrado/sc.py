import sys;sys.path[:0]=['/home/claude']
from cm import *
J=json.load(open('/home/claude/tg/tl.json'));TL=J['tl'];T=J['T'];ct_=ctf(J)
SK=hx('e8c39a');SKD=hx('b98a5e');BR=hx('8a5a34')
def tardi(c,x,y,s,t,k=0,walk=1,face=0,rot=0,al=1,wave=0):
    """oso de agua de lado, cabeza a la derecha. k=0 normal, k=1 bolita"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.push_group()
    col=tuple(lerp(a,b,k) for a,b in zip(SK,hx('a7774a')));lite=tuple(min(1,v*1.12) for v in col)
    sq=1-.62*k;L=1-k
    xs=[-210,-90,30,150]
    # patas de detras
    for j,px in enumerate(xs):
        ph=t*7*walk+j*1.6+pi;dx=22*sin(ph)*walk;ln=118*L
        if ln>4: limb(c,[(px*sq+22,50),(px*sq+22+dx,50+ln)],46,[v*.82 for v in col])
    for j,px in enumerate(xs):
        ph=t*7*walk+j*1.6;dx=22*sin(ph)*walk;ln=128*L;ww=wave if j==3 else 0;X0=px*sq;Y0=60*sq+20*k
        if ln>4:
            if ww: e=(X0+90,Y0-60-30*sin(t*10));limb(c,[(X0,Y0),e],52,col);end=e
            else: end=(X0+dx,Y0+ln);limb(c,[(X0,Y0),end],52,col)
            for q in(-1,0,1): line(c,[(end[0]+q*13,end[1]+18),(end[0]+q*16+8,end[1]+40)],6,INK)
    # cuerpo
    for j,px in enumerate(xs): ell(c,px*sq,-8*sin(j*1.1)*L,135*(1-.1*k)+15*k,(118+5*sin(t*3+j))*(1+.15*k),col)
    for j,px in enumerate(xs[1:]):
        c.new_path();c.arc(px*sq-60*sq,-10,110,pi*.62,pi*1.38) if 0 else None
    for j,px in enumerate(xs[1:]): line(c,[(px*sq-58*sq,-95*(1+.1*k)),(px*sq-64*sq,95*(1+.1*k))],5,(*[v*.7 for v in col],.8))
    # cabeza
    hx_=lerp(255,95,k);hy=lerp(-10,10,k)
    ell(c,hx_,hy,lerp(100,70,k),lerp(92,70,k),col)
    if k<.6:
        a=1-k/.6;c.push_group();rr(c,hx_+78,hy+8,34,30,12,lite,6);ell(c,hx_+112,hy+23,8,8,INK,0)
        for ex in(-10,):
            if face==1: line(c,[(hx_+ex+6,hy-38),(hx_+ex+30,hy-34)],7,INK)
            else: ell(c,hx_+ex+18,hy-34,12,13,(1,1,1),5);ell(c,hx_+ex+21,hy-33,6,6,INK,0)
        c.pop_group_to_source();c.paint_with_alpha(a)
    if k>.4:
        for j in range(6): c.new_path();c.arc(-60*sq+j*52*sq-60,-20,150,pi*1.2,pi*1.45);c.set_source_rgba(*[v*.6 for v in col],(k-.4)*1.5);c.set_line_width(5);c.stroke()
    ell(c,-40,-70*(1+.1*k),120,26,(1,1,1,.18),0)
    c.pop_group_to_source();c.paint_with_alpha(al);c.restore()
def moss(c,y,t,seed=1,col='4f8f3a',n=60,h=120,al=1,brown=0):
    random.seed(seed);cc=hx(col);cc=tuple(lerp(a,b,brown) for a,b in zip(cc,hx('8a6a3a')))
    for i in range(n):
        x=random.uniform(-40,1120);hh=random.uniform(.5,1)*h;sw=6*sin(t*2+i)
        for j in range(5):
            an=-pi/2+random.uniform(-.6,.6);line(c,[(x,y),(x+cos(an)*hh*.5+sw,y+sin(an)*hh*.5),(x+cos(an)*hh+sw*1.5,y+sin(an)*hh)],10,(*[v*random.uniform(.75,1.15) for v in cc],al))
    Rc(c,-50,y,1200,800,(*[v*.45 for v in cc],al))
def micro(c,X,Y,R,fn,t):
    c.save();c.new_path();c.arc(X,Y,R,0,2*pi);c.clip();vg(c,[(0,'cfe6d0'),(1,'9cc7a7')],Y-R,Y+R)
    random.seed(5)
    for i in range(40): ell(c,X+random.uniform(-R,R)+10*sin(t+i),Y+random.uniform(-R,R),random.uniform(5,22),random.uniform(5,22),(1,1,1,.25),0)
    fn(c);c.restore();c.new_path();c.arc(X,Y,R+14,0,2*pi);c.set_source_rgb(*hx('1d222b'));c.set_line_width(30);c.stroke();c.new_path();c.arc(X,Y,R+30,0,2*pi);c.set_source_rgb(*hx('3a4250'));c.set_line_width(8);c.stroke()
def helmet(c,x,y,s,al):
    c.save();c.translate(x,y);c.scale(s,s);c.push_group();ell(c,0,0,120,115,(.9,.93,1),9);ell(c,10,8,82,70,hx('203a66'),7);ell(c,-20,-15,24,14,(1,1,1,.6),0,-.5);rr(c,-100,90,200,40,14,(.75,.8,.9),8);c.pop_group_to_source();c.paint_with_alpha(al);c.restore()
def s0(t,l,D):
    a,c=canvas();starbg(c,t,3,4);k=ease(l/1.2);globe(c,540,1900+200*(1-k),1050,1.2+l*.05,.3);glow(c,540,1000,700,(.3,.6,1),.25)
    z=lerp(1.3,1.0,ease(l/.8));tardi(c,560,700+14*sin(t*2),.95*z,t,0,.5,0,-.15+.06*sin(t*1.3))
    st=TL[0]['s'][1]-.1;q=l-st
    if q>0:
        helmet(c,820,330,.8,ease(q/.25));f=ease((q-.15)/.25)
        if f>0:
            for d in(1,-1): line(c,[(820-110*f,330-110*f*d),(820+110*f,330+110*f*d)],26,hx('ff3b3b'))
    lab(c,'ESPACIO',300,330,70,YE,ease(l/.25)*(1-ease((l-st)/.3)))
    return a
def s1(t,l,D):
    a,c=canvas();vg(c,[(0,'0c1a14'),(1,'12271c')]);X,Y,R=540,760,430;q=l-ct_(1,'Y mide')
    def f(c):
        tardi(c,lerp(380,560,ease(l/D)),720,.85,t,0,1)
    micro(c,X,Y,R,f,t);lab(c,'OSO DE AGUA',540,300,60,YE,ease((l-ct_(1,'o también'))/.3))
    if q>0:
        g=ease(q/.4);line(c,[(250,1250),(250+580*g,1250)],14,(1,1,1));[line(c,[(x,1225),(x,1275)],8,(1,1,1)) for x in(250,250+580*g)];tx(c,'menos de 1 mm',540,1235-8,0,(1,1,1)) if 0 else None
        lab(c,'< 1 mm',540,1215,64,(1,1,1),g)
    return a
def s2(t,l,D):
    a,c=canvas();t2=ct_(2,'Y vive');q=l-t2
    if q<0:
        vg(c,[(0,'10241a'),(1,'0a1611')]);glow(c,540,780,600,(.5,.9,.6),.25);tardi(c,520,700,1.25,t,0,1)
        for j in range(8):
            f=ease((l-.5-j*.12)/.2)
            if f>0:
                xs=[-210,-90,30,150];px=xs[j%4];front=j<4;X=520+1.25*(px+(0 if front else 22));lab(c,str(j+1),X,700+1.25*(70+130)+(0 if front else 80),46,YE,f)
        return a
    pn=[('MUSGO','2f5d2a'),('RÍOS','1f6fa8'),('FONDO DEL MAR','0b1f45')];k=[ct_(2,'musgo'),ct_(2,'ríos'),ct_(2,'fondo')]
    vg(c,[(0,'0b1220'),(1,'101a2c')])
    for i,(n,col) in enumerate(pn):
        f=ease((l-t2-i*.25)/.3);hl=ease((l-k[i]+.15)/.3)
        if f<=0: continue
        y0=230+i*345;c.save();c.translate(80*(1-f),0);rr(c,60,y0,960,310,40,(*hx(col),f),8);c.new_path() if 0 else None;c.save();c.new_path();c.rectangle(64,y0+4,952,302);c.clip()
        if i==0: moss(c,y0+290,t,2,'5aa046',40,140)
        if i==1:
            for w in range(4): c.new_path();[c.line_to(x,y0+120+w*45+12*sin(x*.02+t*3+w)) for x in range(60,1030,20)];c.set_source_rgba(.7,.9,1,.6);c.set_line_width(8);c.stroke()
        if i==2:
            for w in range(25): random.seed(w);ell(c,random.uniform(80,1000),y0+(random.uniform(0,300)-t*40)%300,4,4,(1,1,1,.4),0)
            Rc(c,60,y0+255,960,60,(*hx('2a2f45'),1))
        tardi(c,830,y0+150,.42,t,0,1);c.restore();tx(c,n,330,y0+175,60,YE if hl>.5 else (1,1,1),f);c.restore()
        if hl>0 and hl<1: rr(c,60,y0,960,310,40,(1,1,1,.35*(1-hl)),0)
    return a
def s3(t,l,D):
    a,c=canvas();t1=ct_(3,'Cuando');tw=ct_(3,'expulsa');tp=ct_(3,'encoge');tb=ct_(3,'y se convierte')
    dry=ease((l-t1)/1.2);vg(c,[(0,'163020'),(1,'0e1d14')]);
    c.set_source_rgba(.45,.3,.1,.55*dry);c.paint();glow(c,900,250,400,(1,.8,.3),.5*dry);ell(c,900,250,80,80,(1,.85,.35,dry),0)
    k=ease((l-tp)/(tb-tp+.6));moss(c,1180,t,3,'5aa046',50,150,1,dry)
    tardi(c,540-80*k,800,1.15,t,k,1-k)
    if l>tw-.1:
        for j in range(14):
            p=((l-tw)*.8+j/14)%1 if l<tb+.6 else -1
            if p<0:continue
            an=j*2.3;r=150+380*p;ell(c,540+r*cos(an),800+r*sin(an)*.8,16*(1-p)+4,22*(1-p)+5,(.4,.75,1,.9*(1-p)),0)
    if l<t1: lab(c,'EL TRUCO',540,330,64,YE,ease(l/.3))
    lab(c,'BOLITA',540,1110,56,YE,ease((l-tb-.3)/.3))
    return a
def thermo(c,x,y,v,col,txt,al):
    if al<=0:return
    c.push_group();rr(c,x-34,y-330,68,380,34,(.95,.95,1),8);ell(c,x,y+60,64,64,col,8);h=330*v;rr(c,x-18,y+30-h,36,h+20,18,col,0);tx(c,txt,x,y+190,74,col,1);c.pop_group_to_source();c.paint_with_alpha(al)
def s4(t,l,D):
    a,c=canvas();vg(c,[(0,'141018'),(1,'0c0a10')]);t2=TL[4]['s'][1];tc=ct_(4,'y un calor')
    if l<t2-.1:
        tardi(c,540,620,1.05,t,1,0);g=1-ease((l-.6)/1.0);x0=290;rr(c,x0,960,500,120,24,(.15,.16,.2),8);rr(c,x0+20,980,max(8,460*g),80,14,tuple(lerp(a,b,g) for a,b in zip(hx('ff4a3a'),hx('49d46a'))),0)
        rr(c,x0+500,995,26,50,8,(.15,.16,.2),6);lab(c,'ENERGÍA',540,890,46,(1,1,1),ease(l/.3))
        return a
    q=l-t2;f1=ease(q/.4);f2=ease((l-tc)/.4)
    glow(c,280,800,380,(.3,.6,1),.35*f1);glow(c,800,800,380,(1,.4,.2),.35*f2)
    thermo(c,280,820,.08+.04*sin(t*4),hx('5fb6ff'),'-200 °C',f1);thermo(c,800,820,.95,hx('ff5a3a'),'150 °C',f2)
    tardi(c,540,1110,.38,t,1,0)
    for j in range(10):
        if f1>0: random.seed(j);ell(c,280+random.uniform(-200,200),(300+((t*60+j*90)%700)),6,6,(.85,.95,1,.7*f1),0)
    return a
def capsule(c,x,y,s,rot,t):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);P(c,[(-60,-70),(60,-70),(95,70),(-95,70)],(.85,.87,.9,1));line(c,[(-60,-70),(60,-70),(95,70),(-95,70),(-60,-70)],8,INK);ell(c,0,85,96,26,hx('6b6f78'),8)
    for i in range(3): rr(c,-46+i*34,-30,22,22,6,hx('203a66'),5)
    line(c,[(-95,10),(-210,0)],8,(.7,.7,.75));rr(c,-330,-30,120,60,6,hx('3a6db5'),6);line(c,[(95,10),(210,0)],8,(.7,.7,.75));rr(c,210,-30,120,60,6,hx('3a6db5'),6);c.restore()
def s5(t,l,D):
    a,c=canvas();starbg(c,t,7,-6);ts=TL[5]['s'][1];q=l-ts
    R=560;globe(c,540,1720,R,2.0+l*.04,.5);glow(c,540,1720,R+90,(.3,.6,1),.35)
    ox,oy=540+lerp(-60,60,l/D),lerp(700,560,ease(l/1.5))+10*sin(t*1.5);capsule(c,ox,oy,.9,.05*sin(t),t)
    lab(c,'2007',540,300,90,YE,ease((l-.1)/.3)*(1-ease(q/.3)))
    if q>0:
        f=ease(q/.4)
        for j in range(5): an=j*1.25+l*.2;tardi(c,ox+(150+60*f)*cos(an)*1.6,oy+(150+40*f)*sin(an)-20,.16,t,1,0,0,t+j,f)
        c.set_dash([18,14]);line(c,[(ox,oy+130),(ox,1720-R-10)],6,(1,1,1,.8*f));c.set_dash([]);lab(c,'270 km',ox,(oy+130+1720-R)/2+20,64,YE,f)
        lab(c,'SIN PROTECCIÓN',540,300,58,(1,1,1),f)
    return a
def s6(t,l,D):
    a,c=canvas();s=TL[6]['s'];q1=l-s[1];q2=l-s[2]
    if q1<0:
        starbg(c,t,9,-10);d=min(10,1+int(l/((s[1]-.1)/9.5)));tx(c,f'DÍA {d}',540,420,150,YE)
        for j in range(5): random.seed(j);tardi(c,random.uniform(200,880),random.uniform(620,1150)+20*sin(t+j),.3,t,1,0,0,t*.6+j)
        return a
    vg(c,[(0,'0f2a3a'),(1,'0a1a26')]);glow(c,540,800,500,(.4,.8,1),.3)
    dp=ease(q1/.7);
    if dp<1: ell(c,540,lerp(250,620,dp**2),26,34,(.5,.85,1),6)
    else: c.new_path();c.arc(540,760,lerp(60,520,ease((q1-.7)/.6)),0,2*pi);c.set_source_rgba(.6,.9,1,.6*(1-ease((q1-.7)/.6)));c.set_line_width(10);c.stroke()
    k=1-ease((q1-.7)/1.0);tardi(c,540,800,1.0,t,k,1-k if k>0 else .6,0,0)
    if q2>0:
        lab(c,'¡REVIVIÓ!',540,330,64,YE,ease((q2)/.3)*(1-ease((l-ct_(6,'Incluso'))/.2)))
        f=ease((l-ct_(6,'Incluso'))/.3)
        for j in range(4*(f>0)): ell(c,260+j*75,1090+8*sin(t*3+j),36*f,46*f,hx('fff3d6'),5)
        lab(c,'HUEVOS',372,1210,56,YE,f)
    return a
def s7(t,l,D):
    a,c=canvas();starbg(c,t,11,-3);glow(c,540,760,620,(1,.8,.3),.35);k=back(l/.4)
    for j in range(16): an=j*pi/8+l*.3;P(c,[(540+40*cos(an+.1),760+40*sin(an+.1)),(540+600*cos(an),760+600*sin(an)),(540+600*cos(an+.18),760+600*sin(an+.18)),(540+40*cos(an+.2),760+40*sin(an+.2))],(1,.85,.4,.08))
    c.save();c.translate(540,760);c.scale(k,k);c.new_path();c.arc(0,0,340,0,2*pi);c.set_source_rgba(*YE,1);c.set_line_width(16);c.stroke();c.restore();tardi(c,540,760,.85*k,t,0,.5,0,.08*sin(t*2))
    lab(c,'ÚNICOS',540,320,80,YE,ease((l-.2)/.3))
    return a
def s8(t,l,D):
    a,c=canvas();tq=TL[8]['s'][1]
    z=1+2.2*ease((l-1.0)/2.2) if l<tq-.2 else 3.2;c.save();c.translate(540,1150);c.scale(z,z);c.translate(-540,-1150)
    vg(c,[(0,'9ec9e6'),(1,'d9ecf5')]);
    for i in range(4): rr(c,40+i*260,300+((i*97)%140),220,900,10,hx(['c98f6a','d9b28a','b97c5e','c9a27a'][i]),7)
    for i in range(4):
        for j in range(8): rr(c,70+i*260,360+((i*97)%140)+j*95,60,60,6,hx('f2e6c8'),5);rr(c,150+i*260,360+((i*97)%140)+j*95,60,60,6,hx('f2e6c8'),5)
    Rc(c,0,1120,1080,800,(*hx('8f9298'),1));Rc(c,0,1120,1080,40,(*hx('6d7076'),1));moss(c,1140,t,4,'5aa046',30,60)
    c.restore()
    f=ease((l-1.8)/.6)
    if f>0:
        c.save();c.new_path();c.arc(540,760,400*f,0,2*pi);c.clip();vg(c,[(0,'2f6b2a'),(1,'1d4419')]);moss(c,1180,t,6,'6bb352',40,400);tardi(c,540,780,.9,t,0,.4 if l<tq else 0,0,0,1,1 if l>tq else 0);c.restore()
        c.new_path();c.arc(540,760,400*f+10,0,2*pi);c.set_source_rgb(1,1,1);c.set_line_width(14);c.stroke()
    if l>tq: lab(c,'¿HOLA, VECINO?',540,270,58,YE,ease((l-tq)/.3))
    return a
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8];CY=[1440,1440,1450,1440,1440,1440,1440,1440,1440]
frame=mkframe(J,SC,CY)
