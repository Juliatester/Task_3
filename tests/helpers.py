import requests
from faker import Faker
from selenium import webdriver
from data import TestData

fake = Faker('ru_RU')


def get_driver(browser_name, headless):
    """Создает и возвращает экземпляр веб-драйвера для указанного браузера"""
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

