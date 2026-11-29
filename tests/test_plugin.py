import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PluginContract(unittest.TestCase):
    def test_pins_one_stdio_server_with_product_tools(self):
        manifest = json.loads((ROOT / "kimi.plugin.json").read_text())
        self.assertEqual(manifest["name"], 'veo-by-ace')
        self.assertEqual(manifest["version"], '0.1.0')
        self.assertEqual(list(manifest["mcpServers"]), ['veo'])
        server = manifest["mcpServers"]['veo']
        self.assertEqual(server, {'transport': 'stdio', 'command': 'uvx', 'args': ['mcp-veo==2026.11.27.0'], 'enabledTools': ['veo_list_models', 'veo_text_to_video', 'veo_image_to_video', 'veo_get_task']})
        self.assertFalse(any(key in manifest for key in ("hooks", "tools", "configFile")))
        self.assertTrue((ROOT / manifest["skills"] / 'veo' / "SKILL.md").is_file())
        self.assertTrue((ROOT / manifest["commands"] / "check.md").is_file())

    def test_documents_application_key_and_host_reload(self):
        for path in ("README.md", "readme/README_zh_Hans.md"):
            instructions = (ROOT / path).read_text()
            self.assertIn("/plugins install ", instructions)
            self.assertIn("/reload", instructions)
            self.assertIn("ACEDATACLOUD_API_TOKEN", instructions)

    def test_custom_source_catalog_matches_plugin(self):
        catalog = json.loads((ROOT / "docs/marketplace-candidate.json").read_text())
        manifest = json.loads((ROOT / "kimi.plugin.json").read_text())
        self.assertEqual(catalog["version"], "2")
        entry, = catalog["plugins"]
        self.assertEqual((entry["id"], entry["version"]), (manifest["name"], manifest["version"]))
        self.assertEqual(entry["source"], 'https://github.com/AceDataCloud/VeoKimiCode/tree/feat/native-veo-plugin-20261130')
        self.assertNotIn("tier", entry)
