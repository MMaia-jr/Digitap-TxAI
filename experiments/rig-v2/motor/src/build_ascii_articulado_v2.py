#!/usr/bin/env python3
"""TxAI — ASCII articulado, experimento "O primeiro desenho".

Hipótese testada (proposta do colaborador, 2026-12-13): em vez de deformar a
rasterização do avatar, cada caractere da matriz ASCII original (150x136) é
associado a uma região anatômica e reposicionado a cada quadro por um
esqueleto próprio + cinemática inversa (IK) de dois ossos. Os caracteres são
a matéria; o esqueleto controla a anatomia. Nada é redesenhado: glifo e cor
vêm da arte aprovada (avatar A) e da matriz .txt preservada.

Cena curta: TxAI caminha pelo terminal carregando a semente, para diante de
uma área vazia, transfere o peso, segura a semente com uma mão, desenha com
a outra (caracteres surgem seguindo a mão: Rio Muriaé + broto), contempla,
vira-se para o espectador e sorri. Folha e antena reagem por mola com inércia
(ação secundária). Olhar direcionado: caminho -> mão -> desenho -> espectador.

Saídas: teste-primeiro-desenho-v2.mp4 (1080x1920), prancha-primeiro-desenho-v2.png,
esqueleto-txai.json (intercâmbio p/ Rigby2D/Godot/Rive, sem reconstruir arte).
"""
import json, math, os, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = os.path.dirname(HERE)
BASE_PNG = os.path.join(FILES, "avatar-txai-cyborg", "avatar-txai-cyborg-a.png")
BASE_TXT = os.path.join(FILES, "avatar-txai-cyborg", "avatar-txai-cyborg-ascii.txt")
W, H, FPS, DUR = 1080, 1920, 20, 9.0
BG = (4, 8, 18)
CYAN, MAG, GREEN, GOLD, WHITE = (0,229,255),(255,46,166),(0,239,163),(255,190,80),(235,250,255)
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
def font(s): return ImageFont.truetype(MONO, s)
GLYPH_FONT = font(10)  # v2: avanco ~5.4px casa com grade 840/150=5.6px (v1: fonte 12 em grade 5.9 = borrao)

# ---------- matéria: glifos da matriz original, cor amostrada da arte ----------
def load_glyphs():
    txt = open(BASE_TXT).read().splitlines()
    cols, rows = 150, 136
    im = Image.open(BASE_PNG).convert("RGB").crop((0, 0, 1080, 1180))
    arr = np.array(im).astype(int)  # v2: max-pool por celula (pixel mais brilhante), nao media bilinear que apagava fibras
    small = np.zeros((rows, cols, 3), int)
    for r in range(rows):
        for c in range(cols):
            blk = arr[int(r*1180/rows):int((r+1)*1180/rows), int(c*1080/cols):int((c+1)*1080/cols)]
            small[r, c] = blk.reshape(-1, 3)[np.argmax(blk.sum(axis=2))]
    glyphs = []
    for r in range(rows):
        line = txt[r].ljust(cols) if r < len(txt) else " " * cols
        for c in range(cols):
            ch = line[c]
            if ch == " ":
                continue
            col = small[r, c]
            if col.max() < 22:            # v2: limiar menor preserva raizes/fibras tenues
                continue
            u, v = (c + .5) / cols, (r + .5) / rows
            reg = region(u, v)
            m = col.mean(); col = np.clip((col-m)*1.45 + m, 0, 255) * 1.22 + 16  # saturacao+brilho neon
            if reg == "seed": col = np.clip(col*1.35+np.array([75,95,25]), 0, 255)  # semente luminosa
            glyphs.append([u, v, ch, tuple(min(255,int(x)) for x in col), reg])
    return glyphs

