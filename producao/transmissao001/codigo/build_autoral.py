import numpy as np, subprocess, math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_filme150 import *  # motor: dawn, sacks, beans, seed, river, city, code, land, planet, masks
from PIL import Image

DUR=196.0
M_FRASE1=mask(['A RAIZ NAO PRECISA','POSSUIR A FLORESTA'],18,-34)
M_FRASE2=mask(['PRA CONTRIBUIR COM','O NASCIMENTO DELA'],18,-16)
M_CONF=mask(['CONFLUENCIA'],34,44)
M_AUTO=mask(['AUTONOMIA // NAO DEPENDENCIA'],19,54)

def scene_wave(t):  # fumaça vira onda sonora / língua viva
    img=scene_seed(0.55+0.45*t)
    for k in range(3):
        cy=0.30+k*0.09
        wave=cy+0.035*np.sin(X*22-t*7+k*2.0)*(0.4+0.6*np.sin(X*math.pi)**2)
        line=np.exp(-np.abs(Y-wave)*110)
        img=lerp(img,col((0,240,220)),np.clip(line,0,1)[...,None]*(0.35+0.5*t))
    img[N3>0.994]=col((200,255,240))
    return img

def scene_ocean(t):  # navegação por estrelas, ventos e ondas
    img=np.tile(col((4,8,30)),(GH,GW,1)).astype(np.float32)
    img=lerp(img,col((20,10,50)),(1-Y)[...,None]*0.6)
    stars=(N3>0.986)&(Y<0.55)
    img[stars]=col((230,240,255))
    # constelação-guia
    pts=[(0.18,0.16),(0.34,0.26),(0.50,0.18),(0.66,0.30),(0.82,0.20)]
    for i in range(len(pts)-1):
        ax,ay=pts[i]; bx,by=pts[i+1]
        # distância ao segmento (aprox. por amostragem de projeção)
        vx,vy=bx-ax,by-ay; tt=np.clip(((X-ax)*vx+(Y-ay)*vy)/(vx*vx+vy*vy),0,1)
        d=np.sqrt(((X-(ax+vx*tt))*0.75)**2+(Y-(ay+vy*tt))**2)
        img=lerp(img,col((255,220,150)),(np.exp(-d*160)*0.8)[...,None])
    for px,py in pts:
        d=np.sqrt(((X-px)*0.75)**2+(Y-py)**2)
        img=lerp(img,col((255,240,200)),(np.exp(-d*45))[...,None])
    # mar com ondas
    sea=smooth(0.55,0.58,Y)
    waves=0.5+0.5*np.sin(Y*120-t*10+N1*10+X*14)
    ocean=lerp(col((6,40,90)),col((30,160,200)),(waves*0.6)[...,None])
    img=lerp(img,ocean,sea[...,None]*0.95)
    # canoa: casco em arco + vela triangular, silhueta
    cx=0.30+0.35*t
    hull=np.exp(-np.abs(Y-(0.66+0.10*((X-cx)/0.16)**2))*90)*smooth(0.17,0.13,np.abs(X-cx))
    img=lerp(img,col((240,180,90)),np.clip(hull,0,1)[...,None])
    sail=(X>cx)&(X<cx+0.11*(0.66-Y)/0.24)&(Y<0.66)&(Y>0.42)
    img[sail]=lerp(img[sail],col((255,120,80)),0.85)
    return img

def scene_soil(t):  # terra preta: camadas, raízes, fertilidade produzida
    img=np.zeros((GH,GW,3),np.float32)
    layers=[(0.30,(70,140,60)),(0.48,(90,60,34)),(0.66,(40,28,20)),(0.84,(120,84,44)),(1.01,(70,50,30))]
    prev=0.0
    for edge,c in layers:
        m=smooth(prev,prev+0.03,Y)*(1-smooth(edge-0.03,edge,Y))
        img=lerp(img,col(c)*(0.7+0.55*N1)[...,None],np.clip(m,0,1)[...,None])
        prev=edge
    img=lerp(img,col((255,200,110)),(smooth(0.0,0.30,Y)*(1-smooth(0.26,0.32,Y))*0.25)[...,None])
    # copas
    canopy=smooth(0.34,0.16,Y)*(N2>0.35)
    img=lerp(img,col((40,170,80)),(canopy*0.7)[...,None])
    # raízes descendo e luz de fertilidade subindo
    for k in range(10):
        x0=0.06+k*0.10
        cx=x0+0.06*np.sin(Y*6+k*1.7)
        line=np.exp(-np.abs(X-cx)*75)*smooth(0.30,0.42,Y)
        img=lerp(img,col((180,255,150)),np.clip(line,0,1)[...,None]*(0.4+0.6*t))
    glow=np.exp(-(((X-0.5)*0.8)**2+(Y-0.62)**2)*3.5)
    img=lerp(img,col((255,190,90)),(glow*0.35*t)[...,None])
    return img

