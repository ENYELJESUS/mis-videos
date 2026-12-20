from ship import *
NC=['16304a','12283f','0e2135','0a1a2b','071321']
def st(i): return TL[i]['s'],TL[i]['e']
def s0(c,l,D):
    vg(c,[(0,'1d2a4d'),(.35,'b4577a'),(.55,'f39a5a'),(.66,'ffd58a')],0,1500); glow(c,700,1040,620,(1,.85,.5),.85); ell(c,700,1050,92,92,(1,.94,.75),0)
    for i in range(6): ell(c,(i*260+l*9)%1500-200,520+i*67,190,16,(1,.8,.7,.25),0)
    z=1+.05*l/D; c.save(); c.translate(540,1150); c.scale(z,z); c.translate(-540,-1150)
    x=lerp(330,560,l/D); 
    for q in(-215,-95,25): smoke(c,x+(q-10)*1.12,1150-252*1.12,l+q,1.0,(.2,.14,.2))
    put_ship(c,'day',x,1152+3*sin(l),1.12,.004*sin(l*.9)); c.restore()
    sea(c,1170,l,['c46a55','8f4a58','5d3a58','3a2a4c','221c3a'],8)
    for i in range(26): yy=1185+i*14; random.seed(i); Rc(c,700-60-i*3+30*sin(l*2+i),yy,random.uniform(40,130)+i*3,4,(1,.85,.55,.5*(1-i/26)))
    k=ease((l-.5)/1.2); tx(c,'TITANIC',540,430,190,(1,.96,.88),k,SE); line(c,[(540-330*k,480),(540+330*k,480)],4,(1,.9,.7,k)); tx(c,'1912',540,570,78,(1,.9,.7),ease((l-1.2)/1),SE)
def s1(c,l,D):
    s,e=st(1); vg(c,[(0,'7f97a8'),(.6,'d5cdb8'),(.8,'e6d3ac')],0,1500)
    for i in range(9): Rc(c,-60+i*140,900-(i*53)%120,90,500,(.42,.42,.46,.55)); Rc(c,-30+i*140,800-(i*53)%120,16,140,(.42,.42,.46,.55))
    z=lerp(1.5,1,ease(l/3.0)); c.save(); c.translate(540,1000); c.scale(z,z); c.translate(-540,-1000)
    def G(c):
        for x in range(40,1080,125):
            line(c,[(x,600),(x,1190)],9,hx('5c4a44')); 
            for y in range(620,1180,70): line(c,[(x,y),(x+125,y+70)],3,hx('6d5850')); line(c,[(x+125,y),(x,y+70)],3,hx('6d5850'))
        for y in(600,700): line(c,[(-60,y),(1140,y)],11,hx('5c4a44'))
        for x in(200,620,930): line(c,[(x,600),(x,520),(x+95,490)],8,hx('5c4a44')); line(c,[(x+90,492),(x+90,580)],3,hx('5c4a44'))
    blit(c,cache('gan',lambda:surf(1080,1300,G))); put_ship(c,'day',540,1120,.98)
    Rc(c,-300,1168,1700,1200,(*hx('8a7558'),1)); 
    for x in range(20,1080,75): P(c,[(x,1168),(x+40,1168),(x+50,1200),(x-10,1200)],(*hx('5a4632'),1))
    for i in range(13): pers(c,30+i*87+14*sin(l*1.1+i*2),1245+(i*37)%40,.62,(.2,.17,.16),3)
    c.restore()
    k=ease((l-s[1])/1.3)
    if k>0:
        a,b=48,1032; m=lerp(a,b,k); line(c,[(a,790),(m,790)],9,(1,1,1)); line(c,[(a,760),(a,820)],9,(1,1,1)); line(c,[(m,760),(m,820)],9,(1,1,1)); rr(c,310,625,460,145,20,(.08,.1,.14,.8*k),0); tx(c,f'{int(269*k)} m',540,745,130,(1,.86,.35))
    f=ease((l-s[1]-2.3)/.6)
    if f>0:
        for i in range(2):
            w=105/269*984; x=48+i*(w+14); y=1330; c.save(); c.translate(x+w/2,y+70); c.scale(f,f); c.translate(-w/2,-70); rr(c,0,0,w,140,6,hx('3f9a4a'),0); c.rectangle(8,8,w-16,124); c.move_to(w/2,8); c.line_to(w/2,132); c.new_sub_path(); c.arc(w/2,70,26,0,2*pi); c.rectangle(8,40,44,60); c.rectangle(w-52,40,44,60); c.set_source_rgb(1,1,1); c.set_line_width(4); c.stroke(); c.restore()
