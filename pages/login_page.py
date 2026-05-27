from playwright.sync_api import Page

from common.base_page import BasePage
from config.config import Config


class LoginPage(BasePage):

    # ── 选择器常量（集中管理，改一处全局生效）──────────────
    USERNAME_INPUT = "[data-test='username']"
    PASSWORD_INPUT = "[data-test='password']"
    LOGIN_BUTTON   = "[data-test='login-button']"
    ERROR_MESSAGE  = "[data-test='error']"

    def __init__(self, page: Page):
        super().__init__(page)

    def open(self) -> "LoginPage":
        self.navigate(Config.BASE_URL)
        return self

    def login(self, username: str, password: str) -> None:
        """填写账号密码并点击登录，成功后等待跳转到商品列表页。"""
        self.log.info(f"登录账号: {username}")
        self.fill(self.USERNAME_INPUT, username)
        self.fill(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)
        self.wait_for_url("/inventory")

    def login_expect_fail(self, username: str, password: str) -> None:
        """填写账号密码并点击登录，预期登录失败（不等跳转）。"""
        self.log.info(f"预期失败的登录: {username}")
        self.fill(self.USERNAME_INPUT, username)
        self.fill(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_MESSAGE)

    def is_error_visible(self) -> bool:
        return self.is_visible(self.ERROR_MESSAGE)
