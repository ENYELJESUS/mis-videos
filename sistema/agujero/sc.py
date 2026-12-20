import sys;sys.path[:0]=['/home/claude/bh'];sys.path+=['/home/claude/ti']
from ship import * 
import eng,cv2,numpy as np
J=json.load(open('/home/claude/bh/tl.json'));TL=J['tl'];T=J['T'];YE=(1,.84,.25);J['cap'][0][0]=0.0
def ct_(i,w):
    for a,b,s in J['cap']:
        if a>=TL[i]['a']-.01 and w in s.replace('*',''): return a-TL[i]['a']
    raise KeyError(w)
def cs(a): return C.ImageSurface.create_for_data(memoryview(a).cast("B"),C.FORMAT_ARGB32,a.shape[1],a.shape[0],a.shape[1]*4)
def astro(t,pose=0,face=0):
    a=np.zeros((760,560,4),np.uint8);c=C.Context(cs(a));c.translate(280,0);W_=hx('eef2f7');G=hx('b9c4d2');w=sin(t*7)*14
    def li(p,wd): line(c,p,wd+12,INK);line(c,p,wd,W_)
    arms=[((-150,250+w),(-195,330-w)),((150,250-w),(195,330+w))] if pose==0 else [((-165,215+w),(-200,110-w)),((165,215-w),(200,110+w))] if pose==1 else [((-150,260),(-185,350)),((170,215),(205,110))]
    rr(c,-96,190,192,220,34,G,8)
    for (x,(e,h)) in((-78,arms[0]),(78,arms[1])): li([(x,235),e,h],54);ell(c,h[0],h[1],34,34,hx('ff8a3d'),8)
    for s_ in(-1,1): li([(s_*42,420),(s_*(52+w*.3),540),(s_*54,650)],66);rr(c,s_*54-46,640,92,66,24,hx('ff8a3d'),8)
    rr(c,-88,205,176,250,50,W_,8);rr(c,-52,285,104,74,12,G,6);ell(c,-28,312,9,9,hx('e8323c'),0);ell(c,0,312,9,9,hx('49c46a'),0);ell(c,28,312,9,9,hx('3b82e0'),0);rr(c,-36,332,72,12,5,hx('5b6b80'),0)
    ell(c,0,125,112,106,W_,8);rr(c,-82,66,164,122,56,hx('16233f'),7)
    o=13 if face==0 else 9
    for x in(-32,32): ell(c,x,118,17,19 if face!=2 else 12,(1,1,1),0);ell(c,x+2,120+(5 if face==0 else 0),8,8,(.05,.06,.1),0)
    if face==0: ell(c,0,160,13,11+3*sin(t*9),(1,.6,.6),0)
    else: c.new_path();c.arc(0,148,16,.15*pi,.85*pi);c.set_source_rgb(1,1,1);c.set_line_width(6);c.stroke()
    line(c,[(-60,86),(-38,78)],7,(1,1,1,.5));return a
