import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments" / "ciclo-operacional"))
from custodia import MemoriaComCustodia
from toque_matriz import Scene, Body


class TesteCustodia(unittest.TestCase):
    def setUp(self):
        self.m = MemoriaComCustodia(lambda: 10, {"emissor"}, "gestor", {"c1", "c2"})
        self.r = self.m.criar("emissor", {"geometria"}, {"consequencia": "zoom"})
        self.s = Scene(zoom=1.0)

    def assumir(self, chave, quem="c1"):
        self.m.indicar(chave, "gestor", quem, "revisao_humana")
        self.m.aceitar(chave, quem)

    def test_sem_responsavel(self):
        self.assertIsNone(self.m.recuperar(self.r))
        self.assertEqual(self.m.tocar(self.r, self.s, "x")["resultado"], "bloqueado")
        self.assertEqual(self.s.zoom, 1)
        self.assertFalse(self.s.applied_effects)

    def test_indicacao_nao_basta(self):
        self.m.indicar(self.r, "gestor", "c1", "revisao_humana")
        self.assertIsNone(self.m.recuperar(self.r))
        with self.assertRaises(PermissionError):
            self.m.aceitar(self.r, "c2")
        self.m.aceitar(self.r, "c1")
        self.assertEqual(self.m.tocar(self.r, self.s, "x")["resultado"], "realizado")
        self.assertEqual(self.s.zoom, 2)

    def test_sem_poder_de_ampliar(self):
        self.assumir(self.r)
        with self.assertRaises(PermissionError):
            self.m.revogar(self.r, "c1")
        self.assertIsNone(self.m.recuperar(self.r, "linguagem"))
        self.m.revogar(self.r, "emissor")
        self.assertIsNone(self.m.recuperar(self.r))

    def test_perda_durante_acao(self):
        self.assumir(self.r)
        m, r = self.m, self.r
        class Interrupcao(Body):
            def assess(self, *args):
                resultado = super().assess(*args)
                m.devolver(r, "c1")
                return resultado
        saida = m.tocar(r, self.s, "x", Interrupcao())
        self.assertEqual(saida["resultado"], "bloqueado")
        self.assertEqual(self.s.zoom, 1)
        self.assertFalse(self.s.applied_effects)

    def test_fonte_sem_custodia(self):
        self.assumir(self.r)
        filho = self.m.derivar("emissor", [self.r], {"consequencia": "zoom"})
        self.assertIsNone(self.m.recuperar(filho))
        self.assumir(filho, "c2")
        self.assertIsNotNone(self.m.recuperar(filho))
        self.m.devolver(self.r, "c1")
        self.assertIsNone(self.m.recuperar(filho))
        with self.assertRaises(PermissionError):
            self.m.derivar("emissor", [filho], {})

    def test_revisao_sem_sancao(self):
        self.assumir(self.r)
        self.m.sinalizar(self.r, "c1")
        self.assertIsNone(self.m.recuperar(self.r))
        self.assertEqual(self.m.eventos[-1].tipo, "revisao_humana")
        self.assertEqual(self.m.ficha(self.r).estado, "contestada")
        self.assertNotIn("zoom", repr(self.m.eventos))

    def test_rejeita_punicao_e_indicacao_invalida(self):
        with self.assertRaises(ValueError):
            self.m.indicar(self.r, "gestor", "c1", "punir")
        with self.assertRaises(PermissionError):
            self.m.indicar(self.r, "emissor", "c1", "revisao_humana")
        with self.assertRaises(PermissionError):
            self.m.indicar(self.r, "gestor", "", "revisao_humana")
