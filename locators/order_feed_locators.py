from selenium.webdriver.common.by import By

class OrderFeedLocators:
    # Счетчики выполненных заказов
    COUNTER_TOTAL = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p[contains(@class, 'OrderFeed_number__2MbrQ')]")
    COUNTER_TODAY = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p[contains(@class, 'OrderFeed_number__2MbrQ')]")
    
    # Раздел "В работе"
    IN_PROGRESS_SECTION = (By.XPATH, "//div[contains(@class, 'OrderFeed_orderStatusBox')]")
    IN_PROGRESS_NUMBERS = (By.XPATH, "//div[contains(@class, 'OrderFeed_orderStatusBox')]//ul[contains(@class, 'OrderFeed_orderList')]//li[contains(@class, 'text_type_digits-default')]")
    
    # Элементы ленты заказов
    ORDER_ITEMS = (By.XPATH, "//li[contains(@class, 'OrderHistory_listItem')]")
    ORDER_LINK = (By.XPATH, ".//a[contains(@class, 'OrderHistory_link')]")
    ORDER_NUMBER_IN_ITEM = (By.XPATH, ".//p[contains(@class, 'text_type_digits-default')]")
    # Модальное окно заказа в ленте
    ORDER_MODAL = (By.XPATH, "//div[contains(@class, 'Modal_modal')]")
