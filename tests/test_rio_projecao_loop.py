# Versão corrigida proposta para tests/test_rio_projecao_loop.py
# (MMaia-jr/Digitap-TxAI, main 867c918).
#
# Conversão de estilo pytest (funções soltas) para unittest.TestCase, para que
# o comando documentado `python3 -m unittest discover -s tests` descubra
# também estes 5 testes (118 no total, em vez de 113).
#
# Nomes, asserções e intenção preservados; nenhuma asserção enfraquecida.
# Preparado em 15/12/2026, sem postar nada no GitHub. Para aplicar: substituir
# o conteúdo de tests/test_rio_projecao_loop.py por este arquivo (sem este
# cabeçalho, se preferir), em branch/PR próprios com aprovação de Marcos.

import pathlib
import unittest

HTML = pathlib.Path(__file__).parents[1] / "experiments/territorio-navegavel-rio/index.html"
S = HTML.read_text()


def project(u, v, zoom, fx, fy, w, h):
    return w * (0.5 + zoom * (u - fx)), h * (0.5 + zoom * (v - fy))


class TestRioProjecaoLoop(unittest.TestCase):
    def test_projecao_compartilhada_presente(self):
        self.assertIn("function projectAnchor", S)
        self.assertIn("posicionaAncora()", S)
        self.assertIn("ANCORA_RIO={u:0.62,v:0.72}", S)
        # marcador usa a mesma câmera corrente do desenho
        self.assertIn("projectAnchor(ANCORA_RIO,camera()", S)

    def test_regressao_geometrica_e_controle_deslocado(self):
        # 6 câmeras interpoladas × 2 telas: projeção de referência = fórmula do HTML
        for (w, h) in [(800, 520), (390, 480)]:
            for m in [0, .2, .4, .6, .8, 1]:
                zoom, fx, fy = 1 + m * 1.6, .5 + m * .12, .5 + m * .22
                x, y = project(.62, .72, zoom, fx, fy, w, h)
                # controle deslocado de propósito: botão fixo em 62%/72% deve divergir >8px no mergulho
                if m == 1:
                    self.assertGreater(abs(x - .62 * w) + abs(y - .72 * h), 8)
                # ida/volta
                u = fx + (x / w - .5) / zoom
                v = fy + (y / h - .5) / zoom
                self.assertLess(abs(u - .62), 1e-9)
                self.assertLess(abs(v - .72), 1e-9)

    def test_um_unico_loop(self):
        self.assertEqual(S.count("requestAnimationFrame"), 1)
        self.assertIn("frameAgendado", S)
        # scroll e clique agendam, nunca chamam desenha() direto fora do ciclo
        self.assertNotIn("alvoMergulho=0;desenha()", S)
        self.assertNotIn("mergulho=1;desenha()", S)

    def test_dois_eixos_e_memoria_nao_consultada(self):
        self.assertIn("natureza: fato documentado", S)
        self.assertIn("cobertura: documentado", S)
        self.assertIn("natureza: interpretação", S)
        self.assertIn("expressão artística", S)
        self.assertIn("ainda não foi consultada", S)
        self.assertIn("não foram reunidas neste recorte", S)

    def test_regressoes_chromium_corrigidas(self):
        # mergulho preservado durante rolagem: nenhum listener de scroll cancela intenção
        self.assertNotIn("scrollY<innerHeight", S)
        # resize redesenha (canvas não fica transparente em reduced-motion)
        self.assertIn(
            'addEventListener("resize",()=>{tamanho();posicionaAncora();agendar();});',
            S,
        )
        # retorno explícito e instantâneo em movimento reduzido
        self.assertIn("""document.querySelectorAll('a[href="#panorama"]')""", S)
        self.assertIn("if(reduzido){mergulho=0;}", S)
        # honestidade geométrica: morph, não câmera do mundo
        self.assertIn("marcador×glifo ainda não", S)


if __name__ == "__main__":
    unittest.main()
