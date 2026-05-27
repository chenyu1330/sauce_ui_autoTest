import allure
import pytest
from playwright.sync_api import Page

from pages.login_page import LoginPage
from config.config import Config
from common.data_loader import load_yaml

# 模块级别加载一次，避免每个用例重复读文件
_data = load_yaml("login_data.yaml")


@allure.epic("SauceDemo 电商平台")
@allure.feature("登录模块")
class TestLogin:

    @allure.story("正常登录")
    @allure.title("标准用户登录成功后跳转到商品列表页")
    def test_login_success(self, page: Page):
        account = Config.ACCOUNTS["standard_user"]
        login = LoginPage(page)
        login.open()
        login.login(account["username"], account["password"])

        assert "inventory" in page.url
        assert page.title() == "Swag Labs"

    @allure.story("异常登录")
    @pytest.mark.parametrize(
        "case",
        _data["fail_cases"],
        ids=[c["id"] for c in _data["fail_cases"]],   # 用 id 字段命名用例
    )
    def test_login_fail_cases(self, page: Page, case: dict):
        allure.dynamic.title(case["title"])            # 动态设置 Allure 标题

        login = LoginPage(page)
        login.open()
        login.login_expect_fail(case["username"], case["password"])

        allure.attach(
            f"username={case['username']!r}  password={case['password']!r}",
            name="测试输入",
            attachment_type=allure.attachment_type.TEXT,
        )

        assert login.is_error_visible(), "错误提示应该可见"
        assert case["expected_error"] in login.get_error_message(), (
            f"期望包含: {case['expected_error']!r}\n"
            f"实际内容: {login.get_error_message()!r}"
        )
