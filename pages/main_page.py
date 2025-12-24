import allure
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from locators.base_locators import BaseLocators
from data import TestData

class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
    
    @allure.step("Открыть главную страницу")
    def open_main_page(self):
        self.open(TestData.BASE_URL)
    
    def is_ingredient_popup_visible(self):
        return self.is_element_visible(MainPageLocators.INGREDIENT_POPUP, timeout=5)
    
    @allure.step("Закрыть модальное окно ингредиента")
    def close_ingredient_popup(self):
        self.click(MainPageLocators.INGREDIENT_POPUP_CROSS)
        self.wait_for_element_disappear(MainPageLocators.INGREDIENT_POPUP, timeout=5)
    
    def is_ingredient_popup_hidden(self):
        return not self.is_element_visible(MainPageLocators.INGREDIENT_POPUP, timeout=5)
    
    @allure.step("Перетащить булку в конструктор")
    def drag_bun_to_constructor(self):
        source = self.wait_for_element_visible(MainPageLocators.CRATOR_BUN)
        target = self.wait_for_element_visible(MainPageLocators.CONSTRUCTOR_BASKET)
        self.drag_and_drop(source, target)
        self.wait_for_element_visible(MainPageLocators.CRATOR_BUN_COUNTER, timeout=5)
    
    @allure.step("Оформить заказ")
    def place_order(self):
        self.click(MainPageLocators.PLACE_ORDER_BUTTON)
    
    def wait_for_order_modal(self, timeout=10):
        self.wait_for_element(MainPageLocators.ORDER_MODAL, timeout=timeout)
    
    def wait_for_order_number_field(self, timeout=10):
        order_num = self.wait_for_element(MainPageLocators.ORDER_NUM_FIELD, timeout=timeout)
        self.wait_for_text_not_equal(order_num, "9999", timeout=timeout)
        self.wait_for_text_is_digit(order_num, timeout=timeout)
        return order_num
    
    def get_order_number_from_modal(self):
        order_num = self.wait_for_order_number_field()
        return order_num.text.strip()
    
    @allure.step("Закрыть модальное окно заказа")
    def close_order_modal_by_escape(self):
        self.send_keys_to_body(Keys.ESCAPE)
        self.wait_for_element_disappear(MainPageLocators.ORDER_MODAL, timeout=5)
    
    def normalize_order_number(self, order_number):
        order_number_clean = order_number.replace("#", "") if order_number.startswith("#") else order_number
        if order_number_clean.isdigit():
            return order_number_clean.zfill(7)
        return order_number_clean
    
    @allure.step("Кликнуть на краторную булку")
    def click_crator_bun(self):
        self.click(MainPageLocators.CRATOR_BUN)
        self.wait_for_element_visible(MainPageLocators.INGREDIENT_POPUP, timeout=5)

    def get_crator_bun_counter_text(self):
        counter = self.wait_for_element_visible(MainPageLocators.CRATOR_BUN_COUNTER, timeout=5)
        text = counter.text.strip()
        return text if text and text.isdigit() else "0"
    
    @allure.step("Создать заказ и получить номер")
    def create_order_and_get_number(self):
        self.open_main_page()
        self.drag_bun_to_constructor()
        self.place_order()
        self.wait_for_order_modal()
        order_number = self.get_order_number_from_modal()
        assert order_number and order_number != "9999"
        return order_number
    
    def get_normalized_order_number(self, order_number):
        order_number_clean = order_number.replace("#", "") if order_number.startswith("#") else order_number
        return self.normalize_order_number(order_number_clean)
    
    @allure.step("Перейти в раздел Конструктор")
    def go_to_constructor(self):
        self.click(BaseLocators.CONSTRUCTOR_BUTTON)
        self.wait_for_url_contains("/", timeout=5)
    
    @allure.step("Перейти в раздел Лента заказов")
    def go_to_order_feed(self):
        self.click(BaseLocators.ORDER_FEED_BUTTON)
        self.wait_for_url_contains("/feed", timeout=5)

