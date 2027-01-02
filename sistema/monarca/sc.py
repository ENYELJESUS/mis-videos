import sys;sys.path[:0]=['/home/claude']
from cm import *
J=json.load(open('/home/claude/monarca/tl.json'));TL=J['tl'];T=J['T']
WH=(1,1,1);OR=hx('f28a1a');OR2=hx('d8640e');BK=hx('1a1210');GN=hx('2f6a3a');GN2=hx('1c4a28')
def ilu(c): tx(c,'(ilustración)',880,1240,32,WH,.7,sh=True)
def capi(i,w):
    for a,b,s in J['cap']:
        if a>=TL[i]['a']-.01 and w in s.replace('*',''): return a-TL[i]['a']
    return 0
def wing(c,pts,col):
    poly(c,pts,BK,0,sm=True)
    cx=sum(p[0] for p in pts)/len(pts);cy=sum(p[1] for p in pts)/len(pts)
    c.save();c.translate(cx,cy);c.scale(.8,.8);c.translate(-cx,-cy);poly(c,pts,col,0,sm=True);c.restore()
    for p in pts[1:-1]: line(c,[(0,0),(lerp(0,p[0],.85),lerp(0,p[1],.85))],5,(*BK,.9))
    for j,p in enumerate(pts):
        if j%1==0: ell(c,p[0]*.93,p[1]*.93,5,5,(1,1,1,.95),0)
def bfly(c,x,y,s,t=0,rot=0,sp=9,ph=0):
    f=.25+.75*abs(cos(t*sp+ph))
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    for sg in(-1,1):
        c.save();c.scale(sg*f,1)
        wing(c,[(4,-6),(40,-70),(110,-92),(150,-80),(130,-40),(60,-4)],OR)
        wing(c,[(4,4),(70,6),(110,40),(90,88),(40,80),(6,30)],OR2)
        c.restore()
    ell(c,0,0,9,46,BK,0);ell(c,0,-48,11,11,BK,0)
    line(c,[(-3,-55),(-24,-100)],3,BK);line(c,[(3,-55),(24,-100)],3,BK);ell(c,-24,-100,5,5,BK,0);ell(c,24,-100,5,5,BK,0)
    c.restore()
def sky(c,t,a='5aa8e0',b='d8eef8'):
    vg(c,[(0,a),(1,b)],0,1300);g=C.LinearGradient(0,1240,0,1920);g.add_color_stop_rgb(0,*hx('2a5a30'));g.add_color_stop_rgb(1,*hx('0e2414'));c.rectangle(0,1240,1080,680);c.set_source(g);c.fill();r=random.Random(3)
    for j in range(5):
        x=(r.uniform(-200,1100)+t*10)%1400-200;y=r.uniform(380,1100)
        for d in range(4): ell(c,x+d*55,y+8*sin(d*2),70,38,(1,1,1,.75),0)
def fir(c,x,y,h,col=GN2,bf=0,t=0,seed=0):
    w=h*.36;line(c,[(x,y),(x,y-h*.15)],max(4,h*.05),hx('4a3020'))
    for k in range(5):
        yy=y-h*.12-k*h*.18;ww=w*(1-k*.17);P(c,[(x-ww,yy),(x,yy-h*.32),(x+ww,yy)],(*col,1))
    if bf:
        r=random.Random(seed)
        for j in range(int(60*bf)):
            k=r.random();yy=y-h*.15-k*h*.8;ww=w*(1-k*.85);xx=x+r.uniform(-ww,ww)*.9
            ell(c,xx,yy,h*.018,h*.03,(*r.choice([OR,OR2,hx('f0a030')]),1),0,rot=r.uniform(-.5,.5))
def mountains(c,y=1250,col='3a5a4a'):
    P(c,[(-50,y),(120,y-420),(300,y-250),(520,y-560),(760,y-300),(930,y-470),(1130,y-200),(1130,y+700),(-50,y+700)],(*hx(col),1))
    P(c,[(430,y-440),(520,y-560),(610,y-440),(560,y-470),(520,y-430),(480,y-470)],(1,1,1,.85))
def forest(c,y,t,bf=0,n=14,seed=2):
    r=random.Random(seed)
    for j in range(n):
        x=r.uniform(-40,1120);h=r.uniform(280,480);fir(c,x,y+r.uniform(0,120),h,GN2 if j%2 else GN,bf,t,j+seed)
