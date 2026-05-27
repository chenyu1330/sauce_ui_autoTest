from datetime import datetime
from pathlib import Path
from playwright.sync_api import Page, Locator

from config.config import Config
from common.logger import get_logger


class BasePage:
    """所有页面对象的基类，封装 Playwright 常用操作并统一加日志。"""

    def __init__(self, page: Page):
        self.page = page
        self.timeout = Config.ELEMENT_TIMEOUT
        self.log = get_logger(self.__class__.__name__)

    # ── 导航 ──────────────────────────────────────────────
    def navigate(self, url: str):
        self.log.info(f"导航到: {url}")
        self.page.goto(url, timeout=Config.PAGE_TIMEOUT)
        self.page.wait_for_load_state("networkidle", timeout=Config.PAGE_TIMEOUT)

    def get_current_url(self) -> str:
        return self.page.url

    def get_title(self) -> str:
        return self.page.title()

    # ── 元素定位（统一入口，便于后续加重试/日志）──────────
    def locator(self, selector: str) -> Locator:
        return self.page.locator(selector)

    # ── 基础交互 ──────────────────────────────────────────
    def click(self, selector: str):
        self.log.debug(f"点击: {selector}")
        self.page.locator(selector).click(timeout=self.timeout)

    def fill(self, selector: str, value: str):
        self.log.debug(f"填写 [{selector}] = '{value}'")
        self.page.locator(selector).fill(value, timeout=self.timeout)

    def get_text(self, selector: str) -> str:
        text = self.page.locator(selector).inner_text(timeout=self.timeout)
        self.log.debug(f"获取文本 [{selector}] = '{text}'")
        return text

    def is_visible(self, selector: str) -> bool:
        return self.page.locator(selector).is_visible()

    def wait_for_url(self, url_pattern: str):
        self.log.debug(f"等待 URL 包含: {url_pattern}")
        self.page.wait_for_url(f"**{url_pattern}**", timeout=self.timeout)

    # ── 截图 ──────────────────────────────────────────────
    def screenshot(self, name: str = "") -> Path:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{name}_{timestamp}.png" if name else f"{timestamp}.png"
        path = Config.SCREENSHOTS_DIR / filename
        self.page.screenshot(path=str(path), full_page=True)
        self.log.info(f"截图保存: {path}")
        return path
