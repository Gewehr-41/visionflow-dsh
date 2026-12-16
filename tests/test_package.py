# -*- coding: utf-8 -*-
"""Static checks for the standalone DSH plugin package."""
import hashlib
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT


class DshPluginPackageTests(unittest.TestCase):
    def setUp(self):
        self.manifest = json.loads((PLUGIN / "package.json").read_text("utf-8"))
        self.patch = (PLUGIN / "cordis.patch.yml").read_text("utf-8")

    def test_public_package_metadata(self):
        self.assertEqual(self.manifest["name"], "@gewehr-41/visionflow-dsh")
        self.assertEqual(self.manifest["version"], "1.0.0")
        self.assertEqual(self.manifest["license"], "MIT")
        self.assertNotEqual(self.manifest.get("private"), True)
        self.assertEqual(self.manifest["publishConfig"]["access"], "public")
        self.assertIn("python", self.manifest["files"])
        self.assertIn("skills", self.manifest["files"])
        self.assertIn("docs", self.manifest["files"])
        self.assertIn("LICENSE", self.manifest["files"])
        self.assertTrue((ROOT / "LICENSE").is_file())

    def test_no_local_absolute_paths_in_patch(self):
        self.assertNotIn("C:/Users/baconing", self.patch)
        self.assertNotIn("@local/visionflow-dsh", self.patch)
        self.assertIn("VISIONFLOW_HOME", self.patch)
        self.assertIn("VISIONFLOW_PYTHON", self.patch)
        self.assertIn("DSH_PROFILE_DIR", self.patch)
        self.assertIn("process.argv", self.patch)

    def test_adapter_is_present(self):
        adapter = (ROOT / "python" / "mcp_server.py").read_bytes()
        self.assertGreater(len(adapter), 10000)
        self.assertIn(b"SERVER_NAME = \"visionflow\"", adapter)

    def test_docs_and_install_links_are_present(self):
        readme = (ROOT / "README.md").read_text("utf-8")
        self.assertIn("@gewehr-41/visionflow-dsh", readme)
        self.assertIn("docs/AI先玩游戏再录制步骤指南.md", readme)
        self.assertIn("docs/DSH_VisionFlow_实现与验证记录.md", readme)
        self.assertTrue((ROOT / "docs" / "AI先玩游戏再录制步骤指南.md").is_file())
        self.assertTrue((ROOT / "docs" / "DSH_VisionFlow_实现与验证记录.md").is_file())
        self.assertTrue((ROOT / "docs" / "RELEASE_NOTES_v1.0.0.md").is_file())


if __name__ == "__main__":
    unittest.main()
