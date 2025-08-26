import unittest
from utils import normalize_and_count

class MyTestCase(unittest.TestCase):
    def test_trim_and_collapse_spaces(self):
      result, count = normalize_and_count('  Hello   world!  ', 'world!')
      self.assertEqual(result, ['hello', 'world!'])
      self.assertEqual(count, 1)

    def test_multiple_counts_with_case_insensitivity(self):
      result, count = normalize_and_count('test test TEST', 'test')
      self.assertEqual(result, ['test', 'test', 'test'])
      self.assertEqual(count, 3)

    def test_token_not_found(self):
      result, count = normalize_and_count('Hello world', 'test')
      self.assertEqual(result, ['hello', 'world'])
      self.assertEqual(count, 0)
if __name__ == '__main__':
    unittest.main()
