import sys;sys.path[:0]=['/home/claude']
from cm import *
J=json.load(open('/home/claude/ju/tl.json'));TL=J['tl'];T=J['T'];ct_=ctf(J)
BANDS=['f1e2c6','c9915e','efd7b0','b9784a','f5e6cc','d9a878','e9cfa6','a8693f','f0dcb8','c48d5c','efe0c4']
def spot(c,x,y,rx,ry,t,sp=1,al=1):
    if rx<2:return
    c.push_group()
    for k,col in enumerate(['8e2b1d','b0402a','c9563a','dd6f45','e88b5c','f0aa7c','f6c9a2']):
        f=1-k/7;ell(c,x,y,rx*f,ry*f,hx(col),0)
    for i in range(14):
        f=.35+.6*((i*.37)%1);a0=t*sp*(1.6/f)+i*1.7
        c.save();c.translate(x,y);c.scale(rx*f,ry*f);c.new_path();c.arc(0,0,1,a0,a0+.9);c.restore()
        c.set_source_rgba(1,.93,.85,.35);c.set_line_width(max(2,rx*.025));c.set_line_cap(1);c.stroke()
    c.save();c.translate(x,y);c.scale(rx,ry);c.new_path();c.arc(0,0,1,0,2*pi);c.restore();c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
    c.pop_group_to_source();c.paint_with_alpha(al)
def jup(c,X,Y,R,t,sx=.25,ss=1):
    c.save();c.new_path();c.arc(X,Y,R,0,2*pi);c.clip();n=len(BANDS)
    for i,b in enumerate(BANDS):
        y0=Y-R+2*R*i/n;c.new_path();c.move_to(X-R,y0)
        for k in range(41): xx=X-R+2*R*k/40;c.line_to(xx,y0+R*.012*sin(k*.6+t*.8+i))
        c.line_to(X+R,Y+R);c.line_to(X-R,Y+R);c.close_path();c.set_source_rgb(*hx(b));c.fill()
    spot(c,X+R*sx,Y+R*.36,R*.2*ss,R*.12*ss,t)
    g=C.RadialGradient(X-R*.35,Y-R*.35,R*.2,X,Y,R*1.05);g.add_color_stop_rgba(0,1,1,1,.18);g.add_color_stop_rgba(.6,0,0,0,0);g.add_color_stop_rgba(1,0,0,0,.75);c.set_source(g);c.paint();c.restore()
    c.new_path();c.arc(X,Y,R,0,2*pi);c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
    return X+R*sx,Y+R*.36
def ring(c,x,y,r,col,w=6,al=1):
    c.new_path();c.arc(x,y,r,0,2*pi);c.set_source_rgba(*col,al);c.set_line_width(w);c.stroke()
def ruler(c,x0,x1,y,col,al,txt,ty=None,z=56):
    if al<=0:return
    line(c,[(x0,y),(x0+(x1-x0)*al,y)],10,col);[line(c,[(x,y-24),(x,y+24)],8,col) for x in(x0,x0+(x1-x0)*al)]
    lab(c,txt,(x0+x1)/2,ty if ty else y-50,z,col,al)
def cloudbg(c,t):
    vg(c,[(0,'7a3a22'),(1,'3a160e')])
    for i in range(9):
        y=i*230-80;c.new_path();c.move_to(-50,y)
        for k in range(30): c.line_to(-50+k*42,y+30*sin(k*.5+t*.6+i))
        c.line_to(1130,y+160);c.line_to(-50,y+160);c.close_path();c.set_source_rgba(*hx(BANDS[i%len(BANDS)]),.35);c.fill()
def s0(t,l,D):
    a,c=canvas();cloudbg(c,t);z=lerp(1.15,1.0,ease(l/3));spot(c,540,760,460*z,300*z,t,1.4)
    lab(c,'~200 AÑOS',540,300,96,YE,1)
    lab(c,'SOPLANDO SIN PARAR',540,430,50,(1,1,1),1)
    f=back((l-TL[0]['s'][1]+.1)/.4)
    if f>0:
        c.save();c.translate(540,1130);c.scale(f,f);globe(c,0,0,110,1.4+t*.3);c.restore();lab(c,'TIERRA',540,1230+0,40,(1,1,1),f) if 0 else None
        tx(c,'Tierra',790,1150,54,(1,1,1),ease((l-TL[0]['s'][1])/.3))
    return a
