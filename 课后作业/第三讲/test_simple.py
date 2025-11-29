import pytest
from requests.utils import get_encoding_from_headers

def test_encoding_from_valid_content_type():
    """
    测试正常情况：Content-Type 中包含 charset
    应覆盖分支：解析 charset 成功
    """
    headers = {"content-type": "text/html; charset=UTF-8"}
    assert get_encoding_from_headers(headers) == "UTF-8"


def test_encoding_without_charset():
    """
    测试 Content-Type 存在但没有 charset
    应覆盖分支：Content-Type 存在但不包含 charset，返回默认编码
    """
    headers = {"content-type": "text/html"}
    assert get_encoding_from_headers(headers) == "ISO-8859-1"


def test_no_content_type_header():
    """
    测试 headers 中不包含 Content-Type
    应覆盖分支：Content-Type 缺失，返回 None
    """
    headers = {"Server": "nginx"}
    assert get_encoding_from_headers(headers) is None