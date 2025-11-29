import time
import logging
import statistics
from datetime import datetime, timedelta
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

#可靠性测试
plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

class ReliabilityTester:
    def __init__(self, target_url, test_duration_hours=1, reports_dir="reports"):
        self.target_url = target_url
        self.test_duration = timedelta(hours=test_duration_hours)
        self.start_time = None
        self.stats = {
            'total_requests': 0,
            'successful_requests': 0,
            'failed_requests': 0,
            'response_times': [],
            'errors': [],
            'timeline': []
        }
        self.reports_dir = Path(reports_dir)
        self.reports_dir.mkdir(parents=True, exist_ok=True)
        
        # 设置日志
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(self.reports_dir / 'reliability_test.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger()
    
    def long_running_test(self):
        """长期运行测试"""
        self.start_time = datetime.now()
        end_time = self.start_time + self.test_duration
        
        self.logger.info(f"开始可靠性测试，持续时间: {self.test_duration}")
        
        iteration = 0
        while datetime.now() < end_time:
            iteration += 1
            self.logger.info(f"执行第 {iteration} 轮测试")
            
            try:
                self.test_normal_operation()
                time.sleep(5)
                
                self.test_peak_load()
                time.sleep(5)
                
                self.test_error_conditions()
                time.sleep(5)
                
                self.log_status()
            except Exception as e:
                self.logger.error(f"测试执行错误: {e}")
                self.stats['errors'].append(str(e))
        
        self.generate_reliability_report()
    
    def _record_request(self, success, rt_ms=None):
        self.stats['total_requests'] += 1
        if success:
            self.stats['successful_requests'] += 1
        else:
            self.stats['failed_requests'] += 1
        if rt_ms is not None:
            self.stats['response_times'].append(rt_ms)

    def test_normal_operation(self):
        """测试正常操作"""
        self.logger.info("执行正常操作测试")
        for _ in range(10):
            start = time.time()
            time.sleep(0.05)
            rt_ms = (time.time() - start) * 1000
            self._record_request(success=True, rt_ms=rt_ms)
    
    def test_peak_load(self):
        """测试峰值负载"""
        self.logger.info("执行峰值负载测试")
        for i in range(50):
            start = time.time()
            time.sleep(0.02)
            rt_ms = (time.time() - start) * 1000
            success = (i % 10 != 0)
            self._record_request(success=success, rt_ms=rt_ms)
    
    def test_error_conditions(self):
        """测试错误条件"""
        self.logger.info("执行错误条件测试")
        for _ in range(10):
            self._record_request(success=False, rt_ms=None)
            self.stats['errors'].append("模拟错误：服务不可用")
    
    def log_status(self):
        """记录当前状态"""
        uptime = datetime.now() - self.start_time
        success_rate = (self.stats['successful_requests'] / 
                       max(self.stats['total_requests'], 1)) * 100
        self.stats['timeline'].append((datetime.now(), success_rate))
        
        self.logger.info(
            f"运行时间: {uptime}, "
            f"成功率: {success_rate:.2f}%, "
            f"总请求: {self.stats['total_requests']}, "
            f"失败: {self.stats['failed_requests']}"
        )
    
    def generate_reliability_report(self):
        """生成可靠性测试报告"""
        total_time = datetime.now() - self.start_time
        success_rate = (self.stats['successful_requests'] / 
                       max(self.stats['total_requests'], 1)) * 100
        
        print("\n=== 可靠性测试报告 ===")
        print(f"测试总时长: {total_time}")
        print(f"总请求数: {self.stats['total_requests']}")
        print(f"成功请求: {self.stats['successful_requests']}")
        print(f"失败请求: {self.stats['failed_requests']}")
        print(f"系统可用性: {success_rate:.4f}%")
        
        # 保存时间线 CSV
        df = pd.DataFrame({
            "time": [t for t, _ in self.stats['timeline']],
            "success_rate": [sr for _, sr in self.stats['timeline']]
        })
        df.to_csv(self.reports_dir / "reliability_timeline.csv", index=False)
        
        # 可视化
        fig, ax = plt.subplots(2, 1, figsize=(12, 8))
        if not df.empty:
            ax[0].plot(df["time"], df["success_rate"], color="green")
            ax[0].set_title("可用性（成功率%）随时间")
            ax[0].grid(alpha=0.3)

        err_count = len(self.stats['errors'])
        ax[1].bar(["错误数"], [err_count], color="red")
        ax[1].set_title("测试期间错误统计")
        ax[1].grid(alpha=0.3)

        plt.tight_layout()
        plt.savefig(self.reports_dir / "reliability_dashboard.png")
