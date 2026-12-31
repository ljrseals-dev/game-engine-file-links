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
        media, method = detect_type(Path("asset.dat"), b"\x89PNG\r\n\x1a\nrest")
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


class AssetPipelinePilotTests(unittest.TestCase):
    """Bounded 2D/VFX interchange preflight; not a decoder or engine adapter."""

    def test_sprite_sequence_inventory_is_sorted_and_preserves_source_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "staging"
            root.mkdir()
            # Signature fixtures deliberately exercise inventory only. They are not
            # claimed to be fully decoded PNG files or redistributable art assets.
            frames = {
                "smoke_0002.png": b"\\x89PNG\\r\\n\\x1a\\nframe-two",
                "smoke_0001.png": b"\\x89PNG\\r\\n\\x1a\\nframe-one",
                "smoke_0003.png": b"\\x89PNG\\r\\n\\x1a\\nframe-three",
            }
            for name, payload in frames.items():
                (root / name).write_bytes(payload)
            before = {name: hashlib.sha256(payload).hexdigest() for name, payload in frames.items()}

            manifest = inventory(root)
            assets = manifest["assets"]
            self.assertEqual([item["path"] for item in assets], sorted(frames))
            self.assertEqual(
                [item["sha256"] for item in assets],
                [before[name] for name in sorted(frames)],
            )
            self.assertTrue(all(item["media_type"] == "image/png" for item in assets))
            self.assertTrue(all(item["license_status"] == "unknown" for item in assets))
            self.assertTrue(all(item["engine_compatibility"]["status"] == "not_assessed" for item in assets))
            self.assertEqual(
                {path.name: hashlib.sha256(path.read_bytes()).hexdigest() for path in root.iterdir()},
                before,
            )
            self.assertEqual(
                manifest["policy"],
                {
                    "network_used": False,
                    "files_modified": False,
                    "archives_extracted": False,
                    "code_executed": False,
                    "license_default": "unknown",
                },
            )

    def test_gif_signature_is_classified_without_claiming_animation_metadata(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "effect.gif").write_bytes(b"GIF89a" + b"pilot-fixture")
            asset = inventory(root)["assets"][0]
            self.assertEqual(asset["media_type"], "image/gif")
            self.assertEqual(asset["media_type_detection"], "signature")
            self.assertNotIn("frame_count", asset)
            self.assertNotIn("frame_durations_ms", asset)


if __name__ == "__main__":
    unittest.main()
