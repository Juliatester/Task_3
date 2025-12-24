from selenium.webdriver.common.by import By

class ProfileLocators:
    # Навигация в личном кабинете
    ORDER_HISTORY_LINK = (By.XPATH, "//a[contains(@class, 'Account_link__2ETsJ') and contains(text(), 'История заказов')]")
    
    # Кнопка выхода
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(@class, 'Account_button__14Yp3')]")
    
    # История заказов
    ORDER_HISTORY_SECTION = (By.XPATH, "//section[contains(@class, 'OrderHistory_orderHistory__')]")
    ORDER_ITEMS = (By.XPATH, "//li[contains(@class, 'OrderHistory_orderItem__')]")
    ORDER_NUMBER_IN_ITEM = (By.XPATH, ".//p[contains(@class, 'text_type_digits-default')]")
