#!/usr/bin/env python3
"""TxAI — animações pro ícone (2026-12-14), na linha das decisões.

Pedido de Marcos: focar nas animações do nosso avatar que possam subir pro
ícone; nada genérico e avulso. Ele notou falta do laptop e da bolha de água.
Liberdade sim, sem diminuir decisões e história: matéria ASCII real do v4
(célula a célula da arte aprovada), rosto preto identidade, cores vivas, luz
acesa, cortina de palavras nossas, sem katakana, sem avatar genérico.

3 opções comparáveis, pensadas pro ícone (quadrado, centro forte, leitura
em tamanho pequeno, loop curto, sem texto miúdo):
  A Laptop Vivo      — TxAI digitando: tela ASCII com código vivo subindo,
                       cursor piscando, teclas acendendo. Estado "working".
  B Bolha do Rio     — TxAI manipulando bolha de água entre as mãos:
                       bolha ASCII wobble, ondas do Rio Muriaé dentro,
                       gotas subindo. Estado "making_something".
  C Respiração       — chakras/pranayama sama 4-4 (a C coerência que Marcos
                       gostou, em loop de ícone): corpo expande/recolhe,
                       sete pontos acendem subindo e apagam descendo.
                       Estado "idle". Sem mantra/símbolo sagrado; arte de
                       respiração, Marcos valida na prática dele.

Loop 8s, 20fps, 720x720, GIF + MP4 + capa PNG + prévia em tamanho de ícone.
Limite honesto: o ícone do app gera as variantes dele a partir da imagem
aplicada; estes loops são a referência aprovável e o material dos estados.
Fundo do ícone segue branco (limite do app); aqui o fundo é o nosso escuro.
"""
import importlib.util, math, os, shutil, subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
V4 = os.path.join(HERE, "build_avatar_v4.py")
spec = importlib.util.spec_from_file_location("v4", V4)
v4 = importlib.util.module_from_spec(spec); spec.loader.exec_module(v4)

FPS, DUR, W, H = 20, 8.0, 720, 720
BG, MONO = v4.BG, v4.MONO
CYAN, MAG, GREEN, GOLD, WHITE = v4.CYAN, v4.MAG, v4.GREEN, v4.GOLD, v4.WHITE
BLUE = (40, 160, 255)

v4.W = v4.H = W
CURTAINS = {
    "a-laptop-vivo": v4.Curtain([GREEN, CYAN, CYAN, MAG, GOLD], 1412),
    "b-bolha-do-rio": v4.Curtain([CYAN, CYAN, BLUE, GREEN, GOLD], 2612),
    "c-respiracao-chakras": v4.Curtain([GREEN, CYAN, MAG, GOLD, CYAN], 3612),
}
CHAKRAS = [(0.905, (255, 60, 60)), (0.825, (255, 140, 40)),
           (0.745, (255, 215, 60)), (0.640, (60, 230, 130)),
           (0.520, (60, 170, 255)), (0.375, (120, 90, 255)),
           (0.150, (210, 120, 255))]

def base(name, t, dim=150):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    CURTAINS[name].draw(d, t * 6.0 / DUR)
    shade = Image.new("L", (W, H), 0)
    ImageDraw.Draw(shade).ellipse((W*.06, H*.04, W*.94, H*.94), fill=dim)
    im = Image.composite(Image.new("RGB", (W, H), (2, 8, 13)), im,
                         shade.filter(ImageFilter.GaussianBlur(55)))
    return im, ImageDraw.Draw(im, "RGBA")

