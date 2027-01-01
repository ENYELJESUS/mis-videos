import sys;sys.path[:0]=['/home/claude']
from cm import *
J=json.load(open('/home/claude/salto/tl.json'));TL=J['tl'];T=J['T'];ct_=ctf(J)
WH=(1,1,1);RK=hx('6a4a44');RK2=hx('3e2a2a');GR=hx('2f7a3a');GR2=hx('1a4a24')
def ilu(c): tx(c,'(ilustración)',880,1240,32,WH,.7,sh=True)
def capi(i,w):
    for a,b,s in J['cap']:
        if a>=TL[i]['a']-.01 and w in s.replace('*',''): return a-TL[i]['a']
    return 0
def sky(c,k=0):
    vg(c,[(0,'5aa8e0'),(1,'d8eef8')],0,1100)
    r=random.Random(3)
    for j in range(5):
        x=(r.uniform(-200,1100)+k*8)%1400-200;y=r.uniform(330,650)
        for d in range(4): ell(c,x+d*55,y+8*sin(d*2),70,38,(1,1,1,.8),0)
def tepui(c,x0=-60,x1=760,top=420,bot=1180,t=0):
    pts=[(x0,bot),(x0,top+30),(x0+80,top),(x1-60,top-6),(x1,top+20),(x1+20,top+120),(x1-10,top+260),(x1+40,top+420),(x1+10,top+600),(x1+70,bot)]
    poly(c,pts,RK,8)
    for j in range(6):
        y=top+60+j*110;line(c,[(x0+20,y),(x1-30+20*sin(j),y+6)],5,(*RK2,.55))
    c.new_path();c.move_to(x0,top+4)
    for k in range(18): c.line_to(x0+80+k*(x1-140-x0)/17,top-14-10*sin(k*1.7))
    c.line_to(x1-50,top+4);c.close_path();c.set_source_rgb(*GR2);c.fill()
def fall(c,x,top,bot,t,mist=1,w=60):
    c.save()
    g=C.LinearGradient(0,top,0,bot);g.add_color_stop_rgba(0,1,1,1,.95);g.add_color_stop_rgba(.7,1,1,1,.75);g.add_color_stop_rgba(1,1,1,1,.15)
    c.new_path();c.move_to(x-w/2,top);c.curve_to(x-w/2,top+200,x-w,bot-200,x-w*1.8,bot);c.line_to(x+w*1.8,bot);c.curve_to(x+w,bot-200,x+w/2,top+200,x+w/2,top);c.close_path();c.set_source(g);c.fill()
    for j in range(10):
        yy=top+((t*260+j*97)%(bot-top));k=(yy-top)/(bot-top);ww=lerp(w/2,w*1.6,k)
        line(c,[(x-ww*.6+j*3%ww,yy),(x-ww*.6+j*3%ww,yy+50)],4,(.85,.92,1,.7))
    for j in range(14):
        a=j*.9+t*.4;ell(c,x+140*sin(a)*mist,bot-30-40*cos(a*1.3),150*mist,70*mist,(1,1,1,.32*mist),0)
    c.restore()
def jungle(c,y=1150):
    g=C.LinearGradient(0,y,0,1920);g.add_color_stop_rgb(0,*hx('2f7a3a'));g.add_color_stop_rgb(1,*hx('0e2a14'));c.rectangle(0,y,1080,1920-y);c.set_source(g);c.fill()
    r=random.Random(9)
    for j in range(40):
        x=r.uniform(-40,1120);yy=y+r.uniform(-30,120);s=r.uniform(40,90)
        ell(c,x,yy,s,s*.8,(*[v*r.uniform(.8,1.2) for v in GR],1),0)
def scene(c,t,mist=1):
    sky(c,t);tepui(c);fall(c,600,414,1150,t,mist);jungle(c)
def plane(c,x,y,s,rot=0,t=0,prop=True):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    bd=hx('c0c6cc');
    line(c,[(-40,40),(-60,80)],8,INK);line(c,[(40,40),(55,80)],8,INK);ell(c,-60,82,14,14,INK,0);ell(c,55,82,14,14,INK,0)
    c.new_path();c.move_to(-180,0);c.curve_to(-120,-20,60,-40,140,-20);c.line_to(150,30);c.curve_to(60,45,-120,20,-180,10);c.close_path();fs(c,bd,6)
    poly(c,[(-190,-50),(-150,-5),(-180,8)],bd,6)
    rr(c,-110,-62,230,22,10,hx('d64a3a'),6)
    rr(c,40,-28,60,22,6,hx('203040'),4)
    if prop: ell(c,160,5,8,60*abs(sin(t*40))+6,(.2,.2,.2,.7),0)
    c.restore()
