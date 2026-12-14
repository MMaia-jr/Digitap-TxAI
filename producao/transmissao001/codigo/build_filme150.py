import numpy as np, subprocess, math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_sequencia15s import *
from PIL import Image, ImageDraw, ImageFont

def mask(lines,size=30,dy=0):
    m=text_mask(lines,size)
    return np.roll(m,dy,axis=0)
M_DIGITAP=mask(['DIGITAP'],54,-18)
M_SITE=mask(['digitap.com.br'],19,22)
M_CICLO=[mask([w],44,0) for w in ['SONHAR','PLANEJAR','REALIZAR','CELEBRAR']]
M_PART=mask(['PARTICIPAR // CONSTRUIR','PROPOR // APOIAR'],24,42)
M_EXP=mask(['ITAPERUNA > REGIOES','BRASIL > MUNDO'],22,-52)
M_RAIZES=mask(['O FUTURO','TEM RAIZES'],40,-10)
M_AGPL=mask(['CODIGO ABERTO // AGPL-3.0'],18,52)
M_MEM=mask(['MEMORIA VIVA'],30,52)
M_GEN=mask(['EXPERIMENTO GENESE // 6 MESES'],18,-52)

def scene_river(t):
    img=scene_dawn(0.35+0.3*t)
    # rio sinuoso luminoso descendo
    cx=0.5+0.22*np.sin(Y*5.5+t*1.5)
    w=0.035+0.10*np.clip(Y-0.45,0,1)
    river=np.exp(-np.abs(X-cx)**2/(2*w**2))*smooth(0.42,0.55,Y)
    flow=0.75+0.25*np.sin(Y*90-t*14+N1*8)
    img=lerp(img,col((40,190,230)),np.clip(river*flow,0,1)[...,None]*0.9)
    img=lerp(img,col((220,250,255)),np.clip(river**3,0,1)[...,None]*0.8)
    # sensores: nós pulsantes nas margens + anéis
    for i,(sx,sy) in enumerate([(0.30,0.62),(0.68,0.70),(0.38,0.82),(0.72,0.90)]):
        d=np.sqrt(((X-sx)*0.75)**2+(Y-sy)**2)
        pulse=0.5+0.5*np.sin(t*9-i*1.7)
        img=lerp(img,col((0,255,220)),(np.exp(-d*55)*(0.5+0.5*pulse))[...,None])
        ring=np.exp(-np.abs(d-(0.03+0.05*((t*0.7+i*0.25)%1)))*90)
        img=lerp(img,col((0,255,220)),(ring*0.55)[...,None])
    return img

def scene_city(t):
    img=np.tile(col((6,10,28)),(GH,GW,1)).astype(np.float32)
    img=lerp(img,col((30,16,54)),(1-Y)[...,None]*0.7)
    # estrelas/caracteres
    img[N3>0.992]=col((200,230,255))
    # prédios baixos com janelas
    r=np.random.default_rng(5)
    for i in range(14):
        bx=i/14; bw=0.055; bh=0.16+0.20*((i*37)%10)/10
        m=(X>bx)&(X<bx+bw)&(Y>0.78-bh)&(Y<0.78)
        img[m]=lerp(img[m],col((12,20,44)),0.9)
        win=m&(N2>0.72)&(np.sin(xx*2.4)>0)&(np.sin(yy*2.4)>0)
        img[win]=col((255,205,110))
    # rio na base
    img=lerp(img,col((20,90,140)),smooth(0.80,0.86,Y)[...,None]*0.8)
    # raízes virando circuitos: linhas ramificadas subindo
    for k in range(9):
        x0=0.08+k*0.105
        cx=x0+0.05*np.sin(Y*7+k*2.1)*(1-Y)
        line=np.exp(-np.abs(X-cx)*70)*smooth(1.0,0.55,Y)*smooth(0.25,0.45,Y)
        grow=smooth(0,0.7,t-(k%3)*0.08)
        c=lerp(col((120,220,90)),col((0,230,255)),np.clip(1-Y,0,1)[...,None])
        img=lerp(img,c,np.clip(line*grow,0,1)[...,None]*0.9)
        node=np.exp(-(((X-x0)*0.75)**2+(Y-0.42)**2)*2600)
        img=lerp(img,col((255,80,200)),node[...,None]*grow)
    img=lerp(img,col((255,255,255)),(M_DIGITAP*smooth(0.25,0.65,t)*0.95)[...,None])
    img=lerp(img,col((140,255,170)),(M_MEM*smooth(0.55,0.85,t)*0.9)[...,None])
    img=lerp(img,col((0,240,255)),(M_PART*smooth(0.75,1.0,t)*0.9)[...,None])
    return img

