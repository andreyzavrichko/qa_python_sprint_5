from selenium.webdriver.support import expected_conditions as EC

from locators.locators import *
from .base_page import BasePage


class CreateAdPage(BasePage):
    def fill_title(self, title):
        self.send_keys(INPUT_TITLE, title)

    def fill_description(self, description):
        self.send_keys(INPUT_DESCRIPTION, description)

    def fill_price(self, price):
        self.send_keys(INPUT_PRICE, str(price))

    def select_category_books(self):
        self.click(DROPDOWN_CATEGORY)
        self.click(SELECT_CATEGORY)

    def select_city_kazan(self):
        self.click(DROPDOWN_CITY)
        self.click(SELECT_CITY)

    def select_condition_used(self):
        self.click(RADIO_CONDITION)

    def publish(self):
        self.click(BUTTON_PUBLISH)
        self.wait.until(EC.invisibility_of_element_located(BUTTON_PUBLISH))
