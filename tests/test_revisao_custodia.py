"""Revisão da PR #18. Contrastar devolução, revogação e contestação."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments" / "ciclo-operacional"))
from custodia import MemoriaComCustodia
from toque_matriz import Scene


class RevisaoCustodia(unittest.TestCase):
    def setUp(self):
        self.m = MemoriaComCustodia(lambda: 10, {"a", "b", "revisor"}, "gestor",
                                    {"c1", "c2", "c3", "suplente"})
        self.cena = Scene(zoom=1.0)
        self.a = self.m.criar("a", {"geometria"}, {})
        self.b = self.m.criar("b", {"geometria"}, {})
        self.assumir(self.a, "c1")
        self.assumir(self.b, "c2")
        self.licao = self.m.derivar("b", [self.a, self.b], {"consequencia": "zoom"})
        self.assumir(self.licao, "c3")
        self.assertIsNotNone(self.m.recuperar(self.licao))

    def assumir(self, chave, pessoa):
        self.m.indicar(chave, "gestor", pessoa, "revisao_humana")
        self.m.aceitar(chave, pessoa)

    def verificar_bloqueio(self):
        self.assertIsNone(self.m.recuperar(self.licao))
        r = self.m.tocar(self.licao, self.cena, "tentativa")
        self.assertEqual(r["resultado"], "bloqueado")
        self.assertEqual(self.cena.zoom, 1)
        self.assertFalse(self.cena.applied_effects)

    def test_devolucao_com_autorizacao_intacta(self):
        self.m.devolver(self.a, "c1")
        self.verificar_bloqueio()
        self.assumir(self.a, "suplente")
        self.assertEqual(self.m.tocar(self.licao, self.cena, "tentativa")["resultado"],
                         "realizado")
        self.assertEqual(self.cena.zoom, 2)

    def test_emissor_revoga_sem_aceite_do_custodiante(self):
        self.m.revogar(self.a, "a")
        self.assertEqual(self.m.ficha(self.licao).estado, "revogada")
        self.m.devolver(self.a, "c1")
        with self.assertRaises(PermissionError):
            self.m.indicar(self.a, "gestor", "suplente", "revisao_humana")
        self.verificar_bloqueio()

    def test_troca_em_outra_fonte_nao_supera_contestacao(self):
        self.m.contestar(self.a, "revisor")
        self.assertEqual(self.m.ficha(self.a).estado, "contestada")
        self.m.devolver(self.b, "c2")
        self.assumir(self.b, "suplente")
        self.verificar_bloqueio()

    def test_contestacao_entre_indicacao_e_aceite(self):
        self.m.devolver(self.licao, "c3")
        self.m.indicar(self.licao, "gestor", "suplente", "revisao_humana")
        self.m.contestar(self.a, "a")
        with self.assertRaises(PermissionError):
            self.m.aceitar(self.licao, "suplente")
        self.verificar_bloqueio()

    def test_contestar_e_sinalizar_tem_alcances_distintos(self):
        with self.assertRaises(PermissionError):
            self.m.sinalizar(self.a, "revisor")
        with self.assertRaises(PermissionError):
            self.m.contestar(self.a, "pessoa_externa")
        self.m.contestar(self.a, "revisor")
        self.assertEqual(self.m.eventos[-1].tipo, "contestada")
        self.verificar_bloqueio()
