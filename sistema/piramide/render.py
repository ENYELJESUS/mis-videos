import sys
import subprocess,os
from sc import *
N=int(round(T*30))
def job(i):
    n0=math.ceil(TL[i]['a']*30-1e-3);n1=math.ceil(TL[i+1]['a']*30-1e-3) if i<len(TL)-1 else N;out=f'out/{i:02d}.mp4';tmp=f'out/tmp{i:02d}.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-threads','1','-pix_fmt','yuv420p','-video_track_timescale','15360',tmp],stdin=subprocess.PIPE)
    for n in range(n0,n1):p.stdin.write(frame(n/30).tobytes())
    p.stdin.close();assert p.wait()==0;os.rename(tmp,out);print(i,n1-n0,flush=True)
from multiprocessing import Pool
with Pool(2) as p:p.map(job,[int(x) for x in sys.argv[1:]] or range(len(TL)),chunksize=1)
