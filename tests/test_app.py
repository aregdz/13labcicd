import json
import os
import tempfile
import unittest
from pathlib import Path

from app import main


class CanaryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "flags.json"
        main.FLAGS_FILE = self.path
        os.environ["APP_VERSION"] = "canary"

    def tearDown(self):
        self.temp.cleanup()

    def test_feature_disabled_by_default(self):
        self.assertFalse(main.feature()["enabled"])

    def test_feature_enabled_from_file(self):
        self.path.write_text(json.dumps({"new_feature": True}), encoding="utf-8")
        self.assertTrue(main.feature()["enabled"])

    def test_flag_changes_without_restart(self):
        self.path.write_text('{"new_feature": false}', encoding="utf-8")
        self.assertFalse(main.feature()["enabled"])
        self.path.write_text('{"new_feature": true}', encoding="utf-8")
        self.assertTrue(main.feature()["enabled"])

    def test_health(self):
        self.assertEqual(main.health(), {"status": "ok", "version": "canary"})

    def test_home_version(self):
        self.assertEqual(main.home()["version"], "canary")


if __name__ == "__main__":
    unittest.main()