def region(u, v):
    # semente: objeto independente, sai do tronco
    if ((u-.50)/.052)**2 + ((v-.715)/.048)**2 < 1: return "seed"  # v2b: semente pequena, resto e tronco
    if v < .125 and u < .45: return "leaf"
    if v < .115 and u >= .45: return "antenna"
    if ((u-.50)/.40)**2 + ((v-.315)/.225)**2 < 1 or v < .53: return "head"
    if v >= .865: return "leg_l" if u < .5 else "leg_r"  # saia de raizes = tronco rigido
    if .53 <= v < .87 and u < .235: return "arm_l"
    if .53 <= v < .87 and u > .765: return "arm_r"
    return "torso"

GLYPHS = load_glyphs()

# âncoras anatômicas na arte (u,v normalizados) — anatomia própria, não humana
ANCH = {
    "neck": (.50, .50), "shoulder_l": (.315, .575), "shoulder_r": (.685, .575),
    "hand_l0": (.245, .775), "hand_r0": (.755, .775),
    "hip_l": (.385, .80), "hip_r": (.615, .80),
    "foot_l0": (.325, .985), "foot_r0": (.675, .985),
    "leaf_base": (.365, .125), "antenna_base": (.575, .12),
    "eye_l": (.31, .363), "eye_r": (.63, .363), "mouth": (.47, .51),
    "seed0": (.505, .725),
}
CHAR_W, CHAR_H = 840.0, 918.0          # caixa do personagem em tela
FLOOR = 1480.0

def ik(s, h, l1, l2, bend=1):
    """IK dois ossos: devolve cotovelo/joelho para mão/pé alvo h."""
    dx, dy = h[0]-s[0], h[1]-s[1]
    d = min(math.hypot(dx, dy), (l1+l2)*.999) or 1.0
    a = (l1*l1 - l2*l2 + d*d) / (2*d)
    hh = math.sqrt(max(l1*l1 - a*a, 0))
    ux, uy = dx/math.hypot(dx, dy), dy/math.hypot(dx, dy)
    return (s[0] + a*ux - bend*hh*uy, s[1] + a*uy + bend*hh*ux)

def limb_map(p, a0, b0, A, B, C):
    """Glifo de membro: (u ao longo, perp) na arte -> dois segmentos A-B-C."""
    p = (p[0]*CHAR_W, p[1]*CHAR_H); a0 = (a0[0]*CHAR_W, a0[1]*CHAR_H); b0 = (b0[0]*CHAR_W, b0[1]*CHAR_H)
    ax, ay = a0; bx, by = b0
    vx, vy = bx-ax, by-ay; L = math.hypot(vx, vy)
    u = ((p[0]-ax)*vx + (p[1]-ay)*vy) / (L*L)
    px, py = p[0]-(ax+u*vx), p[1]-(ay+u*vy)      # perp em unidades normalizadas
    u = max(-.08, min(1.12, u))
    if u <= .5:  S, E, f = A, B, u*2
    else:        S, E, f = B, C, (u-.5)*2
    sx, sy = E[0]-S[0], E[1]-S[1]; sl = math.hypot(sx, sy) or 1
    # perp rotacionado p/ direção do segmento, escala da caixa do personagem
    nx, ny = -sy/sl, sx/sl
    ox, oy = -vy/L, vx/L
    perp = (px*ox + py*oy)
    along_extra = (px*vx/L + py*vy/L)
    return (S[0] + sx*f + nx*perp + sx/sl*along_extra*.3,
            S[1] + sy*f + ny*perp + sy/sl*along_extra*.3)

def ease(x): x = max(0., min(1., x)); return x*x*(3-2*x)
def lerp(a, b, f): return a + (b-a)*f
def lerp2(a, b, f): return (lerp(a[0], b[0], f), lerp(a[1], b[1], f))