def land():
    w=json.load(open('package/land-50m.json')); sx,sy=w['transform']['scale']; tx_,ty=w['transform']['translate']; A=[]
    for a in w['arcs']:
        x=y=0;o=[]
        for p in a: x+=p[0];y+=p[1];o.append((x*sx+tx_,y*sy+ty))
        A.append(o)
    R=[]
    for g in w['objects']['land']['geometries']:
        for pol in (g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]):
            o=[]
            for i in pol[0]: o+= A[i] if i>=0 else A[~i][::-1]
            if max(p[0] for p in o)-min(p[0] for p in o)>300: o=[(p[0]+360 if p[0]<-60 else p[0],p[1]) for p in o]
            xs=[p[0] for p in o]; ys=[p[1] for p in o]
            if max(xs)>-105 and min(xs)<45 and max(ys)>5 and min(ys)<82 and (max(xs)-min(xs)>.15): R.append(o)
    return R
MC=cos(49*pi/180)
def s2(c,l,D):
    s,e=st(2); R=cache('land',land); k=ease((l-e[1]-.1)/1.5) 
    z=math.exp(lerp(math.log(112),math.log(19.5),k)); cx,cy=lerp(-4.6,-38,k),lerp(50.6,46,k)
    M=lambda o,a:(540+(o-cx)*MC*z,860-(a-cy)*z)
    vg(c,[(0,'2b5c78'),(1,'173a52')])
    for g in range(-100,40,10 if k>.5 else 2): x=M(g,0)[0]; line(c,[(x,0),(x,1920)],1.5,(1,1,1,.1))
    for g in range(0,86,10 if k>.5 else 2): y=M(0,g)[1]; line(c,[(0,y),(1080,y)],1.5,(1,1,1,.1))
    c.new_path()
    for o in R:
        lx=None
        for i,(a,b) in enumerate(o):
            x,y=M(a,b)
            if i==0: c.move_to(x,y); lx=(x,y)
            elif abs(x-lx[0])+abs(y-lx[1])>2: c.line_to(x,y); lx=(x,y)
        c.close_path()
    c.set_source_rgb(*hx('e2cf9f')); c.fill_preserve(); c.set_source_rgb(*hx('6b5330')); c.set_line_width(3); c.set_line_join(1); c.stroke()
    SO,SP,CH_,LE,QU,FA,HU,NY=(-1.35,50.85),(-1.0,50.55),(-1.6,49.72),(-5.7,49.6),(-8.25,51.78),(-10,51.2),(-50,41.8),(-73.9,40.5)
    rt=[SO,SP,CH_,LE,QU,FA]; seg=[math.dist(rt[i],rt[i+1]) for i in range(5)]; tot=sum(seg)
    u=ease((l-s[0]-1.9)/(e[1]-s[0]-1.9))*tot; pts=[M(*SO)]; pos=SO
    for i in range(5):
        f=cl(u/seg[i]); pos=lp(rt[i],rt[i+1],f); pts.append(M(*pos)); u-=seg[i]
        if f<1: break
    line(c,pts,9,hx('c22f2a'))
    if k>0:
        q=ease((l-e[1]-.7)/(D-e[1]-1.0)); n=40; pp=[(lerp(FA[0],NY[0],i/n),lerp(FA[1],NY[1],i/n)+3.2*sin(pi*i/n)) for i in range(n+1)]
        for i in range(0,n,2): line(c,[M(*pp[i]),M(*pp[i+1])],6,(*hx('c22f2a'),.35+.65*(i/n<q)))
    def pin(p,n,dx,dy,t0,col='c22f2a',al=1):
        f=back((l-t0)/.35) if l>t0 else 0
        if f<=0: return
        x,y=M(*p); ell(c,x,y,17*f,17*f,(1,1,1),0); ell(c,x,y,11*f,11*f,hx(col),0); c.select_font_face(F,0,1); c.set_font_size(44); w=c.text_extents(n)[2]+36; X=cl(x+dx,w/2+14,1066-w/2); rr(c,X-w/2,y+dy-46,w,64,12,(.08,.13,.2,.88*al),0); tx(c,n,X,y+dy,44,(1,1,1),al,sh=False)
    h=1-ease(k*5)
    if h>.05: pin(SO,'Southampton',60,-50,s[0]+1.5,al=h); pin(CH_,'Cherburgo',60,86,s[1]+.5,al=h); pin(QU,'Queenstown',40,-50,s[1]+1.5,al=h)
    if k>.5: pin(NY,'Nueva York',40,90,e[1]+.7); pin(SO,'Southampton',-60,-40,e[1]+.7)
    if k<.3: x,y=M(*pos); c.save(); c.translate(x,y+4); c.scale(-.11,.11); c.scale(1/S0,1/S0); blit(c,ship('day'),-OX*S0,-OY*S0,1-k*3.2); c.restore()
    f=ease((l-s[0])/.5); rr(c,190,170,700,130,18,(.08,.13,.2,.85*f),0); tx(c,'10 ABRIL 1912',540,262,82,(1,.86,.35),f)