def scene_code(t):
    img=np.tile(col((4,8,20)),(GH,GW,1)).astype(np.float32)
    # chuva de caracteres / código vivo
    cols=np.floor(X*40)
    fall=((Y*1.4 - t*0.55 - (cols*0.137)%1)%1)
    rain=smooth(0.75,1.0,fall)*(N1>0.35)
    img=lerp(img,col((0,210,170)),(rain*0.55)[...,None])
    img=lerp(img,col((255,60,190)),(rain*(N2>0.9))[...,None]*0.8)
    # núcleo luminoso central (TxAI nasce)
    d=np.sqrt(((X-0.5)*0.75)**2+(Y-0.42)**2)
    img=lerp(img,col((180,250,255)),(np.exp(-d*9)*0.75)[...,None])
    img=lerp(img,col((255,255,255)),(np.exp(-d*30))[...,None])
    for k in range(12):
        a=k*math.pi/6+t*0.4
        nx,ny=0.5+0.30*math.cos(a),0.42+0.24*math.sin(a)
        nd=np.sqrt(((X-nx)*0.75)**2+(Y-ny)**2)
        img=lerp(img,col((0,240,255)),(np.exp(-nd*60)*0.9)[...,None])
    img=lerp(img,col((0,240,255)),(M_AGPL*smooth(0.55,0.85,t)*0.9)[...,None])
    idx=min(3,int(t*4))
    img=lerp(img,col((255,240,200)),(M_CICLO[idx]*0.95)[...,None])
    return img

def scene_land(t):
    img=scene_dawn(0.15+0.5*t)
    grade=lerp(col((255,190,120)),col((120,230,255)),t)
    img=np.clip(img*0.75+grade*0.25*img,0,1)
    img=lerp(img,col((255,240,200)),(M_GEN*smooth(0.1,0.4,t)*0.9)[...,None])
    img*= (1-0.55*smooth(0.14,0.20,Y)*(1-smooth(0.30,0.36,Y)))[...,None]
    img=lerp(img,col((255,255,255)),(M_EXP*smooth(0.35,0.8,t)*0.92)[...,None])
    return img

def scene_planet(t):
    img=np.tile(col((3,5,18)),(GH,GW,1)).astype(np.float32)
    img[N3>0.988]=col((210,235,255))
    cx,cy,R=0.5,0.44,0.40+0.04*t
    d=np.sqrt((X-cx)**2+((Y-cy)*1.78)**2)
    sphere=smooth(R,R-0.01,d)
    # continentes por ruído deslocado (rotação)
    shift=int(t*18)
    cont=smooth(0.52,0.60,np.roll(N1,shift,axis=1))
    shade=np.clip(1.15-d/R*0.75,0.25,1.15)
    ocean=lerp(col((10,60,140)),col((30,170,230)),shade[...,None])
    land=lerp(col((30,120,60)),col((240,200,110)),(N2*shade)[...,None])
    planet=lerp(ocean,land,cont[...,None])
    # luz terminador
    planet*= (0.45+0.75*np.clip(1-(X-cx)*1.6,0,1))[...,None]
    img=lerp(img,planet,sphere[...,None])
    atm=np.exp(-np.abs(d-R)*45)
    img=lerp(img,col((90,200,255)),(atm*0.65)[...,None])
    # arcos de cooperação
    for k in range(5):
        a=t*2+k*1.26
        px,py=cx+R*1.25*math.cos(a),cy+R*0.95*math.sin(a)
        pd=np.sqrt(((X-px)*0.75)**2+(Y-py)**2)
        img=lerp(img,col((255,90,210)),(np.exp(-pd*70))[...,None])
    return img

def scene_final(t):
    img=np.tile(col((5,8,24)),(GH,GW,1)).astype(np.float32)
    # raízes luminosas na base
    for k in range(11):
        x0=0.05+k*0.09
        cx=x0+0.04*np.sin(Y*6+k*1.9)
        line=np.exp(-np.abs(X-cx)*65)*smooth(0.55,0.85,Y)
        img=lerp(img,col((90,230,130)),np.clip(line,0,1)[...,None]*0.85)
    d=np.sqrt(((X-0.5)*0.75)**2+(Y-0.30)**2)
    img=lerp(img,col((255,80,200)),(np.exp(-d*7)*0.5)[...,None])
    img=lerp(img,col((255,255,255)),(M_DIGITAP*0.97)[...,None])
    img=lerp(img,col((0,240,255)),(M_SITE*smooth(0.15,0.5,t)*0.95)[...,None])
    if (t*2)%2<1:
        cur=(X>0.78)&(X<0.815)&(Y>0.60)&(Y<0.645)
        img[cur]=col((0,255,220))
    return img

