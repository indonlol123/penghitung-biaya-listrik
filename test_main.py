import unittest
from main import biaya_listrik
class T(unittest.TestCase):
    def test_listrik(self):
        kwh,biaya=biaya_listrik(100,10,30,1000); self.assertEqual((kwh,biaya),(30.0,30000.0))
if __name__=="__main__": unittest.main()
