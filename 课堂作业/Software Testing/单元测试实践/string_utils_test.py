import unittest

def to_upper(s): return s.upper()
def trim_spaces(s): return s.strip()
def reverse_string(s): return s[::-1]

class TestStringUtils(unittest.TestCase):
    def test_to_upper(self): self.assertEqual(to_upper("hello"), "HELLO")
    def test_trim_spaces(self): self.assertEqual(trim_spaces("  hello  "), "hello")
    def test_reverse_string(self): self.assertEqual(reverse_string("abc"), "cba")

    def test_unicode(self): self.assertEqual(to_upper("汶隆"), "汶隆")  # 中文不变
    def test_empty(self):
        self.assertEqual(trim_spaces(""), "")
        self.assertEqual(reverse_string(""), "")

if __name__ == "__main__":
    unittest.main(verbosity=2)