SEG=[(0,14,scene_dawn),(12,24,scene_sacks),(22,31,scene_beans),(29,50,scene_seed),
     (48,68,scene_river),(66,86,scene_city),(84,98,scene_code),
     (96,116,scene_land),(114,138,scene_planet),(136,150,scene_final)]
def render(t):
    # mistura suave entre segmentos sobrepostos
    acc=None; wsum=0
    for a,b,fn in SEG:
        if a-0.001<=t<=b+0.001:
            w=smooth(a,a+1.0,t)*(1-smooth(b-1.0,b,t)) if a>0 else (1-smooth(b-1.0,b,t))
            w=max(w,0.02)
            im=fn(np.clip((t-a)/(b-a),0,1))
            acc=im*w if acc is None else acc+im*w; wsum+=w
    img=acc/max(wsum,1e-6)
    vig=1-0.42*(((X-0.5)*1.1)**2+((Y-0.5)*0.9)**2)
    img*=vig[...,None]
    img*=smooth(0,0.8,t)*(1-smooth(149.2,150,t)*0.9)
    return to_frame(img)

def sonoplastia(path='/tmp/filme150/sono.wav'):
    sr=44100; dur=150; n=sr*dur; tt=np.arange(n)/sr
    out=np.zeros(n)
    # pad evolutivo: acordes Am F C G (frequências)
    chords=[(110,165,220),(87.3,131,175),(98,147,196),(82.4,123,165)]
    for i,ch in enumerate(chords*5):
        a=i*7.5; seg=(tt>=a)&(tt<a+9)
        env=np.sin(np.pi*np.clip((tt[seg]-a)/9,0,1))**2
        for f in ch:
            out[seg]+=0.035*env*np.sin(2*np.pi*f*tt[seg]+f)
    # rio: ruído filtrado simples (média móvel) mais forte no presente
    rng2=np.random.default_rng(3); noise=rng2.standard_normal(n)
    k=400; river=np.convolve(noise,np.ones(k)/k,mode='same')*8
    out+=river*0.05*(0.4+0.6*np.exp(-((tt-58)/20)**2))
    # pulso/teclas esparsas no presente-futuro
    for start in np.arange(50,146,0.5):
        i=int(start*sr); L=int(0.03*sr)
        out[i:i+L]+=0.05*np.sin(2*np.pi*880*np.arange(L)/sr)*np.exp(-np.arange(L)/(0.008*sr))
    # brilho futuro
    out+=0.02*np.sin(2*np.pi*660*tt)*smooth(96,112,tt)*(1-smooth(144,150,tt))
    out*=smooth(0,2,tt)*(1-smooth(147,150,tt))
    import wave,struct
    with wave.open(path,'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(out,-0.9,0.9)*32767).astype(np.int16).tobytes())

if __name__=='__main__':
    os.makedirs('/tmp/filme150',exist_ok=True)
    if len(sys.argv)>1 and sys.argv[1]=='stills':
        for t in (7,18,40,58,76,91,106,126,144):
            Image.fromarray(render(t)).save(f'/tmp/filme150/still_{t}.png')
        print('stills ok'); sys.exit()
    sonoplastia()
    base=os.path.expanduser('~/workspace/goals/instagram-que-monetiza-de-forma-sustent-vel/files')
    out=f'{base}/transmissao001-150s-passado-presente-futuro-revisao.mp4'
    cmd=['ffmpeg','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','20','-i','-',
         '-i','/tmp/filme150/v1.mp3','-i','/tmp/filme150/v2.mp3','-i','/tmp/filme150/v3.mp3','-i','/tmp/filme150/sono.wav',
         '-filter_complex',
         '[1:a]adelay=2000|2000[a1];[2:a]adelay=52000|52000[a2];[3:a]adelay=99000|99000[a3];'
         '[4:a]volume=0.55[sono];[a1][a2][a3][sono]amix=inputs=4:duration=longest:normalize=0,alimiter=limit=0.95[a]',
         '-map','0:v','-map','[a]','-t','150','-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-preset','medium',
         '-c:a','aac','-b:a','160k',out]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
    from multiprocessing import Pool
    def frame(i): return render(i/20).tobytes()
    with Pool(4) as pool:
        for i,b in enumerate(pool.imap(frame,range(20*150),chunksize=8)):
            p.stdin.write(b)
            if i%300==0: print(i//20,'s',flush=True)
    p.stdin.close(); p.wait(); print('done',p.returncode,out)