# ---------- desenho que a mão faz: Rio Muriaé + broto + semente-sol ----------
def stroke_points():
    strokes = []
    wave = [(618 + i*4.2, 1108 + math.sin(i*.42)*26) for i in range(84)]          # rio
    stem = [(792 + math.sin(i*.16)*16, 1096 - i*5.4) for i in range(52)]          # caule
    leaf_l = [(792 - math.sin(i/22*math.pi)*118, 838 - i*3.4 + math.sin(i/22*math.pi)*-26) for i in range(23)]
    leaf_r = [(792 + math.sin(i/22*math.pi)*118, 838 - i*3.4 + math.sin(i/22*math.pi)*-26) for i in range(23)]
    sun = [(792 + math.cos(i/34*2*math.pi)*56, 712 + math.sin(i/34*2*math.pi)*56) for i in range(35)]
    return [("~", CYAN, wave), ("|", GREEN, stem), ("*", GREEN, leaf_l),
            ("*", GREEN, leaf_r), ("o", GOLD, sun)]
STROKES = stroke_points()
DRAW_T0, DRAW_T1 = 2.9, 6.3
# frações de tempo por traço (com respiro de levantamento entre eles)
STROKE_FR = [(0.00, .30), (.34, .55), (.58, .70), (.72, .84), (.86, 1.00)]

def hand_and_ink(t):
    """Posição da mão direita desenhando + pontos de tinta já depositados."""
    ink, hand, drawing = [], None, False
    total = DRAW_T1 - DRAW_T0
    for (ch, col, pts), (f0, f1) in zip(STROKES, STROKE_FR):
        t0, t1 = DRAW_T0 + f0*total, DRAW_T0 + f1*total
        if t >= t1:
            ink += [(ch, col, p) for p in pts[::2]]
        elif t >= t0:
            f = (t-t0)/(t1-t0); idx = f*(len(pts)-1)
            ink += [(ch, col, p) for p in pts[:int(idx)+1:2]]
            hand = pts[min(int(idx), len(pts)-1)]; drawing = True
    if hand is None and DRAW_T0 <= t <= DRAW_T1:   # levantamento entre traços
        prev = None
        for (ch, col, pts), (f0, f1) in zip(STROKES, STROKE_FR):
            t0, t1 = DRAW_T0 + f0*total, DRAW_T0 + f1*total
            if t < t0:
                hand = lerp2(prev, pts[0], .5) if prev else pts[0]
                hand = (hand[0], hand[1]-46); break
            prev = pts[-1]
    return hand, ink, drawing

# ---------- pose: intenção -> comportamento corporal ----------
class Springs:
    def __init__(self): self.leaf = [0., 0.]; self.ant = [0., 0.]
    def step(self, dt, leaf_target, ant_target):
        for s, tgt, k, c in ((self.leaf, leaf_target, 42., 5.2),
                             (self.ant, ant_target, 70., 6.5)):
            s[1] += ((tgt - s[0])*k - s[1]*c) * dt
            s[0] += s[1] * dt

