import unittest

def is_valid_score(score):
    return isinstance(score, (int, float)) and 0 <= score <= 100

class TestScoreValidation(unittest.TestCase):
    def test_boundary_values(self):
        self.assertFalse(is_valid_score(-1))   # 下界外
        self.assertTrue(is_valid_score(0))     # 下界
        self.assertTrue(is_valid_score(100))   # 上界
        self.assertFalse(is_valid_score(101))  # 上界外

    def test_equivalence_classes(self):
        self.assertTrue(is_valid_score(50))    # 有效等价类
        self.assertFalse(is_valid_score(-10))  # 无效等价类
        self.assertFalse(is_valid_score(120))  # 无效等价类

    def test_invalid_types(self):
        self.assertFalse(is_valid_score("90"))  # 字符串
        self.assertFalse(is_valid_score(None))  # None

if __name__ == "__main__":
    unittest.main(verbosity=2)
