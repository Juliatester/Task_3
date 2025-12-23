import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.profile_locators import ProfileLocators
from locators.base_locators import BaseLocators

class ProfilePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
    
    @allure.step("Перейти в личный кабинет")
    def go_to_personal_account(self):
        self.click(BaseLocators.PERSONAL_ACCOUNT_BUTTON)
        return self
    
    @allure.step("Перейти в историю заказов")
    def go_to_order_history(self):
        self.click(ProfileLocators.ORDER_HISTORY_LINK)
    
    @allure.step("Выйти из аккаунта")
    def logout(self):
        self.click(ProfileLocators.LOGOUT_BUTTON, timeout=5)
        self.wait_for_url_contains("/login", timeout=5)
    
    def is_order_history_opened(self):
        return self.is_element_present(ProfileLocators.ORDER_HISTORY_SECTION, timeout=10)
    
    def get_first_order_number_from_history(self):
        history_orders = self.wait_for_elements(ProfileLocators.ORDER_ITEMS, timeout=10, min_count=0)
        if not history_orders:
            return None
        return history_orders[0].find_element(*ProfileLocators.ORDER_NUMBER_IN_ITEM).text.strip()
    