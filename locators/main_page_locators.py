from selenium.webdriver.common.by import By

class MainPageLocators:
    # Ингредиенты
    CRATOR_BUN = (By.XPATH, "//a[contains(@href, 'fluorescent') or contains(., 'Краторная')]")
    CONSTRUCTOR_BASKET = (By.XPATH, "//section[contains(@class, 'BurgerConstructor_basket')]//ul")
    CRATOR_BUN_COUNTER = (By.XPATH, "//p[text()='Краторная булка N-200i']/ancestor::a//p[contains(@class, 'counter_counter__num')]")
    
    # Модальное окно с деталями ингредиента
    INGREDIENT_POPUP = (By.XPATH, "//div[contains(@class, 'Modal_modal') and .//h2[contains(@class, 'text_type_main-large')]]")
    INGREDIENT_POPUP_CROSS = (By.XPATH, "//div[contains(@class, 'Modal_modal') and .//h2[contains(@class, 'text_type_main-large')]]//button[contains(@class, 'Modal_modal__close__TnseK')]")
    
    # Кнопка заказа
    PLACE_ORDER_BUTTON = (By.XPATH, "//button[contains(., 'Оформить заказ')]")
    
    # Модальное окно с номером заказа
    ORDER_MODAL = (By.XPATH, "//div[contains(@class, 'Modal_modal')]")
    ORDER_MODAL_CLOSE = (By.XPATH, "//div[contains(@class, 'Modal_modal')]//button[contains(@class, 'Modal_modal__close')]")
    # Номер заказа в модальном окне
    ORDER_NUM_FIELD = (By.XPATH, "//div[contains(@class, 'Modal_modal')]//h2[contains(@class, 'digits-large')]")
