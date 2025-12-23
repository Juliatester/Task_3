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