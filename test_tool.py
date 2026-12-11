# Created and owned by Shoukhin.
import unittest
from tool import evaluate
def cases(*pairs):
    return [dict(expected=a,predicted=b) for a,b in pairs]
class Tests(unittest.TestCase):
    def test_perfect(self):
        r=evaluate(["a","b"],cases(("a","a"),("b","b")))
        self.assertEqual((r["accuracy"],r["macro_f1"],r["coverage"]),(1,1,1))
    def test_abstention(self):
        r=evaluate(["a","b"],cases(("a","a"),("a",None),("b","a")))
        self.assertAlmostEqual(r["accuracy"],1/3)
        self.assertAlmostEqual(r["coverage"],2/3)
        self.assertEqual(r["selective_accuracy"],.5)
        self.assertEqual(r["confusion_matrix"],[[1,0,1],[1,0,0]])
        self.assertEqual(r["classes"][0]["f1"],.5)
    def test_all_abstain(self):
        r=evaluate(["a"],cases(("a",None)))
        self.assertIsNone(r["selective_accuracy"])
        self.assertEqual(r["macro_f1"],0)
    def test_unsupported_class(self):
        r=evaluate(["a","b"],cases(("a","a")))
        self.assertEqual(r["macro_f1"],.5)
    def test_order(self):
        self.assertEqual(evaluate(["b","a"],cases(("a","b")))["matrix_labels"],["a","b"])
    def test_invalid(self):
        for labels,records in [([],cases(("a","a"))),(["a","a"],cases(("a","a"))),(["a"],[]),(["a"],cases(("b","a"))),(["a"],cases(("a",[]))),(["a"],[{"expected":"a"}])]:
            with self.assertRaises(ValueError): evaluate(labels,records)
