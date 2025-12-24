import pytest
from data import TestData
from pages.login_page import LoginPage
from tests.helpers import get_driver, create_test_user, delete_test_user


def pytest_addoption(parser):
    """Хук pytest для добавления опций командной строки"""
    parser.addoption("--browser", action="store", default="chrome",
                     help="Выбор браузера: chrome или firefox")
    parser.addoption("--headless", action="store_true", default=False,
                     help="Запуск в headless режиме")

@pytest.fixture(scope="function")
def browser(request):
    browser_name = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")
    
    driver = get_driver(browser_name, headless)
    yield driver
    driver.quit()

@pytest.fixture(scope="function")
def test_user():
    """Создает тестового пользователя через API перед тестом и удаляет после"""
    user_data = create_test_user()
    if not user_data:
        # Fallback на существующего пользователя, если API недоступен
        user_data = {
            "email": TestData.VALID_EMAIL,
            "password": TestData.VALID_PASSWORD,
            "name": TestData.VALID_NAME,
            "access_token": None,
            "refresh_token": None
        }
    
    yield user_data
    
    # Удаляем пользователя после теста только если он был создан через API
    if user_data.get("access_token"):
        delete_test_user(user_data["access_token"])

@pytest.fixture(scope="function")
def logged_in_driver(browser, test_user):
    """Создает залогиненного пользователя через API и выполняет логин"""
    login_page = LoginPage(browser)
    login_page.open(TestData.LOGIN_URL)
    login_page.login(test_user["email"], test_user["password"])
    
    if "/login" in login_page.get_current_url():
        pytest.fail("Не удалось выполнить логин")
    
    return browser