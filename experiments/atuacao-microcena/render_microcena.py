#!/usr/bin/env python3
"""Renderiza a microcena comparavel em 3 variantes (12s, 1080x1920, 12fps).

Mesma cena (arte rica Itaperuna/Rio Muriae), mesma narracao (seg-01 voz A,
primeiros 12s), mesma trilha de camera e mesma legenda. So muda a presenca:
A arte sozinha | B TxAI em evidencia | C TxAI atuando (anda, para, olha,
toca/zoom, desenha o rio, volta a escuta). Sem rotulo de variante no video.
Midia fica no acervo local/Drive; o repo recebe codigo, poses e manifesto.
"""
import glob
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, "experiments", "atuacao-microcena"))
sys.path.insert(0, os.path.join(FILES, "avatar-txai-expressoes"))
import atuacao  # noqa: E402
import build_avatar_expressoes as avatar  # noqa: E402

W, H, FPS, DUR = 1080, 1920, atuacao.FPS, atuacao.DURATION_S
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
CYAN, MAG, GREEN, GOLD, WHITE = (0, 229, 255), (255, 46, 166), (0, 239, 163), (255, 190, 80), (240, 250, 255)


def font(s):
    return ImageFont.truetype(MONO, s)


_scene = sorted(glob.glob(os.path.join(FILES, "proposta-inspiracao-rica", "media-generation-cena1-*.webp")))[0]
SCENE = Image.open(_scene).convert("RGB").resize((W, H), Image.LANCZOS)
_cache = {}


def char_rgba(expr, t, talk, blink, w=500, look=(0, 0)):
    # concentracao nao existe no rig v1: usa pensando (olhar no traco)
    expr = {"concentracao": "pensando"}.get(expr, expr)
    key = (expr, int(t * 4) % 12, round(talk * 2), blink, w, look)
    if key in _cache:
        return _cache[key]
    if len(_cache) > 80:
        _cache.clear()
    av = avatar.render(expr=expr, t=t, talk=talk, blink=blink, look=look)
    crop = av.crop((30, 130, 1050, 1440)).resize((w, int(w * 1310 / 1020)), Image.LANCZOS)
    crop = ImageEnhance.Color(ImageEnhance.Brightness(crop).enhance(1.22)).enhance(1.28)
    arr = np.asarray(crop.convert("L"))
    lab, _ = ndimage.label(arr < 26)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    alpha = ndimage.binary_fill_holes(ndimage.binary_closing(~np.isin(lab, list(border)), iterations=2))
    lum = Image.fromarray((alpha * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1.2))
    out = crop.convert("RGBA")
    out.putalpha(lum)
    _cache[key] = (out, lum)
    return out, lum


def zoom_scene(cam):
    zoom, (fx, fy) = cam["zoom"], cam["focus"]
    if zoom <= 1.01:
        return SCENE.copy()
    cw, ch = int(W / zoom), int(H / zoom)
    x = int(min(max(fx * W - cw / 2, 0), W - cw))
    y = int(min(max(fy * H - ch / 2, 0), H - ch))
    return SCENE.crop((x, y, x + cw, y + ch)).resize((W, H), Image.LANCZOS)


CAPTIONS = [
    (0.0, "txai> seguindo o Rio Muriae..."),
    (3.0, "txai> olha a Matriz, olha o Cristo."),
    (4.5, "txai> toca aqui: zoom."),
    (6.0, "txai> o rio desenha o caminho."),
    (8.5, "txai> guardando a semente, escutando."),
    (10.5, "txai> o futuro tem raizes. vem!"),
]


