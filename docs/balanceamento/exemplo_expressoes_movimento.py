#!/usr/bin/env python3
"""Segundo lote: expressões e movimentos reutilizáveis do TxAI.

Entrada sintética, somente biblioteca padrão. Não usa arte-fonte, mídia
restrita nem dados pessoais. Ensina o rig mínimo por trás das animações:
uma grade-base, estados de expressão nomeados e movimento pequeno aplicado
como deslocamento inteiro, sem deformar a identidade do desenho.

Uso:
  python3 exemplo_expressoes_movimento.py
  python3 exemplo_expressoes_movimento.py --check
  python3 exemplo_expressoes_movimento.py curioso

Resultado esperado: quadros ASCII rotulados (neutro, piscar, curioso,
feliz, respirando) com a mesma largura/altura; --check imprime PASS.
Falha conhecida: deslocamento maior que 1 célula ou grade abaixo de
24x12 quebra leitura dos olhos/boca; corrija reduzindo amplitude ou
aumentando a grade antes de adicionar detalhe. Texto no terminal não
prova cor, loop nem legibilidade em ícone: renderizar no tamanho final.
"""
import sys

LARGURA, ALTURA = 32, 16

# Estados: olhos, boca, bochechas, antena. Trocar estado não redesenha
# o personagem; só substitui marcas nomeadas na mesma grade.
EXPRESSOES = {
    "neutro":  {"olhos": "o   o", "boca": "  _  ", "bochechas": "     ", "antena": "*"},
    "piscar":  {"olhos": "-   -", "boca": "  _  ", "bochechas": "     ", "antena": "*"},
    "curioso": {"olhos": "O   o", "boca": "  o  ", "bochechas": "     ", "antena": "?"},
    "feliz":   {"olhos": "^   ^", "boca": " \\_/ ", "bochechas": "*   *", "antena": "*"},
    "respirando": {"olhos": "-   -", "boca": "  ~  ", "bochechas": "     ", "antena": "."},
}

# Movimento: (dx, dy) por fase. Amplitude máxima de 1 célula preserva
# silhueta; respiração usa dy, balanço usa dx, pulinho combina os dois.
MOVIMENTOS = {
    "parado": [(0, 0)],
    "respiracao": [(0, 0), (0, -1), (0, 0), (0, 1)],
    "balanco": [(0, 0), (1, 0), (0, 0), (-1, 0)],
    "pulinho": [(0, 0), (0, -1), (0, -1), (0, 0)],
}


def quadro(expressao="neutro", dx=0, dy=0):
    """Compõe um quadro sintético determinístico."""
    if expressao not in EXPRESSOES:
        raise ValueError(f"expressão desconhecida: {expressao}")
    if abs(dx) > 1 or abs(dy) > 1:
        raise ValueError("amplitude acima de 1 célula quebra a leitura")
    e = EXPRESSOES[expressao]
    linhas = [" " * LARGURA for _ in range(ALTURA)]
    desenho = [
        f"        {e['antena']}",
        "        |",
        "    .-------.",
        "   /  . . .  \\",
        f"  |   {e['olhos']}   |",
        f"  |  {e['bochechas']}  |",
        f"  |   {e['boca']}   |",
        "   \\  . . .  /",
        "    '-------'",
        "      /|   |\\",
        "     / |   | \\",
        "       _   _",
    ]
    for i, linha in enumerate(desenho):
        y = 2 + i + dy
        if 0 <= y < ALTURA:
            x = max(0, 6 + dx)
            texto = (" " * x + linha)[:LARGURA].ljust(LARGURA)
            linhas[y] = texto
    return linhas


def linha_do_tempo():
    """Sequência reutilizável: expressão + movimento por fase."""
    return [
        ("neutro", "parado", 0),
        ("piscar", "parado", 0),
        ("curioso", "balanco", 1),
        ("feliz", "pulinho", 1),
        ("respirando", "respiracao", 1),
        ("neutro", "respiracao", 2),
    ]


def verificar():
    quadros = {}
    for nome in EXPRESSOES:
        q = quadro(nome)
        assert len(q) == ALTURA and all(len(l) == LARGURA for l in q), nome
        quadros[nome] = "\n".join(q)
    assert quadros["neutro"] != quadros["piscar"], "piscar precisa mudar os olhos"
    assert quadros["curioso"] != quadros["feliz"], "expressões precisam diferir"
    for movimento, fases in MOVIMENTOS.items():
        for dx, dy in fases:
            q = quadro("neutro", dx, dy)
            assert len(q) == ALTURA and all(len(l) == LARGURA for l in q), movimento
    try:
        quadro("neutro", dx=2)
    except ValueError:
        pass
    else:
        raise AssertionError("amplitude excessiva deveria falhar")
    print("PASS expressões=5 movimentos=4 grade=32x16 amplitude<=1")


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--check"]:
        verificar()
    elif len(args) == 1 and args[0] in EXPRESSOES:
        print("\n".join(quadro(args[0])))
    elif not args:
        for expressao, movimento, fase in linha_do_tempo():
            dx, dy = MOVIMENTOS[movimento][fase]
            print(f"[{expressao} + {movimento} fase {fase} dx={dx} dy={dy}]")
            print("\n".join(quadro(expressao, dx, dy)))
            print()
    else:
        print(__doc__, file=sys.stderr)
        raise SystemExit(2)
