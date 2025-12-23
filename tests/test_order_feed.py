import pytest
import allure
from pages.order_feed_page import OrderFeedPage
from pages.main_page import MainPage
from pages.profile_page import ProfilePage
from locators.order_feed_locators import OrderFeedLocators

@allure.feature("Раздел 'Лента заказов'")
class TestOrderFeed:
    pytestmark = [pytest.mark.chrome, pytest.mark.firefox]
    
    @allure.title("Если кликнуть на заказ, откроется всплывающее окно с деталями")
    def test_order_modal(self, logged_in_driver):
        feed_page = OrderFeedPage(logged_in_driver)
        feed_page.open_feed_page()
        feed_page.click_first_order()
        assert feed_page.is_order_modal_opened()
    
    @allure.title("При создании нового заказа счётчик Выполнено за всё время увеличивается")
    def test_counter_all_time_increases(self, logged_in_driver):
        main_page = MainPage(logged_in_driver)
        feed_page = OrderFeedPage(logged_in_driver)
        
        feed_page.open_feed_page()
        initial_all_time = int(feed_page.get_counter_all_time_text())
        
        main_page.create_order_and_get_number()
        
        feed_page.open_feed_page()
        assert int(feed_page.get_counter_all_time_text()) > initial_all_time
    
    @allure.title("При создании нового заказа счётчик Выполнено за сегодня увеличивается")
    def test_counter_today_increases(self, logged_in_driver):
        main_page = MainPage(logged_in_driver)
        feed_page = OrderFeedPage(logged_in_driver)
        
        feed_page.open_feed_page()
        initial_today = int(feed_page.get_counter_today_text())
        
        main_page.create_order_and_get_number()
        
        feed_page.open_feed_page()
        assert int(feed_page.get_counter_today_text()) > initial_today
    
    @allure.title("Раздел 'В работе' отображается на странице")
    def test_order_in_progress_section(self, logged_in_driver):
        feed_page = OrderFeedPage(logged_in_driver)
        feed_page.open_feed_page()
        assert feed_page.is_in_progress_section_visible()
    
    @allure.title("После оформления заказа его номер появляется в разделе 'В работе'")
    def test_order_appears_in_progress(self, logged_in_driver):
        main_page = MainPage(logged_in_driver)
        feed_page = OrderFeedPage(logged_in_driver)
        
        order_number = main_page.create_order_and_get_number()
        
        feed_page.open_feed_page()
        feed_page.wait_for_element_visible(OrderFeedLocators.IN_PROGRESS_SECTION, timeout=10)
        assert feed_page.check_order_in_progress(order_number)
    
    @allure.title("Заказы пользователя из раздела «История заказов» отображаются на странице «Лента заказов»")
    def test_user_orders_in_feed(self, logged_in_driver):
        main_page = MainPage(logged_in_driver)
        profile_page = ProfilePage(logged_in_driver)
        feed_page = OrderFeedPage(logged_in_driver)
        
        order_number = main_page.create_order_and_get_number()
        main_page.close_order_modal_by_escape()
        
        profile_page.go_to_personal_account().go_to_order_history()
        feed_page.open_feed_page()
        
        order_number_normalized = main_page.get_normalized_order_number(order_number)
        assert feed_page.wait_for_order_in_feed_with_refresh(order_number_normalized)
