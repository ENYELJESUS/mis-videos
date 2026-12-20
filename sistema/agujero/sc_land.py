import json
def land():
    w=json.load(open('/home/claude/ti/package/land-50m.json')); sx,sy=w['transform']['scale']; tx_,ty=w['transform']['translate']; A=[]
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
            if max(xs)-min(xs)>1.2: R.append(o)
    return R
