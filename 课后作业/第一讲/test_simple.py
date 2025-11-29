import pytest

def add(a, b):
    """简单的加法函数"""
    return a + b

def test_add():
    """最简单的测试用例"""
    assert add(1, 2) == 3
    assert add(-1, 1) == 0