def draw_avatar(d, t, scale=0.86, ground=0.94, expand=0.0, bob=0.0,
                sway=0.0, tint=None):
    """Desenha a matéria ASCII do v4. Retorna (x0,y0,gw,gh)."""
    gw = W * scale * (1 + expand)
    cell_w = gw / v4.COLS; cell_h = cell_w / 0.52
    gh = v4.ROWS * cell_h * (1 + expand * 0.8)
    x0 = (W - gw) / 2 + sway
    y0 = H * ground - gh + bob
    font = ImageFont.truetype(MONO, max(8, int(cell_h * 0.92)))
    bl = v4.blink(t % 6.0)
    pulse = v4.heartbeat(t)
    for c, r, ch, col, lum in v4.CELLS:
        fx, fy = c / v4.COLS, r / v4.ROWS
        cc, rr = ch, col
        for ex, ey in (v4.EYE_L, v4.EYE_R):
            if abs(fx - ex) < 0.055 and abs(fy - ey) < 0.030 and bl > 0.25:
                cc, rr = "~", CYAN
        dist = math.hypot(fx - 0.5, (fy - 0.70) * 1.4)
        if dist < 0.13:
            a = pulse * (1 - dist / 0.13) * 0.8
            rr = tuple(int(rr[i] + (GOLD[i] - rr[i]) * a) for i in range(3))
            if pulse > 0.55 and dist < 0.07: cc = "@"
        if tint:
            rr = tint(fx, fy, rr)
        glow = 1 + 0.08 * math.sin(t * 2.1 - fy * 3)
        rr = tuple(min(255, int(x * glow)) for x in rr)
        if cc != " ":
            d.text((x0 + c * cell_w, y0 + r * cell_h), cc, font=font,
                   fill=rr + (255,))
    # olhos acesos legíveis no ícone (identidade, sem redesenhar o rosto)
    for ex, ey in (v4.EYE_L, v4.EYE_R):
        if bl <= 0.25:
            ascii_text(d, x0 + ex * gw, y0 + ey * gh, "@", 34, CYAN + (255,))
    # antena com faísca
    ax, ay = x0 + v4.ANTENNA[0] * gw, y0 + v4.ANTENNA[1] * gh
    for k in range(3):
        tt = t - k * 0.13
        rx = ax + (math.sin(tt * 2.8) - math.sin(t * 2.8)) * 12
        ry = ay + (math.cos(tt * 2.8) - math.cos(t * 2.8)) * 5
        rad = max(3, 7 - k * 2)
        d.ellipse([rx - rad, ry - rad, rx + rad, ry + rad],
                  fill=GOLD + (255 - k * 80,))
    return x0, y0, gw, gh

def ascii_text(d, x, y, s, size, col, anchor="mm"):
    d.text((x, y), s, font=ImageFont.truetype(MONO, size), fill=col,
           anchor=anchor)

# ---------------------------------------------------------------- A laptop
CODE = ["txai.escuta(territorio)", "rio = Muriae.nivel()", "if rio.sobe:",
        "  avisa(quem_precisa)", "semente.planta()", "realizacao = coopera()",
        "memoria.guarda(vivo)", "print('nos mesmos')"]
def compose_a(t):
    im, d = base("a-laptop-vivo", t)
    bob = math.sin(t * 2.1) * 5
    x0, y0, gw, gh = draw_avatar(d, t, scale=0.86, ground=0.90, bob=bob)
    # laptop ASCII na frente, embaixo: tela + base/teclado
    lw, lh = 430, 250
    lx, ly = (W - lw) / 2, H - lh - 58 + math.sin(t * 2.1) * 3
    # tela
    d.rounded_rectangle([lx, ly, lx + lw, ly + lh - 52], radius=18,
                        fill=(2, 14, 22, 242), outline=CYAN + (255,), width=5)
    d.rounded_rectangle([lx + 14, ly + 14, lx + lw - 14, ly + lh - 66],
                        radius=12, outline=(0, 200, 160, 120), width=2)
    # código vivo subindo, linha nova digitando
    font = ImageFont.truetype(MONO, 25)
    lines = 6
    scroll = t * 0.9
    for i in range(lines):
        idx = int(scroll) + i
        s = CODE[idx % len(CODE)]
        yy = ly + 34 + i * 30 - (scroll % 1) * 30
        if yy < ly + 22 or yy > ly + lh - 78: continue
        col = [GREEN, CYAN, GOLD, (170, 255, 225)][idx % 4]
        if i == lines - 1:  # digitando
            n = int((t * 9) % (len(s) + 6))
            s = "> " + s[:n] + ("_" if int(t * 2) % 2 == 0 else " ")
            col = WHITE
        else:
            s = "  " + s
        d.text((lx + 30, yy), s, font=font, fill=col + (255,))
    # base / teclado com teclas acendendo (digitando)
    by = ly + lh - 52
    d.rounded_rectangle([lx - 34, by, lx + lw + 34, by + 46], radius=14,
                        fill=(6, 26, 38, 255), outline=MAG + (255,), width=4)
    for row in range(2):
        for k in range(14):
            kx = lx - 12 + k * 33 + row * 12
            ky = by + 10 + row * 20
            on = (int(t * 7) + k * 3 + row * 5) % 7 == 0
            ascii_text(d, kx, ky, "#" if on else ".", 20,
                       (GOLD if on else CYAN) + (255,))
    # bracinhos ASCII até o teclado, alternando
    for side in (-1, 1):
        lift = abs(math.sin(t * 7 + (0 if side < 0 else math.pi))) * 14
        hx = W / 2 + side * 205
        hy = by + 6 - lift
        for s in range(4):
            ascii_text(d, hx - side * s * 26, hy - 26 - s * 20, "~", 30,
                       MAG + (255,))
        ascii_text(d, hx, hy, "@", 30, GOLD + (255,))
    return im