def s1(t,l,D):
    a,c=canvas();starbg(c,t,6,-4);R=lerp(360,420,ease(l/D));sx,sy=jup(c,540,800,R,t,.25)
    lab(c,'JÚPITER',540,300,74,(1,1,1),ease(l/.3))
    f=ease((l-ct_(1,'y se llama'))/.3)
    if f>0: ring(c,sx,sy,R*.26+6*sin(t*6),YE,9,f);line(c,[(sx,sy+R*.27),(sx,1210)],5,(*YE,f));lab(c,'GRAN MANCHA ROJA',540,1240,52,YE,f)
    return a
def s2(t,l,D):
    a,c=canvas();cloudbg(c,t);S=.045;W=14000*S;Hh=9300*S;X,Y=540,780
    k=back((l-.05)/.5);spot(c,X,Y,W/2*k,Hh/2*k,t)
    ruler(c,X-W/2,X+W/2,Y-Hh/2-70,YE,ease((l-ct_(2,'unos'))/.5),'14.000 km')
    g=ease((l-TL[2]['s'][1]+.1)/.4)
    if g>0:
        er=12742*S/2;c.push_group();globe(c,X,Y,er,1.3+t*.2);c.pop_group_to_source();c.paint_with_alpha(.55*g);ring(c,X,Y,er,(1,1,1),6,g)
        ruler(c,X-er,X+er,Y+er+60,(1,1,1),g,'TIERRA: 12.742 km',Y+er+125,46)
    return a
def s3(t,l,D):
    a,c=canvas();cloudbg(c,t);tb=TL[3]['s'][1];S=.024;X,Y=540,780
    g=ease((l-.1)/(tb+.6));W=lerp(14000,39000,g)*S;Hh=lerp(9300*S,460,g)
    spot(c,X,Y,W/2,Hh/2,t,.8)
    lab(c,'ANTES' if l<tb else '1879',540,300,84,YE,ease(l/.3))
    ruler(c,X-W/2,X+W/2,Y-Hh/2-70,YE,ease((l-ct_(3,'39.000'))/.4),'39.000 km')
    te=ct_(3,'tres Tierras');er=12742*S/2
    for i in range(3):
        f=back((l-te-i*.3)/.35)
        if f>0: c.save();c.translate(X+(i-1)*er*2,Y);c.scale(f,f);globe(c,0,0,er,1.2+i+t*.2);ring(c,0,0,er,(1,1,1),5);c.restore()
    if l>te+.6: lab(c,'× 3 TIERRAS',540,1180,56,(1,1,1),ease((l-te-.6)/.3))
    return a
def train(c,x,y,s):
    rr(c,x,y-s*.5,s*3.2,s*.5,s*.12,hx('e9eef5'),6);P(c,[(x+s*3.2,y-s*.5),(x+s*3.9,y-s*.08),(x+s*3.9,y),(x+s*3.2,y)],(*hx('e9eef5'),1));line(c,[(x+s*3.2,y-s*.5),(x+s*3.9,y-s*.08),(x+s*3.9,y),(x+s*3.2,y)],6,INK)
    Rc(c,x,y-s*.22,s*3.9,s*.07,(*hx('e8323c'),1))
    for j in range(6): rr(c,x+s*.15+j*s*.5,y-s*.44,s*.36,s*.16,6,hx('2b3a55'),0)
def gauge(c,x,y,r,v,txt,col):
    c.new_path();c.arc(x,y,r,pi,2*pi);c.set_source_rgba(1,1,1,.15);c.set_line_width(36);c.stroke()
    c.new_path();c.arc(x,y,r,pi,pi+pi*v);c.set_source_rgb(*col);c.set_line_width(36);c.stroke()
    an=pi+pi*v;line(c,[(x,y),(x+r*.85*cos(an),y+r*.85*sin(an))],12,(1,1,1));ell(c,x,y,22,22,(1,1,1),5)
    tx(c,txt,x,y+90,70,col)
def s4(t,l,D):
    a,c=canvas();cloudbg(c,t);tb=TL[4]['s'][1]
    spot(c,540,500,400,200,t,4.5,.9)
    v=ease((l-ct_(4,'unos'))/.8);gauge(c,540,950,240,.9*v,f'{int(450*v)} km/h',YE)
    lab(c,'VIENTO EN EL BORDE',540,240,50,(1,1,1),ease(l/.3))
    f=ease((l-tb)/.4)
    if f>0:
        Rc(c,0,1100,1080,180,(.05,.04,.08,.8*f));x=lerp(-450,250,ease((l-tb)/1.2));train(c,x,1255,95);line(c,[(0,1262),(1080,1262)],6,(1,1,1,.5*f))
        tx(c,'tren: ~300 km/h',540,1160,48,(1,1,1),f)
    return a
