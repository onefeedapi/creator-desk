import unittest
import check


class Cases(unittest.TestCase):
    def test_cost(self):
        self.assertEqual(check.break_even(2400,300,41,11000),(66,'0.60%'))
        with self.assertRaises(ValueError): check.break_even(1,0,0,1)

    def test_ids(self):
        self.assertEqual(check.overlap(['01','02','02'],['02','03','04']),(['03','04'],0.25))
        self.assertEqual(check.overlap([],[]),([],None))

    def test_outlier(self):
        self.assertEqual(check.pitch([('1','a',100),('1','a',100),('2','a',9000),('3','b',120)]),(2,110))
        self.assertEqual(check.pitch([('1','x',2)]),(0,None))

    def test_article(self):
        self.assertEqual(check.revisions({'A':'Spring','B':'List'},{'A':'Spring II','C':'List'}),
                         {'renamed':['A'],'new':['C'],'unseen':['B']})

    def test_captions(self):
        self.assertEqual(list(check.timing([(0,2500),(2300,6100),(None,None)],6000)),
                         [(2,'overlap',200),(2,'past end',100),(3,'review',None)])
