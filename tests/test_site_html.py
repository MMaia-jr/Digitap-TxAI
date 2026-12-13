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

    # --- índice territorial, não labirinto (resposta ao ChatGPT, PR #4) ---

    def _extrair(self, padrao):
        m = re.search(padrao, self.html, re.S)
        self.assertIsNotNone(m, padrao)
        return m.group(1)

    def test_marcos_acompanham_projecao_sem_posicao_fixa(self):
        # nenhum botão de marco com left/top fixo em CSS
        self.assertNotRegex(self.html, r'\.node\[data-scene="\w+"\]\{left:')
        # projeção é a mesma transformação da câmera de drawWorld
        self.assertIn("function projectAnchor(u, v, vw)", self.html)
        self.assertIn(".5 + vw.zoom * (u - vw.fx)", self.html)
        self.assertIn("positionNodes();", self.html)
        # âncora fora do quadro sai de cena, sem botão fantasma
        self.assertIn('classList.toggle("fora", fora)', self.html)

    def test_projecao_numerica_rio_e_cristo(self):
        # âncoras e cenas extraídas do próprio HTML; fórmula do ChatGPT
        pares = re.findall(r'(\w+):\{ u:([\d.]+), v:([\d.]+) \}',
                           self._extrair(r"var LANDMARKS = \{(.*?)\};"))
        lm = {n: (float(u), float(v)) for n, u, v in pares}
        cenas = {n: (float(z), float(fx), float(fy)) for n, z, fx, fy in
                 re.findall(r'(\w+):\s*\{ label:"[^"]*", zoom:([\d.]+),\s*fx:([\d.]+), fy:([\d.]+) \}',
                            self._extrair(r"var SCENES = \{(.*?)\n      \};"))}
        def proj(u, v, cena):
            zoom, fx, fy = cenas[cena]
            return (.5 + zoom * (u - fx), .5 + zoom * (v - fy))
        # ponto focal de qualquer cena projeta no centro da tela
        for cena, (zoom, fx, fy) in cenas.items():
            x, y = proj(fx, fy, cena)
            self.assertAlmostEqual(x, .5); self.assertAlmostEqual(y, .5)
        # no zoom do Rio, a âncora do Rio acompanha a paisagem (não fica
        # nos 16%/66% do panorama) e a do Cristo sai do enquadramento
        rx, ry = proj(*lm["rio"], "rio")
        self.assertNotAlmostEqual(rx, lm["rio"][0])
        self.assertTrue(.02 < rx < .98 and .02 < ry < .98)
        cx, cy = proj(*lm["cristo"], "rio")
        self.assertTrue(cx > .98 or cy < .02)

    def test_indice_persistente_destino_direto(self):
        for nome in ("territorio", "digitap", "matriz", "cristo",
                     "semente", "rio"):
            self.assertIn(f'data-index-scene="{nome}"', self.html)
        self.assertIn('aria-label="Índice do território"', self.html)
        # destino imediato, sem depender do TxAI terminar de andar
        bloco = self._extrair(r"function selectScene\(name, via\)\{(.*?)\n      \}")
        self.assertIn("setScene(name);", bloco)
        self.assertIn("userSelection = name;", bloco)

    def test_passeio_autonomo_nao_rouba_foco(self):
        bloco = self._extrair(r"passeio autônomo NUNCA muda a cena(.*?)tx\.idleT = 6")
        self.assertNotIn("walkTouchNode", bloco)
        self.assertNotIn("setScene", bloco)
        self.assertIn("walkTo(", bloco)

    def test_estados_epistemicos_coexistem(self):
        for selo in ("documentado", "parcial", "lacuna", "simbolico"):
            self.assertIn(selo, self.html)
        # Rio: documentado E lacuna ao mesmo tempo; sem inventar séries
        rio = re.search(r'\brio:\{ selos:\[(.*?)\],', self.html, re.S).group(1) if False else re.search(r'\brio:\{ selos:\[(.*?)\],\s*nota:', self._extrair(r"var EPISTEMIC = \{(.*?)\n      \};"), re.S).group(1)
        self.assertIn("documentado", rio)
        nota = re.search(r'\brio:\{ selos:.*?nota:"([^"]*)"', self.html, re.S).group(1)
        self.assertIn("S16", nota)
        self.assertIn("ainda não foram reunidos", nota)
        # semente é símbolo, não dado
        self.assertIn("não é registro factual", self.html)


if __name__ == "__main__":
    unittest.main()
