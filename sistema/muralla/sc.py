import sys;sys.path[:0]=['/home/claude']
from cm import *
J=json.load(open('/home/claude/mu/tl.json'));TL=J['tl'];T=J['T'];ct_=ctf(J)
WH=(1,1,1);RD=hx('e8344a');ST=hx('b9a68a');ST2=hx('8a785e');BR=hx('9a6a4e')
def sky(c,t):
    vg(c,[(0,'f6b26b'),(.5,'f9d9a0'),(1,'fbe9c6')])
    glow(c,780,520,300,(1,.95,.7),.6);ell(c,780,520,90,90,hx('fff2c8'),0)
def ridge(x,k,ph=0): return 900+k*170-90*sin(x/210+k*1.7+ph)-45*sin(x/77+k)
def land(c,t,pan=0):
    sky(c,t)
    for k,col in enumerate(('c9a27a','9c8a62','6f7a4a','4f6238')):
        c.new_path();c.move_to(-20,1920)
        for x in range(-20,1121,20): c.line_to(x,ridge(x+pan*(k+1)*.5,k-1)-60)
        c.line_to(1100,1920);c.close_path();c.set_source_rgb(*hx(col));c.fill()
def wall(c,pan=0,k=2,prog=1.0,x0=-40,x1=1120):
    f=lambda x:ridge(x+pan*(k+1)*.5,k-1)-60
    xe=lerp(x0,x1,prog);P_=[(x,f(x)-10) for x in range(x0,int(xe)+1,10)]
    if len(P_)<2: return
    line(c,P_,46,INK);line(c,P_,36,ST)
    for x,y in P_[::2]: rr(c,x-7,y-34,14,16,2,ST2,0)
    for x in range(x0+120,int(xe),260):
        y=f(x)-10;rr(c,x-34,y-90,68,90,4,ST,5);rr(c,x-14,y-62,28,34,10,INK,0)
        for j in range(3): rr(c,x-34+j*26,y-106,16,18,2,ST,4)
def s0(t,l,D):
    a,c=canvas();starbg(c,t,6);tf=TL[0]['s'][1]
    c.save();ell(c,540,1960,900,520,hx('9a9a9e'),0)
    random.seed(3)
    for k in range(12): x=random.uniform(0,1080);y=random.uniform(1480,1900);ell(c,x,y,random.uniform(30,80),random.uniform(10,24),hx('7d7d82'),0)
    c.restore()
    globe(c,540,760,230,-1.9+l*.05,.25)
    c.set_dash([14,12]);line(c,[(540,1450),(540,1020)],6,(1,1,1,.6));c.set_dash([])
    tx(c,'?',650,1230,120,WH,1)
    if l>tf-.1:
        f=back((l-tf+.1)/.3);c.save();c.translate(540,760);c.rotate(-.15);c.scale(f,f)
        rr(c,-300,-90,600,180,20,(*RD,.92),10);tx(c,'FALSO',0,50,140,WH,1,sh=False);c.restore()
    lab(c,'¿SE VE DESDE LA LUNA?',540,250,64,YE,1)
    return a
def s1(t,l,D):
    a,c=canvas();land(c,t,l*40);wall(c,l*40,prog=ease(l/2.5))
    n=int(21196*ease((l-.3)/2.2))
    lab(c,f'{n:,} KM'.replace(',','.'),540,250,80,YE,1)
    tx(c,'(ilustración)',880,1250,34,INK,.6,sh=False)
    return a
def s2(t,l,D):
    a,c=canvas();starbg(c,t,4);R=330
    globe(c,540,780,R,-2.0+l*.08,.4)
    g=ease((l-.2)/1.3)*.53
    c.new_path();c.arc(540,780,R+40,-pi/2,-pi/2+2*pi*g);c.set_source_rgb(*YE);c.set_line_width(18);c.set_line_cap(1);c.stroke()
    c.new_path();c.arc(540,780,R+40,-pi/2+2*pi*g,3*pi/2);c.set_source_rgba(1,1,1,.25);c.set_line_width(8);c.stroke()
    tx(c,'40.075 km',540,1215,40,WH,.8,sh=False)
    lab(c,'MÁS DE MEDIA VUELTA',540,250,66,YE,ease(l/.3))
    return a
SEG=[[(140,520),(330,600),(420,560)],[(500,640),(640,590),(760,650)],[(780,560),(930,610)],[(180,820),(300,760),(460,800)],[(560,880),(700,820),(900,860)],[(380,980),(560,1030)]]
SC_=['e8344a','2f7bd8','2fb573','ff9a3d','9a5ad8','e8b83a']
def mapbg(c):
    vg(c,[(0,'efe0bd'),(1,'e2cc9e')])
    for k in range(6):
        c.new_path();c.move_to(-20,420+k*130)
        for x in range(-20,1121,40): c.line_to(x,420+k*130+18*sin(x/90+k))
        c.set_source_rgba(.5,.38,.2,.12);c.set_line_width(3);c.stroke()
