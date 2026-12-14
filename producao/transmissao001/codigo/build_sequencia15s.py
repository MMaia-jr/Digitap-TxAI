import numpy as np, subprocess, math
from PIL import Image, ImageDraw, ImageFont

GW, GH = 120, 160          # grade de células
TW, TH = 9, 12             # tile do glifo -> 1080x1920
FPS, DUR = 20, 15.0
rng = np.random.default_rng(7)

yy, xx = np.mgrid[0:GH, 0:GW].astype(np.float32)
X, Y = xx/GW, yy/GH        # 0..1
ASP = GH/GW                # aspecto p/ distâncias

def noise(seed, octaves=(3,6,12,24)):
    r = np.random.default_rng(seed); out = np.zeros((GH,GW),np.float32); amp=1.0
    for o in octaves:
        small = r.random((o, max(2,int(o*GW/GH)))).astype(np.float32)
        img = Image.fromarray((small*255).astype(np.uint8)).resize((GW,GH), Image.BICUBIC)
        out += np.asarray(img,np.float32)/255*amp; amp*=0.55
    return out/out.max()

N1,N2,N3 = noise(1),noise(2),noise(3)
def smooth(a,b,x):
    t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def lerp(a,b,t): return a+(b-a)*t
def col(c): return np.array(c,np.float32)/255

# ---------- máscaras de texto estêncil (sacas) ----------
def text_mask(lines, size=26):
    img=Image.new('L',(GW*4,GH*4),0); d=ImageDraw.Draw(img)
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',size*4//2)
    y=GH*4//2 - len(lines)*size
    for ln in lines:
        w=d.textlength(ln,font=f); d.text(((GW*4-w)/2,y),ln,font=f,fill=255); y+=size*2
    return np.asarray(img.resize((GW,GH),Image.LANCZOS),np.float32)/255
STENCIL = text_mask(['CAFÉ 1920'],40)
NUM = text_mask(['277.355'],52)

# ---------- cena 1: amanhecer cafezal ----------
STENCIL=np.roll(STENCIL,-28,axis=0)
NUM=np.roll(NUM,34,axis=0)
def scene_dawn(t):
    # câmera: push-in lento + pan
    z = 1.0+0.18*t; cx = 0.5-0.04*t
    x = (X-cx)*z+0.5; y = (Y-0.42)*z+0.42
    img = np.zeros((GH,GW,3),np.float32)
    sunx, suny = 0.62, 0.40
    d = np.sqrt(((x-sunx)*0.75)**2+(y-suny)**2)
    sky = lerp(col((10,14,38)), col((94,34,72)), np.clip(1-y/0.45,0,1)[...,None])
    sky = lerp(sky, col((255,138,60)), (np.exp(-d*4.5)*0.9)[...,None])
    sky = lerp(sky, col((255,214,140)), (np.exp(-d*14))[...,None])
    img[:] = sky
    # camadas de montanha
    layers=[(0.40,0.05,(38,30,66),3.1),(0.47,0.06,(26,42,52),5.7),(0.55,0.07,(16,48,40),8.3)]
    for base,amp,c,ph in layers:
        ridge = base + amp*np.sin(x*5+ph) + amp*0.6*np.sin(x*11+ph*2) + (N2-0.5)*0.02
        m = smooth(ridge,ridge+0.012,y)
        shade = 0.75+0.5*N1
        img = lerp(img, col(c)*shade[...,None], m[...,None])
        # névoa na crista
        img = lerp(img, col((240,170,140)), (np.exp(-np.abs(y-ridge)*60)*0.35)[...,None])
    # chão: fileiras de café em perspectiva
    hor=0.60
    g = smooth(hor,hor+0.02,y)
    depth = np.clip((y-hor)/0.4,0,1)
    u = (x-0.5)/np.maximum(y-hor,0.015)
    rows = 0.5+0.5*np.sin(u*22 + N1*2)
    bushes = smooth(0.35,0.75,rows) * (0.6+0.4*np.sin(y*160+N2*9))
    ground = lerp(col((24,52,30)), col((74,138,60)), bushes[...,None])
    ground = lerp(ground, col((164,104,58)), ((1-bushes)*0.55)[...,None])  # terra entre fileiras
    ground *= (0.6+0.85*depth)[...,None]
    ground = lerp(ground, col((255,160,90)), (np.exp(-np.abs(x-sunx)*6)*depth*0.25)[...,None])
    img = lerp(img, ground, g[...,None])
    # pontos de cereja madura
    cherry = (N3>0.93)&(y>0.68)
    img[cherry] = lerp(img[cherry], col((230,60,70)), 0.8)
    return img

