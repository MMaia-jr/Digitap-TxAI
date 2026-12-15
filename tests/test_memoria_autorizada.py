"""Contraprovas sintéticas T1–T8 e fronteiras do efeito de zoom."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments" / "ciclo-operacional"))
from toque_matriz import Body, Scene
from memoria_autorizada import Memoria, ErroAmpliacaoAutoridade


class Contrato(unittest.TestCase):
    def setUp(self):
        self.agora = 10
        self.m = Memoria(lambda: self.agora, {"a", "b"}, guardiao="g")
        self.s = Scene(zoom=1.0)
        self.r = self.m.criar("a", {"geometria"}, {"consequencia": "zoom"}, fim=20)

    def executar(self, chave, corpo=None):
        return self.m.tocar(chave, self.s, "tentativa", corpo)

    def test_t1_revogacao_no_intervalo(self):
        self.assertIsNotNone(self.m.recuperar(self.r))
        self.m.revogar(self.r, "a")
        self.assertEqual(self.executar(self.r)["resultado"], "bloqueado")
        self.assertEqual(self.m.eventos[-1].tipo, "efeito_abortado_por_revogacao")
        self.assertEqual(self.s.zoom, 1)
        self.assertFalse(self.s.applied_effects)

    def test_t2_intersecao_e_cascata_transitiva(self):
        outra = self.m.criar("b", {"geometria", "linguagem"}, {})
        l = self.m.derivar("b", [self.r, outra], {})
        neta = self.m.derivar("b", [l], {"consequencia": "zoom"})
        self.assertIsNone(self.m.recuperar(l, "linguagem"))
        self.assertEqual(self.m.ficha(l).fontes, (self.r, outra))
        self.assertEqual(self.m.ficha(l).fim, 20)
        self.assertIsNotNone(self.m.recuperar(neta))
        self.m.revogar(self.r, "a")
        for i in (l, neta):
            self.assertEqual(self.m.ficha(i).estado, "revogada")
            self.assertIsNone(self.m.recuperar(i))
        self.assertIsNotNone(self.m.recuperar(outra))

    def test_t3_contestacao_na_origem(self):
        l = self.m.derivar("b", [self.r], {})
        self.m.contestar(self.r, "b")
        self.assertEqual(self.m.ficha(self.r).estado, "contestada")
        self.assertIsNone(self.m.recuperar(l))
        self.assertIsNone(self.m.recuperar(self.r))

    def test_t4_vigencia(self):
        futura = self.m.criar("a", {"geometria"}, {}, inicio=15)
        self.assertIsNone(self.m.recuperar(futura))
        # Outra chave nunca consultada no instante exato do vencimento.
        tardia = self.m.criar("a", {"geometria"}, {"consequencia": "zoom"}, fim=20)
        self.agora = 19
        self.assertIsNotNone(self.m.recuperar(self.r))
        self.agora = 20
        self.assertIsNotNone(self.m.recuperar(futura))
        self.assertIsNone(self.m.recuperar(self.r))
        self.assertEqual(self.m.ficha(self.r).estado, "expirada")
        self.agora = 21
        self.assertEqual(self.m.ficha(tardia).estado, "ativa")
        self.assertIsNone(self.m.recuperar(tardia))
        self.assertEqual(self.m.ficha(tardia).estado, "expirada")
        self.assertEqual(self.executar(tardia)["resultado"], "bloqueado")
        self.assertEqual(self.s.zoom, 1)

    def test_t5_esquecimento_distinto(self):
        antes = self.m.ficha(self.r)
        self.m.revogar(self.r, "a")
        self.assertIsNotNone(self.m.ficha(self.r).conteudo)
        with self.assertRaises(PermissionError):
            self.m.esquecer(self.r, "a")
        self.m.esquecer(self.r, "g")
        depois = self.m.ficha(self.r)
        self.assertEqual(depois.estado, "esquecida")
        self.assertIsNone(depois.conteudo)
        self.assertEqual(depois.hash_conteudo, antes.hash_conteudo)
        self.assertIsNone(self.m.recuperar(self.r))
        self.assertEqual(self.m.eventos[-1].ator, "g")
        self.assertEqual(self.m.eventos[-1].instante, 10)

    def test_t6_ampliacao(self):
        for pedido in (dict(escopo={"geometria", "linguagem"}), dict(finalidade="ensino")):
            with self.assertRaises(ErroAmpliacaoAutoridade):
                self.m.derivar("a", [self.r], {}, **pedido)
        with self.assertRaises(PermissionError):
            self.m.revogar(self.r, "b")

    def test_t7_autoridade_da_fonte_desativada(self):
        l = self.m.derivar("b", [self.r], {})
        self.m.desativar("a", "g")
        self.assertIsNone(self.m.recuperar(self.r))
        self.assertIsNone(self.m.recuperar(l))

    def test_t8_revogacao_idempotente(self):
        for _ in range(2):
            self.m.revogar(self.r, "a")
        self.assertEqual(self.m.ficha(self.r).estado, "revogada")
        self.assertEqual(sum(e.tipo == "revogada" for e in self.m.eventos), 1)

    def test_revogacao_durante_avaliacao_do_corpo(self):
        m, raiz = self.m, self.r
        l = m.derivar("b", [raiz], {"consequencia": "zoom"})

        class Corpo(Body):
            def assess(self, *args):
                resultado = super().assess(*args)
                m.revogar(raiz, "a")
                return resultado

        r = self.executar(l, Corpo())
        self.assertEqual([e["tipo"] for e in r["eventos"]], ["contato", "soltura"])
        self.assertEqual(r["resultado"], "bloqueado")
        self.assertEqual(self.s.zoom, 1)
        self.assertFalse(self.s.applied_effects)
        self.assertEqual(m.eventos[-1].tipo, "efeito_abortado_por_revogacao")

    def test_controle_e_retomada(self):
        self.assertEqual(self.executar(self.r)["resultado"], "realizado")
        self.assertEqual(self.executar(self.r)["resultado"], "ja-aplicado")
        self.assertEqual(self.s.zoom, 2)

    def test_finalidade_nao_autoriza_execucao(self):
        i = self.m.criar("a", {"geometria"}, {"consequencia": "zoom"}, finalidade="ensino")
        self.assertEqual(self.executar(i)["resultado"], "bloqueado")
        self.assertEqual(self.s.zoom, 1)

    def test_duas_fontes_sem_intersecao(self):
        outro = self.m.criar("b", {"linguagem"}, {})
        with self.assertRaises(ErroAmpliacaoAutoridade):
            self.m.derivar("b", [self.r, outro], {})

    def test_esquecimento_impede_uso_do_derivado(self):
        l = self.m.derivar("b", [self.r], {"consequencia": "zoom"})
        self.m.esquecer(self.r, "g")
        self.assertIsNone(self.m.recuperar(l))
        self.assertEqual(self.executar(l)["resultado"], "bloqueado")
        self.assertEqual(self.s.zoom, 1)

    def test_diamante_sem_eventos_duplicados(self):
        esquerda = self.m.derivar("a", [self.r], {})
        direita = self.m.derivar("b", [self.r], {})
        ponta = self.m.derivar("b", [esquerda, direita], {})
        self.m.revogar(self.r, "a")
        eventos = [e.alvo for e in self.m.eventos if e.tipo == "revogada"]
        self.assertCountEqual(eventos, [self.r, esquerda, direita, ponta])
