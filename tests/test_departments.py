import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

WS_PATH = Path(__file__).resolve().parent.parent / "os" / "services" / "radiant-workspaced.py"
SPEC = importlib.util.spec_from_file_location("radiant_workspaced", WS_PATH)
MOD = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
sys.modules["radiant_workspaced"] = MOD
SPEC.loader.exec_module(MOD)


class TestDepartments(unittest.TestCase):
    def test_nine_departments_present(self) -> None:
        depts = MOD.list_departments()
        self.assertEqual(len(depts), 9)
        self.assertIn("cinematography", depts)
        self.assertIn("vfx", depts)

    def test_user_override_applies(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            usr = Path(tmp)
            (usr / "vfx.toml").write_text('[department]\naccent = "#FF0000"\n', encoding="utf-8")
            profile = MOD.load_department("vfx", user_dir=usr)
            self.assertEqual(profile["accent"], "#FF0000")


if __name__ == "__main__":
    unittest.main()
