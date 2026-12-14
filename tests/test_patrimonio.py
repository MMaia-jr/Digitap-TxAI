import json, re, pathlib, unittest
R=pathlib.Path(__file__).resolve().parents[1]
class T(unittest.TestCase):
    def test_manifesto_schema(self):
        d=json.loads((R/"docs/patrimonio-manifesto.json").read_text())
        self.assertEqual(d["schema"],"txai-patrimonio-manifesto/1")
        estados={"produzido","admitido","reproduzido","integrado","aceito","pendente"}
        for i in d["itens"]:
            self.assertRegex(i["sha256"],r"^[0-9a-f]{64}$")
            self.assertIn(i["estado"],estados)
            self.assertIn(i["destino"],{"git-publico","drive","restrito","pendente"})
            self.assertTrue(i["direitos"] and i["origem"] and i["executor"])
    def test_sem_segredos_e_identidade(self):
        txt=" ".join(p.read_text(errors="ignore") for p in R.rglob("*.md"))
        self.assertIsNone(re.search(r"(ghp_|github_pat_|sk-[A-Za-z0-9]{20,}|BEGIN .*PRIVATE KEY)",txt))
        for termo in ["Chai","Rio Muriaé","não é indígena","voz A"]:
            self.assertIn(termo.lower(),txt.lower())
    def test_status_distincao(self):
        s=(R/"sitrep/STATUS_REPORT.md").read_text()
        for termo in ["produzido","admitido","reproduzido","integrado","aceito"]:
            self.assertIn(termo,s)
if __name__=="__main__": unittest.main()
