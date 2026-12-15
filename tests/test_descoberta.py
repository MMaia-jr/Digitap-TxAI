"""Guarda de descoberta de testes (P5).

O comando documentado `python3 -m unittest discover -s tests` só descobre
métodos de classes TestCase. Funções soltas `def test_*` em estilo pytest
ficam fora em silêncio: na main 867c918 eram 5 testes invisíveis, e a suíte
declarava verde rodando 113 de 118.

Esta guarda falha se:
- existir função de teste solta fora de TestCase em qualquer arquivo
  tests/test_*.py; ou
- a contagem descoberta pelo loader divergir da contagem de métodos de
  teste definidos nas classes TestCase dos arquivos.
"""

import ast
import pathlib
import unittest

TESTS_DIR = pathlib.Path(__file__).resolve().parent


def _inventario():
    soltas = []
    metodos = 0
    for caminho in sorted(TESTS_DIR.glob("test_*.py")):
        arvore = ast.parse(caminho.read_text(encoding="utf-8"))
        for no in arvore.body:
            if isinstance(no, (ast.FunctionDef, ast.AsyncFunctionDef)):
                if no.name.startswith("test"):
                    soltas.append(f"{caminho.name}::{no.name}")
            elif isinstance(no, ast.ClassDef):
                bases = {
                    getattr(b, "attr", getattr(b, "id", ""))
                    for b in no.bases
                }
                if "TestCase" in bases:
                    metodos += sum(
                        1
                        for item in no.body
                        if isinstance(
                            item, (ast.FunctionDef, ast.AsyncFunctionDef)
                        )
                        and item.name.startswith("test")
                    )
    return soltas, metodos


class TestDescoberta(unittest.TestCase):
    def test_sem_funcoes_soltas_fora_de_testcase(self):
        soltas, _ = _inventario()
        self.assertEqual(
            soltas,
            [],
            "funções de teste fora de TestCase não são descobertas pelo "
            f"comando documentado: {soltas}",
        )

    def test_contagem_descoberta_igual_a_definida(self):
        _, metodos = _inventario()
        suite = unittest.TestLoader().discover(
            start_dir=str(TESTS_DIR), top_level_dir=str(TESTS_DIR)
        )
        descobertos = suite.countTestCases()
        self.assertEqual(
            descobertos,
            metodos,
            f"loader descobriu {descobertos}, arquivos definem {metodos} "
            "métodos de teste em TestCase",
        )


if __name__ == "__main__":
    unittest.main()
