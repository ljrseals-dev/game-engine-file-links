import hashlib
import tempfile
import unittest
from pathlib import Path

from tools.asset_pipeline import detect_type, inventory

class AssetPipelineTests(unittest.TestCase):
    def test_inventory_hashes_and_defaults_license_to_unknown(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            payload = b"hello asset"
            (root / "sample.bin").write_bytes(payload)
            result = inventory(root)
            self.assertEqual(len(result["assets"]), 1)
            asset = result["assets"][0]
            self.assertEqual(asset["sha256"], hashlib.sha256(payload).hexdigest())
            self.assertEqual(asset["license_status"], "unknown")
            self.assertEqual(asset["engine_compatibility"]["status"], "not_assessed")
            self.assertFalse(result["policy"]["network_used"])

    def test_detects_png_signature(self):
        media, method = detect_type(Path("asset.dat"), b"\\x89PNG\\r\\n\\x1a\\nrest")
        self.assertEqual(media, "image/png")
        self.assertEqual(method, "signature")

    def test_skips_symlinked_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "target.txt"
            target.write_text("data")
            link = root / "link.txt"
            try:
                link.symlink_to(target)
            except OSError:
                self.skipTest("symlink creation unavailable")
            result = inventory(root)
            self.assertEqual([x["path"] for x in result["assets"]], ["target.txt"])

if __name__ == "__main__":
    unittest.main()
