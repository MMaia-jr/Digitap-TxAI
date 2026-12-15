#!/usr/bin/env python3
"""Exemplo mínimo de autoria própria: grade ASCII -> terminal.

Sem dependências. Desenha uma paisagem sintética (sol, rio, ponte) como
grade de caracteres reais e imprime no terminal. Ensina a passagem que
sustenta a arte do TxAI: uma fonte única (a grade), densidade declarada,
caractere de verdade — nunca pixel disfarçado.

Uso: python3 exemplo_ascii_terminal.py [colunas]   (padrão 72)
Falha conhecida: colunas < 40 colapsam a ponte; corrija subindo a largura
ou simplificando o desenho intermediário antes de converter.
"""
import math, sys

TIERS = " .:-=+*#%@"

def grade(cols=72, rows=24):
    out = []
    for r in range(rows):
        line = []
        for c in range(cols):
            x, y = c / cols, r / rows
            lum = 0.05
            # sol
            d = math.hypot(x - 0.78, (y - 0.22) * 2)
            lum = max(lum, 1.0 - d * 3.2)
            # morros
            horizon = 0.55 + 0.08 * math.sin(x * 9)
            if y > horizon:
                lum = max(lum, 0.35)
            # rio (faixa ondulada na base)
            river = 0.82 + 0.03 * math.sin(x * 14)
            if abs(y - river) < 0.045:
                lum = max(lum, 0.75)
            # ponte: arco + tabuleiro
            if abs(y - (0.72 - 0.10 * math.sin(x * math.pi))) < 0.02 and 0.15 < x < 0.85:
                lum = 1.0
            if abs(y - 0.70) < 0.015 and 0.15 < x < 0.85:
                lum = 0.9
            line.append(TIERS[min(len(TIERS) - 1, int(lum * len(TIERS)))])
        out.append("".join(line))
    return out

if __name__ == "__main__":
    cols = int(sys.argv[1]) if len(sys.argv) > 1 else 72
    if cols < 40:
        print("aviso: abaixo de 40 colunas a ponte colapsa", file=sys.stderr)
    print("\n".join(grade(cols)))