def pose(t, spr, dt):
    """Devolve juntas em tela + estado expressivo. Fases da cena curta."""
    walk = ease(t/2.2) if t < 2.2 else 1.0
    cx = lerp(285, 372, walk)
    vel = (ease(min((t+dt)/2.2, 1)) - ease(max((t-dt)/2.2, 0))) * 183 / (2*dt) if t < 2.4 else 0
    phase = (cx-285)/44.0 * math.pi            # passada amarrada à distância
    walking = t < 2.2
    settle = ease((t-2.2)/.6) if t >= 2.2 else 0
    contemplate = ease((t-6.3)/.7) if t >= 6.3 else 0
    viewer = ease((t-7.1)/.8) if t >= 7.1 else 0
    crouch = math.sin(min(max((t-2.2)/.7, 0), 1)*math.pi) * 16 if 2.2 <= t < 2.9 else 0
    bounce = abs(math.sin((t-7.1)*7)) * 14 * viewer if t >= 7.1 else 0
    bob = (abs(math.sin(phase))*10 if walking else math.sin(t*2.2)*5) + crouch - bounce
    lean = (0.05 if walking else 0) + .06*settle*(1-contemplate) - .02*viewer
    breathe = 1 + math.sin(t*2.2)*.008

    def P(u, v, upper=1.0):
        x = cx + (u-.5)*CHAR_W + lean*(.85-v)*CHAR_W*.55
        y = FLOOR - (1-v)*CHAR_H*breathe + bob*upper
        return (x, y)

    neck, sh_l, sh_r = P(*ANCH["neck"]), P(*ANCH["shoulder_l"]), P(*ANCH["shoulder_r"])
    hip_l, hip_r = P(*ANCH["hip_l"], .25), P(*ANCH["hip_r"], .25)

    # pés: passos independentes, apoio no chão; plantados ao desenhar
    if walking:
        fl = (cx-104 + math.sin(phase)*46, FLOOR - max(0, math.cos(phase))*30)
        fr = (cx+104 + math.sin(phase+math.pi)*46, FLOOR - max(0, -math.cos(phase))*30)
    else:
        fl, fr = (cx-112, FLOOR), (cx+118, FLOOR)
    knee_l = ik(hip_l, fl, 170, 170, bend=1)
    knee_r = ik(hip_r, fr, 170, 170, bend=-1)

    # mão esquerda + semente (objeto manipulável, vínculo mão-semente)
    seed_hold = (cx-118, FLOOR-318+bob)
    seed_present = (cx-6, FLOOR-300+bob)
    seed_pos = lerp2(seed_hold, seed_present, viewer)
    hand_l = (seed_pos[0]-8, seed_pos[1]+52)
    elbow_l = ik(sh_l, hand_l, 185, 185, bend=1)

    # mão direita: balanço andando -> desenha (IK p/ alvo) -> repouso/apresenta
    hand_draw, ink, drawing = hand_and_ink(t)
    swing = (cx+238+math.sin(phase+math.pi)*46, FLOOR-252+bob) if walking else (cx+232, FLOOR-238+bob)
    rest = (cx+196, FLOOR-210+bob)
    if hand_draw is not None and t >= DRAW_T0:
        hand_r = hand_draw
    elif t < DRAW_T0:
        hand_r = lerp2(swing, (618, 1108), ease((t-2.55)/.35)) if t > 2.55 else swing
    else:
        hand_r = lerp2((792, 656), rest, contemplate)
    elbow_r = ik(sh_r, hand_r, 215, 215, bend=1)

    # cabeça/olhar: caminho -> mão -> desenho -> espectador
    if drawing or (DRAW_T0 <= t <= DRAW_T1):
        gaze = (max(-1, min(1, (hand_r[0]-cx)/420)), max(-1, min(1, (hand_r[1]-(FLOOR-560))/420)))
        head_tilt = .055 + gaze[0]*.035
    elif t < 2.2:
        gaze, head_tilt = (.55, .05), .05
    elif t < DRAW_T0:
        gaze, head_tilt = (.8, .18), .09
    elif viewer < 1:
        gaze, head_tilt = lerp2((.65, -.1), (0, 0), viewer), lerp(.12, 0, viewer)
    else:
        gaze, head_tilt = (0, 0), math.sin((t-7.1)*3.2)*.035

    # folha/antena: inércia (alvo oposto à aceleração do corpo/cabeça)
    spr.step(dt, -vel*.0016 - head_tilt*.9, -vel*.0024 + (0.35 if contemplate and not viewer else 0) - head_tilt*1.2)

    smile = .25 + .45*contemplate + .55*viewer
    cmd = ("txai --caminhar terminal" if t < 2.2 else
           "txai --parar; transferir peso" if t < DRAW_T0 else
           "txai --desenhar rio_muriae + broto" if t <= DRAW_T1 else
           "txai --contemplar desenho" if t < 7.1 else
           "txai --olhar espectador; sorrir")
    ok = ("[ok] semente comigo" if t < 2.2 else "[ok] pes plantados" if t < DRAW_T0 else
          "[ok] caracteres seguindo a mao" if t <= DRAW_T1 else
          "[ok] primeiro desenho" if t < 7.1 else "[ok] futuro tem raizes _")
    return dict(cx=cx, bob=bob, P=P, neck=neck, sh_l=sh_l, sh_r=sh_r, hip_l=hip_l, hip_r=hip_r,
                knee_l=knee_l, knee_r=knee_r, foot_l=fl, foot_r=fr, elbow_l=elbow_l, elbow_r=elbow_r,
                hand_l=hand_l, hand_r=hand_r, seed=seed_pos, gaze=gaze, head_tilt=head_tilt,
                leaf_a=spr.leaf[0], ant_a=spr.ant[0], smile=smile, ink=ink, drawing=drawing,
                cmd=cmd, ok=ok, viewer=viewer, t=t)

