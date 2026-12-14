#!/usr/bin/env python3
"""Testes do adaptador de atuacao (stdlib, sem midia)."""
import os
import sys
import unittest

sys.path.insert(
    0,
    os.path.join(os.path.dirname(__file__), "..", "experiments", "atuacao-microcena"),
)
import atuacao  # noqa: E402


class TestComparabilidade(unittest.TestCase):
    def test_mesma_camera_nas_tres_variantes(self):
        for t in [0, 2.5, 5.0, 7.0, 10.0, 12.0]:
            cams = [atuacao.pose_at(v, t)["camera"] for v in atuacao.VARIANTS]
            self.assertEqual(cams[0], cams[1])
            self.assertEqual(cams[1], cams[2])

    def test_unica_variavel_e_presenca(self):
        m = atuacao.manifest()
        self.assertEqual(m["only_variable"], "presenca-e-atuacao-do-txai")
        self.assertEqual(
            [v["presence"] for v in m["variants"].values()],
            ["none", "evidence", "acting"],
        )

    def test_duracao_e_amostras(self):
        for v in atuacao.VARIANTS:
            poses = atuacao.sample_poses(v)
            self.assertEqual(poses[0]["t"], 0.0)
            self.assertEqual(poses[-1]["t"], atuacao.DURATION_S)


class TestAtuacao(unittest.TestCase):
    def test_c_caminha_para_e_apoia_os_dois_pes(self):
        walk = atuacao.pose_at("c-txai-atuando", 1.5)
        self.assertTrue(walk["walking"])
        self.assertNotEqual(
            walk["foot_contact"]["left"], walk["foot_contact"]["right"]
        )
        stopped = atuacao.pose_at("c-txai-atuando", 4.0)
        self.assertFalse(stopped["walking"])
        self.assertTrue(all(stopped["foot_contact"].values()))

    def test_so_c_toca_e_desenha(self):
        for v in ("a-arte-sozinha", "b-txai-em-evidencia"):
            for t in (5.0, 7.0):
                p = atuacao.pose_at(v, t)
                self.assertFalse(p["touch"])
                self.assertEqual(p["draw_progress"], 0.0)
        self.assertTrue(atuacao.pose_at("c-txai-atuando", 5.0)["touch"])
        self.assertGreater(
            atuacao.pose_at("c-txai-atuando", 7.5)["draw_progress"], 0.5
        )

    def test_olhar_segue_intencao_e_volta_a_escuta(self):
        self.assertEqual(
            atuacao.pose_at("c-txai-atuando", 4.0)["gaze_target"], "matriz"
        )
        self.assertEqual(
            atuacao.pose_at("c-txai-atuando", 9.5)["intention"],
            "voltar-a-escuta",
        )
        self.assertEqual(
            atuacao.pose_at("c-txai-atuando", 11.0)["gaze_target"], "camera"
        )

    def test_semente_sempre_carregada_e_identidade(self):
        for v in atuacao.VARIANTS:
            for p in atuacao.sample_poses(v):
                self.assertTrue(p["seed_held"])

    def test_entradas_invalidas(self):
        with self.assertRaises(ValueError):
            atuacao.pose_at("d-inexistente", 1.0)
        with self.assertRaises(ValueError):
            atuacao.pose_at("c-txai-atuando", 99.0)


if __name__ == "__main__":
    unittest.main()
