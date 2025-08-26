import unittest
from utils import print_hi, add

class MyTestCase(unittest.TestCase):
    def test_something(self):
        self.assertEqual(print_hi('Sin'), 'Hi, Sin!')  # add assertion here

    def test_add(self):
        self.assertEqual(add(2, 3), 5)
if __name__ == '__main__':
    unittest.main()
