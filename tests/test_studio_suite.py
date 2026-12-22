import tempfile
import unittest
from pathlib import Path

from radiantfruit.apps.studio_suite import APP_REGISTRY, QML_COLUMNS, ProductionSuiteStore


class TestProductionSuite14Apps(unittest.TestCase):
    def test_all_14_apps_registered_and_seeded(self) -> None:
        self.assertEqual(len(APP_REGISTRY), 14)
        with tempfile.TemporaryDirectory() as tmp:
            store = ProductionSuiteStore(db_path=Path(tmp) / "production.db")
            store.seed_demo()
            for slug in APP_REGISTRY:
                items = store.list_items(slug)
                self.assertGreaterEqual(len(items), 1, f"Missing seeded row for {slug}")

    def test_screenplay_fountain_export(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            store = ProductionSuiteStore(db_path=Path(tmp) / "production.db")
            store.seed_demo()
            out = store.export_screenplay_fountain("proj-solar-drift", Path(tmp) / "script.fountain")
            text = out.read_text(encoding="utf-8")
            self.assertIn("EXT. DESERT RIDGE - DAWN", text)

    def test_finance_summary(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            store = ProductionSuiteStore(db_path=Path(tmp) / "production.db")
            store.seed_demo()
            summary = store.finance_summary("proj-solar-drift")
            self.assertEqual(summary["budget"], 50000.0)
            self.assertEqual(summary["expense"], 12500.0)
            self.assertEqual(summary["remaining"], 37500.0)

    def test_qml_crud_uses_live_sqlite_tables_for_all_apps(self) -> None:
        integer_columns = {"shoot_day", "crew_count", "select_rating", "proxy_ready"}
        real_columns = {"pages", "duration_sec", "lens_mm", "amount"}
        with tempfile.TemporaryDirectory() as tmp:
            store = ProductionSuiteStore(db_path=Path(tmp) / "production.db")
            for slug in APP_REGISTRY:
                values = [
                    "1" if column in integer_columns else
                    "1.25" if column in real_columns else
                    f"{column}-{slug}"
                    for column in QML_COLUMNS[slug]
                ]
                item_id = store.add_qml_item(slug, "test-project", values)
                rows = store.list_items(slug, "test-project")
                self.assertTrue(any(row["id"] == item_id for row in rows), slug)
                self.assertTrue(store.delete_item(slug, item_id), slug)
                self.assertFalse(
                    any(row["id"] == item_id for row in store.list_items(slug, "test-project")),
                    slug,
                )


if __name__ == "__main__":
    unittest.main()
