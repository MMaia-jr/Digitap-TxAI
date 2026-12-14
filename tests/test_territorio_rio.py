"""Testes estruturais da experiência Rio Muriaé (território navegável).

Só biblioteca padrão. Protegem os critérios do recorte da PR #4:
arte ≠ documento, fonte abrível, lacuna honesta, rotas rotuladas,
exploração sem avatar, movimento reduzido e nenhum dado saindo.
"""
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
HTML = (ROOT / "experiments/territorio-navegavel-rio/index.html").read_text(encoding="utf-8")
README = (ROOT / "experiments/territorio-navegavel-rio/README.md").read_text(encoding="utf-8")


class TestTerritorioRio(unittest.TestCase):
    def test_autocontido_sem_coleta(self):
        for proibido in ("fetch(", "localStorage", "XMLHttpRequest", "<form", "sendBeacon"):
            self.assertNotIn(proibido, HTML)

    def test_arte_e_documento_distintos(self):
        self.assertIn("[arte]", HTML)
        # Rotulagem evoluiu para dois eixos (natureza x cobertura); o teste
        # protege a distincao, nao o selo antigo "[documento]".
        self.assertIn("natureza: fato documentado", HTML)
        self.assertIn("natureza: expressão artística", HTML)
        self.assertIn("cobertura:", HTML)
        self.assertIn("não é mapa", HTML)

    def test_registro_rio_e_fonte_s16(self):
        self.assertIn("A vida já está conectada", HTML)
        self.assertIn("atravessa a área urbana de Itaperuna", HTML)
        self.assertIn("Fonte S16", HTML)
        self.assertIn("itaperuna.rj.gov.br", HTML)
        self.assertIn("2026-12-10", HTML)

    def test_lacuna_honesta_sem_memoria_inventada(self):
        self.assertIn("Lacuna visível", HTML)
        self.assertIn("Não inventamos", HTML)

    def test_rotas_existentes_rotuladas_nao_integradas(self):
        for rota in ("/biblioteca-acoes?busca=Rio%20Muria%C3%A9", "/encontros", "/meu-espaco"):
            self.assertIn(rota, HTML)
        self.assertIn("[em construção]", HTML)
        self.assertIn("sem promessa de resultado", HTML)

    def test_sem_avatar_e_voltar_ao_panorama(self):
        self.assertIn("Explorar sem o TxAI", HTML)
        self.assertIn("Voltar ao panorama", HTML)
        self.assertIn('href="#conhecimento"', HTML)

    def test_acessibilidade_e_movimento_reduzido(self):
        self.assertIn("prefers-reduced-motion", HTML)
        self.assertIn(":focus-visible", HTML)
        self.assertIn('lang="pt-BR"', HTML)

    def test_sem_menus_de_cartoes_nem_promessas(self):
        # A transição é margem/afluente/travessia, não grade de cartões.
        for classe in ("margem", "afluente", "travessia"):
            self.assertIn(classe, HTML)
        self.assertNotIn("card", HTML.lower())
        for promessa in ("cadastre-se", "assine", "pagamento", "retorno garantido"):
            self.assertNotIn(promessa, HTML.lower())

    def test_readme_declara_limites(self):
        self.assertIn("não revalidadas externamente", README)
        self.assertIn("Licença pendente", README)
        self.assertTrue(re.search(r"referência reversível", README))


if __name__ == "__main__":
    unittest.main()
