import sys;sys.path[:0]=['/home/claude']
from cm import *
J=json.load(open('/home/claude/ba/tl.json'));TL=J['tl'];T=J['T'];ct_=ctf(J)
BL=hx('4f7fa8');BLD=hx('35587a');BELLY=hx('a9c4da');PK=hx('f28aa0')
def ocean(c,t,top='1f6fa8',bot='04162e'):
    vg(c,[(0,top),(1,bot)])
    for i in range(7):
        x0=-300+i*220+60*sin(t*.4+i);c.new_path();c.move_to(x0,0);c.line_to(x0+160,0);c.line_to(x0+420,1500);c.line_to(x0+260,1500);c.close_path();c.set_source_rgba(1,1,1,.035);c.fill()
    random.seed(5)
    for i in range(30):
        x=random.uniform(0,1080);y=(random.uniform(0,1900)-t*random.uniform(20,60))%1900;r=random.uniform(2,6);ell(c,x,y,r,r,(1,1,1,.25),0)
def whale(c,x,y,L,t,flip=False,mouth=0,al=1,tongue=0):
    c.push_group();c.save();c.translate(x,y);s=L/1000;c.scale(-s if flip else s,s)
    w=4*sin(t*2.2)
    # cola
    tx_=-500;ty=10+w*6
    P(c,[(tx_+40,ty-5),(tx_-90,ty-90+w*4),(tx_-60,ty),(tx_-90,ty+90+w*4)],(*BLD,1))
    c.new_path();c.move_to(tx_+40,ty-5);c.line_to(tx_-90,ty-90+w*4);c.line_to(tx_-60,ty);c.line_to(tx_-90,ty+90+w*4);c.close_path();c.set_source_rgb(*INK);c.set_line_width(7/s if s<1 else 7);c.set_line_width(7);c.stroke()
    # cuerpo
    c.new_path();c.move_to(tx_+30,ty-12);c.curve_to(-250,-70,150,-95,380,-70);c.curve_to(470,-60,510,-20,505,15)
    c.line_to(505+0,15+mouth*40);c.curve_to(460,80,300,105,100,95);c.curve_to(-150,85,-350,40,tx_+30,ty+12);c.close_path()
    c.set_source_rgb(*BL);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(8);c.stroke()
    # vientre con pliegues
    c.save();c.new_path();c.move_to(505,15+mouth*40);c.curve_to(460,80,300,105,100,95);c.curve_to(150,60,350,40,505,15);c.close_path();c.set_source_rgb(*BELLY);c.fill();c.restore()
    for k in range(6): line(c,[(160+k*55,62-k*4),(330+k*30,58-k*6)],4,(*BLD,1))
    if tongue: c.new_path();c.move_to(330,40);c.curve_to(400,10,480,15,500,22);c.curve_to(470,60,380,70,330,40);c.close_path();c.set_source_rgba(*PK,tongue);c.fill_preserve();c.set_source_rgba(*INK,tongue);c.set_line_width(5);c.stroke()
    line(c,[(330,20),(505,15)],5,INK)
    # aleta dorsal y pectoral
    P(c,[(-260,-45),(-230,-80),(-200,-50)],(*BLD,1))
    c.new_path();c.move_to(180,60);c.curve_to(150,120,90,150,60,150);c.curve_to(100,110,130,80,150,60);c.close_path();c.set_source_rgb(*BLD);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
    ell(c,330,0,10,10,INK,0)
    random.seed(8)
    for k in range(14): ell(c,random.uniform(-300,350),random.uniform(-50,30),random.uniform(6,14),random.uniform(4,8),(1,1,1,.18),0)
    c.restore();c.pop_group_to_source();c.paint_with_alpha(al)
