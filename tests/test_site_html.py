"""Testes estruturais da proposta HTML do site DigItap (TxAI Terminal).

Sem dependências: só biblioteca padrão. Rodar da raiz do repositório:
    python3 -m unittest tests.test_site_html -v
ou direto:
    python3 tests/test_site_html.py
"""
import hashlib
import json
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SITE = ROOT / "experiments" / "site-digitap-html"
HTML = SITE / "index.html"
MANIFEST = SITE / "manifest.json"


class TestSiteHtml(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = HTML.read_text(encoding="utf-8")

    def test_arquivo_unico_autocontido(self):
        # Um <style> e um <script> embutidos; nenhum asset local referenciado.
        self.assertEqual(len(re.findall(r"<style\b", self.html)), 1)
        self.assertEqual(len(re.findall(r"<script\b", self.html)), 1)
        self.assertNotRegex(self.html, r'<script[^>]+src=')
        self.assertNotRegex(self.html, r'<link[^>]+rel="stylesheet"[^>]+href="(?!https://fonts\.googleapis\.com)')

    def test_sem_segredos_nem_coleta(self):
        for padrao in (r"api[_-]?key", r"password", r"secret",
                       r"localStorage", r"sessionStorage",
                       r"\bfetch\s*\(", r"XMLHttpRequest"):
            self.assertNotRegex(self.html, re.compile(padrao, re.I), padrao)

    def test_estrutura_produto(self):
        for trecho in ("A inteligência do território",
                       "Como funciona", "Escuta", "Conecta", "Fica",
                       "Quatro portas",
                       "Participar", "Construir", "Propor", "Apoiar",
                       "Pergunta pro TxAI", "Rio Muriaé"):
            self.assertIn(trecho, self.html)

    def test_demo_e_conversa_presentes(self):
        for elemento in ('id="stage"', 'id="scene"', 'id="filmBtn"',
                         'id="log"', 'id="chips"', 'id="input"',
                         'id="downloadCode"', 'id="copyEmbed"'):
            self.assertIn(elemento, self.html)

    def test_sem_promessas_nao_estabelecidas(self):
        # Hipótese não vira fato: nada de preço, vaga garantida ou captação.
        for proibido in ("R$ 250", "vaga garantida", "invista agora",
                         "retorno garantido"):
            self.assertNotIn(proibido, self.html)

    def test_manifesto_confere_hash(self):
        dados = json.loads(MANIFEST.read_text(encoding="utf-8"))
        atual = hashlib.sha256(HTML.read_bytes()).hexdigest()
        self.assertEqual(dados["arquivos"]["index.html"]["sha256"], atual)
        self.assertEqual(dados["arquivos"]["index.html"]["bytes"],
                         HTML.stat().st_size)


if __name__ == "__main__":
    unittest.main()
