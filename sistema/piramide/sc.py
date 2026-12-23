import sys;sys.path[:0]=['/home/claude']
from cm import *
J=json.load(open('/home/claude/pi/tl.json'));TL=J['tl'];T=J['T'];ct_=ctf(J)
SA=hx('e3b46a');SD=hx('b9803f');ST=hx('d9a55a');SK=hx('8a5a2b');WH=hx('f6f1e4');NI=hx('2f7fc4')
def desert(c,t,dusk=0):
    if dusk: vg(c,[(0,'2b1b3d'),(.38,'d8693a'),(.6,'f4b562')])
    else: vg(c,[(0,'4fa3dd'),(.45,'bfe3f2'),(.6,'f3dcae')])
    glow(c,780,620,300,(1,.85,.5),.45 if dusk else .3);ell(c,780,620,60,60,(1,.93,.7),0)
    P(c,[(-50,1150),(200,1080),(520,1130),(820,1070),(1130,1120),(1130,1920),(-50,1920)],(*SD,1))
    Rc(c,-50,1180,1200,800,(*SA,1))
def pyr(c,cx,base,w,h,case=0,steps=14,build=1,shine=0,al=1):
    """pirámide: núcleo escalonado ocre; case=0..1 revestimiento blanco que sube desde la base"""
    if al<=0:return
    c.push_group();hb=h*build
    for k in range(steps):
        y0=base-h*k/steps;y1=base-h*(k+1)/steps
        if base-y1>hb+1: break
        w0=w*(1-k/steps)/2;w1=w*(1-(k+1)/steps)/2
        Rc(c,cx-w0,y1,2*w0,y0-y1,(*(ST if k%2 else SA),1));Rc(c,cx,y1,w0,y0-y1,(*SD,1))
        line(c,[(cx-w0,y0),(cx+w0,y0)],3,(*SK,.6))
        random.seed(k)
        for j in range(int(w0/38)): x=cx-w0+random.uniform(0,2*w0);line(c,[(x,y0),(x,y1)],2,(*SK,.4))
    if case>0:
        yc=base-h*case;c.save();c.rectangle(-100,yc,1300,base-yc+2);c.clip()
        P(c,[(cx-w/2,base),(cx,base-h),(cx,base)],(*WH,1));P(c,[(cx,base-h),(cx+w/2,base),(cx,base)],(*hx('d8d2c2'),1))
        if shine>0: glow(c,cx-w*.12,base-h*.55,h*.6,(1,1,1),.55*shine)
        c.restore()
    if build>=1:
        c.new_path();c.move_to(cx-w/2,base);c.line_to(cx,base-h);c.line_to(cx+w/2,base);c.set_source_rgb(*INK);c.set_line_width(6);c.set_line_join(1);c.stroke()
    c.pop_group_to_source();c.paint_with_alpha(al)
def s0(t,l,D):
    a,c=canvas();desert(c,t,1);z=lerp(1.12,1.0,ease(l/3));c.save();c.translate(540,1180);c.scale(z,z);c.translate(-540,-1180)
    pyr(c,540,1180,940,600);pyr(c,1000,1190,420,260,al=.9);pyr(c,120,1195,300,180,al=.9);c.restore()
    P(c,[(-50,1185),(1130,1185),(1130,1920),(-50,1920)],(*SA,1))
    lab(c,'3.800 AÑOS',540,330,92*(1+.04*sin(t*6)),YE,1)
    lab(c,'EL MÁS ALTO DEL MUNDO',540,470,52,(1,1,1),1)
    f=ease((l-ct_(0,'que esto'))/.3)
    if f>0: glow(c,540,560,200,(1,.95,.6),.6*f)
    return a
def s1(t,l,D):
    a,c=canvas();vg(c,[(0,'e9c98c'),(1,'d6a862')]);Rc(c,0,0,1080,330,(*hx('3d8fd1'),1));lab(c,'MAR MEDITERRÁNEO',540,200,40,(1,1,1),ease(l/.3),bg=hx('1c4f80'))
    g=ease(l/1.2);pts=[(540+60*sin(y/140)+(y-330)*.05,y) for y in range(1250,330,-10)];k=max(2,int(len(pts)*g))
    P(c,[(400,330),(680,330),(560,560),(520,560)],(*hx('7fb26a'),g)) if g>.95 else None
    line(c,pts[:k],26,NI);lab(c,'EGIPTO',300,900,54,(1,1,1),ease((l-.3)/.3),bg=SK)
    lab(c,'Río Nilo',800,1000,40,(1,1,1),ease((l-.6)/.3),bg=hx('1c4f80'))
    gx,gy=400,620;f=back((l-.5)/.4)
    if f>0:
        c.save();c.translate(gx,gy);c.scale(f,f);pyr(c,0,0,120,80,steps=6);c.restore()
        ell(c,gx,gy+14,14,14,hx('e8323c'),5);lab(c,'GUIZA',gx-170,gy-20,50,YE,f)
    h=ease((l-TL[1]['s'][1])/.4)
    if h>0:
        c.save();c.translate(780,700);c.scale(.8+.2*h,.8+.2*h);rr(c,-170,-80,340,160,80,hx('f3e2b4'),8);ell(c,0,0,150,62,(0,0,0,0),5);tx(c,'KEOPS',0,22,64,hx('7a3b12'),h,sh=False);c.restore()
        lab(c,'hace 4.600 años',780,840,44,(1,1,1),h)
    return a