def rot(p, c, a):
    ca, sa = math.cos(a), math.sin(a)
    x, y = p[0]-c[0], p[1]-c[1]
    return (c[0] + x*ca - y*sa, c[1] + x*sa + y*ca)

def glyph_pos(g, ps):
    u, v, ch, col, reg = g; P = ps["P"]
    if reg == "seed":
        s = 1 + math.sin(ps["t"]*3.4)*.07
        return (ps["seed"][0] + (u-ANCH["seed0"][0])*CHAR_W*s,
                ps["seed"][1] + (v-ANCH["seed0"][1])*CHAR_H*s)
    # v2 skinning suave: base rigida (identidade/fibras) + influencia parcial do membro
    base = P(u, v)
    if reg in ("arm_l", "arm_r"):
        side = "l" if reg == "arm_l" else "r"
        lp = limb_map((u, v), ANCH[f"shoulder_{side}"], ANCH[f"hand_{side}0"],
                      ps[f"sh_{side}"], ps[f"elbow_{side}"], ps[f"hand_{side}"])
        w = .15 + .55*max(0., min(1., (abs(u-.5)-.24)/.10))  # ombro preso ao tronco, mao acompanha
        return lerp2(base, lp, w)
    if reg in ("leg_l", "leg_r"):
        side = "l" if reg == "leg_l" else "r"
        lp = limb_map((u, v), ANCH[f"hip_{side}"], ANCH[f"foot_{side}0"],
                      ps[f"hip_{side}"], ps[f"knee_{side}"], ps[f"foot_{side}"])
        w = .05 + .48*max(0., min(1., (v-.865)/.12))  # saia de raizes fica, pe pisa
        return lerp2(base, lp, w)
    if reg == "torso" and v > .60:  # raizes/fibras balancam com atraso, sem deformar o padrao
        f = (v-.60)/.40
        return (base[0] + math.sin(ps["t"]*2.2 - v*7.0)*5.0*f, base[1] + math.sin(ps["t"]*2.2 - v*7.0 + 1.2)*2.0*f)
    p = P(u, v)
    if reg in ("head", "leaf", "antenna"):
        p = rot(p, ps["neck"], ps["head_tilt"])
        if reg == "leaf":    p = rot(p, rot(P(*ANCH["leaf_base"]), ps["neck"], ps["head_tilt"]), ps["leaf_a"])
        if reg == "antenna": p = rot(p, rot(P(*ANCH["antenna_base"]), ps["neck"], ps["head_tilt"]), ps["ant_a"])
        # olhar: glifos dos olhos deslocam na direção do alvo
        for e in ("eye_l", "eye_r"):
            eu, ev = ANCH[e]
            if ((u-eu)/.115)**2 + ((v-ev)/.085)**2 < 1:
                p = (p[0] + ps["gaze"][0]*13, p[1] + ps["gaze"][1]*10)
    return p

