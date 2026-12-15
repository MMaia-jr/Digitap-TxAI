#!/usr/bin/env python3
"""TxAI avatar v4 — 3 opções animadas em ASCII real (2026-12-14).

Evolução sobre o kit Matrix v3: o avatar deixa de ser imagem colada sobre
a cortina e vira matéria ASCII de verdade — cada célula do desenho é um
caractere real (legível no zoom), amostrado da arte aprovada
(txai-matrix-transparente.png), com cor viva da própria arte, rosto preto
preservado (célula escura = caractere escuro/espaço, branco só reflexo),
luz acesa (brilho reforçado, nunca sombra) e cortina Matrix densa de
palavras nossas atrás (zero katakana).

3 opções comparáveis, mesma base, temperamentos diferentes:
  A Semente Viva      — equilíbrio: pulso dourado na barriga/semente,
                        piscar, respiração, cortina verde/ciano.
  B Rio Vivo          — balanço de rio, ondas ASCII na base, cortina
                        ciano/azul dominante, olhar curioso pros lados.
  C Festa do Território — pulinhos com squash, faíscas, magenta/dourado
                        mais presentes, bochechas acesas.

Loop 6s, 20fps, quadrado 720x720 (GIF + MP4 por opção).
Limite honesto: rig 2D sobre arte única; sem braço independente nem perfil.
"""
import colorsys, math, os, random, shutil, subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.environ.get(
    "TXAI_AVATAR_SRC",
    os.path.join(HERE, "fonte", "txai-matrix-transparente.png"))