def building(c,x,base,w,h,floors,shown):
    rr(c,x-w/2,base-h,w,h,6,hx('7d8da3'),6)
    for f in range(min(floors,shown)):
        y=base-(f+1)*h/floors+3
        for j in range(4): Rc(c,x-w/2+10+j*(w-20)/4,y,(w-20)/4-8,h/floors-6,(*hx('cfe8ff'),.9))
def person(c,x,base,s,col=hx('3b4a6b')):
    ell(c,x,base-s*1.7,s*.22,s*.22,col,0);rr(c,x-s*.2,base-s*1.45,s*.4,s*.9,s*.15,col,0);line(c,[(x-s*.1,base-s*.6),(x-s*.12,base)],s*.16,col);line(c,[(x+s*.1,base-s*.6),(x+s*.12,base)],s*.16,col)
def s2(t,l,D):
    a,c=canvas();desert(c,t);base=1180;S=4.9;g=ease((l-.05)/1.2)
    pyr(c,380,base,230*S*.62,146*S,build=g,steps=12)
    f=ease((l-ct_(2,'146'))/.4)
    if f>0:
        y=base-146*S;line(c,[(60,base),(60,y)],8,(*YE,f));line(c,[(40,y),(80,y)],8,(*YE,f));lab(c,'146 m',380,y-60,66,YE,f)
    tb=TL[2]['s'][1];h=ease((l-tb+.1)/1.4)
    if h>0:
        n=int(45*h);building(c,880,base,160,144*S*max(h,.02),max(1,n),n) if 0 else None
        building(c,880,base,160,144*S,45,n);lab(c,f'{n} PISOS',880,base-144*S-60,50,(1,1,1),ease((l-tb)/.3))
    person(c,640,base,14)
    return a
def block(c,x,y,s,col=SA):
    P(c,[(x,y),(x+s,y),(x+s,y+s*.7),(x,y+s*.7)],(*col,1));P(c,[(x,y),(x+s*.3,y-s*.25),(x+s*1.3,y-s*.25),(x+s,y)],(*ST,1));P(c,[(x+s,y),(x+s*1.3,y-s*.25),(x+s*1.3,y+s*.45),(x+s,y+s*.7)],(*SD,1))
    c.new_path();c.rectangle(x,y,s,s*.7);c.set_source_rgb(*INK);c.set_line_width(4);c.stroke()
def car(c,x,y,s,col):
    rr(c,x-s*.9,y-s*.55,s*1.8,s*.42,s*.12,col,5);P(c,[(x-s*.5,y-s*.55),(x-s*.3,y-s*.85),(x+s*.35,y-s*.85),(x+s*.55,y-s*.55)],(*col,1))
    ell(c,x-s*.5,y-s*.12,s*.17,s*.17,INK,0);ell(c,x+s*.5,y-s*.12,s*.17,s*.17,INK,0)
def s3(t,l,D):
    a,c=canvas();vg(c,[(0,'f1d29b'),(1,'d9a960')]);tc=TL[3]['s'][1]
    if l<tc-.1:
        n=int(cl((l-.2)/(tc-.6))*120)
        for i in range(n):
            r=i//12;k=i%12;s=70;x=540-6*s/2+(k%(12-0))*0+((k-(11)/2)*s*.8)-s*.3+r*0;y=1150-r*s*.6
            if k>=12-r: continue
            block(c,x+r*s*.4,y,s*.8)
        cnt=int(2300000*ease(cl((l-.2)/(tc-.8))));lab(c,f'{cnt:,}'.replace(',','.'),540,330,96,YE,ease(l/.2));lab(c,'BLOQUES',540,460,54,(1,1,1),ease(l/.3))
        return a
    q=l-tc;f=ease(q/.3)
    lab(c,'1 BLOQUE',290,330,56,YE,f);lab(c,'2 COCHES',790,330,56,(1,1,1),f)
    tilt=-.08*ease((q-.6)/.6)
    c.save();c.translate(540,950);c.rotate(tilt);rr(c,-470,0,940,30,12,hx('6b5a4a'),6);c.restore()
    P(c,[(540,980),(500,1150),(580,1150)],(*hx('6b5a4a'),1));line(c,[(540,980),(500,1150),(580,1150),(540,980)],6,INK)
    c.save();c.translate(540,950);c.rotate(tilt);block(c,-380,-170,220);car(c,170,-2,130,hx('e8323c'));car(c,380,-2,130,hx('2f7fc4'));c.restore()
    return a