def s3(t,l,D):
    a,c=canvas();mapbg(c);tm=ct_(3,'Son')
    for k,s in enumerate(SEG):
        f=ease((l-tm+.3-k*.25)/.4)
        if f>0: line(c,s,26,INK);line(c,s,16,(*hx(SC_[k]),1));
        if f>0:
            for p in s: ell(c,p[0],p[1],10*f,10*f,hx(SC_[k]),4)
    yr=int(lerp(-700,1644,ease((l-tm)/3)))
    tx(c,f'{-yr} a. C.' if yr<0 else f'{yr} d. C.',540,1220,64,INK,ease((l-tm)/.3),sh=False)
    lab(c,'MUCHOS MUROS',540,250,72,YE,1)
    return a
def s4(t,l,D):
    a,c=canvas();mapbg(c);te=ct_(4,'unió')
    g=ease((l-te+.1)/.9)
    for k,s in enumerate(SEG):
        line(c,s,26,INK);line(c,s,16,hx(SC_[k]) if g<1 else hx('8a785e'))
    J_=[(SEG[0][-1],SEG[1][0]),(SEG[1][-1],SEG[2][0]),(SEG[3][-1],SEG[4][0]),(SEG[0][0],SEG[3][0])]
    for p,q in J_:
        if g>0: line(c,[p,lp(p,q,g)],26,INK);line(c,[p,lp(p,q,g)],16,YE)
    tx(c,'Primer emperador',540,1150,52,INK,ease((l-1.5)/.4),sh=False)
    lab(c,'220 a. C.',540,250,84,YE,back(l/.4))
    return a
def tower(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s)
    rr(c,-150,-420,300,420,6,BR,7)
    for j in range(5): rr(c,-160+j*68,-470,52,56,4,BR,6)
    rr(c,-40,-320,80,120,40,INK,0);rr(c,-40,-160,80,160,40,INK,0)
    for r in range(14):
        for q in range(5): line(c,[(-150,-r*30),(150,-r*30)],2,(0,0,0,.25))
    c.restore()
def bricks(c,x0,y0,w,h,bw=150,bh=64,mortar=hx('e8e0cc')):
    c.save();c.rectangle(x0,y0,w,h);c.clip();Rc(c,x0,y0,w,h,(*mortar,1))
    random.seed(9)
    for r in range(int(h/bh)+1):
        off=(r%2)*bw/2
        for q in range(-1,int(w/bw)+2):
            col=[v*random.uniform(.85,1.05) for v in BR];rr(c,x0+q*bw+off+6,y0+r*bh+6,bw-12,bh-12,6,col,0)
    c.restore()
def s5(t,l,D):
    a,c=canvas();land(c,t)
    c.save();c.translate(0,0);rr(c,-40,1000,1160,300,0,BR,7);c.restore()
    for j in range(12): rr(c,-30+j*100,950,60,60,4,BR,6)
    tower(c,540,1060,1.25*(.9+.1*ease(l/.6)))
    tx(c,'1368 – 1644',540,1250,56,WH,ease((l-1.8)/.4))
    lab(c,'DINASTÍA MING',540,250,74,YE,back(l/.4))
    return a
def s6(t,l,D):
    a,c=canvas();bricks(c,0,0,1080,1920);ta=ct_(6,'llevaba')
    vg(c,[(0,'00000000'[:6]),(1,'000000')]) if 0 else None
    c.set_source_rgba(0,0,0,.35);c.paint()
    if l>ta-.3:
        g=back((l-ta+.3)/.4);c.save();c.translate(360,820);c.scale(g,g)
        c.new_path();c.arc(0,0,170,0,pi);c.close_path();fs(c,hx('3a7ab8'),7)
        random.seed(2)
        for k in range(60): ell(c,random.uniform(-150,150),random.uniform(-40,8),14,7,(1,1,.97),2,random.uniform(0,pi))
        c.restore();tx(c,'arroz',360,1060,48,WH,g)
        g2=back((l-ta-.4)/.4)
        if g2>0:
            tx(c,'+',540,840,100,YE,g2)
            c.save();c.translate(740,820);c.scale(g2,g2);poly(c,[(-110,-90),(110,-90),(90,110),(-90,110)],hx('dcdcd4'),7);ell(c,0,-90,110,22,hx('f4f4ee'),6);c.restore();tx(c,'cal',740,1060,48,WH,g2)
    lab(c,'MEZCLA CON ARROZ',540,250,66,YE,ease(l/.3))
    return a