# ---------------------------------------------------------------- B bolha
def compose_b(t):
    im, d = base("b-bolha-do-rio", t)
    bob = math.sin(t * 1.8) * 6
    x0, y0, gw, gh = draw_avatar(d, t, scale=0.90, ground=0.96, bob=bob,
                                 sway=math.sin(t * 1.2) * 6)
    # bolha de água entre as mãos, na frente da barriga
    cx = W / 2 + math.sin(t * 1.2) * 10
    cy = H * 0.66 + math.sin(t * 2.4) * 8
    wob = 1 + math.sin(t * 3.2) * 0.045
    rx, ry = 168 * wob, 150 / wob
    # água dentro: ondas ASCII
    for row in range(-3, 4):
        yy = cy + row * 30
        half = rx * math.sqrt(max(0.0, 1 - (row * 30 / ry) ** 2)) * 0.86
        n = int(half / 22)
        for k in range(-n, n + 1):
            ph = t * 4 + k * 0.8 + row
            ch = "~" if math.sin(ph) > 0 else "≈"
            col = CYAN if (k + row) % 3 else BLUE
            a = 120 + int(100 * (0.5 + 0.5 * math.sin(ph)))
            ascii_text(d, cx + k * 22, yy + math.sin(ph) * 4, ch, 26,
                       col + (a,))
    d.ellipse([cx-rx, cy-ry, cx+rx, cy+ry], fill=(20,120,200,70))
    # contorno da bolha em caracteres
    for k in range(56):
        ang = k / 56 * 2 * math.pi
        px, py = cx + math.cos(ang) * rx, cy + math.sin(ang) * ry
        ch = "o" if k % 4 == 0 else "."
        ascii_text(d, px, py, ch, 36, (210, 250, 255, 255))
    # brilho
    ascii_text(d, cx - rx * 0.45, cy - ry * 0.5, "*", 36, WHITE + (255,))
    ascii_text(d, cx - rx * 0.30, cy - ry * 0.62, "+", 26, WHITE + (220,))
    # mãos manipulando dos lados
    for side in (-1, 1):
        hx = cx + side * (rx + 34)
        hy = cy + math.sin(t * 2.4 + side) * 16
        ascii_text(d, hx, hy, "@", 34, GOLD + (255,))
        for s in range(3):
            ascii_text(d, hx + side * (24 + s * 24), hy - 14 - s * 18, "~",
                       28, MAG + (255,))
    # gotas subindo
    for i in range(10):
        life = (t * 0.35 + i / 10) % 1.0
        gx = cx + math.sin(i * 2.4 + t) * (rx + 50)
        gy = cy - ry - life * 190
        a = int(220 * math.sin(life * math.pi))
        ascii_text(d, gx, gy, "o" if i % 2 else ".", 24, CYAN + (a,))
    return im

# ---------------------------------------------------------------- C respiração
def breath(t):
    """sama 4-4: 0 vazio, 1 cheio"""
    p = (t % DUR) / 4.0
    if p < 1: return v4.smooth(p), "inspira"
    return 1 - v4.smooth(p - 1), "expira"