# ---------- cena 2: sacas de café / armazém ----------
SACKS=[]
for row in range(6):
    for c in range(4):
        SACKS.append((0.14+c*0.24+(0.05 if row%2 else -0.02), 0.16+row*0.15))
def scene_sacks(t):
    z=1.0+0.25*t; x=(X-0.5)*z+0.5; y=(Y-0.5)*z+0.5
    img=np.tile(col((26,18,12)),(GH,GW,1)).astype(np.float32)
    img*= (0.7+0.5*N1)[...,None]
    # feixe de luz diagonal
    beam=np.exp(-np.abs((x*0.7+y)-0.95)*3.2)
    for sx,sy in SACKS:
        dx=(x-sx)/0.135; dy=(y-sy)/0.082
        r=dx**4+dy**4  # superelipse = saca estufada
        m=smooth(1.0,0.92,r)
        if m.max()<=0: continue
        shade=np.clip(1.3-r*1.15,0.12,1.3)*(0.72+0.5*N2)*(0.85+0.3*((sx*7+sy*13)%1))
        weave=0.92+0.08*np.sin(xx*3.1)*np.sin(yy*3.1)
        sack=lerp(col((112,84,52)),col((196,158,102)),np.clip(shade-0.3,0,1)[...,None])
        sack*=weave[...,None]
        seam=smooth(0.012,0.0,np.abs(dy+0.55))*smooth(0.8,0.6,np.abs(dx))
        sack*= (1-seam*0.45)[...,None]
        img=lerp(img,sack,m[...,None])
    # estêncil na saca central + número materializando
    st=smooth(0.4,0.9,t)*STENCIL
    img=lerp(img,col((30,18,10)),(st*0.95)[...,None])
    num=smooth(0.55,1.0,t)*NUM
    img=lerp(img,col((255,244,214)),(num*0.97)[...,None])
    img=lerp(img,col((255,190,120)),(beam*0.20)[...,None])
    # poeira no feixe
    dust=(N3>0.985)&(beam>0.35)
    img[dust]=lerp(img[dust],col((255,230,190)),0.9)
    return img

# ---------- cena 3: grãos macro ----------
BEANS=[]
r=np.random.default_rng(11)
for i in range(170):
    BEANS.append((r.random(),r.random(),r.uniform(0.06,0.13),r.uniform(0,math.pi)))
def scene_beans(t):
    z=1.0+0.5*t; x=(X-0.5)*z+0.5; y=(Y-0.5)*z+0.5
    img=np.tile(col((20,12,8)),(GH,GW,1)).astype(np.float32)
    for bx,by,br,ang in BEANS:
        ca,sa=math.cos(ang),math.sin(ang)
        px,py=x-bx,(y-by)*1.4
        u=px*ca+py*sa; v=-px*sa+py*ca
        q=(u/(br*0.62))**2+(v/br)**2
        m=smooth(1.0,0.9,q)
        if m.max()<=0: continue
        shade=np.clip(1.2-q*0.9,0.15,1.2)
        bean=lerp(col((84,48,26)),col((196,128,72)),np.clip(shade-0.2,0,1)[...,None])
        crease=np.exp(-np.abs(u)*90)*smooth(0.85,0.4,np.abs(v/br))
        bean*=(1-crease*0.7)[...,None]
        spec=np.exp(-(((u+br*0.2)**2+(v-br*0.35)**2)/(br*0.28)**2))
        bean=lerp(bean,col((255,214,160)),(spec*0.55)[...,None])
        img=lerp(img,bean,m[...,None])
    return img