def frame(variant, t):
    pose = atuacao.pose_at(variant, t)
    fr = Image.blend(zoom_scene(pose["camera"]), Image.new("RGB", (W, H), (2, 5, 14)), 0.22)
    d = ImageDraw.Draw(fr, "RGBA")
    d.rectangle([0, 0, W, 64], fill=(3, 6, 16, 235))
    d.line([(0, 64), (W, 64)], fill=CYAN, width=2)
    d.text((26, 15), "txai@digitap: ~/transmissao_001  [touch]", font=font(26), fill=CYAN)
    feet = H - 250

    if pose["presence"] != "none":
        talk = abs(math.sin(t * 9)) * 0.8
        blink = 1.0 if (t % 1.9) < 0.12 else 0.0
        gx, gy = pose["gaze_xy"]
        look = (int((gx - 0.5) * 40), int((gy - 0.5) * 40))
        ch, lum = char_rgba(pose["expression"], t, talk, blink, 520, look)
        x = int(pose["root_x"] * W - ch.width / 2)
        bob = abs(math.sin(t * 7)) * 20 if pose["walking"] else abs(math.sin(t * 2.2)) * 6
        y = feet - ch.height + 26 - int(bob)
        if pose["walking"]:
            for k in range(10):
                px = x + 240 - k * 40
                if 0 < px < W:
                    d.text((px, feet - 12 + (16 if k % 2 else 0)), ".:01"[k % 4],
                           font=font(26), fill=[CYAN, GOLD, GREEN][k % 3] + (170,), anchor="mm")
        sh = Image.new("RGBA", (520, 110), (0, 0, 0, 0))
        ImageDraw.Draw(sh).ellipse([0, 15, 520, 100], fill=(0, 0, 0, 150))
        sh = sh.filter(ImageFilter.GaussianBlur(24))
        fr.paste(sh, (x - 10, feet - 70), sh)
        halo = Image.new("RGBA", ch.size, (2, 6, 16, 0))
        halo.putalpha(lum.filter(ImageFilter.GaussianBlur(15)).point(lambda v: int(v * 0.9)))
        fr.paste(halo, (x, y), halo)
        rim = Image.new("RGBA", ch.size, CYAN + (0,))
        rim.putalpha(lum.filter(ImageFilter.GaussianBlur(7)).point(lambda v: int(v * 0.5)))
        fr.paste(rim, (x, y), rim)
        fr.paste(ch, (x, y), ch)
        d = ImageDraw.Draw(fr, "RGBA")
        hx, hy = pose["hand_r_xy"][0] * W, pose["hand_r_xy"][1] * H
        if pose["touch"]:
            for r in (34, 62, 92):
                rr = r + int((t * 90) % 28)
                d.ellipse([hx - rr, hy - rr, hx + rr, hy + rr], outline=MAG + (220,), width=5)
            d.ellipse([hx - 13, hy - 13, hx + 13, hy + 13], fill=GOLD + (255,))
            d.text((hx + 105, hy - 16), "> touch", font=font(27), fill=GOLD)
        if pose["draw_progress"] > 0:
            pts = []
            for i in range(41):
                p = i / 40 * pose["draw_progress"]
                pts.append((W * (0.62 - 0.32 * p), H * (0.55 + 0.17 * p) + math.sin(p * 9) * 26))
            if len(pts) > 1:
                d.line(pts, fill=CYAN + (235,), width=7)
                d.ellipse([pts[-1][0] - 12, pts[-1][1] - 12, pts[-1][0] + 12, pts[-1][1] + 12], fill=GOLD + (255,))

    caption = [c for start, c in CAPTIONS if t >= start][-1]
    d.rectangle([0, H - 250, W, H], fill=(3, 6, 16, 248))
    d.line([(0, H - 250), (W, H - 250)], fill=MAG, width=3)
    d.rectangle([32, 84, 820, 158], fill=(3, 6, 16, 235), outline=GREEN, width=2)
    d.text((52, 102), caption, font=font(31), fill=GOLD)
    d.text((34, H - 205), "> itaperuna // rio muriae // matriz // cristo", font=font(29), fill=GREEN)
    d.text((34, H - 140), "arte nossa, direitos nossos", font=font(27), fill=CYAN)
    d.text((34, H - 78), "[ok] microcena comparavel // mesma narracao", font=font(25), fill=WHITE)
    return fr


def render(variant, out):
    audio = os.path.join(FILES, "proposta-fusao-real", "voz", "seg-01.mp3")
    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
         "-r", str(FPS), "-i", "-", "-i", audio, "-c:v", "libx264", "-pix_fmt", "yuv420p",
         "-crf", "20", "-preset", "medium", "-movflags", "+faststart",
         "-c:a", "aac", "-b:a", "160k", "-t", str(DUR), out],
        stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for i in range(int(DUR * FPS)):
        proc.stdin.write(frame(variant, i / FPS).tobytes())
    proc.stdin.close()
    proc.wait()
    print("OK", out)


def main():
    names = {"a-arte-sozinha": "microcena-a-arte-sozinha.mp4",
             "b-txai-em-evidencia": "microcena-b-txai-em-evidencia.mp4",
             "c-txai-atuando": "microcena-c-txai-atuando.mp4"}
    for variant, name in names.items():
        render(variant, os.path.join(HERE, name))
    board = Image.new("RGB", (1080, 1920), (0, 0, 0))
    d = ImageDraw.Draw(board)
    for col, variant in enumerate(names):
        for row, t in enumerate((2.0, 5.2, 7.5)):
            board.paste(frame(variant, t).resize((360, 640)), (col * 360, row * 640))
        d.rectangle([col * 360, 0, col * 360 + 70, 54], fill=(3, 6, 16))
        d.text((col * 360 + 18, 10), "ABC"[col], font=font(34), fill=GOLD)
    board.save(os.path.join(HERE, "prancha-microcena-3versoes.png"))
    print("OK prancha")


if __name__ == "__main__":
    main()
