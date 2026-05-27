# Playwright UI 自动化测试框架

基于 Python + Pytest + Playwright + Allure 搭建的 UI 自动化测试框架，被测系统为 [SauceDemo](https://www.saucedemo.com)。

## 技术栈

| 工具 | 版本 | 用途 |
|------|------|------|
| Python | 3.13 | 主语言 |
| Playwright | 1.50.0 | 浏览器驱动 |
| pytest | 8.3.5 | 测试框架 |
| allure-pytest | 2.13.5 | 测试报告 |
| PyYAML | 6.0.2 | 测试数据 |

## 项目结构

```
ui_AutoTest/
├── config/
│   ├── config.py          # Config 类，统一读取配置
│   └── settings.yaml      # 环境配置（URL、账号、超时、浏览器）
├── common/
│   ├── base_page.py       # BasePage 基类，封装 Playwright 常用操作
│   ├── logger.py          # 日志工具，双输出（终端 + 文件）
│   └── data_loader.py     # YAML 数据读取工具
├── pages/
│   ├── login_page.py      # 登录页对象
│   └── inventory_page.py  # 商品列表页对象
├── testcases/
│   ├── test_login.py      # 登录模块用例（含数据驱动）
│   └── test_inventory.py  # 商品列表模块用例
├── data/
│   └── login_data.yaml    # 登录测试数据
├── logs/                  # 日志文件（按日期）
├── reports/               # Allure 报告数据
├── screenshots/           # 失败截图
├── conftest.py            # fixture：browser / context / page / logged_in_page
├── pytest.ini             # pytest 配置
└── requirements.txt       # 依赖清单
```

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
playwright install chromium
```

### 2. 运行全部用例

```bash
pytest testcases/
```

### 3. 运行指定模块

```bash
pytest testcases/test_login.py
pytest testcases/test_inventory.py
```

### 4. 查看 Allure 报告

```bash
allure serve reports/allure-results
```

### 5. 无头模式运行（CI 环境）

修改 `config/settings.yaml`：

```yaml
browser:
  headless: true
```

## 框架设计

### 分层架构

```
testcases（用例层）
    ↓ 调用
pages（页面层）     ← 只封装操作，不写断言
    ↓ 继承
common/base_page    ← 封装 Playwright API，加日志和超时
    ↓ 读取
config              ← 统一管理 URL、账号、超时等配置
```

### fixture 链

```
browser（session）→ context（function）→ page（function）
                                              ↓
                                    logged_in_page（function）
```

### 失败自动截图

用例失败时，`conftest.py` 的 `page` fixture teardown 自动：
1. 截取全页截图
2. 附加到 Allure 报告
3. 附加失败时的页面 URL

## 测试账号

SauceDemo 内置多种测试账号，密码均为 `secret_sauce`：

| 账号 | 说明 |
|------|------|
| standard_user | 正常用户 |
| locked_out_user | 被锁定用户 |
| problem_user | 图片异常用户 |
| performance_glitch_user | 响应慢用户 |
