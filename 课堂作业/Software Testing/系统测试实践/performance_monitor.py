import psutil
import time
import threading
import statistics
import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path
from memory_profiler import memory_usage

# 性能测试
plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

class PerformanceMonitor:
    def __init__(self, reports_dir="reports"):
        self.metrics = {
            'cpu_percent': [],
            'memory_usage': [],
            'disk_io': [],
            'network_io': [],
            'timestamps': []
        }
        self.monitoring = False
        self.reports_dir = Path(reports_dir)
        self.reports_dir.mkdir(parents=True, exist_ok=True)
    
    def start_monitoring(self, interval=1):
        """开始监控系统资源"""
        self.monitoring = True
        self.monitor_thread = threading.Thread(target=self._collect_metrics, args=(interval,))
        self.monitor_thread.start()
    
    def stop_monitoring(self):
        """停止监控"""
        self.monitoring = False
        if hasattr(self, 'monitor_thread'):
            self.monitor_thread.join()
    
    def _collect_metrics(self, interval):
        """收集系统指标"""
        while self.monitoring:
            ts = pd.Timestamp.now()
            cpu_percent = psutil.cpu_percent(interval=interval)
            memory = psutil.virtual_memory()
            disk_io = psutil.disk_io_counters()
            net_io = psutil.net_io_counters()
            
            self.metrics['timestamps'].append(ts)
            self.metrics['cpu_percent'].append(cpu_percent)
            self.metrics['memory_usage'].append(memory.percent)
            self.metrics['disk_io'].append({
                'read_bytes': disk_io.read_bytes if disk_io else 0,
                'write_bytes': disk_io.write_bytes if disk_io else 0
            })
            self.metrics['network_io'].append({
                'bytes_sent': net_io.bytes_sent,
                'bytes_recv': net_io.bytes_recv
            })
            
            time.sleep(interval)
    
    def analyze_performance(self):
        """分析性能数据并生成图表与报告"""
        print("\n=== 性能分析结果 ===")
        
        cpu_data = self.metrics['cpu_percent']
        memory_data = self.metrics['memory_usage']
        
        print(f"CPU使用率 - 平均: {statistics.mean(cpu_data):.2f}%, 最大: {max(cpu_data):.2f}%")
        print(f"内存使用率 - 平均: {statistics.mean(memory_data):.2f}%, 最大: {max(memory_data):.2f}%")
        
        high_cpu_periods = [i for i, cpu in enumerate(cpu_data) if cpu > 80]
        if high_cpu_periods:
            print(f"检测到CPU使用率超过80%的时段: {len(high_cpu_periods)} 次")
        
        high_memory_periods = [i for i, mem in enumerate(memory_data) if mem > 80]
        if high_memory_periods:
            print(f"检测到内存使用率超过80%的时段: {len(high_memory_periods)} 次")

        # === 保存数据到 CSV ===
        df = pd.DataFrame({
            "time": self.metrics['timestamps'],
            "cpu_percent": self.metrics['cpu_percent'],
            "memory_percent": self.metrics['memory_usage'],
            "disk_read_bytes": [x['read_bytes'] for x in self.metrics['disk_io']],
            "disk_write_bytes": [x['write_bytes'] for x in self.metrics['disk_io']],
            "net_bytes_sent": [x['bytes_sent'] for x in self.metrics['network_io']],
            "net_bytes_recv": [x['bytes_recv'] for x in self.metrics['network_io']],
        })
        df.to_csv(self.reports_dir / "perf_timeseries.csv", index=False)

        # === 绘制图表 ===
        fig, ax = plt.subplots(2, 1, figsize=(12, 8), sharex=True)
        ax[0].plot(df["time"], df["cpu_percent"], label="CPU%")
        ax[0].plot(df["time"], df["memory_percent"], label="内存%")
        ax[0].set_title("CPU / 内存使用率（%）随时间")
        ax[0].legend()
        ax[0].grid(alpha=0.3)

        ax[1].plot(df["time"], df["disk_read_bytes"], label="磁盘读Bytes")
        ax[1].plot(df["time"], df["disk_write_bytes"], label="磁盘写Bytes")
        ax[1].plot(df["time"], df["net_bytes_sent"], label="网络发送Bytes")
        ax[1].plot(df["time"], df["net_bytes_recv"], label="网络接收Bytes")
        ax[1].set_title("磁盘 / 网络 IO 累计随时间")
        ax[1].legend()
        ax[1].grid(alpha=0.3)

        plt.tight_layout()
        plt.savefig(self.reports_dir / "perf_dashboard.png")

def performance_test_decorator(func):
    """性能测试装饰器"""
    def wrapper(*args, **kwargs):
        start_time = time.time()
        
        # 内存使用分析
        mem_usage = memory_usage((func, args, kwargs))
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        print(f"\n函数 {func.__name__} 性能分析:")
        print(f"执行时间: {execution_time:.4f} 秒")
        print(f"内存使用: 峰值 {max(mem_usage)} MiB")
        
        return func(*args, **kwargs)
    return wrapper

# 使用示例
@performance_test_decorator
def expensive_operation():
    """模拟耗时操作"""
    time.sleep(2)
    return sum(i*i for i in range(1000000))
