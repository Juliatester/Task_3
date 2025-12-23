import pytest
import allure
from locators.forgot_password_locators import ForgotPasswordLocators
from data import TestData
from pages.forgot_password_page import ForgotPasswordPage
from pages.login_page import LoginPage

@allure.feature("Восстановление пароля")
class TestForgotPassword:
    pytestmark = [pytest.mark.chrome, pytest.mark.firefox]

    @allure.title("Переход на страницу восстановления пароля")
    def test_go_to_forgot_password_page(self, browser):
        login_page = LoginPage(browser)
        forgot_page = ForgotPasswordPage(browser)
        login_page.open_login_page()
        login_page.is_login_form_visible()
        login_page.go_to_forgot_password()
        assert forgot_page.is_forgot_page_opened()
        assert "/forgot-password" in browser.current_url

    @allure.title("Восстановление пароля с email")
    def test_recover_password(self, browser):
        forgot_page = ForgotPasswordPage(browser)
        forgot_page.open_forgot_password_page()
        forgot_page.enter_email(TestData.VALID_EMAIL)
        forgot_page.wait_for_element_visible(ForgotPasswordLocators.RECOVER_BUTTON, timeout=10)
        forgot_page.click_recover_button()
        assert TestData.FORGOT_PASSWORD_URL in browser.current_url or TestData.RESET_PASSWORD_URL in browser.current_url

    @allure.title("Клик по кнопке показать/скрыть пароль делает поле активным")
    def test_password_show_hide_button(self, browser):
        forgot_page = ForgotPasswordPage(browser)
        forgot_page.open_forgot_password_page()
        forgot_page.enter_email(TestData.VALID_EMAIL)
        forgot_page.wait_for_element_visible(ForgotPasswordLocators.RECOVER_BUTTON, timeout=10)
        forgot_page.click_recover_button()
        forgot_page.wait_for_url_contains("/reset-password", timeout=10)
        forgot_page.wait_for_element_visible(ForgotPasswordLocators.PASSWORD_INPUT, timeout=10)
        show_hide_button = forgot_page.wait_for_element_clickable(ForgotPasswordLocators.SHOW_HIDE_BUTTON, timeout=10)
        show_hide_button.click()
        assert forgot_page.is_element_visible(ForgotPasswordLocators.ACTIVE_INPUT, timeout=5)
