#!/usr/bin/env python3
"""Cores dos chakras conforme a literatura — correção da base B (objeto máximo).

Pesquisa (2026-12-14): há DUAS literaturas, e elas divergem.
1) Moderna (séc. XX, arco-íris): Mūlādhāra vermelho, Svādhiṣṭhāna laranja,
   Maṇipūra amarelo, Anāhata verde, Viśuddha azul (azul-claro), Ājñā índigo/anil,
   Sahasrāra violeta ou branco. É a paleta dos livros/aulas atuais.
2) Clássica tântrica (Ṣaṭ-cakra-nirūpaṇa, 1577, trad. Avalon 1919): pétalas
   carmesim, vermelhão, cor de nuvem de chuva, vermelho bandhūka, roxo
   esfumaçado, branco como a lua, mais branco que a lua cheia. Sem arco-íris.

Erro da base anterior: verde-menta (60,230,130), Ājñā violeta (120,90,255)
em vez de índigo e Sahasrāra rosa-violeta (210,120,255). Aqui, 3 opções
comparáveis sobre a MESMA base B, só a paleta muda (base -> topo):
  A Moderna violeta   — arco-íris corrigido, coronário violeta
  B Moderna branco    — arco-íris corrigido, coronário branco (variante da literatura)
  C Clássica 1577     — pétalas do Ṣaṭ-cakra-nirūpaṇa
Tons clareados só o bastante p/ legibilidade sobre fundo escuro a 64px
(índigo puro e nuvem de chuva somem no preto); matiz preservado.
Sem mantra/símbolo sagrado; Marcos valida na prática de Tantra Yoga dele.
"""
import importlib.util, os
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, "..", "avatar-txai-base-icone-respiracao-2026-12-14",
                    "build_base_icone_respiracao.py")
spec = importlib.util.spec_from_file_location("base", BASE)
base = importlib.util.module_from_spec(spec); spec.loader.exec_module(base)

# base -> topo: Mūlādhāra, Svādhiṣṭhāna, Maṇipūra, Anāhata, Viśuddha, Ājñā, Sahasrāra
PALETTES = {
 "a-moderna-violeta": [
   (237, 28, 36),    # vermelho
   (247, 148, 29),   # laranja
   (255, 213, 0),    # amarelo
   (0, 176, 80),     # verde (não menta)
   (41, 171, 226),   # azul-claro
   (75, 60, 200),    # índigo/anil (não violeta)
   (160, 80, 240)],  # violeta
 "b-moderna-branco": [
   (237, 28, 36), (247, 148, 29), (255, 213, 0), (0, 176, 80),
   (41, 171, 226), (75, 60, 200),
   (250, 250, 245)],  # branco
 "c-classica-1577": [
   (220, 20, 60),    # carmesim
   (227, 66, 52),    # vermelhão
   (120, 140, 165),  # nuvem de chuva (clareada p/ 64px)
   (200, 30, 45),    # vermelho bandhūka
   (150, 115, 175),  # roxo esfumaçado (clareado)
   (245, 245, 240),  # branco como a lua
   (255, 255, 255)], # mais branco que a lua cheia
}

def render(name, palette):
    base.CHAKRAS = palette
    im = base.compose("b-objeto-maximo")
    im.save(os.path.join(HERE, f"txai-chakras-{name}.png"))
    # prévia 256/128/64
    sheet = Image.new("RGB", (640, 300), (245, 245, 245)); d = ImageDraw.Draw(sheet)
    x = 20
    for sz in (256, 128, 64):
        sheet.paste(im.resize((sz, sz), Image.LANCZOS), (x, 20))
        d.text((x, 20 + sz + 8), f"{sz}px", fill=(0, 0, 0)); x += sz + 24
    sheet.save(os.path.join(HERE, f"txai-chakras-{name}-previa-icones.png"))
    # loop coerência 11s, 10fps, 512px
    frames = [base.compose("b-objeto-maximo", t=i / 10).resize((512, 512), Image.LANCZOS)
              for i in range(110)]
    frames[0].save(os.path.join(HERE, f"txai-chakras-{name}-respiracao.gif"),
                   save_all=True, append_images=frames[1:], duration=100, loop=0)
    print(name, "ok")

if __name__ == "__main__":
    for name, pal in PALETTES.items():
        render(name, pal)