LK=2.0
def mp(lon,lat): return ((lon+128)*15.4,420+(58-lat)*15.4)
def namap(c):
    vg(c,[(0,'2a6fa8'),(1,'1a4a78')])
    for o in cache('lnd',lands):
        xs=[p[0] for p in o]
        if max(xs)<-140 or min(xs)>-40: continue
        pts=[mp(a,b) for a,b in o[::2]]
        c.new_path();c.move_to(*pts[0]);[c.line_to(*p) for p in pts[1:]];c.close_path();c.set_source_rgb(*hx('7fb26a'));c.fill_preserve();c.set_source_rgb(*hx('4a7a40'));c.set_line_width(3);c.stroke()
ROUTE=[(-76,46),(-82,42),(-90,37),(-96,32),(-99,27),(-100.3,19.6)]
def route_pt(k):
    n=len(ROUTE)-1;u=cl(k)*n;i=min(int(u),n-1);f=u-i
    a=mp(*ROUTE[i]);b=mp(*ROUTE[i+1]);return lp(a,b,f),math.atan2(b[1]-a[1],b[0]-a[0])
def s0(t,l,D):
    a,c=canvas();sky(c,t);forest(c,1250,t,0,10,5);k=ease(l/D)
    z=lerp(1.25,1,ease(l/2));bfly(c,540+60*sin(l*1.3),720+30*sin(l*2.1),2.6*z,t,.08*sin(l))
    lab(c,'MILES DE KM',540,250,80,YE,1);return a
def s1(t,l,D):
    a,c=canvas();namap(c);tk=capi(1,'pasar de');k=ease((l-tk+.2)/(D-tk-.4))
    pts=[route_pt(j/60)[0] for j in range(61)]
    for j in range(0,int(60*k),2): ell(c,pts[j][0],pts[j][1],6,6,YE,0)
    (x,y),an=route_pt(k);bfly(c,x,y,.45,t,an-pi/2+pi,12)
    ell(c,*mp(-76,46),12,12,WH,5);ell(c,*mp(-100.3,19.6),12,12,hx('ff4a3a'),5)
    tx(c,'Canadá',mp(-76,46)[0]+70,mp(-76,46)[1]-40,40,WH,1);tx(c,'México',mp(-100.3,19.6)[0]+150,mp(-100.3,19.6)[1]+10,40,WH,1)
    lab(c,f'{int(4800*k):,} km'.replace(',','.') if l>tk-.2 else 'MONARCA',540,250,80,YE,1);return a
def s2(t,l,D):
    a,c=canvas();sky(c,t,'3a88d0','c8e4f4');forest(c,1250,t,0,12,8);tk=capi(2,'A veces');k=ease((l-tk+.2)/1.6)
    for j in range(5): c.new_path();c.arc(460,1180-j*150-30*k,60+j*16,0,2*pi);c.set_source_rgba(1,.85,.6,.18);c.set_line_width(5);c.stroke()
    y=lerp(1050,520,k);bfly(c,460+120*sin(l*2),y,.7,t,.3*cos(l*2),6)
    if l>tk-.2:
        line(c,[(900,1180),(900,lerp(1180,460,k))],8,YE);line(c,[(870,1180),(930,1180)],8,YE)
        lab(c,'1 km',900,lerp(1180,460,k)-50,44,YE,1)
    lab(c,'80 KM AL DÍA',540,250,78,YE,1);ilu(c);return a
def s3(t,l,D):
    a,c=canvas();sky(c,t,'f0a040','fbe0a0');X,Y=760,620
    for j in range(12):
        an=j*pi/6+t*.3;line(c,[(X+150*cos(an),Y+150*sin(an)),(X+220*cos(an),Y+220*sin(an))],12,(1,.95,.5))
    ell(c,X,Y,120,120,hx('fff0a0'),0);glow(c,X,Y,300,(1,.9,.5),.5)
    bfly(c,340,950,1.0,t,-.5,8)
    arrow(c,420,880,620,720,14,WH,ease((l-.5)/.5))
    lab(c,'BRÚJULA: EL SOL',540,250,70,YE,1);ilu(c);return a
def s4(t,l,D):
    a,c=canvas();vg(c,[(0,'1a3a2a'),(1,'0e2418')]);te=capi(4,'Ella puede')
    f1=ease((l-.2)/.5);rr(c,120,560,760,70,20,(1,1,1,.15),0);rr(c,120,560,max(40,760*.12*f1),70,20,hx('9ad0f0'),5)
    tx(c,'Padres: unas semanas',540,520,44,WH,1)
    if l>te-.2:
        f2=ease((l-te+.2)/1.2);rr(c,120,820,760,70,20,(1,1,1,.15),0);rr(c,120,820,max(40,760*f2),70,20,OR,5)
        tx(c,'Ella: hasta 8 meses',540,780,44,YE,1);bfly(c,120+760*f2,855,.35,t,pi/2,10)
    bfly(c,540,1080,1.0,t,0,6)
    lab(c,'8 VECES MÁS',540,250,76,YE,1);return a
