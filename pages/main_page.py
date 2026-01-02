from selenium.webdriver.support import expected_conditions as EC

from locators.locators import *
from .base_page import BasePage


class MainPage(BasePage):
    def open_auth_modal(self):
        self.click(LOGIN_REGISTER_BUTTON)

    def click_create_ad(self):
        self.click(BUTTON_CREATE_AD)

    def click_logout(self):
        self.click(LOGOUT_BUTTON)

    def click_avatar(self):
        self.driver.execute_script("window.scrollTo(0, 0);")
        self.click(AVATAR_BUTTON)

    def scroll_to_my_ads(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        self.wait.until(EC.visibility_of_element_located(SECTION_MY_ADS))

    def is_login_button_visible(self):
        return self.is_visible(LOGIN_REGISTER_BUTTON)

    def is_user_avatar_visible(self):
        return self.is_visible(ICON_USER)

    def get_user_name(self):
        return self.get_text(NAME_USER)

    def get_my_ads_count(self):
        self.wait.until(EC.presence_of_element_located(ITEM_AD))
        ads = self.driver.find_elements(*ITEM_AD)
        return len(ads)
