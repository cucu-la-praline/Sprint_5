from pages.auth.auth_page import AuthPage
from pages.main.main_page import MainPage
from pages.profile.profile_page import ProfilePage


class TestCreateAd:

    def test_create_ad_unauthorized_user_shows_auth_form(self, driver):
        auth = AuthPage(driver)
        main = MainPage(driver)

        main.create_ad_click()
        auth.is_to_post_an_ad_need_login_form()
        assert auth.get_need_login_form_text() == 'Чтобы разместить объявление, авторизуйтесь'

    def test_authorized_user_can_create_ad_successfully(self, driver):
        auth = AuthPage(driver)
        main = MainPage(driver)
        profile = ProfilePage(driver)
        name = 'Книжный круг'

        auth.registration_new_user_with_valid_data()
        main.is_profile_avatar_displayed()
        main.create_ad_click()
        main.create_new_ad(name=name, description="Описание круга", price=1200, category="Хобби",
                           city="Нижний Новгород", is_new_state=True)
        profile.go_to_profile()
        profile.my_ad_check()
        assert name == profile.get_ad_name(name)
