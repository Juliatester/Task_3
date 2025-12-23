from selenium.webdriver.common.by import By

class ForgotPasswordLocators:
    EMAIL_INPUT = (By.XPATH, "//input[@type='text' and @name='name']")
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password']")
    RECOVER_BUTTON = (By.XPATH, "//button[contains(text(), 'Восстановить')]")
    BACK_TO_LOGIN = (By.XPATH, "//a[contains(text(), 'Войти')]")
    FORGOT_TITLE = (By.XPATH, "//h2[contains(text(), 'Восстановление пароля')]")
    SHOW_HIDE_BUTTON = (By.XPATH, "//div[contains(@class, 'input__icon')]//button | //div[contains(@class, 'input__icon')]//svg | //div[contains(@class, 'input__icon')]")
    ACTIVE_INPUT = (By.XPATH, "//div[contains(@class, 'input_status_active')]")