def scene_dataflood(t):  # contradição: cidade + dilúvio de dados
    img=scene_city(0.85)
    cols=np.floor(X*46)
    fall=((Y*1.6-t*0.9-(cols*0.173)%1)%1)
    rain=smooth(0.55,1.0,fall)*(N1>0.25)
    img=lerp(img,col((0,230,255)),(rain*0.65)[...,None])
    img=lerp(img,col((255,60,190)),(rain*(N2>0.88))[...,None]*0.9)
    # rio apertado na base, quase apagado
    img=lerp(img,col((30,140,190)),(smooth(0.88,0.93,Y)*0.8)[...,None])
    return img

def scene_confluence(t):  # dois rios de cores distintas confluindo sem se apagar
    img=lerp(col((8,16,34)),col((24,14,48)),Y[...,None]).astype(np.float32)
    img=np.broadcast_to(img,(GH,GW,3)).copy()
    img[N3>0.992]=col((200,230,255))
    for sgn,c in [(-1,(0,220,255)),(1,(255,170,60))]:
        cx=0.5+sgn*0.34*(1-smooth(0.05,0.62,Y))+0.03*np.sin(Y*9+sgn)
        w=0.028+0.075*smooth(0.55,1.0,Y)
        river=np.exp(-np.abs(X-cx)**2/(2*w**2))
        flow=0.75+0.25*np.sin(Y*80-t*12+N1*7)
        img=lerp(img,col(c),np.clip(river*flow,0,1)[...,None]*0.9)
    # nós de encontro
    for i,(sx,sy) in enumerate([(0.5,0.66),(0.42,0.80),(0.60,0.88)]):
        d=np.sqrt(((X-sx)*0.75)**2+(Y-sy)**2)
        img=lerp(img,col((255,255,255)),(np.exp(-d*50)*(0.6+0.4*np.sin(t*8-i)))[...,None])
    img=lerp(img,col((255,255,255)),(M_DIGITAP*smooth(0.15,0.5,t)*0.97)[...,None])
    img=lerp(img,col((140,255,190)),(M_CONF*smooth(0.5,0.85,t)*0.92)[...,None])
    img=lerp(img,col((0,240,255)),(M_AUTO*smooth(0.7,1.0,t)*0.9)[...,None])
    return img

def scene_forest(t):  # floresta de muitas raizes; frase; assinatura
    img=np.tile(col((4,10,22)),(GH,GW,1)).astype(np.float32)
    img[N3>0.991]=col((210,235,255))
    ground=0.74
    img=lerp(img,col((16,40,26)),smooth(ground,ground+0.02,Y)[...,None]*0.85)
    for k in range(7):
        x0=0.09+k*0.135; h=0.16+0.10*((k*29)%7)/7; cy=ground-h
        trunk=np.exp(-np.abs(X-x0)*130)*smooth(ground+0.01,ground-0.01,Y)*smooth(cy-0.03,cy+0.02,Y)
        img=lerp(img,col((170,115,65)),np.clip(trunk,0,1)[...,None]*0.95)
        d=np.sqrt(((X-x0)*1.35)**2+(Y-cy)**2)
        canopy=np.exp(-(d/0.062)**2)*(0.6+0.4*N2)
        c=[(40,200,110),(0,220,200),(255,170,70),(180,120,255),(90,230,140),(0,200,255),(255,120,180)][k]
        img=lerp(img,col(c),np.clip(canopy,0,1)[...,None]*0.8)
        for sgn in (-1,0,1):
            cx=x0+sgn*0.045*smooth(ground,0.92,Y)+0.008*np.sin(Y*16+k*2)
            line=np.exp(-np.abs(X-cx)*280)*smooth(ground-0.01,ground+0.02,Y)*(1-smooth(0.90,0.96,Y))
            img=lerp(img,col((120,255,160)),np.clip(line,0,1)[...,None]*0.85)
    img=lerp(img,col((255,255,255)),(M_FRASE1*smooth(0.05,0.35,t)*0.96)[...,None])
    img=lerp(img,col((170,255,200)),(M_FRASE2*smooth(0.30,0.55,t)*0.96)[...,None])
    img=lerp(img,col((255,255,255)),(mask(['DIGITAP'],38,62)*smooth(0.62,0.85,t)*0.97)[...,None])
    img=lerp(img,col((0,240,255)),(mask(['digitap.com.br'],18,74)*smooth(0.72,0.92,t)*0.95)[...,None])
    if (t*2)%2<1:
        cur=(X>0.80)&(X<0.835)&(Y>0.925)&(Y<0.96); img[cur]=col((0,255,220))
    return img

SEG=[(0,20,scene_dawn),(18,38,scene_seed),(36,54,scene_wave),(52,70,scene_ocean),
     (68,86,scene_soil),(84,104,scene_dataflood),(102,122,scene_river),
     (120,140,scene_confluence),(138,156,scene_code),(154,176,scene_planet),
     (174,196,scene_forest)]