def room(c,y,h,cls,l,on):
    c.save(); rr(c,40,y,1000,h,18,(0,0,0),0); c.rectangle(40,y,1000,h); c.clip()
    B=y+h-50
    if cls==1:
        grad(c,40,y,1000,h,hx('7a4a26'),hx('b87a3c'))
        for i in range(6): rr(c,70+i*168,y+110,128,h-250,10,hx('8f5a2e'),0); rr(c,84+i*168,y+124,100,h-278,8,hx('c99450'),0)
        glow(c,540,y+120,480,(1,.9,.6),.8); line(c,[(540,y),(540,y+60)],6,hx('e8c060'))
        for a in range(-4,5): ell(c,540+a*34,y+80+abs(a)*-5+20,9,14,(1,.97,.8),0); line(c,[(540,y+60),(540+a*34,y+96-abs(a)*5)],3,hx('e8c060'))
        Rc(c,40,B,1000,60,(*hx('7a1f2a'),1)); 
        for i,(x,ht,w) in enumerate(((150,1,0),(230,2,1),(390,1,0),(465,2,1),(690,2,1),(770,1,0),(910,1,0))): pers(c,x+6*sin(l*1.3+i),B+14,3.0,(.09,.05,.08),ht,w)
    else:
        grad(c,40,y,1000,h,hx('4a545a'),hx('6a7270'))
        for x in range(60,1040,58): line(c,[(x,y),(x,B)],3,(0,0,0,.2))
        line(c,[(40,y+36),(1040,y+36)],16,hx('8a9494')); glow(c,540,y+110,330,(1,.85,.5),.45); ell(c,540,y+80,14,18,(1,.93,.7),0)
        for x in(60,800):
            for yy in(y+150,y+300): rr(c,x,yy,220,26,5,hx('7a5a3a'),0); rr(c,x+6,yy-22,208,24,10,hx('b8ab94'),0)
            for xx in(x,x+208): Rc(c,xx,y+90,12,h-130,(*hx('5a422a'),1))
        Rc(c,40,B,1000,60,(*hx('3a3026'),1))
        for i,(x,ht,w,z) in enumerate(((340,3,0,2.9),(420,0,1,2.8),(480,3,0,1.9),(610,0,1,2.8),(665,0,0,1.6),(745,3,0,3))): pers(c,x+5*sin(l*1.1+i),B+14,z,(.06,.07,.09),ht,w)
        for x in(330,560,700): rr(c,x-34,B-28,74,48,6,hx('8a5f38'),0); line(c,[(x-14,B-28),(x-14,B+20)],4,hx('4a3018')); line(c,[(x+20,B-28),(x+20,B+20)],4,hx('4a3018'))
    if on<1: c.set_source_rgba(0,0,0,.72*(1-on)); c.paint()
    c.restore(); rr(c,40,y,260,70,14,hx('ffdb59') if cls==1 else hx('cfd8dc'),0); tx(c,'1ª CLASE' if cls==1 else '3ª CLASE',170,y+52,46,(.1,.1,.14),1,sh=False)
def s3(c,l,D):
    s,e=st(3); vg(c,[(0,'0f1c30'),(1,'08101e')]); k=ease((l-s[0])/1.6); tx(c,f'{int(2200*k):,}'.replace(',','.')+'+',540,290,200,(1,.86,.35)); tx(c,'PERSONAS A BORDO',540,370,56)
    room(c,430,480,1,l,ease((l-s[1]+.2)/.4)*(1-.75*ease((l-s[2]+.1)/.4))); room(c,950,480,3,l,ease((l-s[2]+.1)/.4))
def night(c,l,y=1120):
    vg(c,[(0,'03060f'),(.6,'0a1730'),(1,'14294a')],0,y); blit(c,stars(),-60-l*2,0)
def rad(c,x,y,l):
    for i in range(4): k=(l*.7+i/4)%1; c.new_path(); c.arc(x,y,40+k*420,-2.5,-.65); c.set_source_rgba(.6,.85,1,.6*(1-k)); c.set_line_width(7); c.stroke()
def s4(c,l,D):
    s,e=st(4); night(c,l); fast=ease((l-s[1])/1.2); x=lerp(440,600,l/D)
    for q in(-215,-95,25): smoke(c,x+(q-10)*1.1,1120-252*1.1,l*1.6+q,1,(.16,.17,.22))
    put_ship(c,'lit',x,1122,1.1); glow(c,x-30,1010,560,(1,.8,.45),.16)
    sea(c,1140,l,NC,7,sp=1+1.6*fast); [Rc(c,x-340+i*45+10*sin(l*3+i),1160+(i%5)*22,26,4,(1,.8,.45,.35)) for i in range(15)]
    for i in range(int(14*fast)): yy=1150+(i*47)%330; xx=1200-((l*900+i*333)%1500); line(c,[(xx,yy),(xx+150,yy)],4,(.8,.9,1,.3))
    if fast<1: rad(c,x+330*1.1,1120-305*1.1,l) if l<s[1] else None
    for i in range(3):
        t0=s[0]+1.1+i*.75; f=back((l-t0)/.3) if l>t0 else 0
        if f>0: c.save(); c.translate(300+i*240,330+i*115); c.rotate((-.07,.05,-.04)[i]); c.scale(f,f); rr(c,-210,-80,420,160,8,hx('efe3c0'),0); Rc(c,-210,-80,420,34,(*hx('b8432e'),1)); tx(c,'RADIO · 14 ABRIL',0,-54,24,(1,1,1),1,sh=False); tx(c,'AVISO DE HIELO',0,28,46,(.15,.12,.1),1,sh=False); c.restore()
    if fast>0:
        c.save(); c.translate(540,720); c.restore(); tx(c,'≈ 22 NUDOS (41 km/h)',540,1430,60,(1,.86,.35),fast)