def spag(a,k,H_,wm=1):
    k=max(0,k);H_=int(H_);W_=360;u=np.linspace(0,1,H_,dtype=np.float32);q=.8*min(1,k);vv=u*(1+q)-q*u*u;wd=(1-.45*min(1,k))*(1-.8*min(1,k)*u**1.1)*(1/(1+1.5*max(0,k-1)))
    s=(H_/760)/(1+2.0*k) if k else H_/760;sw=np.maximum(wd*s*1.0,.012)
    x=(np.arange(W_,dtype=np.float32)-W_/2)[None];wob=(9*k*np.sin(u*9+k*6))[:,None]*u[:,None]
    return cv2.remap(a,((x-wob)/sw[:,None]+280).astype(np.float32),np.repeat((vv*759)[:,None],W_,1).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
def pa(c,im,x,y,al=1,rot=0,tint=None):
    im=np.ascontiguousarray(im)
    if tint is not None: im=np.ascontiguousarray(np.clip(im*np.array([tint[2],tint[1],tint[0],1]),0,255).astype(np.uint8))
    c.save();c.translate(x,y);c.rotate(rot);c.set_source_surface(cs(im),-im.shape[1]/2,0);c.paint_with_alpha(al);c.restore()
def small(t,h,pose=0,face=0): a=astro(t,pose,face);w=int(h*560/760);return cv2.resize(a,(w,int(h)),interpolation=cv2.INTER_AREA)
def lab(c,s,x,y,z=46,col=(1,1,1),al=1):
    if al<=0:return
    c.select_font_face(F,0,1);c.set_font_size(z);w=c.text_extents(s)[2]+44;c.save();c.translate(x,y);c.scale(.7+.3*al,.7+.3*al);rr(c,-w/2,-z*.95,w,z*1.45,z*.35,(.03,.04,.09,.82*al),0);tx(c,s,0,z*.12,z,col,al,sh=False);c.restore()
def arrow(c,x0,y0,x1,y1,w,col,al=1):
    a=math.atan2(y1-y0,x1-x0);h=w*2.3;xe,ye=x1-h*.8*cos(a),y1-h*.8*sin(a);c.push_group()
    for e,cc in((14,INK),(0,col)):
        line(c,[(x0,y0),(xe,ye)],w+e,cc);P(c,[(x1+e*cos(a),y1+e*sin(a)),(x1-h*cos(a-.5)+e*.9*cos(a+1.6),y1-h*sin(a-.5)+e*.9*sin(a+1.6)),(x1-h*cos(a+.5)+e*.9*cos(a-1.6),y1-h*sin(a+.5)+e*.9*sin(a-1.6))],(*cc,1))
    c.pop_group_to_source();c.paint_with_alpha(al)
def sp_bg(t,dim=1): 
    v=eng._v.get('E')
    if v is None: e=eng.env()[300:1260,600:1140];v=cv2.resize(e,(1080,1920),interpolation=cv2.INTER_LINEAR);v=v/(1+.4*v);eng._v['E']=v
    o=np.empty((1920,1080,4),np.uint8);o[...,:3]=np.clip(v*255*dim,0,255);o[...,3]=255;return o
def dimi(a,k): a[...,:3]=cv2.convertScaleAbs(a[...,:3],alpha=k) if 1 else a;return a
def s0(t,l,D):
    s,e=TL[0]['s'],TL[0]['e'];z=1.0+.10*l+.55*math.exp(-l*5);a=eng.hole('A',t+3,z,0,60);c=C.Context(cs(a))
    k=cl((l-.15)/2.3);K=k**1.5*1.35;h=420+760*K;x=lerp(800,640,ease(l/2.4));y=lerp(190,330,ease(l/2.4))
    if l<s[1]-.05 or 1:
        f=1-ease((l-s[1]-.2)/.5)
        if f>0: pa(c,spag(astro(t,1,0),K,h),x,y,f,.16*sin(l*2)+.22*k)
    q=l-ct_(0,'espaguetización')
    if q>0:
        ss=back(q/.25);c.save();c.translate(540,430);c.scale(ss*.98,ss*(1.0+1.35*ease((q-.1)/1.3)));tx(c,'ESPAGUETIZACIÓN',0,0,104,YE);c.restore()
    return a
def rays():
    R_=[]
    for b in(-9,-7,-5.4,-4.2,-3.3,-2.8,-2.4,-1.5,-.5,.6,1.6,2.45,2.75,3.4,4.4,5.8,7.4,9.2):
        x,y,vx,vy=-12.,b,1.,0.;h2=b*b;p=[]
        for i in range(1500):
            r=math.hypot(x,y)
            if r<1 or r>16:break
            h=.02*min(r,2);k=-1.5*h2/r**5;vx+=k*x*h;vy+=k*y*h;x+=vx*h;y+=vy*h
            if i%6==0:p.append((x,y))
        R_.append((p,math.hypot(x,y)<1.1))
    return R_
def s1(t,l,D):
    s,e=TL[1]['s'],TL[1]['e'];L0=s[1]-.1;a=eng.hole('A',t+3,1.28+.06*l,0,90);q=l-L0;c=C.Context(cs(a))
    if q>0:
        f=ease(q/.35);c.set_source_rgba(0,0,.02,.62*f);c.paint();X,Y,S=540,800,92;glow(c,X,Y,330,(1,.55,.15),.55*f);ell(c,X,Y,S*1.0,S*1.0,(0,0,0),0);c.new_path();c.arc(X,Y,S,0,2*pi);c.set_source_rgba(1,.6,.2,f);c.set_line_width(7);c.stroke()
        for j,(p,cap) in enumerate(cache('rays',rays)):
            hd=int((max(0,q)*52+20+(j*11)%17)%(len(p)+45));pp=p[max(0,hd-45):max(0,hd)]
            if len(pp)>2:
                co=(1,.35,.25) if cap else (1,.95,.55)
                for m in range(4):
                    seg=pp[int(len(pp)*m/4):int(len(pp)*(m+1)/4)+1]
                    if len(seg)>1: line(c,[(X+u*S,Y+v_*S) for u,v_ in seg],5+m*1.6,(*co,.2+.26*m))
                if hd<len(p): glow(c,X+pp[-1][0]*S,Y+pp[-1][1]*S,34,co,.9)
    return a
def lands(): 
    from sc_land import land
    return land()
def globe(c,X,Y,R,rot,lod=1):
    ell(c,X,Y,R,R,hx('2374c6'),0);c.save();c.new_path();c.arc(X,Y,R,0,2*pi);c.clip();c.new_path()
    for o in cache('lnd',lands):
        o=o[::max(1,int(140/max(R,1)))] if R<140 else o;pts=[];vis=False
        for a,b in o:
            a=(a*pi/180-rot);b=b*pi/180;z=cos(b)*cos(a);x=cos(b)*sin(a);y=sin(b)
            if z<0: n=math.hypot(x,y) or 1;x/=n;y/=n
            else: vis=True
            pts.append((X+R*x,Y-R*y))
        if vis and len(pts)>3: c.move_to(*pts[0]);[c.line_to(*p) for p in pts[1:]];c.close_path()
    c.set_source_rgb(*hx('49b265'));c.fill();g=C.RadialGradient(X-R*.4,Y-R*.4,R*.2,X,Y,R*1.05);g.add_color_stop_rgba(0,1,1,1,.22);g.add_color_stop_rgba(.5,0,0,0,0);g.add_color_stop_rgba(1,0,0,.08,.75);c.set_source(g);c.paint();c.restore()
def s2(t,l,D):
    s=TL[2]['s'];a=sp_bg(t,.8);c=C.Context(cs(a));t1=ct_(2,'aplastarla');k=ease((l-t1)/1.9);R=math.exp(lerp(math.log(350),math.log(62),k));sh=9*sin(t*60)*(0<k<.98);X,Y=540+sh,760
    glow(c,X,Y,R*1.6+60,(.3,.6,1),.4);globe(c,X,Y,R,-.2+l*.5)
    if 0<(l-t1) and k<.99:
        for j in range(8): an=j*pi/4+.2;r0=R+170+40*sin(t*14);arrow(c,X+(r0+90)*cos(an),Y+(r0+90)*sin(an),X+(R+34)*cos(an),Y+(R+34)*sin(an),20,YE,cl((l-t1)/.2)*(1-ease((k-.85)/.14)))
    m=ease((l-t1-1.75)/.35);dia=12742*math.exp(-k*20.4);tt='12.742 km' if l<t1 else ('1,8 cm' if k>.985 else (f'{int(dia):,} km'.replace(',','.') if dia>=1 else f'{int(dia*1000)} m' if dia>.001 else f'{dia*1e5:.0f} cm'));tx(c,tt,540,310,150,YE if k>.98 else (1,1,1))
    if m>0: # regla: 1,8 cm = 124 px
        u=124/1.8;x0=540-u*3.5;c.save();c.translate(0,60*(1-m));rr(c,x0-25,870,u*7+50,120,12,(*hx('f2c94c'),m),0)
        for i in range(71): line(c,[(x0+i*u/10,872),(x0+i*u/10,872+(52 if i%10==0 else 36 if i%5==0 else 24))],3,(.1,.1,.1,m))
        for i in range(8): tx(c,str(i),x0+i*u,970,34,(.1,.1,.1),m,sh=False)
        c.restore()
    if abs(k-.97)<.03 and l<t1+2: c.set_source_rgba(1,1,1,.25);c.paint()
    return a
def s3(t,l,D):
    s=TL[3]['s'];a=eng.hole('B',t,1+.02*l,0,60,br=.7);c=C.Context(cs(a));fall=l-ct_(3,'saltas');g=ease((l-s[1]+.2)/.4)
    y=250 if fall<0 else lerp(150,330,ease(fall/2.6));
    if l<s[1]: 
        if fall<0: rr(c,-40,250+560*.92-0,760,44,10,hx('8a96a8'),8);rr(c,-40,250+560*.92+40,700,30,6,hx('5a6678'),8)
        yy=y if fall<0 else 250-130*sin(min(1,fall/.7)*pi)*(fall<.7)+max(0,fall-.35)*60;k=0
        if 0<=fall<1.2: al=1-ease((fall-.5)/.5);rr(c,-40-500*ease(fall/1.0),765,760,44,10,(*hx('8a96a8'),al),0)
        pa(c,spag(astro(t,0 if fall<0 else 1,1 if fall<.3 else 0),0,560),540,min(yy,330),1,.05*sin(t*3))
    else:
        k=.28*g;h=560*(1+.7*k);pa(c,spag(astro(t,1,0),k,h),540,310,1,0);p=1+.12*sin(t*9);arrow(c,300,400,300,400+80*g*p,20,hx('7fd0ff'),g);f2=ease((l-ct_(3,'de tus')+.2)/.3);f1=ease((l-ct_(3,'mucho')-.1)/.3)
        for x in(330,750): arrow(c,x,820,x,820+(230*p)*max(.2,f1),46,hx('ff4a3a'),f1)
        lab(c,'CABEZA: poco',880,440,46,hx('7fd0ff'),f2);lab(c,'PIES: muchísimo',540,1150,52,hx('ff8a7a'),f2)
    return a
def s4(t,l,D):
    e=TL[4]['e'][0];sn=D-.42;k=.28+.5*ease((l-.1)/.7)+.7*ease((l-ct_(4,'estiraaa'))/.8)+6*ease((l-ct_(4,'hasta')+.1)/2.2);z=1+.28*ease(l/D);a=eng.hole('B',t,z,0,60,br=.7);c=C.Context(cs(a));sh=(3+6*min(1,l/3))*(l<sn);h=min(1500,560*(1+.75*min(k,3)));y=310-140*ease(l/2)
    if l<sn:
        im=spag(astro(t,1,0),k,h);pa(c,im,540+sh*sin(t*71),y,1)
        hh=ease((l-ct_(4,'hilo')+.5)/.6)
        if hh>0:
            for i in range(150): v_=(i/150+l*.9)%1;random.seed(i);ell(c,540+random.uniform(-5,5)*(1+6*(1-v_)*(1-hh*.6))+4*sin(v_*9+t*6),y+80+v_*1250,5,5,(*random.choice([hx('7fd0ff'),hx('ffd84a'),hx('ff8a5a'),(1,1,1)]),hh),0)
    else:
        q=(l-sn)/.42;random.seed(2)
        for i in range(160): v_=i/160;yy=y+v_*h+(1390-y-v_*h)*q*q;ell(c,540+random.uniform(-70,70)*sin(pi*q),yy,6*(1-q)+1,6*(1-q)+1,(*random.choice([hx('7fd0ff'),hx('ffd84a'),(1,1,1)]),1),0)
        c.set_source_rgba(1,1,1,.8*(1-cl(q*4)));c.paint()
    return a
def nave(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);glow(c,-210,20,170,(.3,.7,1),.7);P(c,[(-170,-40),(-235,-95),(-200,0)],(*hx('e8483a'),1));P(c,[(-170,60),(-235,115),(-200,20)],(*hx('e8483a'),1));poly(c,[(-190,-70),(90,-100),(250,10),(90,115),(-190,85)],hx('e6ebf2'),9,True);rr(c,-160,48,250,18,6,hx('e8483a'),0);ell(c,50,-5,78,74,hx('16233f'),10)
    c.save();c.new_path();c.arc(50,-5,72,0,2*pi);c.clip();ell(c,52,45,48,34,hx('3b82e0'),0);ell(c,52,0,38,40,hx('e6b08a'),0);P(c,[(12,-10),(20,-44),(60,-50),(94,-30),(92,-8),(80,-24),(30,-22)],(*hx('4a2c20'),1))
    for q in(40,66): ell(c,q,2,10,12,(1,1,1),0);ell(c,q+2,6,5,5,(0,0,0),0)
    ell(c,54,24,8,6+3*sin(t*5),(.4,.1,.1),0);c.restore();c.restore()
def s5(t,l,D):
    s=TL[5]['s'];a=eng.hole('B',t*.6,1.0,0,90,br=.6);c=C.Context(cs(a));nave(c,290,330+8*sin(t*1.5),1.0,t);q=max(0,l-.8);u=1-math.exp(-q*.42);y0,y1=430,1085;y=lerp(y0,y1,u);red=ease((l-ct_(5,'más rojo')+.3)/1.0);al=1-ease((l-ct_(5,'hasta desa')-.2)/1.1);sl=1/(1+q*.9)
    h=lerp(330,250,u);im=small(l*1.2*sl+1,h,1,0);pa(c,im,lerp(640,570,u),y,al,.25*(1-u),(1,lerp(1,.22,red),lerp(1,.12,red)))
    if al>0 and red>0: glow(c,lerp(640,570,u),y+h/2,230,(1,.1,.05),.35*red*al)
    v_=ease((l-s[1]-.2)/.4);line(c,[(380,350),(lerp(640,570,u)-60,y+60)],4,(1,1,1,.4*v_*al));lab(c,'TU AMIGO',290,505,42,(1,1,1),v_);lab(c,'TÚ',lerp(640,570,u)+170,y+90,46,YE,v_*al);tx(c,'?',300,930,300,YE,ease((l-.3)/.3)*(1-ease((l-s[1]+.2)/.25)));return a
def s6(t,l,D):
    a=dimi(eng.hole('A',t,1.0,0,60),.45);c=C.Context(cs(a));line(c,[(540,330),(540,1230)],5,(1,1,1,.4))
    for x,n,sp,co in((280,'LEJOS',2.6,hx('7fd0ff')),(800,'CERCA',.22,hx('ff8a5a'))):
        k=back(l/.3);c.save();c.translate(x,720);c.scale(k,k);ell(c,0,0,215,215,hx('f5efe0'),0);c.new_path();c.arc(0,0,215,0,2*pi);c.set_source_rgb(*co);c.set_line_width(22);c.stroke()
        for i in range(12): an=i*pi/6;line(c,[(170*sin(an),-170*cos(an)),(190*sin(an),-190*cos(an))],9,(.1,.1,.15))
        m=l*sp*2*pi/1.6;line(c,[(0,0),(95*sin(m/12+1),-95*cos(m/12+1))],18,(.1,.1,.15));line(c,[(0,0),(155*sin(m),-155*cos(m))],11,(.1,.1,.15));ell(c,0,0,16,16,co,0);c.restore();tx(c,n,x,455,74,co);lab(c,'tiempo normal' if x<500 else 'más despacio',x,1010,46,(1,1,1),ease((l-.5)/.4))
    return a
def gal():
    r=np.random.default_rng(1);N=900;a=np.zeros((N,N,3),np.float32);n=230000;R=np.abs(r.exponential(.22,n));arm=r.integers(0,4,n)*pi/2;th=arm+2.6*np.log(R+.06)+r.normal(0,.26+.1*(R<.1),n);th=np.where(r.random(n)<.25,r.uniform(0,2*pi,n),th)
    x=(R*np.cos(th)*N/2+N/2).astype(int);y=(R*np.sin(th)*N/2+N/2).astype(int);k=(x>1)&(x<N-2)&(y>1)&(y<N-2);c=np.where((R<.17)[:,None],np.array([.45,.75,1.]),np.array([1.,.72,.55]))*.16;np.add.at(a,(y[k],x[k]),c[k].astype(np.float32));a=a+cv2.GaussianBlur(a,(0,0),9)*1.6;yy,xx=np.mgrid[:N,:N]/(N/2)-1;a+=(np.exp(-(xx**2+yy**2)/.012)*1.5)[...,None]*np.array([.6,.85,1]);rr_=np.hypot(xx,yy);return (a*np.clip((1-rr_)*4,0,1)[...,None]).astype(np.float32)
def s7(t,l,D):
    tc=ct_(7,'cruzarías');tg=ct_(7,'como el')
    if l<tc:
        q=ease((l-tg)/(tc-tg))**1.4;z=1.05*math.exp(q*2.6);G=cache('gal',gal);th=l*.12+.4;co,si=cos(th),sin(th);sq=lerp(.62,1,q);M=np.float32([[z*co,-z*si,540-z*(co*450-si*450)],[z*sq*si,z*sq*co,760-z*sq*(si*450+co*450)]]);im=cv2.warpAffine(G,M,(1080,1920),flags=cv2.INTER_LINEAR)
        im=im/(1+im*.5)*(1-.0*q);a=sp_bg(t,.6);a[...,:3]=np.clip(a[...,:3]+im*255*(1-.35*q),0,255)
        x=ease((q-.62)/.3)
        if x>0: b=eng.hole('A',t,lerp(1.0,1.2,ease((q-.62)/.38)),0,0);a=cv2.addWeighted(a,1-x,b,x,0)
        c=C.Context(cs(a));
        if q<.7: lab(c,'NUESTRA GALAXIA',540,330,60,(1,1,1),ease((l-tg)/.3)*(1-ease((q-.5)/.2)))
        tx(c,'SAGITARIO A*',540,300,104,YE,x);tx(c,'4 millones de soles',540,385,60,(1,1,1),x)
        if l<tg: k=1-ease((l-tg+.25)/.25);tx(c,'GIGANTE',540,330,190*(.8+.2*back(l/.3)),YE,k)
        return a
    q=(l-tc)/(D-tc);a=eng.hole('B',t,1.0+2.4*q**2.2,0,60,br=.7);c=C.Context(cs(a));h=lerp(420,300,q);y=lerp(330,1010,ease(q*1.05));pa(c,small(t,h,2 if q>.4 else 1,1),540,y,1,.12*sin(t*2));k=ease(l-tc)/1
    lab(c,'ENTERO',790,y+100,52,hx('7dff9a'),ease((l-tc-.4)/.3));return a
def s8(t,l,D):
    a=np.zeros((1920,1080,4),np.uint8);a[...,3]=255;c=C.Context(cs(a));X,Y=540,800;vg(c,[(0,'05030f'),(1,'0b0420')]);glow(c,X,Y,700,(.35,.12,.6),.6)
    for i in range(16):
        k=(i/16-l*.22)%1;r=30+1150*k**1.7;c.new_path()
        for j in range(61): an=j*2*pi/60;c.line_to(X+r*cos(an+.7*(1-k)),Y+r*sin(an+.7*(1-k))*.95)
        c.set_source_rgba(.6,.4,1,.15+.5*k);c.set_line_width(2+5*k);c.stroke()
    for j in range(20): line(c,[(X+(30+1150*(i/14)**1.7)*cos(j*pi/10+.7*(1-i/14)-l*.15),Y+(30+1150*(i/14)**1.7)*sin(j*pi/10+.7*(1-i/14)-l*.15)*.95) for i in range(15)],3,(.6,.4,1,.35))
    w=(1-ease(l/1.6));
    if w>0: c.push_group();ell(c,X,Y-540,150*w+1,60*w+1,(.8,.9,1),0);c.pop_group_to_source();c.paint_with_alpha(w)
    tt=ct_(8,'Todos');f=ease((l-tt+.1)/.4)
    for j in range(10): an=j*pi/5+.3;p=((l*1.3+j*.37)%1);r=lerp(640,210,p);arrow(c,X+(r+120)*cos(an),Y+(r+120)*sin(an),X+r*cos(an),Y+r*sin(an),26,YE,f*sin(pi*p))
    g=l*1.7;rd=lerp(330,60,ease(l/D)**1.3);h=lerp(330,80,ease(l/D));pa(c,small(t*1.4,h,1,0),X+rd*cos(g-1.2),Y+rd*sin(g-1.2)-h/2,1,g*.5);glow(c,X,Y,90+12*sin(t*9),(1,1,1),.9)
    if l<tt: tx(c,'SIN SALIDA',540,290,130,hx('ff5a4a'),ease((l-ct_(8,'Pero')-.5)/.25))
    return a
def s9(t,l,D):
    s=TL[9]['s'];a=np.zeros((1920,1080,4),np.uint8);a[...,3]=255;c=C.Context(cs(a));X,Y=540,760;o=1-ease((l-s[1]+.05)/.12);k=1+.1*sin(t*8)
    if o>0:
        glow(c,X,Y,(330+160*l)*k,(.6,.4,1),.8*o);glow(c,X,Y,170*k,(1,1,1),o)
        for j in range(24): an=j*pi/12+l*.5;L_=(260+120*sin(j*5+t*6))*(1+.3*l);P(c,[(X+14*cos(an+1.57),Y+14*sin(an+1.57)),(X+L_*cos(an),Y+L_*sin(an)),(X-14*cos(an+1.57),Y-14*sin(an+1.57))],(.9,.85,1,.5*o))
    else: q=l-s[1];glow(c,X,Y,520,(.45,.2,.8),.35);c.save();c.translate(540,760);z=back(q/.3)*(1+.03*q);c.scale(z,z);tx(c,'?',0,220,640,YE);c.restore()
    return a
def s10(t,l,D):
    s=TL[10]['s'];tj=s[2]-.15
    if l<tj:
        a=sp_bg(t,1.0);c=C.Context(cs(a));E=(250,1080);B=(800,430);k=ease((l-ct_(10,'el más')+.1)/.5);q=ease((l-s[1]+.1)/1.2);glow(c,*E,210,(.3,.6,1),.5);globe(c,*E,105,-.2+l*.4);lab(c,'LA TIERRA',250,1255,48,(1,1,1),ease(l/.4))
        if k>0:
            sc=150*back(k);glow(c,*B,sc*2,(1,.55,.2),.3*k);ell(c,*B,sc*.42,sc*.42,(0,0,0),0);c.new_path();c.arc(*B,sc*.42+4,0,2*pi);c.set_source_rgba(1,.8,.55,k);c.set_line_width(5);c.stroke();an=l*1.6;ex,ey=B[0]+190*cos(an),B[1]+62*sin(an);glow(c,ex,ey,55,(.8,.9,1),k);ell(c,ex,ey,11,11,(1,1,1),0);lab(c,'GAIA BH21',860,590,52,YE,k);lab(c,'ESA · diciembre 2026',300,330,44,(1,1,1),k)
        if q>0:
            n=26
            for i in range(n):
                if i/n<q and i%2==0: line(c,[lp((330,1000),(745,490),i/n),lp((330,1000),(745,490),(i+1)/n)],8,(1,1,1,.9))
            v_=int(650*q);tx(c,f'{v_}',770,880,210,YE);tx(c,'años luz',770,965,72)
        return a
    q=l-tj;z=1.0+.06*q+.55*ease((l-D+.5)/.5);a=eng.hole('A',t-T+3,z,0,60);c=C.Context(cs(a));rr(c,620,1090,600,46,10,hx('8a96a8'),8);rr(c,660,1136,560,34,6,hx('5a6678'),8);pa(c,small(t,400,0,1 if q<1.2 else 0),790,708,1,-.06*ease(q/1.5)+.03*sin(t*5));return a
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10];CY=[1440,1440,1300,1440,1400,1480,1300,1440,1450,1330,1440]
_k={}
def caption(c,t,i):
    cap=J['cap']
    for n,(a,b,s) in enumerate(cap):
        if s=='*espaguetización*': continue
        nx=cap[n+1][0] if n+1<len(cap) else 1e9
        if a<=t<min(b,nx):
            if n not in _k:
                def f(k):
                    LN=[];on=False
                    for ln in s.split('|'):
                        seg=[];
                        for j,p in enumerate(ln.split('*')):
                            if j>0:on=not on
                            if p:seg.append((p,on))
                        LN.append(seg)
                    k.select_font_face(F,0,1);k.set_font_size(100);ad=lambda p:k.text_extents(p)[4];m=max(sum(ad(p) for p,_ in g) for g in LN);z=min(104,100*960/m)
                    for j,g in enumerate(LN):
                        k.set_font_size(z);x=540-sum(ad(p) for p,_ in g)/2;y=160+(j-(len(LN)-1)/2)*z*1.14+z*.35
                        for ps in(0,1):
                            xx=x
                            for p,o in g:
                                k.new_path();k.move_to(xx,y);k.text_path(p)
                                if ps==0:k.set_source_rgb(.02,.02,.05);k.set_line_width(24);k.set_line_join(1);k.stroke()
                                else:k.set_source_rgb(*(YE if o else (1,1,1)));k.fill()
                                xx+=ad(p)
                _k[n]=surf(1080,320,f)
            z=.78+.22*back((t-a)/.13) if n else 1;c.save();c.translate(540,CY[i]);c.scale(z,z);blit(c,_k[n],-540,-160);c.restore();return
def frame(t):
    i=max(j for j in range(11) if TL[j]['a']<=t+1e-3);l=max(0,t-TL[i]['a']);a=SC[i](t,l,TL[i]['d']);c=C.Context(cs(a))
    if i and l<.12 and i not in(4,): c.set_source_rgba(1,1,1,.38*(1-l/.12));c.paint()
    caption(c,t,i);return a
