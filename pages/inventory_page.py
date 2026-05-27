from playwright.sync_api import Page

from common.base_page import BasePage


class InventoryPage(BasePage):

    # ── 选择器常量 ──────────────────────────────────────────
    PAGE_TITLE       = "[data-test='title']"
    INVENTORY_LIST   = "[data-test='inventory-list']"
    INVENTORY_ITEMS  = "[data-test='inventory-item']"
    ITEM_NAMES       = "[data-test='inventory-item-name']"
    ITEM_PRICES      = "[data-test='inventory-item-price']"
    SORT_DROPDOWN    = "[data-test='product-sort-container']"
    CART_LINK        = "[data-test='shopping-cart-link']"
    CART_BADGE       = ".shopping_cart_badge"
    MENU_BUTTON      = "[data-test='open-menu']"
    LOGOUT_LINK      = "[data-test='logout-sidebar-link']"

    def __init__(self, page: Page):
        super().__init__(page)

    def get_page_title(self) -> str:
        return self.get_text(self.PAGE_TITLE)

    def get_item_count(self) -> int:
        return self.page.locator(self.INVENTORY_ITEMS).count()

    def get_all_item_names(self) -> list[str]:
        return self.page.locator(self.ITEM_NAMES).all_inner_texts()

    def get_all_item_prices(self) -> list[float]:
        raw = self.page.locator(self.ITEM_PRICES).all_inner_texts()
        # 原始值是 "$29.99" 这种格式，去掉 $ 转 float
        return [float(p.replace("$", "")) for p in raw]

    def add_to_cart_by_name(self, item_name: str) -> None:
        """根据商品名称点击对应的加入购物车按钮。"""
        self.log.info(f"加入购物车: {item_name}")
        # 先定位到包含该商品名的 inventory_item 容器，再在容器内找按钮
        item = self.page.locator(self.INVENTORY_ITEMS).filter(
            has=self.page.locator(self.ITEM_NAMES, has_text=item_name)
        )
        item.locator("button").click()

    def get_cart_count(self) -> int:
        badge = self.page.locator(self.CART_BADGE)
        if not badge.is_visible():
            return 0
        return int(badge.inner_text())

    def sort_by(self, option: str) -> None:
        """
        排序选项：
          'az'    → Name (A to Z)
          'za'    → Name (Z to A)
          'lohi'  → Price (low to high)
          'hilo'  → Price (high to low)
        """
        self.log.info(f"商品排序: {option}")
        self.page.locator(self.SORT_DROPDOWN).select_option(option)

    def logout(self) -> None:
        self.click(self.MENU_BUTTON)
        self.page.locator(self.LOGOUT_LINK).wait_for(state="visible")
        self.click(self.LOGOUT_LINK)
        self.wait_for_url("/")