def s5(t,l,D):
    a,c=canvas();vg(c,[(0,'1a3a2a'),(1,'0e2418')])
    for j in range(4):
        f=back((l-.2-j*.35)/.35);x=180+j*240;y=720
        if f>0:
            c.save();c.translate(x,y);c.scale(f,f);bfly(c,0,0,.7 if j<3 else 1.0,t,0,8,j);c.restore()
            tx(c,f'{j+1}ª',x,y+150,52,YE if j==3 else WH,1)
    if l>1.8:
        k=ease((l-1.8)/.6);arrow(c,900,900,900,900+260*k+1,18,YE,k);tx(c,'AL SUR',900,1230,40,YE,k)
    lab(c,'SUPERGENERACIÓN',540,250,70,YE,1);return a
def s6(t,l,D):
    a,c=canvas();vg(c,[(0,'1a3a2a'),(1,'0e2418')]);tn=capi(6,'Ella');N=['Bisabuela','Abuela','Madre','Ella']
    for j in range(4):
        f=ease((l-.3-j*.5)/.4);y=460+j*200
        if f>0:
            bfly(c,330,y,.55,t,0,7,j);tx(c,N[j],640,y+16,52,YE if j==3 else WH,f)
            if j<3: line(c,[(330,y+70),(330,y+130)],6,(1,1,1,.5*f))
    if l>tn-.2:
        lab(c,'¡NUNCA HA IDO!',700,1180-20,46,YE,ease((l-tn+.2)/.4))
    lab(c,'4 GENERACIONES',540,250,72,YE,1);return a
def s7(t,l,D):
    a,c=canvas();sky(c,t,'6ab0e0','e0f0f8');mountains(c,1250);k=ease((l-.5)/1.5)
    forest(c,1250,t,0,10,3)
    line(c,[(960,1250),(960,lerp(1250,700,k))],8,YE);line(c,[(930,1250),(990,1250)],8,YE)
    lab(c,f'{int(3000*k):,} m'.replace(',','.'),880,lerp(1250,700,k)-50,44,YE,1)
    bfly(c,lerp(-80,520,ease(l/D)),lerp(600,760,ease(l/D)),.5,t,.9,10)
    lab(c,'CENTRO DE MÉXICO',540,250,70,YE,1);ilu(c);return a
def s8(t,l,D):
    a,c=canvas();sky(c,t,'8ab8d8','e8f0f4');z=lerp(1,1.18,ease(l/D));c.save();c.translate(540,900);c.scale(z,z);c.translate(-540,-900)
    f=ease((l-.3)/1.5);forest(c,1280,t,f,9,11);fir(c,540,1320,900,GN,f*2.2,t,99);c.restore()
    r=random.Random(4)
    for j in range(14):
        x=(r.uniform(0,1080)+l*r.uniform(-60,60))%1080;y=r.uniform(420,1150)+20*sin(t*2+j);bfly(c,x,y,.18,t,r.uniform(-.6,.6),12,j)
    lab(c,'MILLONES',540,250,84,YE,1);lab(c,'en los oyameles',540,375,44,WH,1);ilu(c);return a
def s9(t,l,D):
    a,c=canvas();vg(c,[(0,'1a3a2a'),(1,'0e2418')]);tp=capi(9,'más')
    f1=ease((l-.3)/.8);f2=ease((l-1.2)/1.0)
    for x,v,lbl,f,col in((330,1.79,'2024-25',f1,(.6,.75,.7)),(750,2.93,'2025-26',f2,OR)):
        h=200*v*f;rr(c,x-110,1150-h,220,max(4,h),12,col,5);tx(c,lbl,x,1210,40,WH,1)
        if f>.02: tx(c,f'{v*f:.2f} ha'.replace('.',','),x,1150-h-24,46,WH,1)
    if l>tp-.2: lab(c,'+64 %',540,430,80,YE,back((l-tp+.2)/.4))
    lab(c,'HECTÁREAS OCUPADAS',540,250,64,YE,1);return a
def s10(t,l,D):
    a,c=canvas();sky(c,t,'e06a40','f8c080');mountains(c,1250,'4a4a5a');forest(c,1250,t,.6,10,3)
    tq=TL[10]['s'][1];bfly(c,540+80*sin(l*1.2),740+30*sin(l*2),lerp(1.6,1.2,ease(l/D)),t,.08*sin(l))
    if l>tq-.2: lab(c,'?',900,560,130,YE,back((l-tq+.2)/.4))
    lab(c,'¿CÓMO LO SABE?' if l>tq-.1 else 'UN BOSQUE NUNCA VISTO',540,250,64,YE,1);ilu(c);return a
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10];CY=[1400]*11
frame=mkframe(J,SC,CY)
