# 综合测试执行器 - 协调所有测试
import asyncio
from performance_monitor import PerformanceMonitor, expensive_operation
from security_audit import SecurityTester
# 兼容性测试需浏览器驱动；如有驱动可引入并执行
# from compatibility_check import run_compatibility_tests
from reliability_test import ReliabilityTester

class SystemTestRunner:
    def __init__(self, base_url):
        self.base_url = base_url
    
    async def run_comprehensive_tests(self):
        """运行完整的系统测试套件"""
        print("开始综合系统测试...")
        
        # 1. 性能测试监控
        print("\n1. 执行性能测试监控...")
        monitor = PerformanceMonitor()
        monitor.start_monitoring(interval=1)
        _ = expensive_operation()  # 触发监控采样
        
        # 2. 负载测试
        print("\n2. 执行负载测试...")
        from load_test import LoadTester
        load_tester = LoadTester(self.base_url, concurrent_users=50)
        await load_tester.run_load_test(duration=30)  # 演示30秒
        
        # 3. 安全测试
        print("\n3. 执行安全测试...")
        security_tester = SecurityTester(self.base_url)
        endpoints = ['/get', '/post', '/anything']  # 演示端点，替换为实际
        security_tester.test_sql_injection(endpoints)
        security_tester.test_xss(endpoints)
        security_tester.test_ssl_tls()
        security_tester.check_security_headers()
        security_tester.generate_report()
        
        # 4. 兼容性测试（可在有驱动的环境单独运行）
        print("\n4. 执行兼容性测试...")
        print("兼容性测试需要浏览器驱动，请在本地具备驱动的环境中单独运行 run_compatibility_tests()")
        
        # 5. 可靠性测试
        print("\n5. 执行可靠性测试...")
        rel = ReliabilityTester(self.base_url, test_duration_hours=0.02)  # ~1.2分钟
        rel.long_running_test()
        
        # 停止监控并生成报告
        monitor.stop_monitoring()
        monitor.analyze_performance()
        
        print("\n=== 系统测试完成，所有报告已生成到 reports/ 目录 ===")

# 使用示例
if __name__ == "__main__":
    # 测试目标URL
    TEST_URL = "http://127.0.0.1:5000" # 使用本地的 Flask 服务网站
    runner = SystemTestRunner(TEST_URL)
    asyncio.run(runner.run_comprehensive_tests())
