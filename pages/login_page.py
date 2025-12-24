import allure
from pages.base_page import BasePage
from locators.login_locators import LoginLocators
from data import TestData

class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
    
    @allure.step("Открыть страницу логина")
    def open_login_page(self):
        self.open(TestData.LOGIN_URL)
    
    @allure.step("Выполнить логин")
    def login(self, email, password):
        self.open(TestData.LOGIN_URL)
        self.wait_for_element_visible(LoginLocators.LOGIN_FORM, timeout=10)
        
        email_field = self.wait_for_element_clickable(LoginLocators.EMAIL_INPUT, timeout=10)
        email_field.clear()
        email_field.send_keys(email)
        
        password_field = self.wait_for_element_clickable(LoginLocators.PASSWORD_INPUT, timeout=10)
        password_field.clear()
        password_field.send_keys(password)
        
        login_button = self.wait_for_element_clickable(LoginLocators.LOGIN_BUTTON, timeout=10)
        login_button.click()
        
        self.wait_for_login_success(timeout=10)
    
    @allure.step("Перейти на восстановление пароля")
    def go_to_forgot_password(self):
        self.click(LoginLocators.FORGOT_PASSWORD_LINK)
    
    def is_login_form_visible(self):
        return self.is_element_visible(LoginLocators.LOGIN_FORM)