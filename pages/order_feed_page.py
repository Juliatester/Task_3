import allure
import re
from pages.base_page import BasePage
from locators.order_feed_locators import OrderFeedLocators
from data import TestData

class OrderFeedPage(BasePage):
    @allure.step("Кликнуть на первый заказ в ленте")
    def click_first_order(self):
        orders = self.wait_for_elements(OrderFeedLocators.ORDER_ITEMS, timeout=15, min_count=1)
        first_order = orders[0]
        self.scroll_into_view(first_order)
        self.wait_for_element_visible_and_positioned(first_order, timeout=5)
        link = first_order.find_element(*OrderFeedLocators.ORDER_LINK)
        self.click_via_script(link)
    
    def is_order_modal_opened(self):
        return self.is_element_present(OrderFeedLocators.ORDER_MODAL, timeout=10)
    
    def get_counter_all_time_text(self):
        element = self.wait_for_element_visible(OrderFeedLocators.COUNTER_TOTAL, timeout=10)
        numbers = re.findall(r'\d+', element.text.strip())
        return numbers[0] if numbers else "0"
    
    def get_counter_today_text(self):
        element = self.wait_for_element_visible(OrderFeedLocators.COUNTER_TODAY, timeout=10)
        numbers = re.findall(r'\d+', element.text.strip())
        return numbers[0] if numbers else "0"
    
    def is_in_progress_section_visible(self):
        return self.is_element_visible(OrderFeedLocators.IN_PROGRESS_SECTION, timeout=10)
    
    @allure.step("Ожидать появления раздела 'В работе'")
    def wait_for_in_progress_section_visible(self, timeout=10):
        self.wait_for_element_visible(OrderFeedLocators.IN_PROGRESS_SECTION, timeout=timeout)
    
    def wait_for_order_in_progress(self, order_number, timeout=10):
        self.wait_for_element_visible(OrderFeedLocators.IN_PROGRESS_SECTION, timeout=timeout)
        self.wait_for_custom_condition(
            lambda: self.check_order_in_progress(order_number),
            timeout=timeout
        )
    
    @allure.step("Проверить, что заказ находится в разделе 'В работе'")
    def is_order_in_progress(self, order_number):
        self.wait_for_element_visible(OrderFeedLocators.IN_PROGRESS_SECTION, timeout=5)
        elements = self.wait_for_elements(OrderFeedLocators.IN_PROGRESS_NUMBERS, timeout=5, min_count=0)
        orders = [elem.text.strip() for elem in elements]
        order_number_clean = order_number.replace("#", "") if order_number.startswith("#") else order_number
        if order_number_clean.isdigit():
            normalized_7 = order_number_clean.zfill(7)
            return (order_number in orders or 
                   order_number_clean in orders or 
                   normalized_7 in orders)
        return order_number in orders or order_number_clean in orders

    @allure.step("Получить номера заказов из ленты")
    def get_order_numbers_from_feed(self, limit=20):
        feed_orders = self.wait_for_elements(OrderFeedLocators.ORDER_ITEMS, timeout=10, min_count=1)
        order_numbers = []
        for order in feed_orders[:limit]:
            order_num = order.find_element(*OrderFeedLocators.ORDER_NUMBER_IN_ITEM).text.strip()
            order_num_clean = order_num.replace("#", "") if order_num.startswith("#") else order_num
            order_numbers.append(order_num_clean)
        return order_numbers
    
    @allure.step("Проверить, что заказ находится в ленте заказов")
    def is_order_in_feed(self, order_number, limit=20):
        normalized_number = order_number.zfill(7) if order_number.isdigit() else order_number
        order_numbers = self.get_order_numbers_from_feed(limit)
        return order_number in order_numbers or normalized_number in order_numbers

    @allure.step("Открыть страницу ленты заказов")
    def open_feed_page(self):
        self.open(TestData.FEED_URL)
        self.wait_page_loaded()
    
    def check_order_in_progress(self, order_number):
        order_number_clean = order_number.replace("#", "") if order_number.startswith("#") else order_number
        order_number_normalized = order_number_clean.zfill(7) if order_number_clean.isdigit() else order_number_clean
        return (self.is_order_in_progress(order_number) or 
                self.is_order_in_progress(order_number_clean) or 
                self.is_order_in_progress(order_number_normalized))
    
    def wait_for_order_in_feed_with_refresh(self, order_number, max_attempts=10):
        for _ in range(max_attempts):
            if self.is_order_in_feed(order_number):
                return True
            self.refresh()
            self.wait_page_loaded()
        return False