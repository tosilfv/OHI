import hashlib
import json
import unittest
from pathlib import Path
from ohi.config import ASSETS

class AssetTests(unittest.TestCase):
    def test_version_14_assets_are_unchanged(self):
        hashes = json.loads((Path(__file__).parent / 'fixtures' / 'v14_assets.json').read_text(encoding='utf-8'))
        for name, expected in hashes.items():
            with self.subTest(asset=name):
                self.assertEqual(hashlib.sha256((ASSETS / name).read_bytes()).hexdigest(), expected)
