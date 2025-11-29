Checkout 微服务测试项目说明
🧾 项目概述
本项目是《现代软件测试》课程的课后作业，围绕一个简单的 Checkout 微服务展开，涵盖测试计划编写、测试脚本开发与执行、持续集成配置三大部分。

✅ 作业一：测试计划文档
文件：六：/test_plan_checkout.md

内容包括：

测试目标与范围

测试策略与方法

测试环境与数据设计

测试准入与退出标准

风险分析与应对措施

格式：Markdown 文档，结构清晰，可直接阅读或转换为 PDF 提交

✅ 作业二：测试脚本与运行结果
被测服务：六：/checkout_service.py

测试脚本：六：/test_checkout.py

测试报告：六：/report.html

运行方式：

bash
pytest 六：/test_checkout.py --html=report.html --self-contained-html
测试覆盖点：

正常购物车计算

空购物车错误处理

所有测试通过，报告已生成并附截图

✅ 作业三：CI 配置与评分标准
持续集成配置文件：.github/workflows/test.yml

依赖清单：requirements.txt

项目结构保持原样（使用中文目录名 六：），已在 CI 中正确指定路径

CI 功能说明：

每次 push 或 PR 自动运行测试

自动生成 report.html 并上传为构建产物

GitHub 仓库地址（如已推送）： https://github.com/your-username/software-testing-checkout

📁 项目结构
代码
代码/
 ├── 六：/
 │   ├── checkout_service.py
 │   ├── test_checkout.py
 │   ├── report.html
 │   └── test_plan_checkout.md
 ├── requirements.txt
 └── .github/
     └── workflows/
         └── test.yml
📌 附加说明
所有测试脚本符合 pytest 规范，函数命名以 test_ 开头

报告使用 pytest-html 生成，格式美观，可直接查看

CI 配置已测试通过，支持中文路径

如需演示，可提供本地运行截图或 GitHub Actions 构建记录