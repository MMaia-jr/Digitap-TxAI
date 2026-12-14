#!/usr/bin/env python3
"""Regenera o inventario do patrimonio TxAI (hashes, direitos, destino).
Uso: python3 tools/inventario_patrimonio.py <pasta> <saida.json>
Exclui registros de sincronizacao locais, __pycache__ e miniaturas.
"""
import hashlib, json, os, sys, collections
TEXT = {".md", ".txt", ".py", ".json", ".html", ".js", ".css", ".jsonl"}
def main(src, out):
    items = []
    for dp, dn, fn in os.walk(src):
        dn[:] = [d for d in dn if d not in (".thumbnails", "__pycache__")]
        for f in sorted(fn):
            if f.endswith(".muse-github-snapshot-sync.json") or f.endswith(".pyc"):
                continue
            p = os.path.join(dp, f); rel = os.path.relpath(p, src)
            h = hashlib.sha256()
            with open(p, "rb") as fh:
                for chunk in iter(lambda: fh.read(1 << 20), b""):
                    h.update(chunk)
            ext = os.path.splitext(f)[1].lower()
            items.append({"path": rel, "bytes": os.path.getsize(p), "sha256": h.hexdigest(),
                          "ext": ext or None,
                          "category": "texto-codigo" if ext in TEXT else "binario",
                          "destination": "repo-candidato" if ext in TEXT else "drive",
                          "rights": "licenca do TxAI pendente; revisar direitos antes de publicar",
                          "state": "produzido"})
    json.dump({"schema": "txai-inventario-patrimonio/v1", "items": items},
              open(out, "w"), ensure_ascii=False, indent=1)
    print(len(items), "itens ->", out)
if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
