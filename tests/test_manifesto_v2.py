import json, pathlib, re, unittest
ROOT = pathlib.Path(__file__).resolve().parents[1]
class TestManifesto(unittest.TestCase):
    def setUp(self):
        self.d = json.loads((ROOT/"docs/patrimonio-manifesto-v2.json").read_text())
    def test_itens_e_direitos(self):
        for i in self.d["itens"]:
            self.assertIn("direitos", i); self.assertIn("estado", i)
            self.assertFalse(i["publicar_repo_publico"])  # nada entra sem licença decidida
    def test_hash_formato(self):
        for i in self.d["itens"]:
            if i.get("sha256"): self.assertRegex(i["sha256"], r"^[0-9a-f]{64}$")
    def test_sem_segredos(self):
        txt = (ROOT/"docs/04-patrimonio-e-engenharia-digitap.md").read_text()
        self.assertIsNone(re.search(r"(ghp_|sk-|AKIA|-----BEGIN)", txt))
    def test_eng_coberta(self):
        txt = (ROOT/"docs/04-patrimonio-e-engenharia-digitap.md").read_text()
        for n in range(1,13): self.assertIn(f"{n:02d}", txt)
if __name__ == "__main__": unittest.main()
