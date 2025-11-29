import requests
import ssl
import socket
import json
from pathlib import Path
import matplotlib.pyplot as plt
from collections import Counter

#安全性测试
plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

class SecurityTester:
    def __init__(self, target_url, reports_dir="reports"):
        self.target_url = target_url
        self.vulnerabilities = []
        self.reports_dir = Path(reports_dir)
        self.reports_dir.mkdir(parents=True, exist_ok=True)
    
    def test_sql_injection(self, endpoints):
        """测试SQL注入漏洞"""
        payloads = [
            "' OR '1'='1",
            "' UNION SELECT 1,2,3--",
            "'; DROP TABLE users--",
            "' OR 1=1--"
        ]
        sql_errors = [
            "sql syntax", "mysql_fetch", "ora-", "microsoft odbc",
            "postgresql", "sybase message"
        ]
        for endpoint in endpoints:
            for payload in payloads:
                test_url = f"{self.target_url}{endpoint}?id={payload}"
                try:
                    response = requests.get(test_url, timeout=10)
                    if any(error in response.text.lower() for error in sql_errors):
                        self.vulnerabilities.append({
                            'type': 'SQL注入',
                            'endpoint': endpoint,
                            'payload': payload,
                            'severity': '高危'
                        })
                        print(f"发现SQL注入漏洞: {endpoint}")
                except requests.RequestException as e:
                    print(f"请求失败: {e}")
    
    def test_xss(self, endpoints):
        """测试XSS漏洞"""
        xss_payloads = [
            "<script>alert('XSS')</script>",
            "<img src=x onerror=alert('XSS')>",
            "<svg onload=alert('XSS')>"
        ]
        for endpoint in endpoints:
            for payload in xss_payloads:
                try:
                    response = requests.post(
                        f"{self.target_url}{endpoint}", 
                        data={'input': payload, 'search': payload},
                        timeout=10
                    )
                    if payload in response.text:
                        self.vulnerabilities.append({
                            'type': 'XSS',
                            'endpoint': endpoint,
                            'payload': payload,
                            'severity': '中危'
                        })
                        print(f"发现XSS漏洞: {endpoint}")
                except requests.RequestException as e:
                    print(f"请求失败: {e}")
    
    def test_ssl_tls(self):
        """测试SSL/TLS配置"""
        try:
            hostname = self.target_url.split('//')[1].split('/')[0]
            context = ssl.create_default_context()
            with socket.create_connection((hostname, 443), timeout=10) as sock:
                with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                    cipher = ssock.cipher()
                    print(f"SSL/TLS信息:")
                    print(f"加密套件: {cipher[0]}")
                    print(f"协议版本: {cipher[1]}")
                    print(f"密钥长度: {cipher[2]} bits")
        except Exception as e:
            print(f"SSL/TLS测试失败: {e}")
    
    def check_security_headers(self):
        """检查安全头设置"""
        security_headers = {
            'X-Frame-Options': '防止点击劫持',
            'X-Content-Type-Options': '防止MIME类型混淆',
            'Strict-Transport-Security': '强制HTTPS',
            'Content-Security-Policy': '内容安全策略'
        }
        
        try:
            response = requests.get(self.target_url, timeout=10)
            missing_headers = []
            for header, description in security_headers.items():
                if header not in response.headers:
                    missing_headers.append(header)
                    print(f"缺少安全头: {header} - {description}")
            if missing_headers:
                self.vulnerabilities.append({
                    'type': '安全头缺失',
                    'headers': missing_headers,
                    'severity': '低危'
                })
        except requests.RequestException as e:
            print(f"请求失败: {e}")
    
    def generate_report(self):
        """生成安全测试报告与图表"""
        print("\n=== 安全测试报告 ===")
        for vuln in self.vulnerabilities:
            print(f"漏洞类型: {vuln['type']}")
            print(f"严重程度: {vuln['severity']}")
            if 'endpoint' in vuln:
                print(f"受影响端点: {vuln['endpoint']}")
            print("---")

        # 保存 JSON
        out_json = self.reports_dir / "security_report.json"
        with open(out_json, "w", encoding="utf-8") as f:
            json.dump(self.vulnerabilities, f, ensure_ascii=False, indent=2)

        # 漏洞类型统计图
        types = [v['type'] for v in self.vulnerabilities]
        if types:
            counts = Counter(types)
            plt.figure(figsize=(8, 5))
            plt.bar(counts.keys(), counts.values(), color="tomato")
            plt.title("漏洞类型统计")
            plt.xlabel("类型")
            plt.ylabel("数量")
            plt.grid(alpha=0.3)
            plt.tight_layout()
            plt.savefig(self.reports_dir / "security_summary.png")
