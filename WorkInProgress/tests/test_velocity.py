import unittest
from scripts.velocity import detect

def e(i,t,card='A',op='c'):return dict(id=i,time=t,card=card,op=op)
class TestVelocity(unittest.TestCase):
    def test_positive(self):self.assertEqual(detect([e(1,0),e(2,20),e(3,59)]),[('A',1,3)])
    def test_outside(self):self.assertEqual(detect([e(1,0),e(2,30),e(3,61)]),[])
    def test_cards(self):self.assertEqual(detect([e(1,0),e(2,1),e(3,2,'B')]),[])
    def test_updates(self):self.assertEqual(detect([e(1,0),e(2,1),e(3,2,op='u'),e(4,3,op='d')]),[])
    def test_duplicate(self):self.assertEqual(detect([e(1,0),e(1,1),e(2,2)]),[])
    def test_boundary(self):self.assertEqual(detect([e(1,0),e(2,30),e(3,60)]),[])
if __name__=='__main__':unittest.main()
