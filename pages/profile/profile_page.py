from methods.base import Base
from pages.main.main_locators import MainLocators
from pages.profile.profile_locators import ProfileLocators


class ProfilePage(Base):

    def __init__(self, driver):
        super().__init__(driver)

    def go_to_profile(self):
        """Открыть профиль"""
        self.click(MainLocators.AVATAR_BTN)
        self.is_visibility(ProfileLocators.MY_PROFILE_HEADER)

    def my_ad_check(self):
        """Метод проверяет наличие карточки объявления"""
        self.is_visibility(ProfileLocators.MY_AD_HEADER)
        self.is_visibility(ProfileLocators.AD_CARD)

    def get_ad_name(self, text: str):
        """Возвращает текст названия объявления"""
        try:
            return self.get_text(ProfileLocators.ad_name(text))
        except:
            return None
