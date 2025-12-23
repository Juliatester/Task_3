from selenium.webdriver.common.by import By

class LoginLocators:
    # Форма логина
    LOGIN_FORM = (By.CLASS_NAME, "Auth_form__3qKeq")
    EMAIL_INPUT = (By.XPATH, "//input[@type='text' and @name='name']")
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти')]")
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[contains(text(), 'Восстановить пароль')]")
