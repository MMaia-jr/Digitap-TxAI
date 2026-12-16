"""Testes do mecanismo de escuta/custódia/devolução. Dados sintéticos."""

import unittest

from escuta import (
    Autorizacao,
    Custodia,
    EstadoCustodia,
    Proveniencia,
    RecusaDeEscuta,
    TransicaoInvalida,
)


def custodia_com_registro():
    c = Custodia()
    r = c.registrar(
        id="esc-001",
        quem_falou="Dona Sintética",
        territorio="Bairro Exemplo",
        contexto="conversa sobre a enchente de exemplo",
        conteudo="fala sintética de teste",
        autorizacao=Autorizacao(
            concedida_por="Dona Sintética",
            escopo="uso no dossiê comunitário de exemplo",
            data="2026-12-15",
        ),
        proveniencia=Proveniencia(
            registrado_por="agente-teste",
            interesse="testar o mecanismo, sem dado real",
            meio="registro sintético",
        ),
        data="2026-12-15",
    )
    return c, r


class TestCriterioDeParada(unittest.TestCase):
    def test_sem_autorizacao_nao_entra(self):
        c = Custodia()
        with self.assertRaises(RecusaDeEscuta):
            c.registrar(
                id="x", quem_falou="Alguém", territorio="T", contexto="c",
                conteudo="fala", autorizacao=None,
                proveniencia=Proveniencia("a", "i", "m"), data="2026-12-15",
            )

    def test_autorizacao_sem_escopo_nao_entra(self):
        c = Custodia()
        with self.assertRaises(RecusaDeEscuta):
            c.registrar(
                id="x", quem_falou="Alguém", territorio="T", contexto="c",
                conteudo="fala",
                autorizacao=Autorizacao("Alguém", "  ", "2026-12-15"),
                proveniencia=Proveniencia("a", "i", "m"), data="2026-12-15",
            )

    def test_autorizacao_de_terceiro_nao_entra(self):
        c = Custodia()
        with self.assertRaises(RecusaDeEscuta):
            c.registrar(
                id="x", quem_falou="Alguém", territorio="T", contexto="c",
                conteudo="fala",
                autorizacao=Autorizacao("Outra Pessoa", "escopo", "2026-12-15"),
                proveniencia=Proveniencia("a", "i", "m"), data="2026-12-15",
            )

    def test_sem_proveniencia_nao_entra(self):
        c = Custodia()
        with self.assertRaises(RecusaDeEscuta):
            c.registrar(
                id="x", quem_falou="Alguém", territorio="T", contexto="c",
                conteudo="fala",
                autorizacao=Autorizacao("Alguém", "escopo", "2026-12-15"),
                proveniencia=None, data="2026-12-15",
            )


class TestDividaDeDevolucao(unittest.TestCase):
    def test_registrar_abre_divida(self):
        c, r = custodia_com_registro()
        self.assertTrue(r.divida.aberta)
        self.assertEqual(len(c.dividas_abertas()), 1)

    def test_devolver_fecha_divida_com_recibo(self):
        c, r = custodia_com_registro()
        r.autorizar()
        r.devolver(
            para_quem="Dona Sintética e associação do bairro",
            como="cópia impressa entregue em reunião",
            quando="2026-12-20",
        )
        self.assertFalse(r.divida.aberta)
        self.assertEqual(r.estado, EstadoCustodia.DEVOLVIDO)
        self.assertEqual(c.dividas_abertas(), [])

    def test_devolucao_sem_recibo_nao_fecha(self):
        c, r = custodia_com_registro()
        r.autorizar()
        with self.assertRaises(RecusaDeEscuta):
            r.devolver(para_quem="", como="cópia", quando="2026-12-20")
        self.assertTrue(r.divida.aberta)


class TestRetirada(unittest.TestCase):
    def test_retirada_apaga_conteudo_e_mantem_recibo(self):
        c, r = custodia_com_registro()
        r.autorizar()
        recibo = r.retirar(decidido_por="Dona Sintética", data="2026-12-21")
        self.assertIsNone(r.conteudo)
        self.assertEqual(r.estado, EstadoCustodia.RETIRADO)
        self.assertTrue(recibo["existiu"])
        self.assertTrue(recibo["conteudo_apagado"])
        self.assertEqual(recibo["retirado_por_decisao_de"], "Dona Sintética")
        self.assertNotIn("fala sintética", str(recibo))

    def test_terceiro_nao_retira_por_quem_falou(self):
        c, r = custodia_com_registro()
        with self.assertRaises(RecusaDeEscuta):
            r.retirar(decidido_por="agente-teste", data="2026-12-21")


class TestMaquinaDeEstados(unittest.TestCase):
    def test_devolver_antes_de_autorizar_e_recusado(self):
        c, r = custodia_com_registro()
        with self.assertRaises(TransicaoInvalida):
            r.devolver(para_quem="x", como="y", quando="2026-12-20")
        self.assertTrue(r.divida.aberta)  # recusa não fecha dívida

    def test_autorizar_duas_vezes_e_recusado(self):
        c, r = custodia_com_registro()
        r.autorizar()
        with self.assertRaises(TransicaoInvalida):
            r.autorizar()

    def test_retirado_e_estado_final(self):
        c, r = custodia_com_registro()
        r.retirar(decidido_por="Dona Sintética", data="2026-12-21")
        with self.assertRaises(TransicaoInvalida):
            r.autorizar()


class TestMapaDeAusencias(unittest.TestCase):
    def test_ausencias_detectadas(self):
        c, r = custodia_com_registro()
        mapa = c.mapa_de_ausencias(
            pessoas_esperadas=["Dona Sintética", "Seu Ausente"],
            territorios_esperados=["Bairro Exemplo", "Morro Não Ouvido"],
        )
        self.assertEqual(mapa["pessoas_nao_escutadas"], ["Seu Ausente"])
        self.assertEqual(mapa["territorios_nao_escutados"], ["Morro Não Ouvido"])


if __name__ == "__main__":
    unittest.main()
