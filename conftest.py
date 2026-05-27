import pytest
import allure
from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page

from config.config import Config
from common.logger import get_logger
from pages.login_page import LoginPage

logger = get_logger("conftest")


# ── 钩子：把用例执行结果挂到 request.node 上 ──────────────────
# page fixture 的 teardown 需要知道用例是否失败，但 pytest 默认不暴露这个信息
# 这个钩子把 setup/call/teardown 三个阶段的结果分别挂到 item 上
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    # rep.when = "setup" / "call" / "teardown"
    setattr(item, f"rep_{rep.when}", rep)


# ── browser fixture：整个会话共享一个浏览器进程 ──────────────
@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        logger.info(f"启动浏览器: {Config.BROWSER_TYPE} | headless={Config.HEADLESS}")
        br = p[Config.BROWSER_TYPE].launch(
            headless=Config.HEADLESS,
            slow_mo=Config.SLOW_MO,
        )
        yield br
        logger.info("关闭浏览器")
        br.close()


# ── context fixture：每个用例独立的浏览器上下文（隔离 Cookie）──
@pytest.fixture(scope="function")
def context(browser: Browser):
    ctx = browser.new_context(viewport=Config.VIEWPORT)
    ctx.set_default_timeout(Config.ELEMENT_TIMEOUT)
    yield ctx
    ctx.close()


# ── page fixture：每个用例独立的标签页，失败时自动截图 ──────────
@pytest.fixture(scope="function")
def page(context: BrowserContext, request):
    pg = context.new_page()

    yield pg

    # teardown：用例执行完之后才走到这里
    # rep_call 存在且失败 → 截图并附加到 Allure
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        logger.warning(f"用例失败，正在截图: {request.node.name}")
        screenshot_bytes = pg.screenshot(full_page=True)

        # 附加到 Allure 报告
        allure.attach(
            screenshot_bytes,
            name=f"失败截图",
            attachment_type=allure.attachment_type.PNG,
        )
        # 附加当前 URL
        allure.attach(
            pg.url,
            name="失败时 URL",
            attachment_type=allure.attachment_type.TEXT,
        )

    pg.close()


# ── logged_in_page fixture：已登录状态，跳过登录步骤 ────────────
@pytest.fixture(scope="function")
def logged_in_page(page: Page) -> Page:
    """返回已登录 standard_user 的 page，用于不需要测试登录本身的用例。"""
    account = Config.ACCOUNTS["standard_user"]
    login = LoginPage(page)
    login.open()
    login.login(account["username"], account["password"])
    logger.info("已登录，进入商品列表页")
    return page