def bus(c,x,y,w,col='f2b632'):
    h=w*.3;rr(c,x,y-h,w,h,w*.05,hx(col),5)
    for k in range(5): rr(c,x+w*.06+k*w*.17,y-h*.82,w*.13,h*.32,4,hx('2b3a55'),0)
    for xx in(x+w*.2,x+w*.8): ell(c,xx,y,w*.07,w*.07,INK,0);ell(c,xx,y,w*.03,w*.03,hx('bbbbbb'),0)
def eleph(c,x,y,s,col=(.72,.72,.76),al=1):
    c.push_group();c.save();c.translate(x,y);c.scale(s,s)
    for lx in(-30,-12,14,32): rr(c,lx-8,0,16,34,5,col,0)
    ell(c,0,0,46,30,col,0);ell(c,44,-12,22,22,col,0);ell(c,34,-12,14,18,tuple(v*.85 for v in col),0)
    line(c,[(60,-6),(66,20),(58,36)],10,col);ell(c,50,-18,3,3,INK,0)
    c.restore();c.pop_group_to_source();c.paint_with_alpha(al)
def sauro(c,x,y,s,al=1):
    c.save();c.translate(x,y);c.scale(s,s);col=(.55,.6,.5,al)
    c.new_path();c.move_to(-200,0);c.curve_to(-120,-40,-60,-80,0,-80);c.curve_to(60,-80,90,-200,120,-260);c.line_to(150,-262);c.curve_to(140,-240,120,-120,90,-40);c.curve_to(80,-10,60,0,40,0);c.close_path()
    c.set_source_rgba(*col);c.fill()
    for lx in(-60,-30,20,50): Rc(c,lx,-10,22,70,col)
    c.restore()
def krill(c,x,y,s,rot=0,al=1):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    c.new_path();c.move_to(-60,0);c.curve_to(-40,-22,40,-22,60,-4);c.curve_to(40,14,-40,16,-60,0);c.close_path();c.set_source_rgba(1,.45,.35,al);c.fill_preserve();c.set_source_rgba(*INK,al);c.set_line_width(4);c.stroke()
    for k in range(6): line(c,[(-30+k*12,10),(-34+k*12,30)],3,(1,.45,.35,al))
    line(c,[(58,-4),(100,-30)],3,(1,.45,.35,al));line(c,[(58,-4),(105,-10)],3,(1,.45,.35,al))
    ell(c,48,-8,5,5,(0,0,0,al),0);P(c,[(-60,0),(-85,-16),(-85,16)],(1,.45,.35,al));c.restore()
def ruler(c,x0,x1,y,col,al,txt,z=58,ty=None):
    if al<=0:return
    xe=x0+(x1-x0)*al;line(c,[(x0,y),(xe,y)],10,col);[line(c,[(x,y-24),(x,y+24)],8,col) for x in(x0,xe)]
    lab(c,txt,(x0+x1)/2,ty if ty else y-60,z,col,al)
def s0(t,l,D):
    a,c=canvas();ocean(c,t);tb=TL[0]['s'][1]
    k=ease(l/D);whale(c,lerp(580,540,k),680,960,t)
    lab(c,'EL ANIMAL MÁS GRANDE',540,250,64,YE,1)
    f=back((l-tb+.1)/.4)
    if f>0:
        c.save();c.translate(540,1110);c.scale(f,f);sauro(c,0,0,.8);line(c,[(-150,-200),(150,60)],22,hx('e8323c'));line(c,[(150,-200),(-150,60)],22,hx('e8323c'));c.restore()
    return a
def s1(t,l,D):
    a,c=canvas();ocean(c,t);tb=TL[1]['s'][1];W=960;x0=60
    whale(c,540,620,W,t)
    lab(c,'BALLENA AZUL',540,250,70,YE,ease(l/.3))
    ruler(c,x0,x0+W,830,(1,1,1),ease((l-ct_(1,'unos'))/.6),'~30 m',58,900)
    for i in range(3):
        f=back((l-tb-i*.25)/.35)
        if f>0: c.save();c.translate(x0+i*W/3+W/6,1150);c.scale(f,f);bus(c,-W/6+8,0,W/3-16);c.restore()
    return a
