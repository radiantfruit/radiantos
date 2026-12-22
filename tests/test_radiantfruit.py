import tempfile
import unittest
from pathlib import Path

from radiantfruit.daemon.radiantfruitd import StudioCache


class TestRadiantfruitCache(unittest.TestCase):
    def test_seed_loads_demo_studio(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cache = StudioCache(db_path=Path(tmp) / "studio.db")
            self.assertEqual(len(cache.list_rows("projects")), 2)
            self.assertEqual(len(cache.list_rows("departments")), 9)
            self.assertEqual(len(cache.list_rows("employees")), 12)
            self.assertEqual(len(cache.list_rows("tasks")), 3)
            self.assertEqual(len(cache.list_rows("call_sheets")), 1)


if __name__ == "__main__":
    unittest.main()
