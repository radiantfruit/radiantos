import tempfile
import unittest
from pathlib import Path

from radiantfruit.apps.camera_sim import calculate_optics
from radiantfruit.apps.render_monitor import parse_render_line
from radiantfruit.apps.shot_planner import ShotPlannerStore


class TestRadiantfruitApps(unittest.TestCase):
    def test_shot_planner_sqlite_and_csv(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / "shots.db"
            csv_file = Path(tmp) / "shots.csv"
            store = ShotPlannerStore(db)
            store.add_shot("proj-solar-drift", "12", "12A", "Wide", "ARRI Alexa 35", 35.0)
            shots = store.list_shots("proj-solar-drift")
            self.assertEqual(len(shots), 1)
            self.assertEqual(shots[0]["lens_mm"], 35.0)
            store.export_csv(csv_file, "proj-solar-drift")
            self.assertIn("ARRI Alexa 35", csv_file.read_text(encoding="utf-8"))

    def test_camera_simulator_optics(self) -> None:
        res = calculate_optics("Full Frame (36x24mm)", focal_mm=50.0, t_stop=2.8, focus_dist_m=3.0)
        self.assertAlmostEqual(res.hfov_deg, 39.6, delta=0.2)
        self.assertLess(res.near_focus_m, 3.0)
        self.assertGreater(res.far_focus_m, 3.0)

    def test_render_monitor_parsers(self) -> None:
        b = parse_render_line("Fra:24 Mem:512.00M | Sample 32/128", total_frames=100)
        self.assertIsNotNone(b)
        assert b is not None
        self.assertEqual(b.tool, "blender")
        self.assertEqual(b.percent, 24.0)

        f = parse_render_line("frame=  150 fps=30.0 q=24.0 size=1024kB", total_frames=300)
        self.assertIsNotNone(f)
        assert f is not None
        self.assertEqual(f.tool, "ffmpeg")
        self.assertEqual(f.percent, 50.0)


if __name__ == "__main__":
    unittest.main()
