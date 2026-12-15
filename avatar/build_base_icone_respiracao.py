#!/usr/bin/env python3
"""Base de ícone TxAI — respiração coerência 5,5–5,5 (escolha C de Marcos).

Redesenho da capa anterior, densa demais pro ícone: avatar grande, UM objeto
grande (anéis de respiração + coluna de chakras com @ grandes), cortina só
nas bordas em caracteres grandes, sem texto miúdo. Matéria ASCII real do v4
(célula a célula da arte aprovada), rosto preto identidade, cores vivas, luz
acesa. Sem mantra/símbolo sagrado; Marcos valida na prática de Tantra Yoga.

3 bases comparáveis dentro da escolha C:
  A Equilibrada    — avatar 0.88, anéis médios, chakras grandes
  B Objeto máximo  — anéis e chakras enormes, avatar 0.78 (recomendada p/ gerador)
  C Rosto máximo   — avatar 0.96, anéis finos atrás
Saída: PNG 1024 (base p/ aplicar), prévia 128/64 sobre escuro e branco,
GIF loop coerência 11s da recomendada. Limite: quem anima o ícone é a Meta
a partir da base aplicada; loop não sobe cru.
"""
import importlib.util, math, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
V4 = os.path.join(HERE, "..", "avatar-txai-evolucao-v4-2026-12-14", "build_avatar_v4.py")
spec = importlib.util.spec_from_file_location("v4", V4)
v4 = importlib.util.module_from_spec(spec); spec.loader.exec_module(v4)

W = H = 1024
BG, MONO = v4.BG, v4.MONO
CYAN, GOLD, WHITE = v4.CYAN, v4.GOLD, v4.WHITE
CHAKRAS = [(255,60,60),(255,140,40),(255,215,60),(60,230,130),
           (60,170,255),(120,90,255),(210,120,255)]  # base->topo
EDGE_WORDS = ["TXAI","RIO","RAIZ","MÃE","NÓS","VIVO"]

def font(sz): return ImageFont.truetype(MONO, sz)

def edge_curtain(d, t):
    # cortina só nas bordas, caracteres grandes (legível como matéria, não texto)
    cols = [(36, CYAN), (W-70, GOLD)]
    for x, col in cols:
        for i, w in enumerate(EDGE_WORDS):
            y = 70 + i*160 + int(18*math.sin(t*0.57 + i))
            d.text((x, y), "~", font=font(40), fill=col+(70,), anchor="mm")

def rings(d, phase, rmax, width, alpha):
    # anéis ASCII de respiração: caracteres grandes ao redor do corpo
    cx, cy = W/2, H*0.52
    for k in range(2):
        r = rmax*(0.62+0.19*k)*(0.92+0.08*phase)
        n = 28+8*k
        for i in range(n):
            a = 2*math.pi*i/n + t_rot*0.05*(1 if k%2 else -1)
            x, y = cx+r*math.cos(a), cy+r*0.92*math.sin(a)
            ch = "~" if i%3 else "o"
            col = CYAN if k<2 else GOLD
            d.text((x,y), ch, font=font(width), fill=col+(alpha,), anchor="mm")

t_rot = 0.0
def draw_avatar(d, scale, expand):
    gw = W*scale*(1+expand); cw = gw/v4.COLS; chh = cw/0.52
    gh = v4.ROWS*chh*(1+expand*0.8)
    x0, y0 = (W-gw)/2, H*0.97-gh
    f = font(max(8,int(chh*0.92)))
    for c,r,ch,col,lum in v4.CELLS:
        if ch!=" ":
            d.text((x0+c*cw, y0+r*chh), ch, font=f, fill=col+(255,))
    for ex,ey in (v4.EYE_L, v4.EYE_R):
        d.text((x0+ex*gw, y0+ey*gh), "@", font=font(48), fill=CYAN+(255,), anchor="mm")
    return x0,y0,gw,gh

def chakras(d, x0,y0,gw,gh, size, phase):
    # coluna grande no eixo do corpo, base->topo, pulsa junto (coerência)
    cx = x0+gw*0.5
    ys = [0.93,0.84,0.75,0.65,0.54,0.40,0.20]
    for (col, fy) in zip(CHAKRAS, ys):
        s = int(size*(0.9+0.25*phase))
        y = y0+gh*fy
        d.ellipse([cx-s*0.62,y-s*0.62,cx+s*0.62,y+s*0.62], fill=(2,8,13,235))
        d.text((cx,y), "@", font=font(s), fill=col+(255,), anchor="mm")

VARIANTS = {
 "a-equilibrada":   dict(scale=0.88, rmax=430, ring_w=44, ring_a=170, chk=64),
 "b-objeto-maximo": dict(scale=0.78, rmax=480, ring_w=58, ring_a=220, chk=84),
 "c-rosto-maximo":  dict(scale=0.96, rmax=400, ring_w=34, ring_a=120, chk=54),
}

def compose(name, t=2.75):  # t=2.75: meio da inspiração (5,5s)
    global t_rot; t_rot = t
    p = VARIANTS[name]
    phase = 0.5-0.5*math.cos(2*math.pi*t/11.0)  # coerência 5,5-5,5
    im = Image.new("RGB",(W,H),BG); d = ImageDraw.Draw(im,"RGBA")
    edge_curtain(d,t)
    rings(d, phase, p["rmax"], p["ring_w"], p["ring_a"])
    box = draw_avatar(d, p["scale"], expand=0.03*phase)
    chakras(d, *box, p["chk"], phase)
    return im

def preview(im, name):
    sheet = Image.new("RGB",(640,300),(245,245,245)); d=ImageDraw.Draw(sheet)
    x=20
    for sz in (256,128,64):
        small = im.resize((sz,sz), Image.LANCZOS)
        sheet.paste(small,(x,20)); d.text((x,20+sz+8),f"{sz}px",fill=(0,0,0))
        x += sz+24
    sheet.save(os.path.join(HERE,f"txai-base-{name}-previa-icones.png"))

if __name__=="__main__":
    for name in VARIANTS:
        im = compose(name)
        im.save(os.path.join(HERE,f"txai-base-{name}.png"))
        preview(im,name)
        print(name, im.size)
    # loop coerência da recomendada B: 11s, 10fps, 512px
    frames=[compose("b-objeto-maximo", t=i/10).resize((512,512),Image.LANCZOS)
            for i in range(110)]
    frames[0].save(os.path.join(HERE,"txai-base-b-objeto-maximo-respiracao.gif"),
                   save_all=True, append_images=frames[1:], duration=100, loop=0)
    print("gif ok", len(frames))
