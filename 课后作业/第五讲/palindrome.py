def is_palindrome(s):
    """
    判断字符串是否为回文（忽略大小写和非字母数字字符）
    
    Args:
        s (str): 待检测的字符串
        
    Returns:
        bool: 如果是回文返回 True，否则返回 False
    """
    # 只保留字母和数字，并转为小写
    cleaned = ''.join(char.lower() for char in s if char.isalnum())
    return cleaned == cleaned[::-1]