def render(ps, skeleton=False):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(0, W, 54): d.line([(x, 0), (x, H)], fill=(8, 20, 34))
    for y in range(0, H, 54): d.line([(0, y), (W, y)], fill=(8, 20, 34))
    d.rectangle([28, 28, W-28, H-28], outline=(0, 120, 150), width=3)
    d.text((56, 52), "txai@digitap: ~/primeiro_desenho", font=font(30), fill=CYAN)
    for i, c in enumerate([MAG, GOLD, GREEN]):
        d.ellipse([W-190+i*52, 52, W-150+i*52, 92], fill=c)
    # área vazia do terminal onde ele desenha + chão
    d.rectangle([588, 600, 1018, 1180], outline=(0, 90, 115), width=2)
    for x in range(588, 1018, 36): d.text((x, 588), ".", font=font(20), fill=(0, 90, 115))
    d.text((606, 616), "# area vazia do terminal", font=font(24), fill=(90, 150, 175))
    d.line([(56, FLOOR+26), (W-56, FLOOR+26)], fill=(0, 120, 150), width=3)
    for x in range(70, W-60, 44): d.text((x, FLOOR+30), "~", font=font(22), fill=(0, 90, 115))
    # tinta depositada pela mão
    for ch, col, p in ps["ink"]:
        tw = 1 + .25*math.sin(ps["t"]*4 + p[0]*.05)
        d.text(p, ch, font=font(int(30*tw)), fill=col+(255,), anchor="mm")
    # brilho da semente
    sx, sy = ps["seed"]; gr = 92
    yy, xx = np.mgrid[0:gr*2, 0:gr*2]
    alpha = np.clip(1-np.hypot(xx-gr, yy-gr)/gr, 0, 1)**2 * 70
    glow = Image.fromarray(np.dstack([np.full_like(alpha, GOLD[0]), np.full_like(alpha, GOLD[1]),
                                      np.full_like(alpha, GOLD[2]), alpha]).astype("uint8"), "RGBA")
    img.paste(glow, (int(sx-gr), int(sy-gr)), glow)
    d = ImageDraw.Draw(img, "RGBA")
    # fibras de caracteres ao longo dos membros (matéria seguindo o esqueleto)
    for a, b, col in [(ps["elbow_r"], ps["hand_r"], CYAN)]:  # v2: sem linhas sobre o corpo (viravam listras)
        seg = math.hypot(b[0]-a[0], b[1]-a[1]); steps = max(2, int(seg/13))
        ang = math.atan2(b[1]-a[1], b[0]-a[0])
        ch = "-" if abs(math.cos(ang)) > .72 else "|" if abs(math.sin(ang)) > .72 else ("/" if math.sin(ang)*math.cos(ang) < 0 else "\\")
        for i in range(steps+1):
            f = i/steps
            d.text((lerp(a[0], b[0], f), lerp(a[1], b[1], f)), ch, font=font(15), fill=col+(120,), anchor="mm")
    # corpo: cada glifo reposicionado pelo esqueleto (ordem: pernas, tronco, braços, cabeça, semente)
    order = {"leg_l": 0, "leg_r": 0, "torso": 1, "arm_l": 2, "arm_r": 2,
             "head": 3, "leaf": 4, "antenna": 4, "seed": 5}
    for g in sorted(GLYPHS, key=lambda g: order[g[4]]):
        x, y = glyph_pos(g, ps)
        if -20 < x < W+20 and -20 < y < H+20:
            d.text((x, y), g[2], font=GLYPH_FONT, fill=g[3], anchor="mm")
    # pupilas + sorriso (caracteres, mesma matéria)
    for e in ("eye_l", "eye_r"):
        p = rot(ps["P"](*ANCH[e]), ps["neck"], ps["head_tilt"])
        p = (p[0] + ps["gaze"][0]*15, p[1] + ps["gaze"][1]*11)
        d.text(p, "*", font=font(22), fill=WHITE, anchor="mm")
    mp = rot(ps["P"](*ANCH["mouth"]), ps["neck"], ps["head_tilt"])
    r = 34 + ps["smile"]*30
    for i in range(13):
        a = math.radians(28 + (152-28)*i/12)
        d.text((mp[0]+r*math.cos(a), mp[1]-14+r*.62*math.sin(a)), "v",
               font=font(18), fill=MAG, anchor="mm")
    if ps["viewer"] > .4:
        for i in range(12):
            a = ps["t"]*1.8 + i*2.4; rr = 330 + math.sin(ps["t"]*3+i)*36
            d.text((ps["cx"]+rr*math.cos(a), 1010+rr*.7*math.sin(a)), "*+."[i % 3],
                   font=font(32), fill=(CYAN if i % 2 else MAG)+(225,), anchor="mm")
    if skeleton:
        joints = [ps[k] for k in ("neck","sh_l","elbow_l","hand_l","sh_r","elbow_r","hand_r",
                                  "hip_l","knee_l","foot_l","hip_r","knee_r","foot_r","seed")]
        for a, b in [("neck","sh_l"),("sh_l","elbow_l"),("elbow_l","hand_l"),("neck","sh_r"),
                     ("sh_r","elbow_r"),("elbow_r","hand_r"),("neck","hip_l"),("hip_l","knee_l"),
                     ("knee_l","foot_l"),("neck","hip_r"),("hip_r","knee_r"),("knee_r","foot_r"),
                     ("hand_l","seed")]:
            d.line([ps[a], ps[b]], fill=(255, 255, 255, 200), width=3)
        for j in joints: d.ellipse([j[0]-8, j[1]-8, j[0]+8, j[1]+8], fill=GOLD)
    # terminal embaixo
    d.rectangle([28, H-300, W-28, H-28], fill=(3, 10, 20, 238))
    d.line([(28, H-300), (W-28, H-300)], fill=(0, 120, 150), width=3)
    typed = ps["cmd"][:max(1, int(len(ps["cmd"]) * min(1, (ps["t"] % 2.2)/.8)))]
    d.text((56, H-258), "> " + typed, font=font(38), fill=CYAN)
    if int(ps["t"]*2) % 2 == 0:
        d.rectangle([66+len(typed)*23, H-258, 88+len(typed)*23, H-216], fill=MAG)
    d.text((56, H-188), ps["ok"], font=font(34), fill=GREEN)
    d.text((56, H-118), "ascii articulado // esqueleto + ik + inercia _", font=font(28), fill=(140, 180, 200))
    return img

