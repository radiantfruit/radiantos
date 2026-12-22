import importlib.util
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parent.parent / "os" / "services" / "radiant-fxd.py"
SPEC = importlib.util.spec_from_file_location("radiant_fxd", MODULE_PATH)
MOD = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
import sys
sys.modules["radiant_fxd"] = MOD
SPEC.loader.exec_module(MOD)


class TestRadiantFxd(unittest.TestCase):
    def test_llvmpipe_selects_lite_or_minimal(self) -> None:
        self.assertEqual(MOD.select_profile(MOD.HardwareProbe("llvmpipe", 8.0, 4, False)), "Lite")
        self.assertEqual(MOD.select_profile(MOD.HardwareProbe("llvmpipe", 3.0, 4, False)), "Minimal")

    def test_virgl_selects_balanced(self) -> None:
        self.assertEqual(MOD.select_profile(MOD.HardwareProbe("virgl", 8.0, 4, False)), "Balanced")

    def test_override_wins(self) -> None:
        self.assertEqual(MOD.select_profile(MOD.HardwareProbe("llvmpipe", 2.0, 2, True), override="Cinematic"), "Cinematic")


if __name__ == "__main__":
    unittest.main()
