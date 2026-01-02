from pages.main_page import MainPage


class TestLogout:
    def test_logout(self, driver, open_main_page, login):
        main_page = MainPage(driver)
        main_page.click_logout()

        assert main_page.is_login_button_visible()
