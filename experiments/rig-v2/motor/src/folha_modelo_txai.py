#!/usr/bin/env python3
"""Folha modelo TxAI — base de movimento sem comer o corpo (pedido Marcos 2026-12-13).

Regra de construcao: tronco e cabeca SEMPRE completos e rigidos (identidade,
fibras, raizes). Bracos e pernas esticam a partir do ombro/quadril com
alongamento radial dos proprios glifos da arte aprovada — nada e recortado do
tronco para virar membro. Posicoes alem da frente: tres-quartos e perfil por
compressao horizontal + deslocamento do olhar (estudo de silhueta, nao arte nova).
"""
import importlib.util, math, os
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("v2", os.path.join(HERE, "build_ascii_articulado_v2.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
GLYPHS, ANCH, font = m.GLYPHS, m.ANCH, m.font
BG, CYAN, MAG, GREEN, GOLD = m.BG, m.CYAN, m.MAG, m.GREEN, m.GOLD

# pose: rotacao/alongamento por membro (graus, fator), squash x, salto, olhar
POSES = [
    ("01 frente // base",        dict()),
    ("02 bracos abertos",        dict(arm_l=(38,1.45), arm_r=(-38,1.45))),
    ("03 bracos pra cima",       dict(arm_l=(108,1.85), arm_r=(-108,1.85), jump=26)),
    ("04 desenhando // lado",    dict(arm_r=(-72,1.65), arm_l=(18,1.2), gaze=(1,.3), tilt=.05)),
    ("05 passo // caminhando",   dict(leg_l=(26,1.35), leg_r=(-24,1.35), arm_l=(-20,1.25), arm_r=(20,1.25), tilt=.04)),
    ("06 pulo // pernas abertas",dict(leg_l=(30,1.28), leg_r=(-30,1.28), arm_l=(95,1.45), arm_r=(-95,1.45), jump=64)),
    ("07 tres-quartos",          dict(sx=.78, gaze=(.8,0), arm_r=(-46,1.4), leg_r=(-16,1.25))),
    ("08 perfil // estudo",      dict(sx=.55, gaze=(1.4,0), arm_r=(-58,1.5), arm_l=(-30,1.3), leg_l=(20,1.3), leg_r=(-18,1.3))),
]

def panel(pose, pw=660, ph=900):
    img = Image.new("RGB", (pw, ph), BG); d = ImageDraw.Draw(img, "RGBA")
    for x in range(0, pw, 44): d.line([(x,0),(x,ph)], fill=(8,20,34))
    for y in range(0, ph, 44): d.line([(0,y),(pw,y)], fill=(8,20,34))
    cw, ch = 600.0, 656.0
    cx, floor = pw/2, ph-70-pose.get("jump",0)
    sx = pose.get("sx",1.0)
    def base(u,v):
        x = cx + (u-.5)*cw*sx + pose.get("tilt",0)*(.85-v)*cw
        return (x, floor-(1-v)*ch)
    def limb(u,v,anchor,rot_deg,stretch):
        a = base(*anchor); p = base(u,v)
        x,y = (p[0]-a[0])*stretch, (p[1]-a[1])*stretch
        t = math.radians(rot_deg); ca,sa = math.cos(t),math.sin(t)
        return (a[0]+x*ca-y*sa, a[1]+x*sa+y*ca)
    order = {"leg_l":0,"leg_r":0,"torso":2,"head":3,"arm_l":4,"arm_r":4,"leaf":5,"antenna":5,"seed":6}  # bracos levantados nao somem atras da cabeca
    gf = font(8)
    for u,v,ch_,col,reg in sorted(GLYPHS, key=lambda g: order[g[4]]):
        if reg in ("arm_l","arm_r","leg_l","leg_r") and reg in pose:
            anch = {"arm_l":"shoulder_l","arm_r":"shoulder_r","leg_l":"hip_l","leg_r":"hip_r"}[reg]
            # mistura: perto da articulacao fica, ponta estica (sem rasgar a fibra)
            w = min(1., max(0., (abs(u-.5)-.16)/.18)) if "arm" in reg else min(1., max(0., (v-.84)/.13))
            p = m.lerp2(base(u,v), limb(u,v,ANCH[anch],*pose[reg]), .25+.75*w)
        else:
            p = base(u,v)
            if reg=="head":  # olhar desloca so os olhos
                for e in ("eye_l","eye_r"):
                    eu,ev = ANCH[e]
                    if ((u-eu)/.115)**2+((v-ev)/.085)**2 < 1:
                        g = pose.get("gaze",(0,0)); p=(p[0]+g[0]*10*sx, p[1]+g[1]*8)
        if sx < .62 and reg=="head":  # perfil: olho distante some, sobra o da frente
            eu,ev = ANCH["eye_l"]
            if ((u-eu)/.13)**2+((v-ev)/.10)**2 < 1: col=tuple(int(c*.3) for c in col)
        if -10 < p[0] < pw+10 and -10 < p[1] < ph+10:
            d.text(p, ch_, font=gf, fill=col, anchor="mm")
    d.line([(30,ph-52),(pw-30,ph-52)], fill=(0,120,150), width=3)
    return img

def main():
    cols, rows, pw, ph, head = 4, 2, 660, 900, 110
    sheet = Image.new("RGB", (cols*pw, head+rows*(ph+54)), BG); d = ImageDraw.Draw(sheet)
    d.text((36,26), "TXAI // FOLHA MODELO — BASE DE MOVIMENTO", font=font(44), fill=CYAN)
    d.text((36,80), "tronco + cabeca completos // bracos e pernas esticados da articulacao // sem comer o corpo",
           font=font(26), fill=(150,200,220))
    for i,(name,pose) in enumerate(POSES):
        x,y = (i%cols)*pw, head+(i//cols)*(ph+54)
        sheet.paste(panel(pose,pw,ph),(x,y))
        d.rectangle([x+6,y+6,x+pw-6,y+ph-6], outline=(0,90,115), width=2)
        d.text((x+24,y+ph+8), name, font=font(30), fill=GREEN)
    out = os.path.join(HERE,"folha-modelo-txai.png"); sheet.save(out); print(out, sheet.size)

if __name__=="__main__":
    main()
