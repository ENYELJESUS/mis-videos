import sys;sys.path[:0]=['/home/claude']
from cm import *
J=json.load(open('/home/claude/marte/tl.json'));TL=J['tl'];T=J['T'];ct_=ctf(J)
WH=(1,1,1);BL=(.55,.8,1);RU=hx('c2643a');DU=hx('d9a070');OR=hx('ff8a3a')
def ilu(c): tx(c,'(ilustración)',880,1240,32,WH,.7,sh=True)
def ground(c,y=1060,col='7a3a22',col2='3a1a10',t=0):
    vg(c,[(0,col),(1,col2)],y,1920) if False else None
    g=C.LinearGradient(0,y,0,1920);g.add_color_stop_rgb(0,*hx(col));g.add_color_stop_rgb(1,*hx(col2))
    c.new_path();c.move_to(-10,y+30)
    for k in range(23): x=k*50;c.line_to(x,y+22*sin(x/140+1.3)+12*sin(x/53))
    c.line_to(1090,1930);c.line_to(-10,1930);c.close_path();c.set_source(g);c.fill()
    r=random.Random(4)
    for j in range(14):
        x=r.uniform(0,1080);yy=r.uniform(y+80,1260);s=r.uniform(12,40)
        ell(c,x,yy,s*1.4,s*.7,(*hx('2a120a'),.85),0);ell(c,x-s*.3,yy-s*.2,s*.6,s*.25,(*hx('9a5a3a'),.6),0)
def msky(c,k,sy=980):
    # k=0 dia rojizo, k=1 atardecer oscuro
    a=[lerp(x,y,k) for x,y in zip(hx('e0a070'),hx('2a1810'))];b=[lerp(x,y,k) for x,y in zip(hx('f0c090'),hx('7a5a48'))]
    g=C.LinearGradient(0,0,0,1100);g.add_color_stop_rgb(0,*a);g.add_color_stop_rgb(1,*b);c.set_source(g);c.rectangle(0,0,1080,1920);c.fill()
def msun(c,x,y,r,blue=1):
    if blue>0:
        glow(c,x,y,r*10,(.3,.55,.95),.75*blue);glow(c,x,y,r*4.5,(.6,.82,1),.8*blue)
    glow(c,x,y,r*2,(1,1,1),.8);ell(c,x,y,r,r,(1,1,.98),0)
def marsset(c,t,l,sy=900,k=1):
    msky(c,k);msun(c,540,sy,34,k);ground(c)
def rover(c,x,y,s,t=0):
    c.save();c.translate(x,y);c.scale(s,s)
    bd=hx('e8e0d0');dk=hx('4a4a52')
    for wx in(-150,-10,130):
        ell(c,wx,60,42,42,dk,7);ell(c,wx,60,16,16,hx('8a8a92'),5)
    line(c,[(-150,60),(-80,-10),(-10,60)],14,INK);line(c,[(-80,-10),(60,0),(130,60)],14,INK)
    rr(c,-170,-80,320,80,14,bd,7);rr(c,-150,-120,120,44,10,hx('c8c0b0'),6)
    line(c,[(90,-80),(90,-260)],22,INK);line(c,[(90,-80),(90,-260)],12,bd)
    rr(c,50,-310,100,56,12,bd,7);ell(c,78,-282,14,14,hx('203040'),4);ell(c,122,-282,14,14,hx('203040'),4)
    line(c,[(150,-40),(230,-20),(260,40)],14,INK);line(c,[(150,-40),(230,-20),(260,40)],6,bd)
    c.restore()
def s0(t,l,D):
    a,c=canvas();sy=lerp(860,920,cl(l/D));marsset(c,t,l,sy)
    lab(c,'ATARDECER EN MARTE',540,250,66,YE,1);ilu(c);return a
def s1(t,l,D):
    a,c=canvas();marsset(c,t,l,860,.8);tn=ct_(1,'956')
    rover(c,lerp(230,270,cl(l/D)),1130,1.0)
    f=ease((l-.3)/.6);c.save();c.translate(700,640);c.scale(f or .001,f or .001)
    rr(c,-220,-150,440,300,20,(0,0,0,.3),8);c.save();c.rectangle(-214,-144,428,288);c.clip()
    msky(c,1);msun(c,0,40,16,1);c.restore()
    for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1)):line(c,[(sx*200,sy*110),(sx*200,sy*130),(sx*180,sy*130)],6,WH)
    c.restore()
    if l>tn-.3: lab(c,'DÍA 956 EN MARTE',540,420,52,WH,ease((l-tn+.3)/.4))
    lab(c,'CURIOSITY · 2015',540,250,66,YE,1);ilu(c);return a
