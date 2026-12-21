import unittest
from headway import measure,seconds,report
class Test(unittest.TestCase):
    def test_midnight(self):
        self.assertEqual(seconds('24:01:00')-seconds('23:59:00'),120)
    def test_invalid(self):
        for v in ('-1:01:00','20:60:00','00:00:60',''):
            with self.assertRaises(ValueError): seconds(v)
    def test_even(self):
        self.assertEqual(measure([0,600,1200])['expected_wait_s'],300)
    def test_uneven(self):
        self.assertEqual(measure([1200,0,300,300])['expected_wait_s'],375)
    def test_single(self):
        self.assertIsNone(measure([1,1]))
    def test_group(self):
        rows=[dict(route='7',stop='x',direction=d,departure='10:00:00') for d in 'EW']
        self.assertEqual(len(report(rows)),2)
    def test_error(self):
        with self.assertRaisesRegex(ValueError,'line 2'): report([{}])
