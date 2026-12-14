#!/usr/bin/env python3
"""Regenera o inventario do patrimonio TxAI (hashes, direitos, destino).
Uso: python3 tools/inventario_patrimonio.py <pasta> <saida.json>
Exclui registros de sincronizacao locais, __pycache__ e miniaturas.

Direitos/divulgacao sao classificados POR ORIGEM (pasta/nome conhecidos),
nao so pela extensao. Sem prova de origem, o item e "nao-verificado" e nao
vira candidato a repo publico. Hash prova integridade, nao autorizacao.
"""
import hashlib, json, os, sys, collections
TEXT = {".md", ".txt", ".py", ".json", ".html", ".js", ".css", ".jsonl"}
# Estrategia comercial/financiamento/collabs/planos pessoais: fora do repo publico.
PRIVADO = ("collabs-", "sistema-viral", "plano-", "pauta-", "portal-transparencia",
           "experimento-genese", "inventario-drive")
# Acervo de fotos com catalogo de licencas item a item (dominio publico / CC BY-SA).
CATALOGO = ("acervo-fotos-itaperuna-puris", "acervo-fotos-melhores", "fontes-licencas")
# Derivados de fotos reais: conferir catalogo antes de publicar (credito/CC BY-SA).
DERIVADO_FOTO = ("proposta-imagens-reais", "proposta-ascii-classica",
                 "proposta-desenho-intermediario", "proposta-desenho-meio",
                 "proposta-desenho-filme", "proposta-silhueta")
def classify(rel, ext):
    """Retorna (rights_class, disclosure, rights). Conservador por padrao."""
    base = os.path.basename(rel)
    if any(k in rel for k in CATALOGO):
        return ("catalogo-licencas", "conforme-catalogo-item-a-item",
                "ver CATALOGO de licencas do acervo (dominio publico / CC BY-SA conforme item); credito obrigatorio onde indicado")
    if any(base.startswith(k) for k in PRIVADO):
        return ("estrategia-ou-pessoal", "nao-divulgar-sem-revisao-humana",
                "estrategia/comercial/pessoal de Marcos; fora do repo publico por decisao registrada")
    if base.startswith("media-generation") or ext in (".log", ".jsonl"):
        return ("nao-verificado", "nao-divulgar-sem-revisao-humana",
                "metadado/log de geracao; pode conter referencias internas; direitos e conteudo nao verificados item a item")
    if rel.startswith("txai-gpt-expressoes/"):
        return ("autoria-chatgpt-licenca-pendente", "candidato-apos-revisao-humana",
                "contribuicao do ChatGPT via Marcos; licenca do TxAI pendente de decisao de Marcos")
    if any(rel.startswith(k) for k in DERIVADO_FOTO):
        return ("derivado-foto-real", "conforme-catalogo-item-a-item",
                "derivado de foto real; conferir catalogo de licencas e creditar (CC BY-SA onde indicado) antes de publicar")
    if ext in TEXT:
        return ("autoria-propria-licenca-pendente", "candidato-apos-revisao-humana",
                "autoria Marcos/TxAI/ChatGPT conforme proveniencia; licenca do TxAI pendente de decisao de Marcos")
    return ("gerado-ou-derivado-licenca-pendente", "nao-publicar-sem-revisao-de-direitos",
            "arte/audio/video gerado ou derivado; licenca pendente; nao publicar sem revisao de direitos")
def destination(rel, ext, disclosure):
    if disclosure == "nao-divulgar-sem-revisao-humana":
        return "drive"
    return "repo-candidato" if ext in TEXT else "drive"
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
            rc, disc, rights = classify(rel, ext)
            items.append({"path": rel, "bytes": os.path.getsize(p), "sha256": h.hexdigest(),
                          "ext": ext or None,
                          "category": "texto-codigo" if ext in TEXT else "binario",
                          "destination": destination(rel, ext, disc),
                          "rights_class": rc, "disclosure": disc,
                          "rights": rights, "state": "produzido"})
    json.dump({"schema": "txai-inventario-patrimonio/v1", "items": items},
              open(out, "w"), ensure_ascii=False, indent=1)
    print(len(items), "itens ->", out)
if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