def earthhalf(c,x0,day,t):
    c.save();c.rectangle(x0,330,520,900);c.clip()
    if day: vg(c,[(0,'2a7ad8'),(1,'a8d8ff')],330,1050);msun(c,x0+260,520,40,0)
    else: vg(c,[(0,'3a2a6a'),(.6,'e8603a'),(1,'ffb050')],330,1050);glow(c,x0+260,1010,260,(1,.5,.2),.6);ell(c,x0+260,1010,54,54,hx('ffd070'),0)
    c.new_path();c.move_to(x0,1040)
    for k in range(12):c.line_to(x0+k*48,1030+14*sin(k*1.3))
    c.line_to(x0+540,1240);c.line_to(x0,1240);c.close_path();c.set_source_rgb(*hx('2a5a2a' if day else '1a2a1a'));c.fill()
    c.restore();rr(c,x0,330,520,910,0,(0,0,0,0),8)
def s2(t,l,D):
    a,c=canvas();vg(c,[(0,'0a1020'),(1,'141a30')]);tr=ct_(2,'rojo')
    earthhalf(c,20,1,t)
    f=ease((l-tr+.6)/.5)
    if f>0:
        c.save();c.rectangle(540,0,540*f,1920);c.clip();earthhalf(c,540,0,t);c.restore()
    tx(c,'DE DÍA',280,1200,44,WH,1);tx(c,'ATARDECER',800,1200,44,WH,f)
    lab(c,'EN LA TIERRA',540,250,72,YE,1);return a
def s3(t,l,D):
    a,c=canvas();msky(c,0);msun(c,540,lerp(560,520,cl(l/D)),30,.15);ground(c,1060,'b06038','5a2a18')
    lab(c,'MARTE, DE DÍA',540,250,72,YE,1);tx(c,'cielo rojizo',540,360,46,WH,1);ilu(c);return a
def s4(t,l,D):
    a,c=canvas();msky(c,.25);ground(c,1060,'9a5030','4a2014');tt=ct_(4,'tormentas')
    r=random.Random(7)
    for j in range(160):
        x=(r.uniform(0,1080)+t*r.uniform(10,40))%1100;y=r.uniform(330,1200)+10*sin(t+j);s=r.uniform(2,6)
        ell(c,x,y,s,s,(*DU,r.uniform(.4,.85)),0)
    if l>tt-.3:
        f=ease((l-tt+.3)/1.5)
        for j in range(26):
            x=680+120*sin(j*1.7+t*1.5)*(.4+f);y=lerp(1150,1150-700*f,j/26);s=lerp(120,60,j/26)*(.5+f)
            ell(c,x,y,s,s*.7,(*hx('c88a58'),.35),0)
        arrow(c,300,1100,300,lerp(1050,650,f),16,YE,f)
    c.save();c.translate(230,700);ell(c,0,0,110,110,(1,1,1,.12),5)
    r2=random.Random(2)
    for j in range(30): ell(c,r2.uniform(-80,80),r2.uniform(-80,80),5,5,DU,0)
    c.restore();tx(c,'polvo fino',230,860,36,WH,1)
    lab(c,'LA CULPA: EL POLVO',540,250,66,YE,1);ilu(c);return a
def s5(t,l,D):
    a,c=canvas();msky(c,.9);tr=ct_(5,'La luz *roja*') if False else None
    tb=[x for x in range(len(J['cap'])) if J['cap'][x][0]>=TL[5]['a']-.01 and 'roja' in J['cap'][x][2]][0];tr=J['cap'][tb][0]-TL[5]['a']
    sx,sy=540,760;fb=ease((l-.5)/1.2)
    glow(c,sx,sy,420,(.35,.6,.95),.6*fb);glow(c,sx,sy,180,(.6,.82,1),.7*fb);glow(c,sx,sy,60,(1,1,1),.9);ell(c,sx,sy,30,30,(1,1,1),0)
    for j in range(6):
        an=j*pi/3+.3;d=lerp(60,150,fb)
        arrow(c,sx+cos(an)*45,sy+sin(an)*45,sx+cos(an)*d,sy+sin(an)*d,10,BL,fb)
    fr=ease((l-tr+.2)/1)
    if fr>0:
        for j in range(10):
            an=j*pi/5+.1;r0=200;r1=lerp(220,470,fr)
            arrow(c,sx+cos(an)*r0,sy+sin(an)*r0,sx+cos(an)*r1,sy+sin(an)*r1,10,OR,fr)
    ground(c,1100,'5a2a18','2a1008')
    lab(c,'AZUL CERCA DEL SOL' if l<tr-.1 else 'ROJO POR EL RESTO',540,250,64,YE,1);ilu(c);return a