def berg(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s)
    P(c,[(-210,0),(-185,-120),(-120,-190),(-95,-300),(-30,-390),(20,-330),(60,-350),(120,-210),(175,-150),(220,0)],(*hx('8fb4cc'),1)); P(c,[(-30,-390),(20,-330),(10,-180),(50,0),(-120,0),(-60,-170)],(*hx('c8e0ee'),1)); P(c,[(60,-350),(120,-210),(175,-150),(220,0),(110,0),(90,-180)],(*hx('5f86a3'),1)); P(c,[(-210,0),(-185,-120),(-120,-190),(-130,-60),(-150,0)],(*hx('b0cfe0'),1)); P(c,[(-210,0),(220,0),(150,170),(20,240),(-130,150)],(.35,.6,.75,.35)); c.restore()
def clock(c,x,y,r,h,m,al=1):
    c.save(); c.translate(x,y); ell(c,0,0,r,r,hx('e9dcb8'),0); c.new_path(); c.arc(0,0,r,0,2*pi); c.set_source_rgb(*hx('b8862e')); c.set_line_width(16); c.stroke()
    for i in range(12): a=i*pi/6; line(c,[(r*.8*sin(a),-r*.8*cos(a)),(r*.9*sin(a),-r*.9*cos(a))],6,(.15,.12,.1))
    for a,L,w in(((h%12+m/60)*pi/6,.5,13),(m*pi/30,.74,8)): line(c,[(0,0),(r*L*sin(a),-r*L*cos(a))],w,(.12,.1,.1))
    ell(c,0,0,10,10,(.7,.1,.1),0); c.restore()
def s5(c,l,D):
    s,e=st(5); hit=s[2]+.35; sh=10*math.exp(-max(0,l-hit)*1.6)*(l>hit); c.translate(sh*sin(l*61),sh*sin(l*47))
    night(c,l); f=ease((l-1.6)/2.6); z=1+.18*ease((l-s[1])/2.5); c.save(); c.translate(620,1100); c.scale(z,z); c.translate(-620,-1100)
    # proa a la derecha = vemos estribor: el iceberg pasa por delante, en el lado de camara
    k=ease((l-s[0])/(hit-s[0])); x=lerp(150,470,k)+45*cl((l-hit)/2.4); bx=lerp(1010,890,k)
    glow(c,bx,900,420,(.55,.75,.95),.28*f);
    for q in(-215,-95,25): smoke(c,x+(q-10)*.98,1130-252*.98,l+q,.9,(.16,.17,.22))
    put_ship(c,'lit',x,1132,.98,-.012*ease((l-s[1])/1)*(1-cl(l-hit))+.02*sin(l*9)*math.exp(-max(0,l-hit))*(l>hit)); glow(c,x,1030,480,(1,.8,.45),.14)
    c.push_group(); berg(c,bx+25,1150,lerp(.72,.95,k)); c.pop_group_to_source(); c.paint_with_alpha(f)
    if l>hit:
        random.seed(5)
        for i in range(46):
            g=l-hit; vx,vy,r=random.uniform(-330,230),random.uniform(-520,-60),random.uniform(5,20); yy=1070+vy*g+520*g*g
            if yy<1170: P(c,[(850+vx*g-r,yy),(850+vx*g,yy-r),(850+vx*g+r,yy+r*.6)],(.85,.95,1,1))
    c.restore(); sea(c,1150,l,NC,7)
    a=ease((l-s[0]+.3)/.5); 
    if a>0: clock(c,540,400,lerp(0,165,back((l-s[0]+.3)/.4)),11,40); tx(c,'23:40',540,690,110,(1,.86,.35),a)
    if l>hit: c.set_source_rgba(1,1,1,.7*math.exp(-(l-hit)*7)); c.paint()