def audio(path):
    sr, n = 44100, int(DUR*44100)
    t = np.arange(n)/sr
    sig = .05*np.sin(2*np.pi*196*t) + .035*np.sin(2*np.pi*294*t) + .02*np.sin(2*np.pi*392*t)
    sig *= np.minimum(1, t/1.2) * np.minimum(1, (DUR-t)/1.2)
    rng = np.random.default_rng(7)
    for start in np.arange(DRAW_T0, DRAW_T1, .16):     # tecla/risco da mão
        i = int(start*sr); L = int(.03*sr)
        sig[i:i+L] += rng.normal(0, .10, L) * np.exp(-np.arange(L)/(.008*sr))
    for start in (0.35, 0.9, 1.45, 2.0):               # passinhos
        i = int(start*sr); L = int(.07*sr)
        sig[i:i+L] += .16*np.sin(2*np.pi*82*np.arange(L)/sr)*np.exp(-np.arange(L)/(.025*sr))
    pcm = (np.clip(sig, -1, 1)*32767).astype("<i2")
    with wave.open(path, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm.tobytes())

def skeleton_json(path):
    data = {
        "character": "TxAI A (companheiro neon) — arte aprovada, nao redesenhada",
        "matter": {"matrix_cols": 150, "matrix_rows": 136, "glyphs_used": len(GLYPHS),
                   "regions": sorted({g[4] for g in GLYPHS})},
        "anchors_normalized": ANCH,
        "bones": ["root","neck","head","leaf","antenna","shoulder_l","elbow_l","hand_l",
                  "shoulder_r","elbow_r","hand_r","hip_l","knee_l","foot_l",
                  "hip_r","knee_r","foot_r","seed(object)"],
        "ik_chains": [{"chain": ["shoulder_r","elbow_r","hand_r"], "lengths_px": [215,215], "use": "desenhar/apontar"},
                      {"chain": ["shoulder_l","elbow_l","hand_l"], "lengths_px": [168,168], "use": "segurar semente"},
                      {"chain": ["hip_l","knee_l","foot_l"], "lengths_px": [150,150], "use": "passo/apoio"},
                      {"chain": ["hip_r","knee_r","foot_r"], "lengths_px": [150,150], "use": "passo/apoio"}],
        "secondary_motion": {"leaf": "mola k=42 c=5.2", "antenna": "mola k=70 c=6.5"},
        "rhubarb_viseme_map": {"A":"fechada","B":"leve","C":"aberta","D":"muito aberta",
                               "E":"redonda","F":"biquinho","G":"dente-labio","H":"lingua","X":"repouso/sorriso"},
        "interchange_note": "Esqueleto/IK/visemas exportados p/ teste Rigby2D/Godot/Rive sem reconstruir a arte; render ASCII permanece neste motor.",
    }
    json.dump(data, open(path, "w"), ensure_ascii=False, indent=2)
    return data

