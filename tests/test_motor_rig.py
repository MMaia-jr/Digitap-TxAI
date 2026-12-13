import hashlib, json, pathlib, py_compile, unittest
ROOT = pathlib.Path(__file__).resolve().parents[1]
MOTOR = ROOT / "experiments/rig-v2/motor"
class TestMotorRig(unittest.TestCase):
    def test_scripts_compilam(self):
        for p in sorted((MOTOR/"src").glob("*.py")): py_compile.compile(p, doraise=True)
    def test_esqueleto_e_manifesto_validos(self):
        json.loads((MOTOR/"data/esqueleto-txai.json").read_text())
        man = json.loads((ROOT/"docs/05-motor-rig-manifesto-direitos.json").read_text())
        for item in man["itens"]:
            p = ROOT/item["path"]
            if p.exists():
                self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(), item["sha256"], item["path"])
    def test_matriz_ascii(self):
        linhas = (MOTOR/"data/avatar-txai-cyborg-ascii.txt").read_text().splitlines()
        self.assertGreaterEqual(len(linhas), 100)
        self.assertLessEqual(max(len(l) for l in linhas), 160)
    def test_sem_segredos(self):
        for p in MOTOR.rglob("*"):
            if p.is_file():
                t = p.read_text(errors="ignore").lower()
                for termo in ("api_key", "password=", "bearer "):
                    self.assertNotIn(termo, t, str(p))
if __name__ == "__main__": unittest.main()
