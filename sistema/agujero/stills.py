import sys,time,cv2,numpy as np
from sc import *
im=[];n=5
for q in sys.argv[2:]:
    i,l=q.split(':');t=TL[int(i)]['a']+float(l);frame(t);z=time.time();a=frame(t+.001);print(q,round(time.time()-z,3),end='  ');im.append(cv2.resize(a[...,:3],(400,711),interpolation=cv2.INTER_AREA))
im+=[im[0]*0]*((-len(im))%n);cv2.imwrite(sys.argv[1],np.vstack([np.hstack(im[i:i+n]) for i in range(0,len(im),n)]));print()