def main():
    frames = os.path.join(HERE, "frames-v2"); os.makedirs(frames, exist_ok=True)
    spr, dt, stills = Springs(), 1/FPS, {}
    for i in range(int(DUR*FPS)):
        t = i/FPS
        ps = pose(t, spr, dt)
        img = render(ps)
        img.save(os.path.join(frames, f"f{i:04d}.jpg"), quality=90)
        for name, tt in [("caminhando", 1.2), ("parando", 2.6), ("desenhando", 4.6),
                         ("contemplando", 6.7), ("espectador", 8.3)]:
            if abs(t-tt) < dt/2: stills[name] = img.copy()
        if abs(t-4.6) < dt/2: stills["esqueleto"] = render(ps, skeleton=True)
    # prancha
    names = ["caminhando","parando","desenhando","esqueleto","contemplando","espectador"]
    tw, th = 540, 960
    sheet = Image.new("RGB", (3*tw, 2*(th+56)+84), BG); d = ImageDraw.Draw(sheet)
    d.text((36, 24), "TXAI // ASCII ARTICULADO V2 — IDENTIDADE PRESERVADA", font=font(40), fill=CYAN)
    for i, name in enumerate(names):
        fr = stills[name].resize((tw-20, th-20), Image.LANCZOS)
        x, y = (i % 3)*tw+10, 84+(i//3)*(th+56)
        sheet.paste(fr, (x, y)); d.text((x+14, y+th-6), name, font=font(30), fill=GREEN)
    sheet_path = os.path.join(HERE, "prancha-primeiro-desenho-v2.png"); sheet.save(sheet_path)
    stills["espectador"].save(os.path.join(HERE, "capa-primeiro-desenho-v2.png"))
    wav = os.path.join(HERE, "trilha-teste.wav"); audio(wav)
    out = os.path.join(HERE, "teste-primeiro-desenho-v2.mp4")
    subprocess.run(["ffmpeg", "-y", "-framerate", str(FPS), "-i", os.path.join(frames, "f%04d.jpg"),
                    "-i", wav, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19",
                    "-c:a", "aac", "-shortest", "-movflags", "+faststart", out],
                   check=True, capture_output=True)
    skeleton_json(os.path.join(HERE, "esqueleto-txai.json"))
    print(out, sheet_path, "glyphs", len(GLYPHS))

if __name__ == "__main__":
    main()