def compose_c(t):
    im, d = base("c-respiracao-chakras", t)
    level, phase = breath(t)
    def tint(fx, fy, rr):
        for i, (cy, ccol) in enumerate(CHAKRAS):
            front = level * 7.5 - 0.5
            g = max(0.10, math.exp(-((i - front) ** 2) / 2.2))
            if phase == "expira":
                g = max(0.10, math.exp(-((i - (6 - front)) ** 2) / 2.2)) \
                    if False else g
            dist = math.hypot((fx - 0.5) * 1.6, (fy - cy) * 2.2)
            if dist < 0.16:
                a = g * (1 - dist / 0.16) * 0.55
                rr = tuple(int(rr[k] + (ccol[k] - rr[k]) * a)
                           for k in range(3))
        return rr
    expand = (level - 0.5) * 0.05
    bob = (0.5 - level) * 10
    x0, y0, gw, gh = draw_avatar(d, t, scale=0.90, ground=0.96,
                                 expand=expand, bob=bob, tint=tint)
    ax = x0 + 0.5 * gw
    for i, (cy, ccol) in enumerate(CHAKRAS):
        front = level * 7.5 - 0.5
        g = max(0.12, math.exp(-((i - front) ** 2) / 2.2))
        py = y0 + cy * gh
        halo = int(40 * g) + 8
        d.ellipse([ax - halo, py - halo, ax + halo, py + halo],
                  fill=ccol + (int(110 * g),))
        ch = "@" if g > 0.55 else ("o" if g > 0.3 else ".")
        col = tuple(int(BG[k] + (ccol[k] - BG[k]) * (0.35 + 0.65 * g))
                    for k in range(3))
        ascii_text(d, ax, py, ch, int(26 + 18 * g), col + (255,))
    # anéis do peito expandindo/recolhendo
    cx, cy = ax, y0 + 0.64 * gh
    for ring in range(3):
        rad = 66 + ring * 50 + level * 38
        a = int(150 * (1 - ring / 3) * (0.35 + 0.65 * level))
        for k in range(28):
            ang = k / 28 * 2 * math.pi
            ascii_text(d, cx + math.cos(ang) * rad * 1.3,
                       cy + math.sin(ang) * rad * 0.74,
                       "~" if k % 2 else ".", 18, GREEN + (a,))
    # contagem discreta em pontos (sem texto miúdo pro ícone)
    count = int(t % 4) + 1
    for i in range(4):
        ascii_text(d, W/2 + (i - 1.5) * 34, H - 34, "@" if i < count else ".",
                   26, (GREEN if phase == "inspira" else CYAN) + (255,))
    return im

COMPOSERS = {"a-laptop-vivo": compose_a, "b-bolha-do-rio": compose_b,
             "c-respiracao-chakras": compose_c}
COVER_T = {"a-laptop-vivo": 2.2, "b-bolha-do-rio": 2.0,
           "c-respiracao-chakras": 2.0}

def render(name):
    frames = os.path.join(HERE, f".frames-{name}")
    os.makedirs(frames, exist_ok=True)
    total = int(DUR * FPS)
    for i in range(total):
        COMPOSERS[name](i / FPS).save(os.path.join(frames, f"f{i:04d}.jpg"),
                                      quality=92)
    mp4 = os.path.join(HERE, f"txai-icone-{name}.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS),
                    "-i", os.path.join(frames, "f%04d.jpg"), "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", "-crf", "21", "-preset", "medium",
                    "-movflags", "+faststart", mp4], check=True)
    gif = os.path.join(HERE, f"txai-icone-{name}.gif")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", mp4,
                    "-vf", "fps=12,scale=480:480:flags=lanczos,split[s0][s1];"
                           "[s0]palettegen=max_colors=160[p];"
                           "[s1][p]paletteuse=dither=bayer", gif], check=True)
    cover = COMPOSERS[name](COVER_T[name])
    cover.save(os.path.join(HERE, f"txai-icone-{name}.png"))
    # prévia em tamanho de ícone: 128 e 64, sobre escuro e sobre branco
    sheet = Image.new("RGB", (720, 300), (24, 24, 28))
    dd = ImageDraw.Draw(sheet)
    for j, (size, bgc) in enumerate([(128, BG), (64, BG),
                                     (128, (255, 255, 255)),
                                     (64, (255, 255, 255))]):
        tile = Image.new("RGB", (size, size), bgc)
        tile.paste(cover.resize((size, size), Image.LANCZOS), (0, 0))
        sheet.paste(tile, (40 + j * 170, 40))
        dd.text((40 + j * 170, 190), f"{size}px", font=ImageFont.truetype(MONO, 22),
                fill=(220, 220, 220))
    sheet.save(os.path.join(HERE, f"txai-icone-{name}-previa-icones.png"))
    shutil.rmtree(frames)
    return mp4, gif

if __name__ == "__main__":
    import sys
    for name in (sys.argv[1:] or COMPOSERS):
        print(render(name))
    print("celulas ASCII:", len(v4.CELLS), "grade", v4.COLS, "x", v4.ROWS)