def probe(c,x,y,s,t):
    c.save();c.translate(x,y);c.rotate(t*.6)
    for k in range(3): c.save();c.rotate(k*2*pi/3);rr(c,s*.25,-s*.12,s*1.4,s*.24,4,hx('2c4f8a'),5);c.restore()
    ell(c,0,0,s*.32,s*.32,hx('d9dde5'),5);c.restore()
def s5(t,l,D):
    a,c=canvas();vg(c,[(0,'0a0c22'),(.32,'1b1230'),(.33,'e0b88a'),(1,'5a2a18')]);top=620
    for i in range(6): line(c,[(0,top+120+i*110),(1080,top+120+i*110+20*sin(i))],30,(1,1,1,.05))
    sw=360;dp=ease((l-.2)/1.4);depth=dp*470
    c.new_path();c.move_to(540-sw,top);c.curve_to(540-sw,top+depth*.9,540-sw*.3,top+depth,540,top+depth);c.curve_to(540+sw*.3,top+depth,540+sw,top+depth*.9,540+sw,top);c.close_path()
    g=C.LinearGradient(0,top,0,top+470);g.add_color_stop_rgb(0,*hx('d9603a'));g.add_color_stop_rgb(1,*hx('7a2416'));c.set_source(g);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
    line(c,[(0,top),(1080,top)],6,INK);spot(c,540,top,sw,40,t)
    f=ease((l-ct_(5,'300'))/.4)
    if f>0: line(c,[(990,top),(990,top+470*f)],9,YE);line(c,[(960,top+470),(1020,top+470)],9,(*YE,f));lab(c,'300 km',870,top+520,58,YE,f)
    probe(c,lerp(200,300,ease(l/D)),330,70,t);lab(c,'SONDA JUNO',600,330,50,(1,1,1),ease((l-ct_(5,'Juno'))/.3))
    tx(c,'(corte ilustrativo)',300,1240,36,(1,1,1),.65,sh=False)
    return a
def s6(t,l,D):
    a,c=canvas();cloudbg(c,t);ph=(l-.4)*2*pi/2.2;k=.22*ease((l-.3)/.5)
    spot(c,540,760,330*(1+k*sin(ph)),220*(1-k*sin(ph)),t)
    lab(c,'HUBBLE',540,300,72,(1,1,1),ease(l/.3))
    f=ease((l-ct_(6,'en unos'))/.4)
    if f>0:
        d=int(90*((l-ct_(6,'en unos'))/1.6%1)) if l<D-.5 else 90;rr(c,380,1040,320,180,24,(1,1,1),7);Rc(c,384,1044,312,50,(*hx('e8323c'),1));tx(c,f'{d} días',540,1180,64,INK,f,sh=False)
    else:
        lab(c,'SE ESTIRA',300,1130,50,YE,ease((l-ct_(6,'estirarse'))/.3));lab(c,'SE ENCOGE',780,1130,50,YE,ease((l-ct_(6,'encogerse'))/.3))
    return a
def s7(t,l,D):
    a,c=canvas();vg(c,[(0,'1b0f12'),(1,'2a1612')]);S=.022;data=[(1879,39000),(1979,23300),(2014,16500),(2024,14000)]
    lab(c,'CADA VEZ MÁS PEQUEÑA',540,280,54,YE,ease(l/.3))
    for i,(yr,w) in enumerate(data):
        f=ease((l-.2-i*.45)/.4)
        if f<=0: continue
        y=470+i*175;spot(c,540,y,w*S/2*f,60*f,t);tx(c,str(yr),110,y+20,44,(1,1,1),f) if 0 else None
        lab(c,f'{yr}',90+0,y-80,36,(1,1,1),f) if 0 else None
        tx(c,f'{yr} · {w:,} km'.replace(',','.'),540,y+100,40,(1,1,1),f)
    q=ease((l-ct_(7,'nadie'))/.3)
    if q>0: lab(c,'¿?',900,1110,90,YE,q)
    return a
def s8(t,l,D):
    a,c=canvas();starbg(c,t,7,-3);R=lerp(380,430,ease(l/D));sx,sy=jup(c,540,800,R,t,lerp(.1,.3,l/D))
    glow(c,sx,sy,160,(1,.6,.4),.35)
    lab(c,'1831',220,300,56,(1,1,1),ease(l/.3));lab(c,'HOY',540,300,56,YE,ease((l-.3)/.3));lab(c,'¿2100?',860,300,56,(1,1,1),ease((l-TL[8]['s'][1])/.3))
    line(c,[(310,300),(450,300)],6,(1,1,1,.5*ease(l/.6)));line(c,[(630,300),(740,300)],6,(1,1,1,.5*ease((l-TL[8]['s'][1])/.3)))
    return a
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8];CY=[1420]*9
frame=mkframe(J,SC,CY)