def s4(t,l,D):
    a,c=canvas();desert(c,t);tb=ct_(4,'Estaba');cs_=ease((l-tb)/1.6)
    pyr(c,540,1180,1000,640,case=cs_,shine=ease((l-tb-1.2)/.6))
    lab(c,'HOY',540,330,64,(1,1,1),ease(l/.3)*(1-ease((l-tb)/.3)))
    f=ease((l-tb)/.3)
    if f>0: lab(c,'ANTES',540,330,64,YE,f);lab(c,'PIEDRA BLANCA PULIDA',540,450,48,(1,1,1),ease((l-tb-.4)/.3))
    if l>tb+1.4:
        for i in range(5):
            u=(t*1.3+i*.37)%1;x=540+lerp(-260,240,(i*.31)%1);y=1180-640*lerp(.25,.8,(i*.57)%1);s=40*sin(pi*u)
            line(c,[(x-s,y),(x+s,y)],6,(1,1,1,.9));line(c,[(x,y-s),(x,y+s)],6,(1,1,1,.9))
    return a
def worker(c,x,y,s,col,ph):
    w=sin(ph)*.3
    limb(c,[(x,y-s),(x-s*.3+w*s,y)],s*.14,hx('8a5a3b'));limb(c,[(x,y-s),(x+s*.3-w*s,y)],s*.14,hx('8a5a3b'))
    rr(c,x-s*.25,y-s*1.7,s*.5,s*.8,s*.12,col,5);ell(c,x,y-s*1.95,s*.24,s*.24,hx('8a5a3b'),5)
    limb(c,[(x,y-s*1.5),(x-s*.55,y-s*1.15)],s*.12,hx('8a5a3b'))
def s5(t,l,D):
    a,c=canvas();vg(c,[(0,'f1d29b'),(1,'d9a960')]);tb=TL[5]['s'][1]
    if l<ct_(5,'No eran'):
        k=back(l/.3);c.save();c.translate(540,760);c.scale(k,k);tx(c,'¿QUIÉN?',0,40,170,hx('7a3b12'));c.restore();return a
    if l<tb:
        lab(c,'NO ERAN ESCLAVOS',540,760,74,YE,ease((l-ct_(5,'No eran'))/.25));return a
    q=l-tb;lab(c,'MILES DE TRABAJADORES',540,330,54,YE,ease(q/.3));Rc(c,0,1180,1080,800,(*SA,1))
    cols=[hx('e8323c'),hx('2f7fc4'),hx('3aa655')]
    for r,(yy,col) in enumerate(zip((700,940,1180),cols)):
        f=ease((q-.2-r*.35)/.4)
        if f<=0: continue
        off=((q*60)%120)-60 if r%2 else 60-((q*60)%120)
        x0=200+off;block(c,x0+520,yy-150,140)
        line(c,[(x0+40,yy-110),(x0+520,yy-80)],5,hx('6b4a2a'))
        for i in range(6): worker(c,x0+i*80,yy,70*f,col,t*6+i)
        rr(c,x0-90,yy-230,60,40,6,col,4);line(c,[(x0-90,yy-230),(x0-90,yy)],6,INK)
    return a
