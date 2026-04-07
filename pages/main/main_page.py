from selenium.webdriver.common.by import By

from methods.base import Base
from pages.auth.auth_locators import AuthLocators
from pages.main.main_locators import MainLocators


class MainPage(Base):

    def __init__(self, driver):
        super().__init__(driver)

    def get_profile_name(self):
        """Возвращает текст имени профиля"""
        try:
            return self.get_text(MainLocators.PROFILE_NAME)
        except:
            return None

    def is_profile_name_displayed(self):
        """Проверяет, отображается ли имя пользователя"""
        try:
            self.is_visibility(MainLocators.PROFILE_NAME)
            return True
        except:
            return False

    def is_profile_avatar_displayed(self):
        """Проверяет, отображается ли аватар пользователя"""
        try:
            self.is_visibility(MainLocators.AVATAR_BTN)
            return True
        except:
            return False

    def create_ad_click(self):
        """Клик Разместить объявление"""
        self.click(AuthLocators.PLACE_AN_AD)

    def category_choose(self, category: str):
        """Выбор категории объявления"""
        self.click((By.XPATH, MainLocators.CATEGORY_SELECT[1] + MainLocators.DROPDOWN_BTN[1]))
        self.is_visibility(MainLocators.DROPDOWN_LST)
        self.click(MainLocators.field_btn(category))

    def city_choose(self, city: str):
        """Выбор города объявления"""
        self.click((By.XPATH, MainLocators.CITY_SELECT[1] + MainLocators.DROPDOWN_BTN[1]))
        self.is_visibility(MainLocators.DROPDOWN_LST)
        self.click(MainLocators.field_btn(city))

    def select_radio_btn_product_state(self, is_new: bool):
        """Выбор статуса продукта"""
        if is_new:
            self.click(MainLocators.NEW_RADIO_BTN)
        else:
            self.click(MainLocators.OLD_RADIO_BTN)

    def create_new_ad(self, name: str, description: str, price: int, category: str, city: str,
                      is_new_state: bool):
        """Метод создания нового объявления"""
        self.send_keys(MainLocators.NAME_INPUT, f'{name}')
        self.send_keys(MainLocators.DESCRIPTION_INPUT, f'{description}')
        self.send_keys(MainLocators.PRICE_INPUT, f'{price}')
        self.category_choose(category)
        self.city_choose(city)
        self.select_radio_btn_product_state(is_new_state)
        self.click(MainLocators.PUBLISH_BTN)
        self.is_visibility(MainLocators.SEARCH_BAR)

    def logout(self):
        """Выход из профиля"""
        self.click(MainLocators.LOGOUT_BTN)
        self.is_visibility(AuthLocators.LOGIN_AND_REG_BTN)
