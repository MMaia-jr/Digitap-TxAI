import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments" / "ciclo-operacional"))
from experimento_abcd import run_experiment

class ExperimentoABCD(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = run_experiment()

    def test_a_falha_e_registra(self):
        a = self.r["A_primeira_tentativa"]
        self.assertEqual(a["resultado"], "inalcancavel")
        self.assertEqual(a["zoom_final"], 1.0)
        self.assertAlmostEqual(self.r["experiencia_registrada"]["residuo_h"], 0.577110, places=5)

    def test_b_mesmas_condicoes_sem_memoria_falha_igual(self):
        # B repete A nas mesmas condicoes iniciais: sem recuperar, nada muda.
        self.assertEqual(self.r["B_controle_sem_recuperar"]["resultado"], "inalcancavel")
        self.assertEqual(self.r["B_controle_sem_recuperar"]["deslocamento_h"], 0.0)
        self.assertEqual(self.r["B_controle_sem_recuperar"]["zoom_final"], 1.0)

    def test_sham_conteudo_falso_nao_desbloqueia(self):
        # Se qualquer objeto desbloqueasse, seria efeito do sinalizador.
        s = self.r["controle_sham_experiencia_falsa"]
        self.assertEqual(s["resultado"], "experiencia-invalida")
        self.assertEqual(s["zoom_final"], 1.0)
        self.assertEqual(s["deslocamento_h"], 0.0)

    def test_c_recuperacao_faz_diferenca(self):
        c = self.r["C_recuperando_experiencia"]
        self.assertEqual(c["resultado"], "realizado")
        self.assertEqual(c["zoom_final"], 2.0)
        self.assertEqual(c["eventos"], ["contato", "soltura", "efeito"])
        self.assertTrue(self.r["veredito"]["memoria_acrescentou_capacidade"])

    def test_d_transferencia_com_controle(self):
        self.assertEqual(self.r["D_situacao_inedita_sem_memoria"]["resultado"], "inalcancavel")
        d = self.r["D_situacao_inedita_com_memoria"]
        self.assertEqual(d["resultado"], "realizado")
        self.assertEqual(d["zoom_final"], 2.0)
        # deslocamento recalculado da geometria nova, nao memorizado de A/C
        self.assertNotAlmostEqual(d["deslocamento_h"],
                                  self.r["C_recuperando_experiencia"]["deslocamento_h"], places=3)
        self.assertTrue(self.r["veredito"]["transferencia_situacao_inedita"])

if __name__ == "__main__":
    unittest.main()
