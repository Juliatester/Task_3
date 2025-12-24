import pytest
import allure
from data import TestData
from pages.profile_page import ProfilePage
from pages.login_page import LoginPage

@allure.feature("Личный кабинет")
class TestProfile:
    pytestmark = [pytest.mark.chrome, pytest.mark.firefox]

    @allure.title("Переход по клику на Личный кабинет")
    def test_go_to_personal_account(self, browser, test_user):
        login_page = LoginPage(browser)
        login_page.open(TestData.LOGIN_URL)
        login_page.login(test_user["email"], test_user["password"])
        login_page.wait_for_url_contains("/", timeout=5)
        assert TestData.LOGIN_URL not in login_page.get_current_url()
        
        profile_page = ProfilePage(browser)
        profile_page.go_to_personal_account()
        profile_page.wait_for_url_contains(TestData.PROFILE_URL, timeout=5)
        assert TestData.PROFILE_URL in profile_page.get_current_url()

    @allure.title("Переход в раздел История заказов")
    def test_go_to_order_history(self, browser, test_user):
        login_page = LoginPage(browser)
        login_page.open(TestData.LOGIN_URL)
        login_page.login(test_user["email"], test_user["password"])
        login_page.wait_for_url_contains("/", timeout=10)
        assert TestData.LOGIN_URL not in login_page.get_current_url()
        
        profile_page = ProfilePage(browser)
        profile_page.go_to_personal_account()
        profile_page.go_to_order_history()
        profile_page.wait_for_url_contains(TestData.ORDER_HISTORY_URL, timeout=5)
        assert TestData.ORDER_HISTORY_URL in profile_page.get_current_url()

    @allure.title("Выход из аккаунта")
    def test_logout(self, browser, test_user):
        login_page = LoginPage(browser)
        login_page.open(TestData.LOGIN_URL)
        login_page.login(test_user["email"], test_user["password"])
        login_page.wait_for_url_contains("/", timeout=5)
        assert TestData.LOGIN_URL not in login_page.get_current_url()
        
        profile_page = ProfilePage(browser)
        profile_page.go_to_personal_account()
        profile_page.wait_for_url_contains(TestData.PROFILE_URL, timeout=5)
        assert TestData.PROFILE_URL in profile_page.get_current_url()
        
        profile_page.logout()
        profile_page.wait_for_url_contains(TestData.LOGIN_URL, timeout=5)
        assert TestData.LOGIN_URL in profile_page.get_current_url()
