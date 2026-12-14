import subprocess, sys
sys.path.insert(0,'/tmp/t001')
from render import render_frame
import numpy as np
FPS=20; DUR=170.70; N=int(FPS*DUR)
out='<patrimonio-local>/transmissao001-final-2min50.mp4'
cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-',
 '-i','/tmp/t001/final_audio.wav','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p',
 '-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',out]
p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
for i in range(N):
    im=render_frame(i/FPS)
    p.stdin.write(np.asarray(im).tobytes())
    if i%200==0: print(i,'/',N,flush=True)
p.stdin.close(); p.wait(); print('done',p.returncode)
