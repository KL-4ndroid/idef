"""Read-only Python import graph. No project code is executed."""
import ast
from pathlib import Path

def scan(root, targets):
    root=Path(root).resolve(); files={}; unknown=[]
    for p in sorted(root.rglob('*.py')):
        if p.is_symlink() or not p.resolve().is_relative_to(root) or any(x.startswith('.') or x in ('venv','__pycache__','node_modules') for x in p.relative_to(root).parts): continue
        name=p.relative_to(root).as_posix(); mod=name[:-3].replace('/','.')
        if mod.endswith('.__init__'): mod=mod[:-9]
        files[name]=(mod,p)
    modules={m:n for n,(m,p) in files.items()}; edges={n:set() for n in files}
    for n,(m,p) in files.items():
        try: tree=ast.parse(p.read_text(encoding='utf-8'))
        except (SyntaxError,UnicodeError,OSError): unknown.append([n,'parse/read failure']); continue
        package=m if n.endswith('/__init__.py') else m.rpartition('.')[0]
        for node in ast.walk(tree):
            names=[]
            if isinstance(node,ast.Import): names=[a.name for a in node.names]
            elif isinstance(node,ast.ImportFrom):
                base=node.module or ''
                if node.level:
                    parts=package.split('.') if package else []
                    if node.level>len(parts): unknown.append([n,'unresolved relative import']); continue
                    base='.'.join(parts[:len(parts)-node.level+1]+([base] if base else []))
                names=[base]+[base+'.'+a.name for a in node.names if base and a.name!='*']
            elif isinstance(node,ast.Call) and (getattr(node.func,'id','')=='__import__' or getattr(node.func,'attr','')=='import_module'): unknown.append([n,'dynamic import'])
            for name in names:
                for i in range(1,len(name.split('.'))+1):
                    key='.'.join(name.split('.')[:i]); dest=modules.get(key)
                    if dest and dest!=n: edges[n].add(dest)
    if not targets or any(t not in files for t in targets): raise ValueError('unknown or empty target')
    affected=set(targets)
    while True:
        extra={n for n,ds in edges.items() if ds & affected}-affected
        if not extra: break
        affected.update(extra)
    return {'scope':'Python static imports only','targets':sorted(targets),'affected':sorted(affected),'edges':{n:sorted(ds) for n,ds in edges.items()},'unknown':unknown,'complete':False}


if __name__ == '__main__':
    import argparse
    import json

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    parser.add_argument('target', nargs='+', help='Python file relative to root')
    args = parser.parse_args()
    print(json.dumps(scan(args.root, args.target), indent=2, ensure_ascii=False))