def s6(t,l,D):
    a,c=canvas();vg(c,[(0,'3a2618'),(1,'1f140c')]);tb=TL[6]['s'][1]
    if l<tb-.05:
        g=ease((l-.1)/.9);W=860*g+20;rr(c,540-W/2,520,W,520,16,hx('e9d6a4'),7)
        for e in(540-W/2,540+W/2): rr(c,e-26,500,52,560,26,hx('cbb27a'),6)
        random.seed(3)
        for r in range(7):
            for j in range(9):
                x=540-W/2+60+j*90
                if x>540+W/2-60:break
                y=580+r*62;line(c,[(x,y),(x+random.uniform(25,60),y+random.uniform(-6,6))],7,(*hx('5a3a1a'),.75))
        lab(c,'2013',540,330,90,YE,ease(l/.25));lab(c,'DIARIO DE MERER',540,1130,54,(1,1,1),ease((l-ct_(6,'llamado'))/.3))
        tx(c,'(dibujo ilustrativo)',540,1210,38,(1,1,1),.6*ease(l/.5),sh=False)
        return a
    q=l-tb;vg(c,[(0,'f4c57a'),(.5,'f7dca8'),(1,'d9a960')]);Rc(c,0,820,1080,260,(*NI,1))
    for i in range(6): x=(i*220-q*80)%1300-110;line(c,[(x,880+i%3*60),(x+80,880+i%3*60)],5,(1,1,1,.6))
    pyr(c,880,820,260,170,case=1)
    bx=lerp(-150,520,ease(q/3.2));by=900+6*sin(t*3)
    P(c,[(bx-200,by),(bx+200,by),(bx+150,by+60),(bx-150,by+60)],(*hx('8a5a2b'),1));line(c,[(bx-200,by),(bx+200,by),(bx+150,by+60),(bx-150,by+60),(bx-200,by)],6,INK)
    block(c,bx-110,by-90,130,WH);line(c,[(bx+70,by),(bx+70,by-260)],8,INK);P(c,[(bx+76,by-250),(bx+190,by-120),(bx+76,by-110)],(*hx('f6f1e4'),1))
    lab(c,'RÍO NILO',540,330,62,(1,1,1),ease(q/.3),bg=hx('1c4f80'));lab(c,'PIEDRA BLANCA',540,450,46,YE,ease((q-.4)/.3))
    return a
def cathedral(c,x,base,S,fall=0,al=1):
    nave=40*S;Rc(c,x-150,base-nave,300,nave,(*hx('8f8a80'),1));c.new_path();c.rectangle(x-150,base-nave,300,nave);c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
    for j in range(5): rr(c,x-130+j*56,base-nave+30,30,nave*.55,15,hx('4a5470'),3)
    tw=83*S;rr(c,x-55,base-tw,110,tw,4,hx('a39d92'),5)
    for j in range(4): rr(c,x-30,base-tw+30+j*tw/4.6,60,tw/7,25,hx('4a5470'),3)
    c.save();c.translate(x,base-tw)
    if fall: c.translate(fall*60,fall*fall*500);c.rotate(fall*1.4)
    P(c,[(-50,0),(0,-77*S),(50,0)],(*hx('7e786e'),1));line(c,[(-50,0),(0,-77*S),(50,0)],5,INK);c.restore()
def s7(t,l,D):
    a,c=canvas();tb=TL[7]['s'][1];storm=ease((l-tb+.2)/.3)
    vg(c,[(0,'5a8fb8'),(1,'c9dce6')]) if storm<1 else vg(c,[(0,'1a2230'),(1,'45505e')])
    if storm>0 and storm<1: Rc(c,0,0,1080,1920,(.1,.13,.19,storm))
    Rc(c,0,1180,1080,800,(*(SA if storm<.5 else hx('5a6650')),1));base=1180;S=4.9
    pyr(c,320,base,230*S*.55,146*S,steps=12);lab(c,'146 m',320,base-146*S-50,48,(1,1,1),1)
    g=ease((l-.3)/1.0);fall=ease((l-tb-.3)/1.2)
    c.save();c.rectangle(0,base-g*170*S-10,1080,g*170*S+12);c.clip();cathedral(c,820,base,S,fall);c.restore()
    if g>.9 and fall<.1: lab(c,'~160 m',820,base-160*S-50,48,YE,ease((l-1.2)/.3))
    lab(c,'1311',540,330,90,YE,ease((l-ct_(7,'1311'))/.3))
    if storm>.5:
        random.seed(int(t*12))
        for i in range(40): x=random.uniform(0,1080);y=random.uniform(0,1300);line(c,[(x,y),(x-14,y+50)],3,(1,1,1,.4))
        if int(t*5)%7==0: Rc(c,0,0,1080,1920,(1,1,1,.25))
    return a
def s8(t,l,D):
    a,c=canvas();desert(c,t,1);z=lerp(1.0,1.06,ease(l/D));tq=TL[8]['s'][1]
    c.save();c.translate(540,1180);c.scale(z,z);c.translate(-540,-1180);sh=ease((l-tq)/1.2)
    pyr(c,540,1180,900,560,case=sh,shine=sh);c.restore()
    P(c,[(-50,1185),(1130,1185),(1130,1920),(-50,1920)],(*SA,1))
    glow(c,540,1180-560*z,180,(1,.95,.8),.3+.4*sh)
    lab(c,'SIGUE EN PIE',540,330,72,YE,ease(l/.3)*(1-ease((l-ct_(8,'última')+.05)/.25)))
    f=ease((l-ct_(8,'última'))/.3)
    if f>0: lab(c,'LA ÚLTIMA DE LAS',540,320,52,(1,1,1),f);lab(c,'7 MARAVILLAS',540,420,72,YE,f)
    return a
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8];CY=[1420]*9
frame=mkframe(J,SC,CY)
