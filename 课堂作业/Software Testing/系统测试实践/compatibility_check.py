from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

#兼容性测试
plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

class CompatibilityTester:
    def __init__(self, reports_dir="reports"):
        self.browsers = {}
        self.results = {}
        self.matrix = []
        self.reports_dir = Path(reports_dir)
        self.reports_dir.mkdir(parents=True, exist_ok=True)
    
    def setup_browsers(self):
        """设置不同浏览器驱动"""
        try:
            # Chrome
            chrome_options = webdriver.ChromeOptions()
            chrome_options.add_argument('--headless')
            chrome_options.add_argument('--no-sandbox')
            chrome_options.add_argument('--disable-gpu')
            self.browsers['Chrome'] = webdriver.Chrome(options=chrome_options)
            
            # Firefox
            firefox_options = webdriver.FirefoxOptions()
            firefox_options.add_argument('--headless')
            self.browsers['Firefox'] = webdriver.Firefox(options=firefox_options)
            
        except Exception as e:
            print(f"浏览器设置失败: {e}")
    
    def test_responsive_design(self, url, breakpoints):
        """测试响应式设计"""
        for browser_name, driver in self.browsers.items():
            print(f"\n测试 {browser_name} 响应式设计:")
            for width, height in breakpoints:
                driver.set_window_size(width, height)
                driver.get(url)
                time.sleep(1.5)
                try:
                    navbar_displayed = driver.find_element(By.TAG_NAME, 'nav').is_displayed()
                    content_displayed = driver.find_element(By.TAG_NAME, 'main').is_displayed()
                    self.matrix.append({
                        "browser": browser_name,
                        "resolution": f"{width}x{height}",
                        "navbar_visible": int(navbar_displayed),
                        "main_visible": int(content_displayed)
                    })
                    print(f"分辨率 {width}x{height}: 导航栏-{navbar_displayed}, 内容-{content_displayed}")
                except Exception as e:
                    self.matrix.append({
                        "browser": browser_name,
                        "resolution": f"{width}x{height}",
                        "navbar_visible": 0,
                        "main_visible": 0
                    })
                    print(f"分辨率 {width}x{height}: 元素检查失败 - {e}")
    
    def test_functionality_across_browsers(self, url, test_cases):
        """跨浏览器功能测试"""
        for browser_name, driver in self.browsers.items():
            print(f"\n在 {browser_name} 中测试功能:")
            for test_name, test_func in test_cases.items():
                try:
                    success = test_func(driver, url)
                    self.record_result(browser_name, test_name, success)
                    print(f"  {test_name}: {'通过' if success else '失败'}")
                except Exception as e:
                    print(f"  {test_name}: 错误 - {e}")
                    self.record_result(browser_name, test_name, False)
    
    def test_form_submission(self, driver, url):
        """测试表单提交功能"""
        driver.get(url)
        try:
            inputs = driver.find_elements(By.TAG_NAME, 'input')
            for input_field in inputs[:2]:
                if input_field.is_displayed() and input_field.is_enabled():
                    input_field.send_keys("测试数据")
            submit_btn = driver.find_element(By.XPATH, "//button[@type='submit']")
            submit_btn.click()
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "body")))
            return True
        except Exception:
            return False
    
    def test_navigation(self, driver, url):
        """测试页面导航"""
        driver.get(url)
        try:
            links = driver.find_elements(By.TAG_NAME, "a")
            if links:
                links[0].click()
                WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "body")))
                return True
        except Exception:
            return False
        return False
    
    def record_result(self, browser, test_case, result):
        """记录测试结果"""
        if browser not in self.results:
            self.results[browser] = {}
        self.results[browser][test_case] = result
    
    def generate_compatibility_report(self):
        """生成兼容性测试报告与热力图"""
        print("\n=== 兼容性测试报告 ===")
        for browser, tests in self.results.items():
            passed = sum(1 for result in tests.values() if result)
            total = len(tests)
            print(f"{browser}: {passed}/{total} 测试通过 ({passed/max(total,1)*100:.1f}%)")
        
        df = pd.DataFrame(self.matrix)
        df.to_csv(self.reports_dir / "compat_matrix.csv", index=False)
        if not df.empty:
            pivot_nav = df.pivot(index="resolution", columns="browser", values="navbar_visible").fillna(0)
            pivot_main = df.pivot(index="resolution", columns="browser", values="main_visible").fillna(0)

            fig, ax = plt.subplots(1, 2, figsize=(12, 5))
            im1 = ax[0].imshow(pivot_nav.values, cmap="Greens", aspect="auto")
            ax[0].set_title("导航栏可见性热力图")
            ax[0].set_xticks(range(len(pivot_nav.columns)))
            ax[0].set_xticklabels(pivot_nav.columns, rotation=45)
            ax[0].set_yticks(range(len(pivot_nav.index)))
            ax[0].set_yticklabels(pivot_nav.index)
            fig.colorbar(im1, ax=ax[0], fraction=0.046, pad=0.04)

            im2 = ax[1].imshow(pivot_main.values, cmap="Blues", aspect="auto")
            ax[1].set_title("主要内容可见性热力图")
            ax[1].set_xticks(range(len(pivot_main.columns)))
            ax[1].set_xticklabels(pivot_main.columns, rotation=45)
            ax[1].set_yticks(range(len(pivot_main.index)))
            ax[1].set_yticklabels(pivot_main.index)
            fig.colorbar(im2, ax=ax[1], fraction=0.046, pad=0.04)

            plt.tight_layout()
            plt.savefig(self.reports_dir / "compat_heatmap.png")
    
    def close_browsers(self):
        """关闭所有浏览器"""
        for driver in self.browsers.values():
            try:
                driver.quit()
            except:
                pass

# 使用示例
def run_compatibility_tests():
    tester = CompatibilityTester()
    try:
        tester.setup_browsers()
        breakpoints = [(1920, 1080), (1366, 768), (768, 1024), (375, 667)]
        # 修改这里，把 example.com 改为本地 Flask 服务页面
        tester.test_responsive_design("http://127.0.0.1:5000/", breakpoints)
        test_cases = {
            "表单提交": tester.test_form_submission,
            "页面导航": tester.test_navigation
        }
        tester.test_functionality_across_browsers("http://127.0.0.1:5000/", test_cases)
        tester.generate_compatibility_report()
    finally:
        tester.close_browsers()

        
if __name__ == "__main__":
    run_compatibility_tests()

