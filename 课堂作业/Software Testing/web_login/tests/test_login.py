from selenium.webdriver.common.by import By
import time

def test_login_success(driver):
    driver.find_element(By.ID, "username").send_keys("admin")
    driver.find_element(By.ID, "password").send_keys("123456")
    driver.find_element(By.ID, "login-btn").click()
    time.sleep(2)
    assert "欢迎，admin！" in driver.page_source

def test_login_wrong_password(driver):
    driver.find_element(By.ID, "username").send_keys("admin")
    driver.find_element(By.ID, "password").send_keys("wrong")
    driver.find_element(By.ID, "login-btn").click()
    time.sleep(2)
    assert "用户名或密码错误" in driver.page_source

def test_login_empty_input(driver):
    driver.find_element(By.ID, "login-btn").click()
    time.sleep(2)
    assert "用户名和密码均为必填项" in driver.page_source

def test_remember_me_cookie(driver):
    # 输入正确的用户名和密码
    driver.find_element(By.ID, "username").send_keys("test")
    driver.find_element(By.ID, "password").send_keys("test123")
    # 勾选"记住我"
    driver.find_element(By.ID, "remember").click()
    driver.find_element(By.ID, "login-btn").click()
    time.sleep(3)
    
    # 验证登录成功
    assert "欢迎，test！" in driver.page_source, f"登录失败，页面内容: {driver.page_source[:200]}"
    
    # 检查 cookie 是否被设置
    cookies = driver.get_cookies()
    remember_cookie = next((c for c in cookies if c['name'] == 'remember_user'), None)
    assert remember_cookie is not None, f"记住我 cookie 应该被设置，当前 cookies: {cookies}"
    assert remember_cookie['value'] == 'test', f"cookie 值应该是 'test'，实际是 {remember_cookie['value']}"

    # 登录成功后，先退出登录
    driver.find_element(By.LINK_TEXT, "退出登录").click()
    time.sleep(2)

    # 再次访问登录页，检查 cookie 是否被保留
    driver.get("http://127.0.0.1:5000/login")
    time.sleep(2)
    
    # 再次验证 cookie 是否还存在
    cookies_after = driver.get_cookies()
    remember_cookie_after = next((c for c in cookies_after if c['name'] == 'remember_user'), None)
    assert remember_cookie_after is not None, f"记住我 cookie 应该在 logout 后仍然存在"
