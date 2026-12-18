import tempfile,unittest
from pathlib import Path
from impact import scan
class ImpactTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup); self.root=Path(self.tmp.name)
 def put(self,n,s):
  p=self.root/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s)
 def test_transitive(self):
  self.put('a.py','import b');self.put('b.py','import c');self.put('c.py','');self.put('d.py','')
  self.assertEqual(scan(self.root,['c.py'])['affected'],['a.py','b.py','c.py'])
 def test_relative(self):
  self.put('pkg/__init__.py','');self.put('pkg/a.py','from . import b');self.put('pkg/b.py','')
  self.assertIn('pkg/a.py',scan(self.root,['pkg/b.py'])['affected'])
 def test_cycle(self):
  self.put('a.py','import b');self.put('b.py','import a');self.assertEqual(len(scan(self.root,['a.py'])['affected']),2)
 def test_dynamic(self):
  self.put('a.py','importlib.import_module(name)');self.assertTrue(scan(self.root,['a.py'])['unknown'])
 def test_syntax(self):
  self.put('a.py','if');self.assertTrue(scan(self.root,['a.py'])['unknown'])
 def test_unknown(self):
  with self.assertRaises(ValueError):scan(self.root,['missing.py'])
 def test_no_execution(self):
  self.put('a.py','raise RuntimeError()');self.assertFalse(scan(self.root,['a.py'])['complete'])
 def test_hidden(self):
  self.put('a.py','');self.put('.git/b.py','import a');self.assertEqual(scan(self.root,['a.py'])['affected'],['a.py'])
if __name__=='__main__':unittest.main()
