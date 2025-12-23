import pytest
import requests
from faker import Faker
from selenium import webdriver
from data import TestData

fake = Faker('ru_RU')

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome",
                     help="Выбор браузера: chrome или firefox")
    parser.addoption("--headless", action="store_true", default=False,
                     help="Запуск в headless режиме")

def get_driver(browser_name, headless):
    if browser_name.lower() == "chrome":
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument("--headless")
        options.add_argument("--window-size=1920,1080")
        return webdriver.Chrome(options=options)
    
    elif browser_name.lower() == "firefox":
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("--headless")
        return webdriver.Firefox(options=options)
    
    raise ValueError(f"Браузер {browser_name} не поддерживается")

def create_test_user():
    """Создает тестового пользователя через API"""
    api_url = f"{TestData.BASE_URL}/api/auth/register"
    
    # Генерируем уникальные данные для пользователя через Faker
    email = fake.email()
    password = fake.password(length=12)
    name = fake.first_name()
    
    payload = {
        "email": email,
        "password": password,
        "name": name
    }
    
    try:
        response = requests.post(api_url, json=payload)
        if response.status_code in [200, 201]:
            user_data = {
                "email": email,
                "password": password,
                "name": name,
                "access_token": response.json().get("accessToken", ""),
                "refresh_token": response.json().get("refreshToken", "")
            }
            return user_data
        else:
            return None
    except Exception as e:
        return None

def delete_test_user(access_token):
    """Удаляет тестового пользователя через API"""
    if not access_token:
        return
    
    api_url = f"{TestData.BASE_URL}/api/auth/user"
    headers = {"Authorization": f"Bearer {access_token}"}
    
    try:
        requests.delete(api_url, headers=headers)
    except Exception:
        pass

@pytest.fixture(scope="function")
def browser(request):
    browser_name = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")
    
    driver = get_driver(browser_name, headless)
    driver.implicitly_wait(5)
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
    from pages.login_page import LoginPage
    
    login_page = LoginPage(browser)
    login_page.open(TestData.LOGIN_URL)
    login_page.login(test_user["email"], test_user["password"])
    
    if "/login" in browser.current_url:
        pytest.fail("Не удалось выполнить логин")
    
    yield browser