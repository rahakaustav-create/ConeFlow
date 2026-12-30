import unittest
from controller import train, select, sequence

class ControllerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model,cls.metrics=train()

    def test_order(self):
        for n in (6,8,12,16,18,24):
            for p in select(self.model,n):
                self.assertEqual(p['moves']*p['grip'],n)
                self.assertEqual(p['rows']*p['cols']*p['layers'],n)
                self.assertEqual(sum('separator' in s for s in sequence(p)),p['layers']-1)

    def test_hold(self):
        for q in (0,-1,19,25,1.5):
            with self.assertRaises(ValueError):
                select(self.model,q)

    def test_objectives(self):
        for key in ('seconds','cost'):
            plans=select(self.model,24,key)
            self.assertEqual(plans[0][key],min(p[key] for p in plans))

    def test_model(self):
        self.assertLess(self.metrics['mae'],self.metrics['baseline'])
