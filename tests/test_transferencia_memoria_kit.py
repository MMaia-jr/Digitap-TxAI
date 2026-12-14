import json, os, re, unittest
ROOT = os.path.join(os.path.dirname(__file__), "..")
class TestTransferencia(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m = json.load(open(os.path.join(ROOT, "docs/transferencia-memoria-kit-manifesto.json")))
    def test_itens_existem_e_hash(self):
        import hashlib
        for i in self.m["items"]:
            p = os.path.join(ROOT, i["path"])
            self.assertTrue(os.path.exists(p), i["path"])
            self.assertEqual(hashlib.sha256(open(p, "rb").read()).hexdigest(), i["sha256"], i["path"])
    def test_sem_caminho_absoluto_local(self):
        for i in self.m["items"]:
            self.assertNotIn("/home/hatch", open(os.path.join(ROOT, i["path"]), errors="ignore").read())
    def test_sem_identificador_drive(self):
        for i in self.m["items"]:
            txt = open(os.path.join(ROOT, i["path"]), errors="ignore").read()
            self.assertIsNone(re.search(r"Drive[^\n]{0,40}\bid [A-Za-z0-9_-]{20,}", txt), i["path"])
            self.assertNotIn("drive.google.com/file/d/", txt, i["path"])
    def test_sem_estrategia_financeira(self):
        for i in self.m["items"]:
            self.assertNotIn("sistema-viral", i["path"])
            self.assertNotIn("collabs", i["path"])
if __name__ == "__main__":
    unittest.main()
