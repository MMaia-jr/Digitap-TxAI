#!/usr/bin/env python3
"""Regressão: os 4 geradores reproduzem fora do acervo de origem.

Copia só os scripts para diretório temporário, usa imagem sintética
transparente com área opaca (arte aprovada fica fora do Git), importa os
módulos e compõe 1 quadro de cada uma das 12 variantes, conferindo dimensões.
Uso: python3 test_reproducao_geradores.py   (requer Pillow e fonte mono)
"""
import importlib.util, os, shutil, sys, tempfile
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = ["build_avatar_v4.py", "build_animacoes_icone.py",
           "build_base_icone_respiracao.py", "build_chakras_literatura.py"]

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod

def main():
    with tempfile.TemporaryDirectory() as tmp:
        for s in SCRIPTS:
            shutil.copy(os.path.join(HERE, s), os.path.join(tmp, s))
        src = os.path.join(tmp, "sintetica.png")
        im = Image.new("RGBA", (400, 400), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.ellipse((60, 40, 340, 320), fill=(30, 200, 220, 255))
        d.ellipse((140, 140, 190, 190), fill=(10, 10, 10, 255))
        d.ellipse((220, 140, 270, 190), fill=(10, 10, 10, 255))
        im.save(src)
        os.environ["TXAI_AVATAR_SRC"] = src
        v4 = load("v4", os.path.join(tmp, "build_avatar_v4.py"))
        anim = load("anim", os.path.join(tmp, "build_animacoes_icone.py"))
        base = load("base", os.path.join(tmp, "build_base_icone_respiracao.py"))
        chak = load("chak", os.path.join(tmp, "build_chakras_literatura.py"))
        got = []
        for name in v4.VARIANTS:
            got.append((f"v4/{name}", v4.compose(name, 1.0).size, (1080, 1080)))
        for fn in (anim.compose_a, anim.compose_b, anim.compose_c):
            got.append((f"icone/{fn.__name__}", fn(1.0).size, (720, 720)))
        for name in base.VARIANTS:
            got.append((f"base/{name}", base.compose(name).size, (1024, 1024)))
        for name, pal in chak.PALETTES.items():
            base.CHAKRAS = pal
            got.append((f"chakras/{name}", base.compose("b-objeto-maximo").size, (1024, 1024)))
        assert len(got) == 12, got
        for label, size, want in got:
            assert size == want, (label, size, want)
            print("PASS", label, size)
        print("12/12 variantes compõem fora do acervo")

if __name__ == "__main__":
    main()
