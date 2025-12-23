import pytest
import allure
from pages.main_page import MainPage
from data import TestData
from locators.base_locators import BaseLocators
from locators.main_page_locators import MainPageLocators

class TestMainFunctionality:
    pytestmark = [pytest.mark.chrome, pytest.mark.firefox]
    
    @allure.title("Если кликнуть на ингредиент, появится всплывающее окно с деталями")
    def test_ingredient_popup(self, browser):
        main_page = MainPage(browser)
        main_page.open_main_page()
        main_page.click_crator_bun()
        assert main_page.is_ingredient_popup_visible()
    
    @allure.title("Всплывающее окно закрывается кликом по крестику")
    def test_ingredient_popup_cross(self, browser):
        main_page = MainPage(browser)
        main_page.open_main_page()
        main_page.click_crator_bun()
        assert main_page.is_ingredient_popup_visible()
        main_page.close_ingredient_popup()
        assert main_page.is_ingredient_popup_hidden()
    
    @allure.title("При добавлении ингредиента в заказ, увеличивается каунтер")
    def test_ingredient_counter(self, browser):
        main_page = MainPage(browser)
        main_page.open_main_page()
        
        initial_count = main_page.get_crator_bun_counter_text()
        initial_value = int(initial_count) if initial_count.isdigit() else 0
        
        main_page.drag_bun_to_constructor()
        first_count = main_page.get_crator_bun_counter_text()
        first_value = int(first_count) if first_count.isdigit() else 0
        assert first_value > initial_value
        
        main_page.drag_bun_to_constructor()
        main_page.wait_for_element_visible(MainPageLocators.CRATOR_BUN_COUNTER, timeout=5)
        second_count = main_page.get_crator_bun_counter_text()
        second_value = int(second_count) if second_count.isdigit() else 0
        assert second_value >= first_value
    
    @allure.title("Переход по клику на Конструктор")
    def test_go_to_constructor(self, browser):
        main_page = MainPage(browser)
        main_page.open_main_page()
        main_page.click(BaseLocators.CONSTRUCTOR_BUTTON)
        main_page.wait_for_url_contains("/", timeout=5)
        assert TestData.BASE_URL in browser.current_url or browser.current_url.endswith("/")
    
    @allure.title("Переход по клику на Лента заказов")
    def test_go_to_order_feed(self, browser):
        main_page = MainPage(browser)
        main_page.open_main_page()
        main_page.click(BaseLocators.ORDER_FEED_BUTTON)
        main_page.wait_for_url_contains("/feed", timeout=5)
        assert TestData.FEED_URL in browser.current_url
    
    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_logged_user_can_place_order(self, logged_in_driver):
        main_page = MainPage(logged_in_driver)
        order_number = main_page.create_order_and_get_number()
        assert order_number.isdigit()