def s6(c,l,D):
    s,e=st(6); vg(c,[(0,'050a16'),(.36,'0d1c36')],0,1700); blit(c,stars(9,200,760)); tl=.055*ease((l-s[2])/3); WL=900
    vg2=C.LinearGradient(0,WL,0,1920); vg2.add_color_stop_rgb(0,*hx('1c5474')); vg2.add_color_stop_rgb(1,*hx('04101e')); c.set_source(vg2); c.rectangle(0,WL,1080,1100); c.fill()
    c.save(); c.translate(540,WL+30*ease((l-s[2])/3)); c.rotate(tl); c.scale(1.02,1.02); c.save(); c.scale(1/S0,1/S0); blit(c,ship('lit'),-OX*S0,-OY*S0); c.restore()
    # corte: 16 compartimentos ampliados
    hp=[(-470,-60),(488,-60),(478,10),(455,50),(-452,50)]; c.new_path(); c.move_to(*hp[0]); [c.line_to(*p) for p in hp[1:]]; c.close_path(); c.save(); c.clip(); Rc(c,-520,-70,1040,130,(*hx('d9c9a0'),.95*ease((l-.3)/.6)))
    w=958/16
    for i in range(16):
        x=488-(i+1)*w
        if i<4: f=ease((l-s[1]-.9-i*.45)/.8)*.75
        elif i==4: f=ease((l-s[2]-.2)/.8)*.8
        else: f=0
        if l>s[2] and i<5: f=min(1,f+.25*ease((l-s[2]-.8)/1.5))
        if f>0: hh=110*f; col=hx('2f7fb8') if i<4 else hx('d23a34'); c.new_path(); c.move_to(x,60); [c.line_to(x+j*w/6,50-hh+3*sin(l*5+j+i)) for j in range(7)]; c.line_to(x+w,60); c.close_path(); c.set_source_rgba(*col,.92); c.fill()
        line(c,[(x,-70),(x,60)],4,(.25,.2,.16)); 
    c.restore(); c.new_path(); c.move_to(*hp[0]); [c.line_to(*p) for p in hp[1:]]; c.close_path(); c.set_source_rgba(.95,.9,.75,ease((l-.3)/.6)); c.set_line_width(4); c.stroke()
    g=ease((l-s[0]-.4)/1.6)
    for i in range(6):
        if g>i/6: x=470-i*46; line(c,[(x,28),(x-32,32+3*sin(i*4))],7,hx('ff5a3c')); glow(c,x-16,30,44,(1,.3,.15),.5+.3*sin(l*8))
    for i in range(16):
        q=1 if i<(4 if l<s[2]+.2 else 5) and l>s[1]+.9+min(i,3)*.45 else 0; x=488-(i+.5)*w; tx(c,str(i+1),x,-72+0,26,(1,.86,.35) if q else (.8,.85,.9),1)
    c.restore(); c.set_source_rgba(.1,.35,.5,.28); c.rectangle(0,WL,1080,1100); c.fill(); line(c,[(x,WL+5*sin(x*.02+l*2)) for x in range(-20,1120,20)],5,(.7,.9,1,.7))
    for i in range(24): k=(l*.35+i*.137)%1; ell(c,1000-(i*43)%420,1010+k*-90+(i*71)%140,5,5,(.8,.95,1,.5*(1-k)),0)
    a=ease((l-s[1])/.5); n=int(sum(l>s[1]+.9+i*.45 for i in range(4))+(l>s[2]+.2)); red=l>s[2]+.2
    if a>0: tx(c,f'{n}',540,1270,250,hx('ff5a4a') if red else (1,.86,.35),a); tx(c,'COMPARTIMENTOS INUNDADOS',540,1350,50,(1,1,1),a); tx(c,'LÍMITE SUPERADO' if red else 'LÍMITE PARA FLOTAR: 4',540,1425,50,hx('ff8a7a') if red else (.7,.85,.95),a)
