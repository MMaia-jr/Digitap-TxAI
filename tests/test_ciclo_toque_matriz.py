import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments" / "ciclo-operacional"))
from toque_matriz import Body, Scene, run_cycle, REST_POSE

LESSON = {"id": "licao-toque-zoom", "fonte": "fixture-contrato-memoria-viva",
          "consequencia": "zoom", "contato_min_s": 0.25, "autorizada": True}

class Ciclo(unittest.TestCase):
    def test_comprimentos_derivados_da_pose_canonica(self):
        b = Body(REST_POSE)
        self.assertAlmostEqual(b.l1, 0.176918, places=5)
        self.assertAlmostEqual(b.l2, 0.152315, places=5)
    def test_alcancavel_um_evento_zoom_apos_soltura(self):
        s = Scene(zoom=1.0)
        r = run_cycle(target=(0.25, 0.0), region_radius=0.02, scene=s, lesson=LESSON,
                      authorized=True, idempotency_key="toque-1")
        self.assertEqual(r["resultado"], "realizado")
        self.assertEqual([e["tipo"] for e in r["eventos"]], ["contato", "soltura", "efeito"])
        self.assertEqual(s.zoom, 2.0)
    def test_inalcancavel_corpo_informa_sem_simular(self):
        s = Scene(zoom=1.0)
        r = run_cycle(target=(0.9, 0.0), region_radius=0.02, scene=s, lesson=LESSON,
                      authorized=True, idempotency_key="toque-2")
        self.assertEqual(r["resultado"], "inalcancavel")
        self.assertGreater(r["residuo_h"], 0)
        self.assertEqual(s.zoom, 1.0); self.assertEqual(r["eventos"], [])
    def test_regiao_nao_ponto_borda_alcancavel(self):
        s = Scene(zoom=1.0)
        r = run_cycle(target=(0.34, 0.0), region_radius=0.05, scene=s, lesson=LESSON,
                      authorized=True, idempotency_key="toque-3")
        self.assertEqual(r["resultado"], "realizado")
    def test_nao_autorizado_sem_efeito(self):
        s = Scene(zoom=1.0)
        r = run_cycle(target=(0.25, 0.0), region_radius=0.02, scene=s, lesson=LESSON,
                      authorized=False, idempotency_key="toque-4")
        self.assertEqual(r["resultado"], "bloqueado"); self.assertEqual(s.zoom, 1.0)
    def test_interrompido_nao_finge_sucesso(self):
        s = Scene(zoom=1.0)
        r = run_cycle(target=(0.25, 0.0), region_radius=0.02, scene=s, lesson=LESSON,
                      authorized=True, idempotency_key="toque-5", interrupt_after_contact=True)
        self.assertEqual(r["resultado"], "interrompido"); self.assertEqual(s.zoom, 1.0)
    def test_retomada_idempotente_nao_repete_efeito(self):
        s = Scene(zoom=1.0)
        run_cycle(target=(0.25,0.0), region_radius=0.02, scene=s, lesson=LESSON,
                  authorized=True, idempotency_key="toque-6")
        r = run_cycle(target=(0.25,0.0), region_radius=0.02, scene=s, lesson=LESSON,
                      authorized=True, idempotency_key="toque-6")
        self.assertEqual(r["resultado"], "ja-aplicado"); self.assertEqual(s.zoom, 2.0)
    def test_registro_exportavel_com_fonte(self):
        s = Scene(zoom=1.0)
        r = run_cycle(target=(0.25,0.0), region_radius=0.02, scene=s, lesson=LESSON,
                      authorized=True, idempotency_key="toque-7")
        self.assertEqual(r["registro"]["fonte_licao"], "fixture-contrato-memoria-viva")
        self.assertEqual(r["registro"]["antes"]["zoom"], 1.0)
        self.assertEqual(r["registro"]["depois"]["zoom"], 2.0)

if __name__ == "__main__":
    unittest.main()