def s0(t,l,D):
    a,c=canvas();z=lerp(1.15,1,ease(l/2.5));c.save();c.translate(600,900);c.scale(z,z);c.translate(-600,-900)
    scene(c,t,lerp(.6,1.3,cl(l/D)));c.restore()
    lab(c,'SE VUELVE NIEBLA',540,250,70,YE,1);ilu(c);return a
def s1(t,l,D):
    a,c=canvas();vg(c,[(0,'05081a'),(1,'10183a')]);blit(c,stars(4,300,1920),0,0,.6)
    tm=capi(1,'La cascada')
    rot=lerp(-20,-62,ease(l/2))*pi/180;globe(c,540,780,360,rot,lerp(0,-.1,ease(l/2)))
    k=ease((l-1.2)/.5)
    if k>0:
        ell(c,540,780-36,22*k,22*k,hx('ff4a3a'),6);tx(c,'Venezuela',540,700-20,44,WH,k)
    lab(c,'LA MÁS ALTA DEL MUNDO' if l>tm-.1 else 'SALTO ÁNGEL',540,250,64,YE,1);return a
def eiffel(c,x,y,h,col):
    w=h*.45
    poly(c,[(x-w/2,y),(x-w*.08,y-h),(x+w*.08,y-h),(x+w/2,y),(x+w*.3,y),(x,y-h*.3),(x-w*.3,y)],hx('9a8a7a'),5)
    line(c,[(x-w*.33,y-h*.32),(x+w*.33,y-h*.32)],max(3,h/40),col);line(c,[(x-w*.18,y-h*.62),(x+w*.18,y-h*.62)],max(3,h/50),col)
def s2(t,l,D):
    a,c=canvas();sky(c,t);jungle(c,1200);tn=capi(2,'tres')
    base=1200;px=800/979;k=ease((l-.2)/1.5)
    tepui(c,-60,420,base-979*px,base,t);fall(c,340,base-979*px,base,t,.6,36)
    line(c,[(470,base),(470,base-979*px*k)],8,YE);line(c,[(450,base-979*px),(490,base-979*px)],8,(*YE,k))
    lab(c,f'{int(979*k)} m',470,base-979*px*k-50,44,YE,1)
    for j in range(3):
        f=ease((l-tn+.2-j*.35)/.4)
        if f>0: c.save();c.translate(0,-(1-f)*60);c.push_group();eiffel(c,760,base-j*330*px,330*px,hx('3a3a4a'));c.pop_group_to_source();c.paint_with_alpha(f);c.restore()
    lab(c,'979 METROS',540,250,72,YE,1);return a
def s3(t,l,D):
    a,c=canvas();sky(c,t);tepui(c);fall(c,600,414,1150,t,.7);jungle(c)
    k=ease((l-.3)/1.2);top=414;fb=414+(1150-414)*807/979
    line(c,[(760,top),(760,lerp(top,fb,k))],10,YE);line(c,[(735,top),(785,top)],10,YE)
    if k>.98: line(c,[(735,fb),(785,fb)],10,YE)
    lab(c,f'{int(807*k)} m',880,lerp(top,fb,k)*.5+top*.5,44,YE,1)
    lab(c,'UN SOLO SALTO',540,250,72,YE,1);ilu(c);return a
def s4(t,l,D):
    a,c=canvas();sky(c,t);tm=capi(4,'como')
    tepui(c,60,1020,560,1150,t);fall(c,720,554,1150,t,.6,40);jungle(c)
    arrow(c,260,420,400,540,14,YE,ease((l-1)/.5))
    if l>tm-.3:
        f=back((l-tm+.3)/.5);c.save();c.translate(800,440);c.scale(f or .001,f or .001)
        rr(c,-110,-20,220,26,8,hx('b07a4a'),6);line(c,[(-85,6),(-85,90)],14,INK);line(c,[(85,6),(85,90)],14,INK);c.restore()
    lab(c,'TEPUY',540,250,80,YE,1);lab(c,'cima plana',540,375,42,WH,1);ilu(c);return a