def s2(t,l,D):
    a,c=canvas();ocean(c,t,'174f80','03101f');v=ease((l-.1)/1.4)
    tx(c,f'{int(150*v)} t',540,370,170,YE)
    e0=ct_(2,'Más que')
    for i in range(20):
        f=back((l-e0-i*.07)/.3)
        if f>0: r=i//5;q=i%5;eleph(c,170+q*185,600+r*145,f*1.25)
    if l>e0: tx(c,'× 20',540,1200,64,(1,1,1),ease((l-e0-1.3)/.3))
    return a
def s3(t,l,D):
    a,c=canvas();ocean(c,t);tb=TL[3]['s'][1]
    whale(c,330,560,1100,t,mouth=.6,tongue=ease((l-.3)/.4))
    lab(c,'LENGUA ≈ 4 t',540,250,70,YE,ease((l-ct_(3,'4 toneladas'))/.3))
    f=ease((l-tb)/.4)
    if f>0:
        # balanza
        line(c,[(540,1230),(540,900)],12,(1,1,1,f));line(c,[(240,900),(840,900)],12,(1,1,1,f))
        for xx in(240,840): line(c,[(xx,900),(xx,1000)],5,(1,1,1,f));rr(c,xx-120,1000,240,24,12,(1,1,1,f),0)
        c.new_path();c.move_to(140,995);c.curve_to(190,930,300,930,340,995);c.close_path();c.set_source_rgba(*PK,f);c.fill()
        eleph(c,840,955,1.3,al=f);tx(c,'=',540,880,90,YE,f)
    return a
def bones(c,x,y,s,al=1):
    c.save();c.translate(x,y);c.scale(s,s)
    for k in range(13):
        xx=-360+k*60;hh=50-abs(k-5)*3;rr(c,xx-24,-hh/2,48,hh,10,(.93,.88,.76,al),4)
        line(c,[(xx,-hh/2),(xx,-hh/2-40)],10,(.93,.88,.76,al))
        if 2<k<10: c.new_path();c.move_to(xx,hh/2);c.curve_to(xx-20,hh/2+60,xx+10,hh/2+110,xx+20,hh/2+130);c.set_source_rgba(.93,.88,.76,al);c.set_line_width(9);c.stroke()
    c.restore()
def crown(c,x,y,s,al=1):
    c.save();c.translate(x,y);c.scale(s,s);P(c,[(-60,30),(-70,-30),(-35,0),(0,-45),(35,0),(70,-30),(60,30)],(*YE,al));c.restore()
def s4(t,l,D):
    a,c=canvas();tb=TL[4]['s'][1]
    if l<tb-.1:
        vg(c,[(0,'c9a46a'),(1,'6e4b26')]);bones(c,540,780,1.3,ease(l/.4))
        lab(c,'FÓSIL · PERÚ · 2023',540,280,60,(1,1,1),ease(l/.3))
        f=back((l-ct_(4,'el'))/.4) if l>ct_(4,'el') else 0
        if f>0: crown(c,540,560,1.3*f);lab(c,'¿NUEVO RÉCORD?',540,1100,60,YE,f)
        tx(c,'(ilustración)',870,1240,34,(1,1,1),.7,sh=False)
        return a
    k=l-tb;ocean(c,t,'174f80','03101f')
    lab(c,'2024 · RECALCULADO',540,260,60,(1,1,1),ease(k/.3))
    g=ease((k-.3)/1.0)
    for i,(nm,v,col) in enumerate((('fósil de Perú: ~60–113 t',113,(.93,.88,.76)),('ballena azul: hasta ~150 t',150,(.45,.7,1)))):
        y=520+i*260;rr(c,90,y,900,70,35,(1,1,1,.12),0);rr(c,90,y,max(70,900*v/150*g),70,35,col,5);tx(c,nm,540,y-30,46,(1,1,1),ease((k-.2)/.3))
    f=back((k-ct_(4,'reina')+tb)/.4) if k>ct_(4,'reina')-tb else 0
    if f>0: crown(c,540,980,1.3*f);whale(c,540,1150,620,t,al=f)
    return a