def render(t):
    acc=None; wsum=0
    for a,b,fn in SEG:
        if a-0.001<=t<=b+0.001:
            w=smooth(a,a+1.2,t)*(1-smooth(b-1.2,b,t)) if a>0 else (1-smooth(b-1.2,b,t))
            w=max(w,0.02)
            im=fn(np.clip((t-a)/(b-a),0,1))
            acc=im*w if acc is None else acc+im*w; wsum+=w
    img=acc/max(wsum,1e-6)
    # fio-raiz luminoso atravessando a obra inteira (base da tela, cresce)
    prog=np.clip(t/DUR,0,1)
    root_y=0.965-0.012*np.sin(X*18+t*0.7)
    thread=np.exp(-np.abs(Y-root_y)*130)*smooth(prog,prog-0.04,X)*0.55
    img=lerp(img,col((140,255,170)),np.clip(thread,0,1)[...,None])
    tip=np.exp(-(((X-prog)*0.75)**2+(Y-0.965)**2)*900)
    img=lerp(img,col((255,255,220)),tip[...,None]*0.9)
    vig=1-0.42*(((X-0.5)*1.1)**2+((Y-0.5)*0.9)**2)
    img*=vig[...,None]
    img*=smooth(0,0.9,t)*(1-smooth(194.8,196,t)*0.92)
    return to_frame(img)

def sonoplastia(path='/tmp/filme-autoral/sono.wav'):
    sr=44100; n=int(sr*DUR); tt=np.arange(n)/sr; out=np.zeros(n)
    chords=[(110,165,220),(87.3,131,175),(98,147,196),(82.4,123,165),(110,147,220)]
    for i,ch in enumerate(chords*6):
        a=i*7.0; seg=(tt>=a)&(tt<a+8.5)
        if not seg.any(): break
        env=np.sin(np.pi*np.clip((tt[seg]-a)/8.5,0,1))**2
        for f in ch: out[seg]+=0.032*env*np.sin(2*np.pi*f*tt[seg]+f)
    rng2=np.random.default_rng(3); noise=rng2.standard_normal(n)
    river=np.convolve(noise,np.ones(400)/400,mode='same')*8
    out+=river*0.045*(0.35+0.65*np.exp(-((tt-112)/26)**2)+0.4*np.exp(-((tt-60)/18)**2))
    # motivo da semente: três notas que voltam no fim
    for base in (14,86,182):
        for j,f in enumerate((523.25,659.25,783.99)):
            a=base+j*0.55; i=int(a*sr); L=int(1.4*sr)
            env=np.exp(-np.arange(L)/(0.45*sr))
            out[i:i+L]+=0.05*env*np.sin(2*np.pi*f*np.arange(L)/sr)
    for start in np.arange(100,150,0.5):
        i=int(start*sr); L=int(0.03*sr)
        out[i:i+L]+=0.04*np.sin(2*np.pi*880*np.arange(L)/sr)*np.exp(-np.arange(L)/(0.008*sr))
    out*=smooth(0,2,tt)*(1-smooth(192,196,tt))
    import wave
    with wave.open(path,'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(out,-0.9,0.9)*32767).astype(np.int16).tobytes())

if __name__=='__main__':
    os.makedirs('/tmp/filme-autoral',exist_ok=True)
    if len(sys.argv)>1 and sys.argv[1]=='stills':
        for t in (10,28,45,61,77,94,112,130,147,165,188):
            Image.fromarray(render(t)).save(f'/tmp/filme-autoral/still_{t}.png')
        print('stills ok'); sys.exit()
    sonoplastia()
    base=os.path.expanduser('~/workspace/goals/instagram-que-monetiza-de-forma-sustent-vel/files')
    out=f'{base}/digitap-filme-autoral-raiz-floresta-revisao.mp4'
    cmd=['ffmpeg','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','20','-i','-',
         '-i','/tmp/filme-autoral/v1.mp3','-i','/tmp/filme-autoral/v2.mp3','-i','/tmp/filme-autoral/v3.mp3','-i','/tmp/filme-autoral/sono.wav',
         '-filter_complex',
         '[1:a]adelay=2000|2000[a1];[2:a]adelay=56000|56000[a2];[3:a]adelay=114000|114000[a3];'
         '[4:a]volume=0.5[sono];[a1][a2][a3][sono]amix=inputs=4:duration=longest:normalize=0,alimiter=limit=0.95[a]',
         '-map','0:v','-map','[a]','-t','196','-c:v','libx264','-pix_fmt','yuv420p','-crf','21','-preset','fast',
         '-c:a','aac','-b:a','160k',out]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
    from multiprocessing import Pool
    def frame(i): return render(i/20).tobytes()
    with Pool(4) as pool:
        for i,b in enumerate(pool.imap(frame,range(int(20*DUR)),chunksize=8)):
            p.stdin.write(b)
            if i%400==0: print(i//20,'s',flush=True)
    p.stdin.close(); p.wait(); print('done',p.returncode,out)
