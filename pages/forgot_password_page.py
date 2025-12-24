import allure
from pages.base_page import BasePage
from locators.forgot_password_locators import ForgotPasswordLocators
from data import TestData

class ForgotPasswordPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
    
    @allure.step("Открыть страницу восстановления пароля")
    def open_forgot_password_page(self):
        self.open(TestData.FORGOT_PASSWORD_URL)
    
    @allure.step("Ввести email для восстановления")
    def enter_email(self, email):
        self.send_keys(ForgotPasswordLocators.EMAIL_INPUT, email)
    
    @allure.step("Нажать кнопку Восстановить")
    def click_recover_button(self):
        self.click(ForgotPasswordLocators.RECOVER_BUTTON)
    
    def is_forgot_page_opened(self):
        return self.is_element_visible(ForgotPasswordLocators.FORGOT_TITLE)
    
    @allure.step("Ожидать появления кнопки Восстановить")
    def wait_for_recover_button_visible(self, timeout=10):
        self.wait_for_element_visible(ForgotPasswordLocators.RECOVER_BUTTON, timeout=timeout)
    
    @allure.step("Ожидать появления поля ввода пароля")
    def wait_for_password_input_visible(self, timeout=10):
        self.wait_for_element_visible(ForgotPasswordLocators.PASSWORD_INPUT, timeout=timeout)
    
    @allure.step("Кликнуть по кнопке показать/скрыть пароль")
    def click_show_hide_password_button(self, timeout=10):
        show_hide_button = self.wait_for_element_clickable(ForgotPasswordLocators.SHOW_HIDE_BUTTON, timeout=timeout)
        show_hide_button.click()
    
    @allure.step("Проверить, что поле ввода пароля активно")
    def is_password_input_active(self, timeout=5):
        return self.is_element_visible(ForgotPasswordLocators.ACTIVE_INPUT, timeout=timeout)