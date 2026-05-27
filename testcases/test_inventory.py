import allure
import pytest
from playwright.sync_api import Page

from pages.inventory_page import InventoryPage


@allure.epic("SauceDemo 电商平台")
@allure.feature("商品列表模块")
class TestInventory:

    @allure.story("商品展示")
    @allure.title("商品列表页标题正确且展示 6 件商品")
    def test_inventory_page_title_and_count(self, logged_in_page: Page):
        inv = InventoryPage(logged_in_page)

        allure.attach(logged_in_page.url, name="当前 URL", attachment_type=allure.attachment_type.TEXT)

        assert inv.get_page_title() == "Products"
        assert inv.get_item_count() == 6

    @allure.story("商品展示")
    @allure.title("商品价格均为正数")
    def test_all_prices_positive(self, logged_in_page: Page):
        inv = InventoryPage(logged_in_page)
        prices = inv.get_all_item_prices()

        allure.attach(str(prices), name="所有商品价格", attachment_type=allure.attachment_type.TEXT)

        assert len(prices) == 6
        assert all(p > 0 for p in prices)

    @allure.story("商品排序")
    @allure.title("按价格从低到高排序后第一件商品价格最低")
    def test_sort_by_price_low_to_high(self, logged_in_page: Page):
        inv = InventoryPage(logged_in_page)
        inv.sort_by("lohi")

        prices = inv.get_all_item_prices()
        allure.attach(str(prices), name="排序后价格列表", attachment_type=allure.attachment_type.TEXT)

        assert prices == sorted(prices), f"价格未按升序排列: {prices}"

    @allure.story("商品排序")
    @allure.title("按名称 Z→A 排序后商品名称倒序正确")
    def test_sort_by_name_z_to_a(self, logged_in_page: Page):
        inv = InventoryPage(logged_in_page)
        inv.sort_by("za")

        names = inv.get_all_item_names()
        allure.attach(str(names), name="排序后商品名列表", attachment_type=allure.attachment_type.TEXT)

        assert names == sorted(names, reverse=True), f"名称未按 Z→A 排列: {names}"

    @allure.story("购物车")
    @allure.title("加入一件商品后购物车数量变为 1")
    def test_add_one_item_to_cart(self, logged_in_page: Page):
        inv = InventoryPage(logged_in_page)

        assert inv.get_cart_count() == 0, "进入商品页时购物车应为空"

        inv.add_to_cart_by_name("Sauce Labs Backpack")

        assert inv.get_cart_count() == 1

    @allure.story("购物车")
    @allure.title("加入两件不同商品后购物车数量变为 2")
    def test_add_two_items_to_cart(self, logged_in_page: Page):
        inv = InventoryPage(logged_in_page)

        inv.add_to_cart_by_name("Sauce Labs Backpack")
        inv.add_to_cart_by_name("Sauce Labs Bike Light")

        assert inv.get_cart_count() == 2
