import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from verify import ROOT, verify


class Distribution(unittest.TestCase):
    def setUp(self):
        self.expected = json.loads((ROOT / 'MANIFEST.json').read_text(encoding='utf-8'))

    def test_checkout(self):
        self.assertEqual(verify(ROOT, self.expected), 21)

    def test_changes_rejected(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            for name in self.expected['sha256']:
                dest = root / name
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes((ROOT / name).read_bytes())
            self.assertEqual(verify(root, self.expected), 21)
            start = root / 'START.md'
            start.write_bytes(start.read_bytes() + b'!')
            with self.assertRaises(ValueError):
                verify(root, self.expected)
            start.unlink()
            with self.assertRaises(ValueError):
                verify(root, self.expected)
