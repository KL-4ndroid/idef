"""Local checks for IDEF Lite documents. No network, project execution or writes."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORDER = 'STATE GUARD SPEC IMPACT PLAN DEBUG TEST REVIEW VERIFY'.split()
IDENTITY = ('project', 'task', 'ref')
CONTEXT = ('head', 'policy', 'workspace', 'environment')


def custom(commit, root=ROOT):
    if not re.fullmatch('[0-9a-f]{40}', commit) or commit == '0' * 40:
        raise ValueError('Supply a complete verified GitHub commit ID')
    return (root / 'CUSTOM.txt').read_text(encoding='utf-8').replace('{COMMIT}', commit)


def routes(root=ROOT):
    """Use the exact activation table, never a second task-to-file mapping."""
    result = {}
    for row in (root / 'START.md').read_text(encoding='utf-8').splitlines():
        if not row.startswith('| '):
            continue
        title, modules, _ = [v.strip() for v in row.strip('|').split('|')]
        if title == '情境':
            continue
        names = set() if modules == '—' else set(modules.split())
        if title in result or names.difference(ORDER):
            raise ValueError(f'Invalid activation row: {title}')
        result[title] = names
    if set().union(*result.values()) != set(ORDER):
        raise ValueError('Incomplete activation table')
    return result


def plan(labels, root=ROOT):
    mapping = routes(root)
    if not labels or set(labels).difference(mapping):
        raise ValueError('Missing or unknown label; inspect scope first')
    selected = set().union(*(mapping[k] for k in labels))
    paths = ['START.md'] + [f'skills/{name}.md' for name in ORDER if name in selected]
    sizes = {p: (root / p).stat().st_size for p in paths}
    return {'files': sizes, 'utf8_bytes': sum(sizes.values())}


def valid_value(x):
    return isinstance(x, str) and x == x.strip() and x.casefold() not in {
        '', 'unknown', 'null', 'none', 'n/a', '未知', '?'
    }


def reconcile(old, live):
    """Compare supplied observations. No result grants permission or verifies a test."""
    result = {'replay': False, 'verified': False, 'grants_access': False}
    for record in (old, live):
        if not isinstance(record, dict) or set(record) != set(IDENTITY + CONTEXT + ('receipts',)):
            raise ValueError('Use the exact observation fields; no authorization fields')
        receipts = record['receipts']
        if not isinstance(receipts, list) or not all(map(valid_value, receipts)):
            raise ValueError('Expected a list of receipt IDs')
        if len(receipts) != len(set(receipts)):
            raise ValueError('Duplicate receipt')
    missing = [k for k in IDENTITY + CONTEXT if not all(valid_value(r[k]) for r in (old, live))]
    changed = [k for k in IDENTITY + CONTEXT if k not in missing and old[k] != live[k]]
    if set(old['receipts']) != set(live['receipts']):
        changed.append('receipts')
    if missing or set(IDENTITY).intersection(changed):
        action = 'CHECK_SOURCE'
    elif changed or live['workspace'] != 'clean':
        action = 'COMPARE_READ_ONLY'
    else:
        action = 'CHECK_EVIDENCE'
    return dict(result, next=action, missing=missing, changed=changed)


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError('Duplicate key')
    return obj


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('custom').add_argument('commit')
    commands.add_parser('plan').add_argument('labels', nargs='+', choices=routes())
    commands.add_parser('resume').add_argument('observations', nargs=2, type=Path)
    args = parser.parse_args()
    if args.command == 'custom':
        print(custom(args.commit), end='')
        return
    if args.command == 'plan':
        output = plan(args.labels)
    else:
        output = reconcile(*(json.loads(f.read_text(encoding='utf-8'), object_pairs_hook=unique)
                             for f in args.observations))
    print(json.dumps(output, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
