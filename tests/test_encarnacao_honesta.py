import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"experiments"/"encarnacao-honesta"))
from encarnacao_honesta import project, VOCABULARIO

class EncarnacaoHonesta(unittest.TestCase):
    def test_limite_veto_desconhecido_distintos(self):
        a=project({"processo":"observacao","resultado":"inalcancavel","motivo":"longe-demais","evidencia":"simulado","residuo_h":0.577})
        b=project({"processo":"espera","resultado":"bloqueado","motivo":"sem-autorizacao","evidencia":"observado"})
        c=project({"processo":"recuperacao","resultado":"desconhecido","motivo":"fonte-indisponivel","evidencia":"nao-verificado"})
        self.assertEqual(len({a["sinal"],b["sinal"],c["sinal"]}),3)
        self.assertEqual(len({a["glifo"],b["glifo"],c["glifo"]}),3)
        self.assertFalse(a["celebrar"] or b["celebrar"])
    def test_sucesso_sem_efeito_nao_celebra(self):
        p=project({"processo":"observacao","resultado":"realizado","evidencia":"simulado","eventos":[]})
        self.assertEqual(p["sinal"],"inconsistente"); self.assertFalse(p["celebrar"])
    def test_efeito_apos_veto_inconsistente(self):
        p=project({"resultado":"bloqueado","evidencia":"observado","eventos":[{"tipo":"efeito"}]})
        self.assertEqual(p["sinal"],"inconsistente"); self.assertFalse(p["celebrar"])
    def test_realizado_simulado_tem_selo(self):
        p=project({"resultado":"realizado","evidencia":"simulado",
                   "eventos":[{"tipo":"contato"},{"tipo":"soltura"},{"tipo":"efeito"}]})
        self.assertEqual(p["sinal"],"realizado"); self.assertIn("[simulado]",p["legenda"])
    def test_sem_registro_nao_inventa(self):
        p=project(None)
        self.assertEqual(p["sinal"],"nao-verificado"); self.assertFalse(p["celebrar"])
        self.assertNotIn("consult",p["legenda"].lower())
    def test_canais_redundantes(self):
        for nome,v in VOCABULARIO.items():
            for canal in ("postura","olhar","ritmo","glifo","legenda"):
                self.assertTrue(v[canal],(nome,canal))
    def test_emocao_nao_sobrescreve_processo(self):
        p=project({"processo":"avaliacao","resultado":"pendente","evidencia":"simulado","emocao":"alegria"})
        self.assertEqual(p["sinal"],"avaliando")

if __name__=="__main__": unittest.main()
