from data.data import LoginExistUser, InvalidEmailShowsError
from pages.login_page import AuthPage
from pages.main_page import MainPage
from utils.helpers import create_email, create_password


class TestRegistration:
    ERROR_TITLE = "Ошибка"

    def test_success_registration(self, driver, open_main_page):
        main_page = MainPage(driver)
        auth_page = AuthPage(driver)

        email = create_email()
        password = create_password()

        main_page.open_auth_modal()
        auth_page.click_no_account()
        auth_page.fill_email(email)
        auth_page.fill_password(password)
        auth_page.fill_confirm_password(password)
        auth_page.click_create_account()

        assert main_page.get_user_name() == "User."
        assert main_page.is_user_avatar_visible()

    def test_register_existing_user(self, driver, open_main_page):
        main_page = MainPage(driver)
        auth_page = AuthPage(driver)

        main_page.open_auth_modal()
        auth_page.click_no_account()
        auth_page.fill_email(LoginExistUser.exist_user_mail)
        auth_page.fill_password(LoginExistUser.exist_user_pass)
        auth_page.fill_confirm_password(LoginExistUser.exist_user_pass)
        auth_page.click_create_account()

        assert auth_page.get_error_message() == self.ERROR_TITLE

    def test_registration_with_invalid_email(self, driver, open_main_page):
        main_page = MainPage(driver)
        auth_page = AuthPage(driver)

        main_page.open_auth_modal()
        auth_page.click_no_account()
        auth_page.fill_email(InvalidEmailShowsError.invalid_mail)
        auth_page.fill_password(InvalidEmailShowsError.password)
        auth_page.fill_confirm_password(InvalidEmailShowsError.password)
        auth_page.click_create_account()

        assert auth_page.get_error_message() == self.ERROR_TITLE

    def test_password_mismatch(self, driver, open_main_page):
        main_page = MainPage(driver)
        auth_page = AuthPage(driver)

        email = create_email()

        main_page.open_auth_modal()
        auth_page.click_no_account()
        auth_page.fill_email(email)
        auth_page.fill_password(InvalidEmailShowsError.password)
        auth_page.fill_confirm_password(InvalidEmailShowsError.mismatched_pass)
        auth_page.click_create_account()

        assert "Пароли не совпадают" in auth_page.get_password_mismatch_error()