def s7(t,l,D):
    a,c=canvas();starbg(c,t,8);ti=ct_(7,'Desde la Luna')
    if l<ti:
        globe(c,540,780,300,-1.9+l*.1,.25);lab(c,'¿DESDE EL ESPACIO?',540,250,66,YE,1)
    else:
        k=l-ti;r=lerp(300,26,ease(k/1.2));x=lerp(540,540,0);globe(c,540,lerp(780,640,ease(k/1.2)),r,-1.9,.25)
        ell(c,540,2000,1000,700,hx('9a9a9e'),0)
        n=int(384400*ease((k-.2)/1.4));lab(c,f'{n:,} KM'.replace(',','.'),540,250,74,YE,1)
        if k>1.6: f=back((k-1.6)/.3);c.save();c.translate(540,900);c.scale(f,f);rr(c,-280,-70,560,140,20,(*RD,.92),8);tx(c,'IMPOSIBLE',0,38,92,WH,1,sh=False);c.restore()
    return a
def s8(t,l,D):
    a,c=canvas();te=ct_(8,'estrecha')
    random.seed(5);vg(c,[(0,'a8936a'),(1,'8f7a55')])
    for k in range(120): ell(c,random.uniform(0,1080),random.uniform(0,1920),random.uniform(20,90),random.uniform(10,50),(*hx(random.choice(['9c8660','b49e74','7d6a48','a28b62'])),.7),0,random.uniform(0,3))
    pts=[(x,780+120*sin(x/160)+40*sin(x/53)) for x in range(-20,1101,20)]
    line(c,pts,3,(*hx('b8a47e'),.9))
    if l>te-.2:
        g=ease((l-te+.2)/.5);X,Y=540,780+120*sin(540/160)+40*sin(540/53);R_=200
        c.save();c.new_path();c.arc(X,Y,R_*g,0,2*pi);c.clip();c.translate(X,Y);c.scale(5,5);c.translate(-X,-Y)
        vg(c,[(0,'a8936a'),(1,'8f7a55')]);line(c,pts,3,ST);c.restore()
        c.new_path();c.arc(X,Y,R_*g,0,2*pi);c.set_source_rgb(*WH);c.set_line_width(12);c.stroke()
        line(c,[(X+R_*.72*g,Y+R_*.72*g),(X+R_*1.3*g,Y+R_*1.3*g)],30,WH)
    lab(c,'DESDE LA ÓRBITA',540,250,72,YE,ease(l/.3))
    tx(c,'(ilustración)',880,1250,34,WH,.7,sh=False)
    return a
def s9(t,l,D):
    a,c=canvas();vg(c,[(0,'2a2430'),(1,'15121a')]);tv=ct_(9,'viñeta')
    g=ease((l-tv+.4)/.6)
    if g<1:
        c.save();c.translate(540,lerp(760,560,ease(l/2)));c.push_group()
        poly(c,[(0,-260),(70,-120),(70,150),(-70,150),(-70,-120)],hx('eeeeee'),7,False);ell(c,0,-40,34,34,hx('4aa0e8'),6)
        poly(c,[(-70,60),(-140,190),(-70,150)],RD,6);poly(c,[(70,60),(140,190),(70,150)],RD,6)
        for k in range(3): ell(c,-30+k*30,200+20*sin(t*20+k),18,50,hx('ffb43a'),0)
        c.pop_group_to_source();c.paint_with_alpha(1-g);c.restore()
    c.save();c.translate(540,780);c.rotate(-.04);c.scale(lerp(.6,1,g),lerp(.6,1,g));c.push_group()
    rr(c,-380,-430,760,800,8,hx('efe6cf'),7)
    for k in range(8): line(c,[(-330,215+k*20),(lerp(330,100,k%2),220+k*22)],5,(0,0,0,.25))
    rr(c,-330,-380,660,560,4,hx('fbf5e4'),5)
    ell(c,180,-260,70,70,hx('d8d8d0'),5);ell(c,160,-280,14,14,hx('b0b0a8'),0)
    ell(c,-170,0,110,110,hx('cfd8dc'),5);line(c,[(-250,-20),(-110,30),(-90,-40)],8,INK)
    c.set_dash([12,10]);line(c,[(130,-220),(-80,-60)],5,INK);c.set_dash([])
    text(c,'1932',0,-300,64,INK);c.pop_group_to_source();c.paint_with_alpha(g);c.restore()
    lab(c,'UN MITO ANTIGUO',540,250,70,YE,ease(l/.3))
    tx(c,'(ilustración)',880,1250,34,WH,.7,sh=False)
    return a
def s10(t,l,D):
    a,c=canvas();land(c,t,l*30);wall(c,l*30);tq=ct_(10,'atreverías')
    tp=TL[10]['s'][1]
    if l<tp: W='NO SE VE DESDE LA LUNA'
    elif l<tq-.1: W='21.196 KM A PIE'
    else: W='¿TE ATREVERÍAS?'
    lab(c,W,540,250,64,YE,1)
    return a
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10];CY=[1400]*11
frame=mkframe(J,SC,CY)
