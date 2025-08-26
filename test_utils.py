import unittest
from utils import normalize_and_count

class MyTestCase(unittest.TestCase):
    def test_trim_and_collapse_spaces(self):
      result, count = normalize_and_count('  Hello   world!  ', 'world!')
      print(result, count)
      self.assertEqual(result, ['hello', 'world!'])
      self.assertEqual(count, 1)
if __name__ == '__main__':
    unittest.main()
