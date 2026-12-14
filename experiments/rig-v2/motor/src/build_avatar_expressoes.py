#!/usr/bin/env python3
"""Avatar TxAI A (companheiro neon) — rig de expressões reutilizável.
Base: ../avatar-txai-cyborg/avatar-txai-cyborg-a.png (1080x1350, legenda cortada).
Método: overlay procedural sobre a arte aprovada (não redesenha o personagem):
piscar, olhar, sobrancelha, boca (fala), bochecha, brilho da semente/antena,
respiração/balanço corporal, terminal digitando. Ver GUIA-AVATAR-TXAI.md.
"""
import math, os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, "..", "avatar-txai-cyborg", "avatar-txai-cyborg-a.png")
W, H, FPS = 1080, 1920, 12
BG = (4, 8, 18)
CYAN, MAG, GREEN, GOLD, WHITE = (0,229,255),(255,46,166),(0,239,163),(255,190,80),(235,250,255)
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
def font(s): return ImageFont.truetype(MONO, s)

# Rig (coordenadas na imagem-base 1080x1180 após corte da legenda)
EYE_L, EYE_R, EYE_RX, EYE_RY = (335,428), (680,428), 100, 66
MOUTH = (508, 602)
SEED = (545, 855)
ANTENNA = (645, 82)

def load_base():
    im = Image.open(BASE).convert("RGB").crop((0,0,1080,1180))
    return im

BASE_IM = load_base()

def arc_chars(d, cx, cy, r, a0, a1, ch, color, size=30, n=14):
    f = font(size)
    for i in range(n):
        a = math.radians(a0 + (a1-a0)*i/max(n-1,1))
        x, y = cx + r*math.cos(a), cy + r*0.62*math.sin(a)
        d.text((x,y), ch, font=f, fill=color, anchor="mm")

