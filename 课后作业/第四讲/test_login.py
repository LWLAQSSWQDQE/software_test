import pytest
from requests.utils import get_encoding_from_headers

def test_encoding_from_valid_content_type():
    """
    测试正常情况：Content-Type 中包含 charset
    应覆盖分支：解析 charset 成功
    """
    headers = {"content-type": "text/html; charset=UTF-8"}  # 改为小写键名
    assert get_encoding_from_headers(headers) == "UTF-8"


def test_encoding_without_charset():
    """
    测试 Content-Type 存在但没有 charset
    应覆盖分支：Content-Type 存在但不包含 charset，返回 None
    """
    headers = {"content-type": "application/json"}  # 改为小写键名
    assert get_encoding_from_headers(headers) is None


def test_no_content_type_header():
    """
    测试 headers 中不包含 Content-Type
    应覆盖分支：Content-Type 缺失，返回 None
    """
    headers = {"Server": "nginx"}
    assert get_encoding_from_headers(headers) is None


# 借书功能实现（新增）
def borrow_book(user, book):
    """
    实现图书借阅功能
    参数:
        user: 用户名
        book: 书名
    异常:
        ValueError: 用户不存在、书不存在、库存为0
    """
    # 模拟用户数据库
    users = {"alice", "bob", "charlie"}
    # 模拟图书库存
    books = {
        "python编程": {"stock": 3},
        "数据结构": {"stock": 2},
        "算法导论": {"stock": 0}
    }

    # 1. 检查用户是否存在
    if user not in users:
        raise ValueError(f"用户 {user} 不存在")

    # 2. 检查图书是否存在且可借
    if book not in books:
        raise ValueError(f"图书 {book} 不存在")
    if books[book]["stock"] == 0:
        raise ValueError(f"图书 {book} 库存为0，不可借阅")

    # 3. 借书后库存减少
    books[book]["stock"] -= 1


# 单元测试用例（新增或修改）

def test_borrow_book_normal():
    """测试正常借书：用户存在，图书存在且有库存"""
    try:
        borrow_book("alice", "python编程")
        assert True
    except Exception as e:
        assert False, f"正常借书失败: {e}"


def test_borrow_book_user_not_exist():
    """测试用户不存在的情况"""
    with pytest.raises(ValueError) as exc_info:
        borrow_book("david", "python编程")
    assert "用户 david 不存在" in str(exc_info.value)


def test_borrow_book_book_not_exist():
    """测试图书不存在的情况"""
    with pytest.raises(ValueError) as exc_info:
        borrow_book("alice", "机器学习")
    assert "图书 机器学习 不存在" in str(exc_info.value)


def test_borrow_book_stock_zero():
    """测试图书库存为0的情况"""
    with pytest.raises(ValueError) as exc_info:
        borrow_book("alice", "算法导论")
    assert "图书 算法导论 库存为0，不可借阅" in str(exc_info.value)


def test_borrow_book_multiple_times():
    """测试多次借阅同一本书，库存应正确减少"""
    # 第一次借阅
    borrow_book("alice", "python编程")
    # 第二次借阅
    borrow_book("bob", "python编程")
    # 第三次借阅
    borrow_book("charlie", "python编程")
    # 再次尝试借阅，应报错
    with pytest.raises(ValueError) as exc_info:
        borrow_book("alice", "python编程")
    assert "图书 python编程 库存为0，不可借阅" in str(exc_info.value)
