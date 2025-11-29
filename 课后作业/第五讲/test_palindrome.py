import pytest
from palindrome import is_palindrome

def test_palindrome_true():
    """测试正常回文字符串"""
    assert is_palindrome("madam") is True
    assert is_palindrome("racecar") is True
    assert is_palindrome("上海自来水来自海上") is True
    assert is_palindrome("A man a plan a canal Panama") is True
    assert is_palindrome("Was it a car or a cat I saw?") is True
    # 合并大小写混合测试
    assert is_palindrome("Noon") is True
    assert is_palindrome("Racecar") is True

def test_palindrome_false():
    """测试非回文字符串"""
    assert is_palindrome("hello") is False
    assert is_palindrome("python") is False
    assert is_palindrome("hello world") is False
    # 合并大小写混合测试
    assert is_palindrome("Hello") is False

def test_edge_cases():
    """测试边界情况"""
    assert is_palindrome("") is True  # 空字符串
    assert is_palindrome("a") is True  # 单字符
    assert is_palindrome(" ") is True  # 空格
    assert is_palindrome("!!@@##$$%%") is True  # 非字母数字字符
    assert is_palindrome("12321") is True  # 数字回文
    assert is_palindrome("12345") is False  # 数字非回文

