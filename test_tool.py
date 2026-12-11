# Created and owned by Shoukhin.
import unittest
from tool import analyze
def s(a,b,c,d):return dict(t1=a,t2=b,t3=c,t4=d)
class Tests(unittest.TestCase):
    def test_symmetric(self):
        r=analyze([s(0,15,18,13)])
        self.assertEqual(r["samples"][0]["round_trip"],10)
        self.assertEqual(r["intersection"]["lower"],5)
        self.assertEqual(r["intersection"]["upper"],15)
        self.assertEqual(r["intersection"]["midpoint"],{"numerator":10,"denominator":1})
    def test_asymmetric(self):
        r=analyze([s(0,14,17,14)])
        self.assertEqual((r["intersection"]["lower"],r["intersection"]["upper"]),(3,14))
        self.assertEqual(r["intersection"]["midpoint"],{"numerator":17,"denominator":2})
    def test_intersection(self):
        r=analyze([s(0,15,18,13),s(20,32,34,25)])
        self.assertEqual((r["intersection"]["lower"],r["intersection"]["upper"]),(9,12))
        self.assertEqual(r["minimum_delay_sample_index"],1)
    def test_inconsistent(self):
        r=analyze([s(0,1,2,1),s(10,20,21,11)])
        self.assertFalse(r["constant_offset_consistent"])
        self.assertIsNone(r["intersection"])
    def test_negative_offset(self):
        self.assertEqual(analyze([s(10,0,1,11)])["intersection"]["lower"],-10)
    def test_exact_large(self):
        n=2**62
        r=analyze([s(n,n+2,n+3,n+2)])
        self.assertEqual(r["intersection"]["midpoint"],{"numerator":3,"denominator":2})
    def test_tie(self):
        self.assertEqual(analyze([s(0,1,2,3),s(10,11,12,13)])["minimum_delay_sample_index"],0)
    def test_invalid(self):
        for samples in ([],None,[s(3,1,2,2)],[s(0,3,2,5)],[s(0,1,5,2)],[s(True,1,2,3)],[s(0,1,2,2**63)],[{}]):
            with self.subTest(samples=samples),self.assertRaises(ValueError):analyze(samples)
    def test_known_offset_invariants(self):
        for offset in (-20,0,17):
            samples=[]
            for forward,reverse in ((1,8),(6,2),(3,3),(0,5)):
                a=100;b=a+forward+offset;c=b+4;d=a+forward+4+reverse
                samples.append(s(a,b,c,d))
            r=analyze(samples)
            self.assertTrue(r["constant_offset_consistent"])
            self.assertLessEqual(r["intersection"]["lower"],offset)
            self.assertGreaterEqual(r["intersection"]["upper"],offset)