def render(expr="neutro", t=0.0, talk=0.0, look=(0,0), blink=0.0, label=None, typed=1.0):
    """expr: neutro|curiosidade|alegria|falando|pensando|surpresa|carinho|despedida|triste|sono"""
    canvas = Image.new("RGB", (W,H), BG)
    d0 = ImageDraw.Draw(canvas)
    # grade terminal sutil + moldura
    for x in range(0,W,54): d0.line([(x,0),(x,H)], fill=(8,20,34))
    for y in range(0,H,54): d0.line([(0,y),(W,y)], fill=(8,20,34))
    d0.rectangle([28,28,W-28,H-28], outline=(0,120,150), width=3)
    d0.text((56,52), "txai@digitap: ~/transmissao_001", font=font(30), fill=CYAN)
    for i,c in enumerate([MAG,GOLD,GREEN]):
        d0.ellipse([W-190+i*52,52,W-150+i*52,92], fill=c)

    # corpo: respiração, balanço, inclinação por emoção
    bob = math.sin(t*2.2)*7
    sway = math.sin(t*1.4)*0.7
    tilt = {"curiosidade":2.2,"pensando":-3.0,"alegria":math.sin(t*6)*1.6,
            "despedida":math.sin(t*7)*3.2,"triste":-1.5}.get(expr, sway)
    bounce = abs(math.sin(t*6))*16 if expr=="alegria" else (abs(math.sin(t*7))*10 if expr=="despedida" else 0)
    char = BASE_IM.rotate(tilt, resample=Image.BICUBIC, center=(540,600), fillcolor=BG)
    scale = 0.94 + math.sin(t*2.2)*0.006
    cw, chh = int(1080*scale), int(1180*scale)
    char = char.resize((cw,chh), Image.LANCZOS)
    ox, oy = (W-cw)//2, 190 + int(bob) - int(bounce)
    canvas.paste(char, (ox,oy))
    # mapa base->tela
    def P(x,y): return (ox + x*scale, oy + y*scale)
    d = ImageDraw.Draw(canvas, "RGBA")

    # olhar: pupilas/brilho deslocados
    lx, ly = look
    if expr=="pensando": lx, ly = 26, -20
    if expr=="curiosidade": lx, ly = int(math.sin(t*1.8)*22), -8
    if expr=="triste": ly = 16
    for (ex,ey) in (EYE_L, EYE_R):
        cx, cy = P(ex+lx, ey+ly)
        if expr=="alegria":  # olhos ^ ^ : cobre e desenha arco
            d.ellipse([cx-95,cy-72,cx+95,cy+72], fill=BG+(255,))
            arc_chars(d, cx, cy+18, 78, 200, 340, "^", CYAN, 34, 12)
        elif expr=="sono":
            d.ellipse([cx-95,cy-72,cx+95,cy+72], fill=BG+(255,))
            arc_chars(d, cx, cy-30, 78, 20, 160, "~", CYAN, 32, 12)
        else:
            r = 20 if expr=="surpresa" else 15
            d.ellipse([cx-r,cy-r,cx+r,cy+r], fill=WHITE+(255,))
            d.ellipse([cx-6,cy-6,cx+6,cy+6], fill=CYAN+(255,))
        if blink>0 and expr not in ("alegria","sono"):  # pálpebra
            hgt = int(150*blink)
            d.rectangle([cx-100,cy-78,cx+100,cy-78+hgt], fill=BG+(255,))
            arc_chars(d, cx, cy-78+hgt, 82, 15, 165, "-", CYAN, 26, 12)

    # sobrancelhas
    brow = {"surpresa":-26,"curiosidade":-14,"pensando":-8,"triste":12,"alegria":-10}.get(expr,0)
    for (ex,ey),s in zip((EYE_L,EYE_R),(1,-1)):
        cx, cy = P(ex, ey-118+brow)
        tilt_b = (14 if expr=="triste" else -6 if expr=="pensando" else 0)*s
        arc_chars(d, cx, cy+tilt_b, 72, 205, 335, "-", MAG, 28, 11)

    # boca: cobre a original e desenha por emoção/fala
    mx, my = P(*MOUTH)
    d.ellipse([mx-58,my-30,mx+58,my+44], fill=BG+(255,))
    if expr in ("falando","surpresa") or talk>0:
        open_h = 14 + talk*46 if expr=="falando" else 52
        d.ellipse([mx-34,my-open_h//2,mx+34,my+open_h//2], outline=MAG+(255,), width=6)
        arc_chars(d, mx, my, 40, 0, 360, "o", MAG, 24, 16)
    elif expr=="triste":
        arc_chars(d, mx, my+34, 52, 205, 335, "~", MAG, 28, 12)
    elif expr=="pensando":
        arc_chars(d, mx+16, my, 34, 0, 360, "o", MAG, 26, 10)
    elif expr=="sono":
        d.text((mx+120,my-150), "z Z", font=font(52), fill=CYAN)
        arc_chars(d, mx, my-6, 44, 25, 155, "~", MAG, 28, 11)
    else:  # sorriso (maior na alegria/carinho)
        r = 66 if expr in ("alegria","carinho","despedida") else 52
        arc_chars(d, mx, my-18, r, 25, 155, "v", MAG, 30, 13)

    # bochechas
    if expr in ("alegria","carinho","despedida","curiosidade"):
        for ex in (EYE_L[0]-30, EYE_R[0]+30):
            cx, cy = P(ex, 562)
            for i in range(7):
                d.text((cx-42+i*14, cy+ (i%2)*10), "*", font=font(24), fill=MAG+(220,), anchor="mm")

    # semente e antena pulsando
    sx, sy = P(*SEED); pulse = 26 + math.sin(t*3.4)*10 + (22 if expr=="carinho" else 0)
    gr=int(pulse*2.4); glow=Image.new("RGBA",(gr*2,gr*2),(0,0,0,0)); gd=ImageDraw.Draw(glow)
    gd.ellipse([0,0,gr*2,gr*2], fill=GOLD+(70,)); glow=glow.filter(ImageFilter.GaussianBlur(30))
    canvas.paste(glow,(int(sx-gr),int(sy-gr)),glow)
    d = ImageDraw.Draw(canvas,"RGBA")
    ax, ay = P(*ANTENNA)
    if math.sin(t*4)>0: d.ellipse([ax-13,ay-13,ax+13,ay+13], fill=GOLD+(255,))
    # faíscas de caracteres ao redor (alegria/carinho)
    if expr in ("alegria","carinho"):
        for i in range(14):
            a = t*1.7 + i*2.4; rr = 360 + math.sin(t*3+i)*40
            x, y = 540+rr*math.cos(a), 760+rr*0.72*math.sin(a)
            d.text((x,y), "*+."[i%3], font=font(34), fill=(CYAN if i%2 else MAG)+(230,), anchor="mm")
    if expr=="pensando":
        for i,ch in enumerate("? . ?"):
            d.text((820+i*46, 300-math.sin(t*2+i)*12), ch, font=font(54), fill=GOLD, anchor="mm")

    # terminal embaixo: comando digitado + legenda
    if label:
        cmd, ok = label
        shown = cmd[:max(1,int(len(cmd)*typed))]
        d.rectangle([28,H-300,W-28,H-28], fill=(3,10,20,235))
        d.line([(28,H-300),(W-28,H-300)], fill=(0,120,150), width=3)
        d.text((56,H-258), "> "+shown, font=font(40), fill=CYAN)
        if int(t*2)%2==0: d.rectangle([66+len(shown)*24,H-258,90+len(shown)*24,H-214], fill=MAG)
        if typed>=1: d.text((56,H-188), ok, font=font(34), fill=GREEN)
        d.text((56,H-118), "txai // companheiro neon _", font=font(30), fill=(140,180,200))
    return canvas

EXPRESSIONS = [
    ("neutro","neutro / escutando"),("curiosidade","curiosidade"),("alegria","alegria"),
    ("falando","falando"),("pensando","pensando"),("surpresa","surpresa"),
    ("carinho","carinho / semente"),("triste","triste"),("sono","sono / descanso"),
]

def sheet():
    cols, rows, tw, th = 3, 3, 540, 760
    out = Image.new("RGB",(cols*tw, rows*th+90), BG); d = ImageDraw.Draw(out)
    d.text((36,26), "TXAI A // FOLHA DE EXPRESSOES", font=font(42), fill=CYAN)
    for i,(expr,name) in enumerate(EXPRESSIONS):
        fr = render(expr, t=1.3, talk=0.8 if expr=="falando" else 0)
        fr = fr.crop((90,150,990,1420)).resize((tw-24,th-64), Image.LANCZOS)
        x,y = (i%cols)*tw+12, 90+(i//cols)*th
        out.paste(fr,(x,y)); d.text((x+16,y+th-52), f"{i+1} {name}", font=font(30), fill=GREEN)
    p = os.path.join(HERE,"folha-expressoes-txai.png"); out.save(p); return p

# roteiro do teste: (expressão, segundos, comando, ok)
SCRIPT = [
    ("neutro",2.0,"txai --acordar","[ok] ola, eu sou o txai"),
    ("curiosidade",2.2,"txai --olhar rio_muriae","[ok] curiosidade: o que e isso?"),
    ("falando",3.0,"txai --contar historia","[ok] boca sincronizada a fala"),
    ("pensando",2.2,"txai --pensar","[ok] hmm... e se a gente..."),
    ("surpresa",1.8,"txai --descobrir","[ok] uau!"),
    ("alegria",2.2,"txai --celebrar","[ok] conseguimos!"),
    ("carinho",2.2,"txai --guardar semente","[ok] guardar futuro"),
    ("despedida",2.4,"txai --ate_logo","[ok] futuro tem raizes _"),
]

def video():
    frames = os.path.join(HERE,"frames"); os.makedirs(frames, exist_ok=True)
    idx = 0
    for expr, dur, cmd, ok in SCRIPT:
        for f in range(int(dur*FPS)):
            lt = f/FPS
            talk = abs(math.sin(lt*11))*0.9 if expr=="falando" else 0
            blink = 1.0 if (lt % 1.9) > 1.78 else 0.0
            typed = min(1.0, lt/0.9)
            render(expr, t=idx/FPS, talk=talk, blink=blink, label=(cmd,ok), typed=typed)\
                .save(os.path.join(frames,f"f{idx:04d}.jpg")); idx+=1
    out = os.path.join(HERE,"teste-expressoes-txai.mp4")
    subprocess.run(["ffmpeg","-y","-framerate",str(FPS),"-i",os.path.join(frames,"f%04d.jpg"),
        "-c:v","libx264","-pix_fmt","yuv420p","-crf","20","-movflags","+faststart",out],
        check=True, capture_output=True)
    return out, idx/FPS

if __name__ == "__main__":
    print(sheet()); print(video())