AV = Image.open(SRC).convert("RGBA")
FPS, DUR, W, H = 20, 6.0, 1080, 1080
BG = (3, 12, 20)
CYAN, MAG, GREEN, GOLD, WHITE = (0,229,255),(255,46,166),(0,255,170),(255,190,80),(235,255,245)
MONO = os.environ.get(
    "TXAI_MONO_FONT",
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf")
WORDS = ["ITAPERUNA","RIOMURIAÉ","DIGITAP","TXAI","SEMENTE","CÓDIGOVIVO",
         "REALIZAÇÃO","TERRITÓRIO","COOPERAÇÃO","APRAÇA","MÃE","RAIZ",
         "FUTURO","NÓSMESMOS","GANHAGANHA"]
SEPS = ["//","{}","<>","[]","#","@","::","+=","01","$","%",";","|","*","="]
TIERS = [" .", ".:;", "-=+~", "*#x", "%@&"]  # textura variada, sem listra
def tier_char(lum, c, r):
    i = min(len(TIERS)-1, int((lum**0.55)*len(TIERS)))
    t = TIERS[i]
    return t[(c*7+r*13) % len(t)]
EYE_L, EYE_R = (0.300,0.358),(0.699,0.345)
CHEEK_L, CHEEK_R = (0.235,0.418),(0.765,0.410)
BELLY, ANTENNA = (0.500,0.700),(0.663,0.045)

def smooth(x):
    x = max(0.0, min(1.0, x)); return x*x*(3-2*x)

def boost(rgb, sat=1.35, val=1.18):
    r,g,b = [c/255 for c in rgb]
    h,s,v = colorsys.rgb_to_hsv(r,g,b)
    r,g,b = colorsys.hsv_to_rgb(h, min(1,s*sat), min(1,v*val))
    return tuple(int(c*255) for c in (r,g,b))

# ---------------------------------------------------------- avatar ASCII
COLS = 104
ROWS = int(COLS * AV.height / AV.width * 0.52)   # célula mono é ~2x alta
small = AV.resize((COLS, ROWS), Image.LANCZOS)
px = small.load()
CELLS = []   # (col,row,char,cor) — só células com arte
for r in range(ROWS):
    for c in range(COLS):
        R,G,B,A = px[c,r]
        if A < 40:
            continue
        lum = (0.299*R + 0.587*G + 0.114*B) / 255
        ch = tier_char(lum, c, r)
        if ch == " ":
            ch = "."   # rosto preto: ponto escuro define a silhueta, identidade
            CELLS.append((c, r, ch, (26,52,58), lum)); continue
        CELLS.append((c, r, ch, boost((R,G,B)), lum))

# ---------------------------------------------------------- cortina
class Curtain:
    def __init__(self, palette, seed):
        self.cell, self.font = 26, ImageFont.truetype(MONO, 27)
        self.cols, self.rows = W//self.cell+1, H//self.cell+1
        rng = random.Random(seed)
        deck = []
        while len(deck) < self.cols:
            w = WORDS[:]; rng.shuffle(w); deck += w
        self.col = []
        for c in range(self.cols):
            cycle = self.rows + rng.randint(24, 52)
            unit = deck[c]
            while len(unit) < 10: unit += deck[c]
            unit += rng.choice(SEPS)
            self.col.append(dict(cycle=cycle, laps=rng.randint(2,3),
                                 phase=rng.random(),
                                 trail=cycle-rng.randint(3,10),
                                 base=rng.choice(palette), unit=unit,
                                 offset=rng.randrange(len(unit))))
    def draw(self, d, t):
        for c, st in enumerate(self.col):
            head = (st["phase"] + st["laps"]*t/DUR) % 1.0 * st["cycle"]
            for r in range(self.rows):
                behind = (head - r) % st["cycle"]
                if behind > st["trail"]: continue
                fade = math.exp(-behind/(st["trail"]*0.45))
                if fade < 0.04: continue
                ch = st["unit"][(r+st["offset"]) % len(st["unit"])]
                if behind < 1.0:
                    col = tuple(int(BG[i]+(WHITE[i]-BG[i])*0.85) for i in range(3))
                else:
                    a = fade*0.45
                    col = tuple(int(BG[i]+(st["base"][i]-BG[i])*a) for i in range(3))
                d.text((c*self.cell+1, r*self.cell), ch, font=self.font, fill=col)

VARIANTS = {
    "a-semente-viva": dict(palette=[GREEN,GREEN,CYAN,CYAN,MAG,GOLD], seed=1412,
                           hop=0.0, sway=0.6, waves=False, sparks=6, blush=70),
    "b-rio-vivo":     dict(palette=[CYAN,CYAN,CYAN,GREEN,(40,140,255),GOLD], seed=2612,
                           hop=0.0, sway=1.6, waves=True, sparks=4, blush=55),
    "c-festa-territorio": dict(palette=[GREEN,CYAN,MAG,MAG,GOLD,GOLD], seed=3612,
                               hop=1.0, sway=0.9, waves=False, sparks=20, blush=140),
}
CURTAINS = {k: Curtain(v["palette"], v["seed"]) for k,v in VARIANTS.items()}

def blink(t):
    for s in (1.1, 2.6, 2.92, 4.4, 5.3):
        if s <= t < s+0.22: return math.sin((t-s)/0.22*math.pi)
    return 0.0

def heartbeat(t):
    cyc = t % 1.5; v = 0.0
    for s, amp in ((0.0,1.0),(0.26,0.65)):
        if s <= cyc < s+0.3: v = max(v, amp*math.sin((cyc-s)/0.3*math.pi))
    return v

def compose(name, t):
    v = VARIANTS[name]
    im = Image.new("RGB", (W,H), BG)
    d = ImageDraw.Draw(im)
    CURTAINS[name].draw(d, t)
    # halo escuro suave atrás do avatar p/ ele saltar (luz nele, não sombra)
    shade = Image.new("L", (W,H), 0)
    ImageDraw.Draw(shade).ellipse((W*.08,H*.10,W*.92,H*.90), fill=150)
    im = Image.composite(Image.new("RGB",(W,H),(2,8,13)), im,
                         shade.filter(ImageFilter.GaussianBlur(70)))
    d = ImageDraw.Draw(im, "RGBA")
    env = smooth(min(t, DUR-t)/0.4)
    # movimento do corpo
    bob = math.sin(t*2.1)*6*env
    sway = math.sin(t*1.4)*10*v["sway"]*env
    jump = squash = 0.0
    if v["hop"]:
        ph = (t % 1.0)
        if ph < 0.16: squash = -0.05*smooth(ph/0.16)
        elif ph < 0.58:
            u=(ph-0.16)/0.42; jump = math.sin(u*math.pi)*34; squash = 0.045*math.sin(u*math.pi)
        elif ph < 0.78:
            u=(ph-0.58)/0.20; squash = -0.055*math.sin(u*math.pi)
        jump*=env; squash*=env
    breathe = math.sin(t*2.1)*0.008*env
    # grade do avatar na tela
    gw = W*0.80*(1-squash*0.7+breathe*0.4)
    cell_w = gw/COLS; cell_h = cell_w/0.52
    gh = ROWS*cell_h*(1+squash+breathe)
    x0 = (W-gw)/2 + sway
    ground = H*0.90
    y0 = ground-gh + bob - jump
    font = ImageFont.truetype(MONO, max(8,int(cell_h*0.92)))
    bl = blink(t)*env
    pulse = heartbeat(t)*env
    for c,r,ch,col,lum in CELLS:
        fx, fy = c/COLS, r/ROWS
        cc, rr = ch, col
        # piscar: região dos olhos vira ~ ciano
        for ex,ey in (EYE_L,EYE_R):
            if abs(fx-ex)<0.055 and abs(fy-ey)<0.030 and bl>0.25:
                cc, rr = "~", CYAN
        # bochechas acesas
        for ex,ey in (CHEEK_L,CHEEK_R):
            if abs(fx-ex)<0.06 and abs(fy-ey)<0.035 and lum>0.05:
                a = v["blush"]/255*env
                rr = tuple(int(rr[i]+(MAG[i]-rr[i])*a*0.7) for i in range(3))
        # pulso dourado na semente/barriga
        dist = math.hypot(fx-BELLY[0], (fy-BELLY[1])*1.4)
        if dist < 0.13:
            a = pulse*(1-dist/0.13)*0.85
            rr = tuple(int(rr[i]+(GOLD[i]-rr[i])*a) for i in range(3))
            if pulse>0.55 and dist<0.07: cc = "@"
        # luz acesa: respiro de brilho varrendo a arte
        glow = 1 + 0.10*math.sin(t*2.1 - fy*3)*env
        rr = tuple(min(255,int(x*glow)) for x in rr)
        if cc != " ":
            d.text((x0+c*cell_w, y0+r*cell_h), cc, font=font, fill=rr+(255,))
    # antena: faísca dourada com rastro
    ax, ay = x0+ANTENNA[0]*gw, y0+ANTENNA[1]*gh
    for k in range(3):
        tt = t-k*0.13
        rx = ax+(math.sin(tt*2.8)-math.sin(t*2.8))*14*env
        ry = ay+(math.cos(tt*2.8)-math.cos(t*2.8))*6*env
        rad = max(3, 7-k*2)
        d.ellipse([rx-rad,ry-rad,rx+rad,ry+rad], fill=GOLD+(int((255-k*80)*env),))
    # faíscas subindo
    for i in range(v["sparks"]):
        life = (t*0.4+i/max(v["sparks"],1)) % 1.0
        fx = W/2+(1 if i%2 else -1)*(gw*0.44+(i*47)%70)+math.sin(t*2+i)*14
        fy = ground-120-life*H*0.45
        a = int(210*math.sin(life*math.pi)*env)
        d.text((fx,fy), "*+."[i%3], font=ImageFont.truetype(MONO,26+(i%3)*6),
               fill=(CYAN if i%2 else MAG)+(a,), anchor="mm")
    # ondas do rio na base (opção B)
    if v["waves"]:
        wf = ImageFont.truetype(MONO, 30)
        for row in range(2):
            yy = H-64+row*30
            for i in range(26):
                ch = "~" if (i+int(t*4)+row)%3 else "≈"
                a = 200-row*70
                d.text((14+i*27, yy+math.sin(t*3+i*0.7+row)*4), ch, font=wf,
                       fill=CYAN+(a,))
    # etiqueta terminal
    font = ImageFont.truetype(MONO, 24)
    txt = "txai // codigo vivo " + ("_" if int(t*2)%2==0 else " ")
    tw = d.textlength(txt, font=font); ly = H-46
    if v["waves"]: ly = H-118
    d.rounded_rectangle([(W-tw)/2-18,ly-8,(W+tw)/2+18,ly+34], radius=12,
                        fill=(1,8,12,210), outline=(0,200,160,150), width=2)
    d.text(((W-tw)/2,ly), txt, font=font, fill=(160,255,220,255))
    return im

def render(name):
    frames = os.path.join(HERE, f".frames-{name}")
    os.makedirs(frames, exist_ok=True)
    total = int(DUR*FPS)
    for i in range(total):
        compose(name, i/FPS).save(os.path.join(frames, f"f{i:04d}.jpg"), quality=92)
    mp4 = os.path.join(HERE, f"txai-v4-{name}.mp4")
    subprocess.run(["ffmpeg","-y","-v","error","-framerate",str(FPS),
                    "-i",os.path.join(frames,"f%04d.jpg"),"-c:v","libx264",
                    "-pix_fmt","yuv420p","-crf","21","-preset","medium",
                    "-movflags","+faststart",mp4], check=True)
    gif = os.path.join(HERE, f"txai-v4-{name}.gif")
    subprocess.run(["ffmpeg","-y","-v","error","-i",mp4,
                    "-vf","fps=12,scale=540:540:flags=lanczos,split[s0][s1];"
                          "[s0]palettegen=max_colors=160[p];[s1][p]paletteuse=dither=bayer",
                    gif], check=True)
    compose(name, 2.2).save(os.path.join(HERE, f"txai-v4-{name}.png"))
    shutil.rmtree(frames)
    return mp4, gif

if __name__ == "__main__":
    for name in VARIANTS:
        print(render(name))
    print("celulas ASCII do avatar:", len(CELLS), "grade", COLS, "x", ROWS)
