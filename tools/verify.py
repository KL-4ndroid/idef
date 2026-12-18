"""Verify the distribution against the manifest in an independently pinned checkout."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = "DEBUG GUARD IMPACT PLAN REVIEW SPEC STATE TEST VERIFY".split()


def snapshot(root):
    names = ['QUICK.txt', 'INLINE.txt', 'CUSTOM.txt', 'START.md', 'CHANGELOG.md', 'README.md', 'versions/IDEF-Lite-Native-R011.md']
    names += ['skills/' + name + '.md' for name in SKILLS + ['INDEX']]
    names += ['tools/' + name for name in (
        'README.md', 'native.py', 'test_native.py', 'verify.py', 'test_verify.py', 'impact.py',
        'test_impact.py', 'impact-ts.cjs', 'test-ts.cjs')]
    contents = {}
    for name in sorted(names):
        path = root / name
        if not path.is_file() or path.resolve() != path:
            raise ValueError(f'Missing or linked file: {name}')
        contents[name] = hashlib.sha256(path.read_bytes()).hexdigest()
    return {'version': 'R013', 'sha256': contents}


def verify(root, expected):
    actual = snapshot(root)
    if actual != expected:
        raise ValueError('Manifest differs from checkout')
    start = (root / 'START.md').read_text(encoding='utf-8')
    for name in SKILLS:
        if name not in start:
            raise ValueError(f'Missing route: {name}')
    return len(actual['sha256'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--build', action='store_true')
    manifest = ROOT / 'MANIFEST.json'
    if parser.parse_args().build:
        manifest.write_text(json.dumps(snapshot(ROOT), indent=2) + '\n', encoding='utf-8')
    count = verify(ROOT, json.loads(manifest.read_text(encoding='utf-8')))
    print(f'R013: {count} listed files match. Publisher identity not verified.')
