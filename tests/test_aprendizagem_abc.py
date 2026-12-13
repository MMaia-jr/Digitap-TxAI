import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments" / "ciclo-operacional"))
from toque_matriz import Body, Scene, run_adaptive

LESSON = {"id": "licao-toque-zoom", "fonte": "fixture-contrato-memoria-viva",
          "consequencia": "zoom", "contato_min_s": 0.25, "autorizada": True}
FAR = (0.90, 0.0); R = 0.02

def attempt(scene, key, experience=None, target=FAR, radius=R, max_approach=0.65, authorized=True):
    return run_adaptive(target=target, region_radius=radius, scene=scene, lesson=LESSON,
                        authorized=authorized, idempotency_key=key,
                        experience=experience, max_approach_h=max_approach)

class AnelDeAlcance(unittest.TestCase):
    def test_capacidade_intervalo_e_restricoes(self):
        c = Body().capacity()
        self.assertAlmostEqual(c["alcance_min_h"], 0.024608, places=5)
        self.assertAlmostEqual(c["alcance_max_h"], 0.302890, places=5)
        self.assertIn("anel_radial", c["restricoes_avaliadas"])
        self.assertIn("limites_articulares", c["restricoes_nao_avaliadas"])
    def test_alvo_no_ombro_perto_demais(self):
        v = Body().assess((0.0, 0.0), 0.0)
        self.assertFalse(v["viavel"]); self.assertEqual(v["motivo"], "perto-demais")
        self.assertAlmostEqual(v["residuo_h"], 0.024608, places=5)
    def test_regiao_que_intersecta_o_anel(self):
        # centro dentro do furo, mas a regiao alcanca o anel
        v = Body().assess((0.01, 0.0), 0.02)
        self.assertTrue(v["viavel"]); self.assertEqual(v["residuo_h"], 0.0)
    def test_tabela_do_chat_residuos(self):
        b = Body()
        self.assertAlmostEqual(b.assess(FAR, R)["residuo_h"], 0.577110, places=5)
        self.assertAlmostEqual(b.shifted(0.30, 0).assess(FAR, R)["residuo_h"], 0.277110, places=5)
        self.assertTrue(b.shifted(0.60, 0).assess(FAR, R)["viavel"])

class ExperimentoABC(unittest.TestCase):
    def test_a_falha_b_controle_falha_c_aprende(self):
        sa, sb, sc = Scene(), Scene(), Scene()
        a = attempt(sa, "a")
        self.assertEqual(a["resultado"], "inalcancavel"); self.assertEqual(sa.zoom, 1.0)
        exp = a["experiencia"]
        self.assertAlmostEqual(exp["residuo_h"], 0.577110, places=5)
        b = attempt(sb, "b", experience=None)  # controle: sem recuperar
        self.assertEqual(b["resultado"], "inalcancavel"); self.assertEqual(sb.zoom, 1.0)
        self.assertEqual(b["deslocamento_h"], 0.0)
        c = attempt(sc, "c", experience=exp)   # recupera e aproxima
        self.assertEqual(c["resultado"], "realizado"); self.assertEqual(sc.zoom, 2.0)
        self.assertGreater(c["deslocamento_h"], 0.577)
        self.assertLessEqual(c["deslocamento_h"], 0.65)
        self.assertEqual([e["tipo"] for e in c["eventos"]], ["contato", "soltura", "efeito"])
    def test_aproximacao_insuficiente_continua_falhando(self):
        s = Scene(); a = attempt(Scene(), "a2")
        r = attempt(s, "c2", experience=a["experiencia"], max_approach=0.30)
        self.assertEqual(r["resultado"], "precisa-ajuda")
        self.assertEqual(s.zoom, 1.0); self.assertEqual(r["deslocamento_h"], 0.0)
    def test_sem_autorizacao_nao_desloca_nem_aplica(self):
        s = Scene(); a = attempt(Scene(), "a3")
        r = attempt(s, "c3", experience=a["experiencia"], authorized=False)
        self.assertEqual(r["resultado"], "bloqueado")
        self.assertEqual(s.zoom, 1.0); self.assertEqual(r["deslocamento_h"], 0.0)
    def test_transferencia_situacao_inedita_diagonal(self):
        a = attempt(Scene(), "a4"); s = Scene()
        r = attempt(s, "novo", experience=a["experiencia"],
                    target=(-0.55, 0.45), radius=0.03, max_approach=0.65)
        self.assertEqual(r["resultado"], "realizado"); self.assertEqual(s.zoom, 2.0)
        # deslocamento recalculado da nova geometria, nao o 0,60 memorizado
        self.assertNotAlmostEqual(r["deslocamento_h"], 0.597110, places=3)
    def test_transferencia_perto_demais_afasta(self):
        a = attempt(Scene(), "a5"); s = Scene()
        r = attempt(s, "perto", experience=a["experiencia"],
                    target=(0.0, 0.0), radius=0.0, max_approach=0.65)
        self.assertEqual(r["resultado"], "realizado"); self.assertEqual(s.zoom, 2.0)
        self.assertGreater(r["deslocamento_h"], 0.024)
        self.assertLess(r["deslocamento_h"], 0.10)

if __name__ == "__main__":
    unittest.main()