def s7(c,l,D):
    s,e=st(7); night(c,l,1250); k=l-s[0]
    for i in range(20):
        f=back((k-.25-i*.06)/.25) if k>.25+i*.06 else 0
        if f>0: bote(c,150+(i%5)*195,260+(i//5)*92,.78*f,0)
    tx(c,'20 BOTES',540,180,92,(1,.86,.35),ease(k/.4))
    q=ease((l-s[0]-2.3)/.9); n=20
    if q>0:
        tx(c,'1.178 plazas para unas 2.200 personas',540,650,48,(1,1,1),q)
        for i in range(n): on=i<n*q*.53 and i<11; pers(c,95+i*47,770,1.25,hx('ffd45a') if on else (.33,.38,.47))
    # costado del barco con bote bajando
    P(c,[(-60,860),(420,860),(440,1500),(-60,1500)],(*hx('12151c'),1)); Rc(c,-60,850,490,26,(*hx('8a8676'),1))
    for j in range(3):
        for i in range(5): x=30+i*82; ell(c,x,950+j*110,17,17,(1,.85,.5),0); glow(c,x,950+j*110,44,(1,.8,.4),.4)
    by=lerp(930,1235,ease(l/(D-.3))); rt=.05*sin(l*1.5)
    line(c,[(420,850),(560,800),(560,by-30)],8,hx('8a8676')); line(c,[(420,850),(860,800),(860,by-30)],8,hx('8a8676')); bote(c,710,by,1.75,5,4,rt)
    sea(c,1290,l,NC,8)
    bote(c,960-l*6,1330+4*sin(l*1.4),.8,4,7); bote(c,250+l*5,1365+4*sin(l*1.2+1),.7,3,8)
def s8(c,l,D):
    s,e=st(8); night(c,l,1180); SL=1130; off=s[0]+1.5; br=s[0]+1.8; end=e[0]
    z=1.08; c.save(); c.translate(540,1130); c.scale(z,z); c.translate(-540,-1130)
    fl=1 if l<off-.5 else (int(l*17)%3>0)*1 if l<off else 0; m='lit' if fl else 'dark'
    if l<br: a=lerp(.13,.2,l/br); put_ship(c,m,470,SL-18,.98,a,px=-60)
    else:
        g=l-br; B=ease(g/2.2); put_ship(c,'dark',470+40*B,SL-18+lerp(0,560,B*B if B<1 else 1),.98,.2+.75*B,clip=(-60,None),px=-60,al=1)
        L=end+.5-br; d=ease((g-.15)/.5)*(1-ease((g-.7)/1.3)); up=ease((g-.7)/(L*.42)); sk=ease((g-L*.5)/(L*.5)); a=.2*(1-d)-.02*d; a=lerp(a,1.2,up); put_ship(c,'dark',470,SL-10+430*sk**1.5+30*up,.98,a,clip=(None,-60),px=-60)
        if g<1.2:
            random.seed(2)
            for i in range(30): vx,vy=random.uniform(-200,260),random.uniform(-330,-40); ell(c,470+vx*g,SL-70+vy*g+300*g*g,4,4,(1,.7,.3,1-g/1.2),0)
        for i in range(26): k=(l*.6+i*.17)%1; r=(14+36*k)*(1-ease((l-end-.6)/1.5)); ell(c,470+(i*61)%190-60,SL+10-30*k,r+.1,r*.4+.1,(.8,.9,1,.25*(1-k)),0)
    c.restore(); sea(c,1150,l,['0c1c30','0a182a','081323','060f1c','040a14'],6,sp=.7)
    for i in range(5): x=(90,260,850,960,700)[i]; bote(c,x+3*l,1215+(i*41)%110+3*sin(l+i),.5,5,i,0,(.5,.52,.56),(.3,.33,.4))
    a=ease((l-s[0]+.2)/.5)*(1-ease((l-s[1]+.3)/.5)); tx(c,'2:20',540,420,190,(1,.86,.35),a); tx(c,'15 de abril de 1912',540,500,52,(1,1,1),a)
    b=ease((l-s[1])/.9); c.set_source_rgba(0,0,.02,.45*b); c.paint(); tx(c,'≈ 1.500',540,760,240,(1,1,1),b,SE); tx(c,'vidas perdidas',540,860,76,(.85,.88,.95),b,SE)
def s9(c,l,D):
    s,e=st(9); vg(c,[(0,'2b4468'),(.45,'c98a94'),(.75,'ffd9a8')],0,1150); glow(c,300,1090,560,(1,.85,.6),.8); ell(c,300,1100,70,70,(1,.95,.8),0)
    berg(c,130,1110,.35); berg(c,930,1105,.28); x=lerp(760,640,l/D)
    def f(c):
        c.scale(2,2); c.translate(320,200); P(c,[(-300,-62),(300,-58),(288,-10),(262,20),(-268,20),(-292,-30)],(.1,.1,.12,1)); Rc(c,-300,-66,600,8,(.92,.9,.85,1)); Rc(c,-180,-92,330,28,(.94,.92,.87,1)); Rc(c,-150,-108,260,18,(.94,.92,.87,1))
        P(c,[(-30,-108),(14,-108),(8,-190),(-34,-190)],(*hx('c8402e'),1)); P(c,[(-33,-172),(9,-172),(8,-190),(-34,-190)],(.08,.08,.1,1)); [line(c,[(q,-60),(q-4,-195)],4,hx('8a6238')) for q in(-235,-130,130,225)]
        for q in range(-170,145,14): Rc(c,q,-84,7,10,(1,.88,.55,1))
        for q in range(-270,280,17): ell(c,q,-38,2.6,2.6,(1,.88,.55),0)
    cs=cache('car',lambda:surf(1280,480,f)); smoke(c,x-12,1120-190*1.15,l,.9,(.35,.3,.33),wind=1)
    c.save(); c.translate(x,1120); c.scale(-1.15/2,1.15/2); blit(c,cs,-640,-400); c.restore(); tx(c,'CARPATHIA',x,1060,0.1)
    sea(c,1140,l,['b57f80','7f6a80','56587a','38466a','243355'],7)
    for i in range(7): bote(c,(110,330,560,820,240,690,960)[i]+l*(8 if i<3 else -6),(1185,1230,1205,1245,1330,1340,1310)[i]+4*sin(l*1.5+i),(.5,.6,.5,.62,.85,.9,.75)[i],5+i%3,i,.03*sin(l*1.3+i))
    a=ease((l-s[0]-1.6)/.6); tx(c,'≈ 700',540,420,210,(1,.96,.85),a,SE); tx(c,'supervivientes',540,510,74,(1,.94,.85),a,SE)
def wreck(c,al=1):
    def f(c):
        c.translate(60,620); g=lambda h,a=1:(*hx(h),a)
        P(c,[(0,60),(40,-250),(330,-236),(520,-270),(800,-215),(1000,-160),(1060,-40),(1080,60)],g('2d3a38')); P(c,[(40,-250),(330,-236),(520,-270),(800,-215),(1000,-160),(1006,-140),(800,-190),(520,-245),(330,-212),(38,-226)],g('55605a'))
        P(c,[(40,-250),(0,60),(60,60),(84,-244)],g('3d4b47'))
        P(c,[(560,-262),(790,-216),(800,-290),(720,-330),(580,-320)],g('36433f')); P(c,[(600,-318),(700,-326),(715,-380),(610,-372)],g('2c3835')); line(c,[(350,-236),(700,-345)],12,hx('4a564f'))
        random.seed(4)
        for i in range(34): x=30+i*8+(i%3)*2; line(c,[(x+20,-252),(x+20,-285)],3,hx('6a756c'))
        line(c,[(44,-286),(330,-272)],4,hx('6a756c'))
        for j in range(3):
            for i in range(16): x=110+i*55; y=-170+j*62+max(0,i-9)*9; ell(c,x,y,10,10,(.03,.06,.08),0)
        for i in range(150): x=random.uniform(20,1040); y=random.uniform(-230,30); L=random.uniform(15,90); line(c,[(x,y),(x+random.uniform(-4,4),min(y+L,55))],random.uniform(2,7),(*hx(random.choice(['9a5a30','7a4426','b06a38','59422c'])),random.uniform(.25,.6)))
        for i in range(46): x=random.uniform(20,900); y=-236+random.uniform(-6,10); line(c,[(x,y),(x,y+random.uniform(15,60))],5,(*hx('b0703c'),.5))
        ell(c,160,-150,16,24,hx('2a3330'),0); line(c,[(160,-160),(160,-90)],10,hx('6b4a30')); line(c,[(130,-95),(190,-95)],12,hx('6b4a30'))
        P(c,[(-60,80),(60,20),(300,46),(560,22),(860,44),(1180,10),(1180,120),(-60,120)],g('2a322e'))
    return cache('wr',lambda:surf(1260,740,f))
def deep(c,l,seed=1,n=70):
    random.seed(seed)
    for i in range(n): x=(random.uniform(0,1080)+l*random.uniform(4,16))%1080; y=(random.uniform(0,1920)+l*random.uniform(10,34))%1920; r=random.uniform(1,3.6); ell(c,x,y,r,r,(.75,.9,.95,random.uniform(.1,.5)),0)
def wscene(c,l,vis,zoom=1,sw=0):
    vg(c,[(0,'020912'),(.6,'06202c'),(1,'04141c')]); 
    c.save(); c.translate(540,1150); c.scale(zoom,zoom); c.translate(-540,-1150); P(c,[(-300,1230),(1400,1215),(1400,2300),(-300,2300)],(*hx('26302c'),1)); blit(c,wreck(c),-60,640); c.set_operator(C.OPERATOR_ADD); glow(c,540+sw,980,620,(.32,.42,.36),.75*vis); c.set_operator(C.OPERATOR_OVER)
    random.seed(8)
    for i in range(40): ell(c,random.uniform(-100,1200),random.uniform(1260,1800),random.uniform(8,40),random.uniform(3,9),(.1,.13,.12,.7),0)
    c.restore()
    lx=540+sw; g=C.RadialGradient(lx,950,120,lx,980,900); g.add_color_stop_rgba(0,.01,.05,.08,1-vis); g.add_color_stop_rgba(.55,.01,.05,.08,.28+.72*(1-vis)); g.add_color_stop_rgba(1,.005,.03,.05,.97); c.set_source(g); c.paint()
def s10(c,l,D):
    s,e=st(10); t1=s[1]-.2
    if l<t1:
        vg(c,[(0,'6fb1d8'),(.6,'d8edf5')],0,1200); P(c,[(-60,760),(1140,760),(1140,1350),(-60,1350)],(*hx('1d2c44'),1)); Rc(c,-60,745,1200,30,(*hx('f2efe6'),1))
        for j in range(3):
            for i in range(9): ell(c,70+i*120,880+j*110,20,20,hx('ffe9b0'),0)
        n=0
        for i in range(8):
            f=back((l-s[0]-1.3-i*.2)/.3) if l>s[0]+1.3+i*.2 else 0
            if f>0: x=160+(i%4)*253; y=(700,540)[i//4]; bote(c,x,y,1.15*f,7,i,0,hx('ff8a2a')); 
        sea(c,1270,l,['2f7fa8','276c94','1f5a80','17496b','103853'],8); f=ease((l-s[0]-1.2)/.5); tx(c,'BOTES PARA TODOS',540,350,96,hx('12305a'),f,sh=False); 
        ell(c,540,200,52*f+.1,52*f+.1,hx('2fb573'),0)
        if f>.5: line(c,[(516,202),(534,222),(568,180)],13,(1,1,1))
    else:
        q=l-t1; R=e[2]+.1-t1; k=ease((q-1.0)/(R-1.0)); dep=int(round(3800*k/10)*10)
        if k<.80:
            d=k/.8; a=lambda u,v:tuple(lerp(hx(u)[i],hx(v)[i],min(1,d*1.15)) for i in range(3)); g=C.LinearGradient(0,0,0,1920); g.add_color_stop_rgb(0,*a('3fa0c4','020a12')); g.add_color_stop_rgb(1,*a('0d4a68','010508')); c.set_source(g); c.paint()
            random.seed(6)
            for i in range(60): y=(random.uniform(0,1920)-k*9000*random.uniform(.6,1.2))%1920; r=random.uniform(2,8); ell(c,random.uniform(0,1080),y,r,r,(.8,.95,1,.35),0)
            if d<.5:
                for i in range(6): P(c,[(100+i*170,0),(190+i*170,0),(60+i*190,1500),(-100+i*190,1500)],(1,1,1,.07*(1-2*d)))
        else: wscene(c,l,ease((k-.8)/.2),1.0)
        al=1-ease((k-.86)/.14)
        if al>0: # sonda
            x,y=600+20*sin(l),800; P(c,[(x-40,y+30),(x+40,y+30),(x+260,y+640),(x-260,y+640)],(1,1,.8,.13*al*ease(k*3))); line(c,[(x,y-50),(x-20,-50)],4,(.9,.9,.8,.6*al)); rr(c,x-95,y-50,190,86,24,(*hx('f0b52e'),al),0); rr(c,x-80,y+20,160,22,8,(.15,.17,.2,al),0); [ell(c,x+j,y+42,11,9,(1,1,.85,al),0) for j in(-50,0,50)]
        tx(c,'1985',540,250,130,(1,.86,.35),ease(q/.5)*(1-ease((q-2.3)/.5)),SE)
        a=ease((q-1.0)/.5); b=ease((q-2.5)/.5); line(c,[(110,400),(110,1400)],8,(1,1,1,.45*a)); 
        for i in range(5): line(c,[(110,400+i*250),(145,400+i*250)],6,(1,1,1,.6*a))
        ell(c,110,400+1000*k,20,20,(1,.86,.35,a),0); tx(c,f'{dep:,}'.replace(',','.')+' m',600,470,170,(1,1,1),a)
def s11(c,l,D):
    s,e=st(11); wscene(c,l,1,1.0+.14*l/D,260*sin(l*.35-.8)); deep(c,l)
    a=ease((l-e[2]-.2)/1.0); c.set_source_rgba(0,0,0,.45*a); c.paint(); tx(c,'TITANIC',540,600,180,(1,.96,.88),a,SE); line(c,[(540-320*a,650),(540+320*a,650)],3,(1,.9,.7,a)); tx(c,'En memoria de las víctimas',540,735,58,(.9,.92,.96),a,SE); tx(c,'15 de abril de 1912',540,815,52,(1,.86,.5),a,SE)
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11]
_k={}
def caption(c,t):
    for i,(a,b,s) in enumerate(J['cap']):
        nx=J['cap'][i+1][0] if i+1<len(J['cap']) else 1e9
        if a<=t<min(b,nx):
            if i not in _k:
                def f(k):
                    L=s.split('|'); k.select_font_face(F,0,1); k.set_font_size(66); m=max(k.text_extents(q)[2] for q in L); z=min(70,66*950/m)
                    for j,q in enumerate(L): text(k,q,540,130+(j-(len(L)-1)/2)*z*1.2+z*.35,z,(1,1,1),(.02,.03,.06),16)
                _k[i]=surf(1080,260,f)
            blit(c,_k[i],0,1450,cl((t-a)/.1+.2)); return
def frame(t):
    su=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(su)
    i=max(j for j in range(12) if TL[j]['a']<=t+1e-3); l=t-TL[i]['a']; D=TL[i]['d']; c.save(); SC[i](c,l,D); c.restore(); blit(c,vign())
    d=1 if i==0 and 0 else min(l/.28, (D-l)/(.28 if i<11 else 1.2)); 
    if i in(10,) and abs(l-(TL[10]['s'][1]-.2))<.2: d=min(d,abs(l-(TL[10]['s'][1]-.2))/.2)
    if i==0: d=max(d,.0) if l>.05 else .2
    if i==10 and D-l<.28 or i==11 and l<.28: d=1
    if d<1: c.set_source_rgba(0,0,0,1-cl(d)); c.paint()
    caption(c,t); return su
