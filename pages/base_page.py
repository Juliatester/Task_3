from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import allure
from data import TestData

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        self.long_wait = WebDriverWait(driver, 30)
        self.short_wait = WebDriverWait(driver, 5)
        self.base_url = TestData.BASE_URL
    
    def open(self, url=None):
        if url:
            full_url = url if "://" in url else f"{self.base_url}{url}"
            self.driver.get(full_url)
        elif hasattr(self, 'url'):
            self.driver.get(self.url)
        else:
            self.driver.get(self.base_url)
        self.wait_page_loaded()
    
    def wait_page_loaded(self, timeout=30, check_js=True):
        WebDriverWait(self.driver, timeout).until(
            lambda driver: driver.execute_script("return document.readyState") == "complete"
        )
        
        if check_js:
            try:
                WebDriverWait(self.driver, 2).until(
                    lambda driver: driver.execute_script("return typeof jQuery === 'undefined' || jQuery.active === 0")
                )
            except TimeoutException:
                pass
    
    def wait_for_element(self, locator, timeout=15):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )
    
    def wait_for_element_visible(self, locator, timeout=15):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )
    
    def wait_for_element_clickable(self, locator, timeout=15):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
    
    def wait_for_elements(self, locator, timeout=15, min_count=1):
        WebDriverWait(self.driver, timeout).until(
            lambda driver: len(driver.find_elements(*locator)) >= min_count
        )
        return self.driver.find_elements(*locator)
    
    def wait_for_url_contains(self, text, timeout=15):
        WebDriverWait(self.driver, timeout).until(
            EC.url_contains(text)
        )
    
    def wait_for_text_in_element(self, locator, text, timeout=15):
        WebDriverWait(self.driver, timeout).until(
            EC.text_to_be_present_in_element(locator, text)
        )
    
    def click(self, locator, timeout=15):
        element = self.wait_for_element_clickable(locator, timeout)
        try:
            element.click()
            return True
        except Exception:
            try:
                self.click_via_script(element)
                return True
            except Exception:
                self.take_screenshot(f"click_failed_{str(locator)}")
                raise
    
    def send_keys(self, locator, text, timeout=15):
        element = self.wait_for_element_visible(locator, timeout)
        element.clear()
        element.send_keys(text)
        return self
    
    def get_text(self, locator, timeout=15):
        element = self.wait_for_element_visible(locator, timeout)
        return element.text.strip()
    
    def is_element_visible(self, locator, timeout=10):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False
    
    def is_element_present(self, locator, timeout=10):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False
    
    def take_screenshot(self, name="screenshot"):
        allure.attach(
            self.driver.get_screenshot_as_png(),
            name=name,
            attachment_type=allure.attachment_type.PNG
        )
    
    def find_element(self, locator):
        return self.wait_for_element(locator, timeout=10)
    
    def find_elements(self, locator):
        return self.wait_for_elements(locator, timeout=10, min_count=0)

    def wait_for_login_success(self, timeout=10):
        """Ожидание успешного логина - URL не должен содержать /login"""
        WebDriverWait(self.driver, timeout).until(
            lambda d: "/login" not in d.current_url
        )
    
    def wait_for_element_visible_and_positioned(self, element, timeout=10):
        """Ожидание видимости элемента и его позиционирования на странице"""
        WebDriverWait(self.driver, timeout).until(
            lambda d: element.is_displayed() and element.location['x'] >= 0
        )
    
    def wait_for_custom_condition(self, condition_func, timeout=10):
        """Ожидание кастомного условия"""
        WebDriverWait(self.driver, timeout).until(
            lambda d: condition_func()
        )
    
    def wait_for_text_not_equal(self, element, not_equal_text, timeout=10):
        """Ожидание, что текст элемента не равен указанному значению"""
        WebDriverWait(self.driver, timeout).until(
            lambda d: element.text.strip() != not_equal_text
        )
    
    def wait_for_text_is_digit(self, element, timeout=10):
        """Ожидание, что текст элемента является числом"""
        WebDriverWait(self.driver, timeout).until(
            lambda d: element.text.strip().isdigit()
        )
    
    def wait_for_element_disappear(self, locator, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )
    
    def get_current_url(self):
        return self.driver.current_url
    
    def execute_script(self, script, *args):
        """Выполнить JavaScript скрипт"""
        return self.driver.execute_script(script, *args)
    
    def scroll_into_view(self, element, block='center', behavior='smooth'):
        """Прокрутить элемент в видимую область"""
        self.driver.execute_script(
            f"arguments[0].scrollIntoView({{block: '{block}', behavior: '{behavior}'}});",
            element
        )
    
    def click_via_script(self, element):
        """Кликнуть по элементу через JavaScript"""
        self.driver.execute_script("arguments[0].click();", element)
    
    def refresh(self):
        """Обновить страницу"""
        self.driver.refresh()
    
    def send_keys_to_body(self, keys):
        """Закрыть модальное окно нажатием на Escape"""
        body = self.driver.find_element("tag name", "body")
        body.send_keys(keys)
    
    def drag_and_drop(self, source, target):
        """Перетащить ингредиент в корзину"""
        from seletools.actions import drag_and_drop as seletools_drag_and_drop
        seletools_drag_and_drop(self.driver, source, target)