import unittest
from native import ROOT, custom, plan, reconcile, unique


class NativeTests(unittest.TestCase):
    old = dict(project='sample', task='t1', ref='dev', head='a' * 40, policy='5',
               environment='test', workspace='clean', receipts=['r1'])

    def test_ready_to_paste(self):
        revision = "98367ee3fe5fee0f2cc0e0182a68cb6d9dff539a"
        short = (ROOT / 'QUICK.txt').read_text(encoding='utf-8')
        inline = (ROOT / 'INLINE.txt').read_text(encoding='utf-8')
        self.assertEqual(short, custom(revision))
        self.assertTrue(inline.endswith((ROOT / 'START.md').read_text(encoding='utf-8')))
        self.assertIn(revision, inline)
        self.assertLess(len(inline), 1500)

    def test_only_start(self):
        self.assertEqual(list(plan(['小改動'])['files']), ['START.md'])

    def test_combined(self):
        self.assertEqual(list(plan(['除錯','跨檔案','行為改動','除錯'])['files']),
                         ['START.md','skills/IMPACT.md','skills/DEBUG.md','skills/TEST.md'])

    def test_resume_and_risk(self):
        labels = ['權限、資料或正式操作','接續或交接','正式驗收','架構變更']
        self.assertEqual(list(plan(labels)['files']),
                         ['START.md','skills/STATE.md','skills/GUARD.md','skills/REVIEW.md','skills/VERIFY.md'])

    def test_unknown_scope(self):
        for items in [[],['未辨識'],['小改動','未知']]:
            with self.assertRaises(ValueError):
                plan(items)

    def test_pinned_template(self):
        self.assertIn('b'*40,custom('b'*40))
        self.assertNotIn('{COMMIT}',custom('b'*40))
        for bad in ['main','abc0123','0'*40,'z'*40]:
            with self.assertRaises(ValueError):
                custom(bad)

    def test_read_only(self):
        for key in ['head','policy','workspace','environment','receipts']:
            value = [] if key=='receipts' else 'changed'
            result = reconcile(self.old, {**self.old, key:value})
            self.assertEqual(result['next'],'COMPARE_READ_ONLY')
            self.assertEqual(result['changed'],[key])
            self.assertFalse(result['replay'] or result['grants_access'] or result['verified'])

    def test_dirty_even_if_matching(self):
        dirty = dict(self.old,workspace='dirty')
        self.assertEqual(reconcile(dirty,dirty)['next'],'COMPARE_READ_ONLY')

    def test_match_still_requires_verification(self):
        result = reconcile(self.old,self.old)
        self.assertEqual(result['next'],'CHECK_EVIDENCE')
        self.assertFalse(result['replay'] or result['grants_access'] or result['verified'])

    def test_wrong_source(self):
        for key in ['project','task','ref']:
            self.assertEqual(reconcile(self.old,{**self.old,key:'other'})['next'],'CHECK_SOURCE')
        for bad in [None,'未知','unknown','  ',False]:
            self.assertEqual(reconcile(self.old,dict(self.old,head=bad))['next'],'CHECK_SOURCE')

    def test_unsafe_shape(self):
        for extra in [dict(authorized=True),dict(next='deploy'),dict(receipts=['r1','r1']),dict(receipts=None)]:
            with self.assertRaises(ValueError):
                reconcile(dict(self.old,**extra),self.old)
        with self.assertRaises(ValueError):
            unique([('project','a'),('project','b')])
