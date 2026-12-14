# Receita do vídeo Cristo + tap em ASCII noturno

## Passo 1 — imagem base
Geração de imagem a partir da composição noturna aprovada, com marcos reais conferidos: Cristo com pedestal de cúpula azul, Matriz São José do Avahy creme com torres de cúpula e painel azul, ponte baixa de concreto com guarda-corpo vermelho, casas baixas, mão de pedra do tap saindo do Rio Muriaé, rede ciano, anéis magenta, noite neon. Arquivo: media-generation-cristo-tap-noite-neon-corrigid-*.png

## Passo 2 — conversão ASCII tonal (código)
Python + Pillow. Ideia: reduzir a imagem para uma malha de 400 colunas, mapear luminância para rampa de glifos e preservar a cor neon de cada célula.

```python
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
import colorsys

src = Image.open("cristo-tap-noite-neon.png").convert("RGB")
src = ImageEnhance.Contrast(src).enhance(1.12)
src = ImageEnhance.Color(src).enhance(1.25)

cols = 400
rows = int(cols * src.size[1] / src.size[0] * 0.55)  # 0.55 compensa altura do glifo
small = src.resize((cols, rows), Image.LANCZOS)

ramp = " .:-=+*#%@"
grid = []
for y in range(rows):
    row = []
    for x in range(cols):
        r, g, b = small.getpixel((x, y))
        lum = (0.2126*r + 0.7152*g + 0.0722*b) / 255
        idx = int((lum ** 0.58) * (len(ramp) - 1))
        if lum < 0.085:
            idx = 0  # fundo limpo, sem ruído
        ch = ramp[idx]
        h, s, lv = colorsys.rgb_to_hsv(r/255, g/255, b/255)
        s = min(1, s * 1.35)
        lv = min(1, lv * 1.45 + 0.10)  # neon mais forte
        rr, gg, bb = [int(c*255) for c in colorsys.hsv_to_rgb(h, s, lv)]
        if lum > 0.72 and s < 0.28:
            rr, gg, bb = 235, 248, 255  # brancos do Cristo/Matriz
        row.append((ch, (rr, gg, bb)))
    grid.append(row)

# desenhar em canvas 3200px com DejaVuSansMono-Bold, fundo azul quase preto (3,7,18)
# depois glow: GaussianBlur(5) misturado a 32% e redesenhar os glifos por cima
```

Saídas: PNG da arte e TXT com a malha pura de caracteres.

## Passo 3 — animação (prompt de vídeo)
Imagem de referência: o PNG ASCII. Prompt usado:

"Faz o vídeo. Animate this ASCII art scene as an Instagram Reel: thousands of tiny cyan magenta and white terminal characters flicker and assemble line by line like a terminal booting, Cristo statue, Matriz church with domed towers, stone tap hand and bridge emerge from the characters, magenta tap rings pulse outward from the fingertip, cyan network nodes light up one by one across the dome, river characters flow below, ending holding on the complete ASCII scene. Subtle electronic ambient sound with soft terminal clicks. Keep it pure ASCII characters, no smooth photographic rendering, no new text."

Resultado: 10s, 1216x640, com áudio. Limite conhecido: o modelo suaviza os caracteres no caminho e a Matriz perde forma no quadro final.

## Passo 4 — legenda em código + barulho de tecla (ffmpeg)
- Cliques sintetizados em Python: ruído curto com envelope exponencial + seno de 1,7–1,8 kHz, um por caractere, sincronizados às linhas.
- Legendas com drawtext em DejaVuSansMono-Bold, ciano 0x00e5ff e magenta 0xff63cb alternados, sobre faixa preta translúcida no rodapé.
- Versão lenta: setpts=2.4*PTS para 24s, uma linha a cada 3s.

## Arquivos
Todos em 03-conteudos no Drive: cristo-tap-noite-neon-corrigido.png, cristo-tap-noite-neon-ascii-v2.png/.txt, cristo-tap-ascii-reel.mp4, cristo-tap-reel-legenda-codigo.mp4, post-apresentacao-reel-lento.mp4.
