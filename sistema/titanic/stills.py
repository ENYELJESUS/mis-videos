import sys,time,numpy as np,cv2
from sc import *
im=[];n=5
for a in sys.argv[2:]:
    i,l=a.split(':'); t=TL[int(i)]['a']+float(l); z=time.time(); s=frame(t); frame(t+.03); z2=time.time(); frame(t+.06); print(a,round(time.time()-z2,3),end='  ')
    im.append(cv2.resize(np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,:3],(400,711),interpolation=cv2.INTER_AREA))
im+=[im[0]*0]*((-len(im))%n); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(im[i:i+n]) for i in range(0,len(im),n)])); print()
