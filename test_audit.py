import unittest
from src.audit import evaluate,audit,read_rows
class TestAudit(unittest.TestCase):
    def test_confusion(self):
        rows=[{'score':.8,'actual':1},{'score':.8,'actual':0},{'score':.1,'actual':1},{'score':.1,'actual':0}]
        m=evaluate(rows)
        self.assertEqual([m[k] for k in ('tp','fp','tn','fn')],[1,1,1,1])
        self.assertEqual(m['tpr'],.5)
    def test_undefined(self): self.assertIsNone(evaluate([])['selection_rate'])
    def test_groups(self):
        a=audit(read_rows())
        self.assertEqual(sum(r['n'] for r in a['groups'].values()),a['overall']['n'])