# ---------- cena 4: semente na cinza, fumaça, broto ----------
def scene_seed(t):
    # terra escura com cinza
    img=lerp(col((24,18,14)),col((66,52,38)),N1[...,None])
    ash=smooth(0.55,0.8,N2)
    img=lerp(img,col((150,146,140)),(ash*0.5)[...,None])
    img*= (0.55+0.65*np.exp(-(((X-0.5)*0.8)**2+(Y-0.62)**2)*2.2))[...,None]
    # semente grande centro-baixo
    dx=(X-0.5)/0.17; dy=(Y-0.64)/0.13
    q=dx**2+dy**2; m=smooth(1.0,0.92,q)
    shade=np.clip(1.25-q*0.85,0.2,1.25)
    seed=lerp(col((96,64,34)),col((216,170,104)),np.clip(shade-0.25,0,1)[...,None])
    seed*=(0.85+0.3*N3)[...,None]
    crack=np.exp(-np.abs(dx-0.15*np.sin(dy*4))*14)*smooth(0.9,0.3,np.abs(dy))
    seed*=(1-crack*0.55)[...,None]
    img=lerp(img,seed,m[...,None])
    # broto crescendo da fenda
    grow=smooth(0.15,1.0,t)
    stem_y=0.60-grow*0.26
    stem=np.exp(-np.abs(X-0.5-0.03*np.sin((Y-stem_y)*9))*60)*smooth(stem_y-0.01,stem_y+0.03,Y)*smooth(0.62,0.58,Y)
    img=lerp(img,col((90,200,90)),np.clip(stem,0,1)[...,None])
    for sgn in (-1,1):
        lx=0.5+sgn*(0.02+grow*0.10); ly=stem_y+0.005
        ca,sa=0.8,sgn*0.6; px,py=X-lx,(Y-ly)*1.5
        leaf_q=(((px*ca+py*sa)/(0.015+grow*0.085))**2+((-px*sa+py*ca)/(0.008+grow*0.03))**2)
        leaf=smooth(1.0,0.7,leaf_q)*grow
        img=lerp(img,col((70,220,110)),leaf[...,None])
    # fumaça subindo em espirais
    for k,ph in enumerate((0.0,2.1,4.2)):
        cx=0.5+0.10*np.sin(Y*7+ph+t*3.0)*(0.62-Y)
        wisp=np.exp(-np.abs(X-cx)*38)*smooth(0.62,0.45,Y)*smooth(0.05,0.30,Y)
        img=lerp(img,col((205,215,225)),(wisp*0.16)[...,None])
    # brasa / luz nascendo
    glow=np.exp(-(((X-0.5)*0.9)**2+(Y-0.55)**2)*5)*grow
    img=lerp(img,col((160,255,180)),(glow*0.28)[...,None])
    return img

# ---------- atlas de glifos ----------
RAMP=" .:-=+*#%@"
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',13)
atlas=[]
for ch in RAMP:
    im=Image.new('L',(TW,TH),0); d=ImageDraw.Draw(im)
    d.text((0,-1),ch,font=font,fill=255)
    atlas.append(np.asarray(im,np.float32)/255)
atlas=np.stack(atlas)  # [10,TH,TW]

def to_frame(img):
    img=np.clip(img*(0.82+0.36*N3)[...,None],0,1)
    lum=np.clip(img@[0.299,0.587,0.114],0,1)
    idx=np.clip((lum**0.58*len(RAMP)).astype(int),0,len(RAMP)-1)
    glyph=atlas[idx]                       # GH,GW,TH,TW
    fg=np.clip(img*1.35+0.04,0,1)
    bg=img*0.32
    cell=bg[:,:,None,None,:]+(fg-bg)[:,:,None,None,:]*glyph[...,None]
    frame=cell.transpose(0,2,1,3,4).reshape(GH*TH,GW*TW,3)
    return (np.clip(frame,0,1)*255).astype(np.uint8)

def render(t):
    # linha do tempo: amanhecer 0-5, sacas 4.2-9, grãos 8.2-11.5, semente 10.8-15
    if t<4.2: img=scene_dawn(t/5)
    elif t<5.0: img=lerp(scene_dawn(t/5),scene_sacks((t-4.2)/4.8),smooth(4.2,5.0,t))
    elif t<8.2: img=scene_sacks((t-4.2)/4.8)
    elif t<9.0: img=lerp(scene_sacks((t-4.2)/4.8),scene_beans((t-8.2)/3.3),smooth(8.2,9.0,t))
    elif t<10.8: img=scene_beans((t-8.2)/3.3)
    elif t<11.6: img=lerp(scene_beans((t-8.2)/3.3),scene_seed((t-10.8)/4.2),smooth(10.8,11.6,t))
    else: img=scene_seed((t-10.8)/4.2)
    # vinheta cinematográfica + fade in/out
    vig=1-0.45*(((X-0.5)*1.1)**2+((Y-0.5)*0.9)**2)
    img*=vig[...,None]
    img*= smooth(0,0.6,t)* (1-smooth(14.6,15.0,t)*0.85)
    return to_frame(img)

if __name__=='__main__':
    import sys
    if len(sys.argv)>1 and sys.argv[1]=='stills':
        for t in (2.0,6.5,10.0,14.2):
            Image.fromarray(render(t)).save(f'/tmp/seq15/still_{t}.png')
        print('stills ok')
    else:
        cmd=['ffmpeg','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),
             '-i','-','-i','/tmp/seq15/voz2.mp3','-filter_complex',
             '[1:a]adelay=400|400,apad[a]','-map','0:v','-map','[a]','-t','15',
             '-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-c:a','aac','-shortest',
             '/tmp/seq15/seq15.mp4']
        p=subprocess.Popen(cmd,stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
        for i in range(int(FPS*DUR)):
            p.stdin.write(render(i/FPS).tobytes())
        p.stdin.close(); p.wait(); print('done',p.returncode)
