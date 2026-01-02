from data.data import Advertisement
from locators.locators import NOTIFICATION_MODAL
from pages.create_ad_page import CreateAdPage
from pages.main_page import MainPage
from utils.helpers import generate_product_name


class TestAdCreation:
    def test_create_ad_unauthenticated_user(self, driver, open_main_page):
        main_page = MainPage(driver)
        main_page.click_create_ad()
        assert driver.find_element(*NOTIFICATION_MODAL).is_displayed()

    def test_create_ad_authenticated_user(self, driver, open_main_page, login):
        main_page = MainPage(driver)
        create_ad_page = CreateAdPage(driver)

        main_page.is_user_avatar_visible()

        main_page.click_create_ad()

        product = generate_product_name()
        create_ad_page.fill_title(product)
        create_ad_page.fill_description(Advertisement.description)
        create_ad_page.fill_price(Advertisement.price)
        create_ad_page.select_category_books()
        create_ad_page.select_city_kazan()
        create_ad_page.select_condition_used()
        create_ad_page.publish()

        main_page.click_avatar()
        main_page.scroll_to_my_ads()

        assert main_page.get_my_ads_count() > 0, "Объявление не было создано"