def s5(t,l,D):
    a,c=canvas();ocean(c,t,'2a6f8f','061a2a');tb=TL[5]['s'][1]
    if l<tb-.05:
        f=back((l-ct_(5,'kril'))/.4)
        if f>0: krill(c,540,720,4.2*f,sin(t)*.08)
        lab(c,'DIMINUTO',540,260,66,YE,ease(l/.3));lab(c,'KRIL',540,1060,70,(1,1,1),f)
        tx(c,'(tamaño aumentado)',540,1180,36,(1,1,1),.7*f,sh=False)
        return a
    k=l-tb;random.seed(3)
    for i in range(120):
        x=random.uniform(40,1040);y=random.uniform(380,1200)+20*sin(t+i);krill(c,x,y,.35,random.uniform(-1,1),ease((k-i*.004)/.3))
    lab(c,'6 t AL DÍA',540,260,80,YE,ease(k/.3))
    return a
def s6(t,l,D):
    a,c=canvas();ocean(c,t);v=ease((l-.2)/1.8)
    random.seed(9)
    for i in range(70):
        x=random.uniform(520,1060);y=random.uniform(450,850);sx=lerp(x,560,ease((l-.3)/1.2));sy=lerp(y,640,ease((l-.3)/1.2));krill(c,sx,sy,.3,0,1-ease((l-1.2)/.4))
    whale(c,120,660,1000,t,mouth=lerp(1,.2,ease((l-1.1)/.4)))
    lab(c,f'{int(457000*v):,} kcal'.replace(',','.'),540,270,76,YE,1)
    f=ease((l-ct_(6,'Lo que'))/.3)
    if f>0:
        for i in range(6):
            g=back((l-ct_(6,'Lo que')-i*.15)/.3);x=160+i*152;c.save();c.translate(x,980);c.scale(g,g)
            rr(c,-62,-70,124,140,16,(1,1,1),5);Rc(c,-58,-66,116,34,(*hx('e8323c'),1));tx(c,str(i+1),0,40,56,INK,1,sh=False);c.restore()
        tx(c,'+6 MESES de tu comida',540,1150,54,(1,1,1),f)
    return a
def s7(t,l,D):
    a,c=canvas();ocean(c,t,'123e66','020a18');tb=TL[7]['s'][1]
    wx=230;wy=560;whale(c,wx,wy,600,t)
    for i in range(6):
        r=((t*220+i*140)%840);c.new_path();c.arc(wx+250,wy,r+40,-.6,.6);c.set_source_rgba(1,1,1,.5*(1-r/840));c.set_line_width(10);c.stroke()
    lab(c,'DE LOS MÁS FUERTES',540,250,60,YE,ease(l/.3)*(1-ease((l-tb)/.3)))
    f=ease((l-tb)/.4)
    if f>0:
        whale(c,880,1000,260,t,flip=True,al=f);ruler(c,160,780,1110,YE,ease((l-ct_(7,'1.600'))/.6),'hasta ~1.600 km',56,1190)
        lab(c,'SI EL MAR AYUDA',540,250,60,(1,1,1),f)
    return a
def s8(t,l,D):
    a,c=canvas();ocean(c,t,'2a86c0','05203f');k=l/D
    whale(c,lerp(420,560,k),720,940,t)
    lab(c,'NADANDO AHORA',540,260,70,YE,ease((l-ct_(8,'nadando'))/.3))
    q=ease((l-TL[8]['s'][1])/.3)
    if q>0: lab(c,'¿?',880,1100,90,YE,q)
    return a
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8];CY=[1420]*9
frame=mkframe(J,SC,CY)
