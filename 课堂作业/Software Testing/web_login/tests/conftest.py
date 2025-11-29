import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import shutil
import time

@pytest.fixture
def driver():
    chrome_path = shutil.which("chrome")  # 找到本机 Chrome 路径
    options = Options()
    options.add_argument("--window-size=1280,800")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--headless=new")

    service = Service(chrome_path)  # 使用本机 Chrome
    driver = webdriver.Chrome(service=service, options=options)
    driver.set_page_load_timeout(20)
    driver.implicitly_wait(10)
    driver.get("http://127.0.0.1:5000/login")
    time.sleep(5)  # 等待页面加载
    yield driver
    driver.quit()