def s5(t,l,D):
    a,c=canvas();z=lerp(1.0,1.1,cl(l/D));c.save();c.translate(600,700);c.scale(z,z);c.translate(-600,-700);scene(c,t,1.1);c.restore()
    c.set_source_rgba(0,0,.05,.35);c.paint()
    f=ease((l-1)/.6);lab(c,'KEREPAKUPAI MERÚ',540,760,70,WH,f)
    lab(c,'NOMBRE PEMÓN',540,250,72,YE,1);return a
def s6(t,l,D):
    a,c=canvas();scene(c,t,.8);k=cl(l/D)
    plane(c,lerp(-200,1250,k),lerp(640,520,k),.9,-.08,t)
    lab(c,'1933',540,250,84,YE,1);lab(c,'Jimmie Angel la sobrevuela',540,375,42,WH,1);ilu(c);return a
def s7(t,l,D):
    a,c=canvas();sky(c,t);tb=capi(7,'Pero')
    c.rectangle(0,1000,1080,920);c.set_source_rgb(*RK);c.fill();c.save();c.translate(540,1100);c.scale(1.6,1.6);c.translate(-540,-1100);tepui(c,-300,1400,760,1400,t);c.restore()
    k=ease(l/max(.1,tb-.2))
    if l<tb: plane(c,lerp(1250,560,k),lerp(420,640,k),.9,lerp(.2,0,k),t)
    else:
        f=ease((l-tb)/.6);plane(c,560,640+20*f,.9,lerp(0,.55,f),t,prop=f<.5)
        ell(c,610,720,180,26,(*hx('4a3020'),.9),0)
    lab(c,'1937',540,250,84,YE,1);lab(c,'aterriza en la cima',540,375,42,WH,1);ilu(c);return a
def s8(t,l,D):
    a,c=canvas();sky(c,t);tepui(c,-60,900,520,1180,t);jungle(c,1180)
    plane(c,300,480,.45,.55,t,False)
    tk=capi(8,'Tardaron');k=ease((l-tk+.2)/(D-tk-.3))
    pts=[(360+80*sin(u*9),520+u*640) for u in [j/40 for j in range(41)]];n=int(41*k)
    for j in range(0,n,2): ell(c,pts[j][0],pts[j][1],7,7,YE,0)
    d=max(1,min(11,int(11*k)+1)) if l>tk-.2 else 0
    if d: lab(c,f'DÍA {d}',760,700,60,WH,1)
    lab(c,'NO VOLVIÓ A VOLAR' if d==0 else '11 DÍAS A PIE',540,250,66,YE,1);ilu(c);return a
def s9(t,l,D):
    a,c=canvas();tc=capi(9,'Ahora')
    if l<tc-.2:
        sky(c,t);tepui(c,-60,900,520,1180,t);jungle(c,1180);plane(c,300,480,.45,.55,t,False)
        y=int(lerp(1937,1970,ease(l/(tc-.4))));lab(c,str(y),760,720,90,YE,1)
        lab(c,'33 AÑOS ARRIBA',540,250,70,YE,1)
    else:
        vg(c,[(0,'7ab8e8'),(1,'e8f4fa')],0,1150);c.rectangle(0,1100,1080,820);c.set_source_rgb(*hx('7a7a72'));c.fill()
        rr(c,380,920,320,200,10,hx('d8d0c0'),7);line(c,[(540,920),(540,800)],24,INK);line(c,[(540,920),(540,800)],14,hx('a8a8a8'))
        plane(c,540,740,.95,0,t,False)
        lab(c,'CIUDAD BOLÍVAR',540,250,70,YE,1);lab(c,'frente al aeropuerto',540,375,42,WH,1)
    ilu(c);return a
def s10(t,l,D):
    a,c=canvas();tq=TL[10]['s'][1];z=lerp(1,1.15,cl(l/D))
    c.save();c.translate(600,500);c.scale(z,z);c.translate(-600,-500);scene(c,t,1.2);c.restore()
    if l>tq-.2: lab(c,'?',900,560,130,YE,back((l-tq+.2)/.4))
    lab(c,'¿TE ASOMARÍAS?' if l>tq-.1 else 'CASI 1 KM DE CAÍDA',540,250,66,YE,1);ilu(c);return a
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10];CY=[1400]*11
frame=mkframe(J,SC,CY)
