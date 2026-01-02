from data.data import LoginExistUser
from pages.login_page import AuthPage
from pages.main_page import MainPage


class TestLogin:
    def test_success_login(self, driver, open_main_page):
        main_page = MainPage(driver)
        auth_page = AuthPage(driver)

        main_page.open_auth_modal()
        auth_page.fill_email(LoginExistUser.exist_user_mail)
        auth_page.fill_password(LoginExistUser.exist_user_pass)
        auth_page.click_login()

        assert main_page.get_user_name() == "User."
        assert main_page.is_user_avatar_visible()
