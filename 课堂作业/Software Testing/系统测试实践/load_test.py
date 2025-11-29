import asyncio
import aiohttp
import time
import statistics
from concurrent.futures import ThreadPoolExecutor
import matplotlib.pyplot as plt
import pandas as pd

#负载测试
class LoadTester:
    def __init__(self, base_url, concurrent_users=100):
        self.base_url = base_url
        self.concurrent_users = concurrent_users
        self.results = []
    
    async def simulate_user(self, user_id):
        """模拟单个用户行为"""
        start_time = time.time()
        try:
            async with aiohttp.ClientSession() as session:
                # 模拟用户访问多个页面
                tasks = [
                    self.make_request(session, f"{self.base_url}/get"),
                    self.make_request(session, f"{self.base_url}/post"),
                    self.make_request(session, f"{self.base_url}/anything")
                ]

                responses = await asyncio.gather(*tasks, return_exceptions=True)
                
                end_time = time.time()
                response_time = (end_time - start_time) * 1000  # 转换为毫秒
                
                return {
                    'user_id': user_id,
                    'response_time': response_time,
                    'success': all(isinstance(r, aiohttp.ClientResponse) for r in responses),
                    'timestamp': start_time
                }
        except Exception as e:
            return {
                'user_id': user_id,
                'response_time': 0,
                'success': False,
                'error': str(e),
                'timestamp': start_time
            }
    
    async def make_request(self, session, url):
        """发送HTTP请求"""
        async with session.get(url, timeout=30) as response:
            await response.text()
            return response
    
    async def run_load_test(self, duration=300):
        """运行负载测试"""
        print(f"开始负载测试: {self.concurrent_users} 并发用户, 持续 {duration} 秒")
        
        start_time = time.time()
        while time.time() - start_time < duration:
            tasks = []
            for i in range(self.concurrent_users):
                tasks.append(self.simulate_user(i))
            
            batch_results = await asyncio.gather(*tasks)
            self.results.extend(batch_results)
            
            # 每秒执行一批请求
            await asyncio.sleep(1)
        
        self.analyze_results()
    
    def analyze_results(self):
        """分析测试结果"""
        df = pd.DataFrame(self.results)
        successful_requests = df[df['success'] == True]
        
        print("\n=== 负载测试结果 ===")
        print(f"总请求数: {len(df)}")
        print(f"成功请求数: {len(successful_requests)}")
        print(f"成功率: {len(successful_requests)/len(df)*100:.2f}%")
        print(f"平均响应时间: {successful_requests['response_time'].mean():.2f} ms")
        print(f"最大响应时间: {successful_requests['response_time'].max():.2f} ms")
        print(f"最小响应时间: {successful_requests['response_time'].min():.2f} ms")
        print(f"响应时间标准差: {successful_requests['response_time'].std():.2f} ms")
        
        # 绘制响应时间分布图
        plt.figure(figsize=(12, 4))
        
        plt.subplot(1, 2, 1)
        plt.hist(successful_requests['response_time'], bins=50, alpha=0.7)
        plt.xlabel('响应时间 (ms)')
        plt.ylabel('频次')
        plt.title('响应时间分布')
        
        plt.subplot(1, 2, 2)
        successful_requests['response_time'].rolling(window=10).mean().plot()
        plt.xlabel('时间窗口')
        plt.ylabel('平均响应时间 (ms)')
        plt.title('响应时间趋势')
        
        plt.tight_layout()
        plt.savefig('load_test_results.png')
        plt.show()

# 使用示例
async def main():
    tester = LoadTester("http://your-api-endpoint", concurrent_users=50)
    await tester.run_load_test(duration=60)

# asyncio.run(main())