def s6(t,l,D):
    a,c=canvas();vg(c,[(0,'05060f'),(1,'10122a')]);blit(c,stars(3,300,1920),0,0,.6)
    cx,cy,R=540,1700,900
    ell(c,cx,cy,R+140,R+140,(.55,.35,.25,.35),0);ell(c,cx,cy,R,R,RU,8)
    ox,oy=540,cy-R
    # rayo del mediodia
    line(c,[(ox,330),(ox,oy-8)],12,(1,1,.9,.9));ell(c,ox,330,26,26,(1,1,.9),0)
    tx(c,'mediodía',ox+110,420,36,WH,1);lb=ease((l-.8)/1.4)
    if lb>0:
        x0=ox-900*lb;line(c,[(x0,oy-30),(ox,oy-8)],12,(*BL,1));ell(c,x0,oy-30,26,26,(1,1,.9),0)
        tx(c,'atardecer',250,oy-70,36,WH,lb)
    ell(c,ox,oy-8,14,14,YE,4)
    lab(c,'MÁS AIRE AL ATARDECER',540,250,60,YE,1);ilu(c);return a
def s7(t,l,D):
    a,c=canvas();vg(c,[(0,'10121e'),(1,'1a1a2a')])
    f1=back(l/.5);f2=back((l-.6)/.5)
    c.save();c.translate(300,720);c.scale(f1 or .001,f1 or .001);glow(c,0,0,260,(1,.9,.6),.4);ell(c,0,0,200,200,hx('fff0c0'),0);c.restore()
    c.save();c.translate(800,720);c.scale(f2 or .001,f2 or .001);glow(c,0,0,200,(.6,.8,1),.4);ell(c,0,0,140,140,hx('fffaf0'),0);c.restore()
    tx(c,'desde la Tierra',300,1010,40,WH,cl(f1));tx(c,'desde Marte',800,1010,40,WH,cl(f2))
    tx(c,'0,5°',300,1080,40,YE,cl(f1));tx(c,'0,35°',800,1080,40,YE,cl(f2))
    lab(c,'UN SOL MÁS PEQUEÑO',540,250,64,YE,1);tx(c,'≈ 2/3 de tamaño',540,370,46,WH,1);return a
def s8(t,l,D):
    a,c=canvas();k=cl(l/D);msky(c,1);c.set_source_rgba(0,0,.02,.35+.3*k);c.paint()
    glow(c,540,1060,lerp(700,520,k),(.35,.6,.95),.5);glow(c,540,600,500,(.5,.45,.6),.25)
    ground(c,1060,'3a1a10','1a0a06')
    h=int(lerp(0,120,ease(l/(D-.5))));cx,cy=540,620
    ell(c,cx,cy,130,130,(0,0,0,.4),8)
    an=-pi/2+2*pi*h/60;line(c,[(cx,cy),(cx+cos(an)*95,cy+sin(an)*95)],10,WH)
    an2=-pi/2+2*pi*h/720;line(c,[(cx,cy),(cx+cos(an2)*60,cy+sin(an2)*60)],14,YE)
    tx(c,f'+{h//60} h {h%60:02d} min',540,830,48,WH,1)
    lab(c,'DOS HORAS O MÁS',540,250,68,YE,1);ilu(c);return a
def s9(t,l,D):
    a,c=canvas();tq=TL[9]['s'][1];z=lerp(1,1.12,cl(l/D))
    c.save();c.translate(540,900);c.scale(z,z);c.translate(-540,-900);marsset(c,t,l,lerp(900,960,cl(l/D)));rover(c,250,1150,.6);c.restore()
    if l>tq-.2: lab(c,'?',860,520,130,YE,back((l-tq+.2)/.4))
    lab(c,'¿LO VERÍAS EN PERSONA?' if l>tq-.1 else 'PLANETA ROJO, OCASO AZUL',540,250,58,YE,1);ilu(c)
    return a
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9];CY=[1400]*10
frame=mkframe(J,SC,CY)
