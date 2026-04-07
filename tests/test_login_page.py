import pytest

from pages.auth.auth_page import AuthPage
from pages.main.main_page import MainPage


class TestAuth:

    def test_registation_user_open_main_page_profile_name_check(self, driver):
        auth = AuthPage(driver)
        main = MainPage(driver)

        auth.registration_new_user_with_valid_data()
        main.is_profile_avatar_displayed()
        assert main.get_profile_name() == 'User.'
        assert main.is_profile_avatar_displayed()

    @pytest.mark.parametrize("mail", ['emaild.ru', 'email@cc', '123323@.ru'])
    def test_registation_user_with_invalid_email_error(self, driver, mail):
        auth = AuthPage(driver)

        auth.go_to_regisration()
        auth.email_send(mail)
        auth.create_account_click()
        auth.wait_input_errors()
        assert auth.get_mail_error_text() == 'Ошибка'

    def test_registration_with_existing_email_error(self, driver):
        auth = AuthPage(driver)
        mail = "email@email.ru"

        auth.go_to_regisration()
        auth.email_send(mail)
        auth.create_account_click()
        auth.wait_input_errors()
        assert auth.get_mail_error_text() == 'Ошибка'

    def test_user_logout_successfully(self, driver):
        auth = AuthPage(driver)
        main = MainPage(driver)

        auth.registration_new_user_with_valid_data()
        main.is_profile_avatar_displayed()
        main.logout()
        assert auth.is_login_button_displayed()
        assert not main.is_profile_name_displayed()
        assert not main.is_profile_avatar_displayed()
