import time

from selenium.webdriver.common.by import By

from methods.base import Base
from methods.value_generator import Generator
from pages.auth.auth_locators import AuthLocators


class AuthPage(Base):

    def __init__(self, driver):
        super().__init__(driver)
        self.generator = Generator

    def auth_form_open(self):
        """Метод открытия окна авторизации"""
        self.click(AuthLocators.LOGIN_AND_REG_BTN)
        self.is_visibility(AuthLocators.LOGIN_HEADER)

    def no_account_click(self):
        """Клик на кнопку Нет аккаунта"""
        self.click(AuthLocators.NO_ACCOUNT_BTN)

    def email_send(self, email: str = None):
        """Ввод почты"""
        if not email:
            email = self.generator.generate_email()
        self.send_keys(AuthLocators.EMAIL_INPUT, email)

    def password_send(self, password: str = None):
        """Ввод пароля"""
        if not password:
            password = self.generator.generate_password()
        self.send_keys(AuthLocators.PASSWORD_INPUT, password)
        return password

    def reapit_password_send(self, password):
        """Ввод повтора пароля"""
        self.send_keys(AuthLocators.REAPIT_PASSWORD_INPUT, password)

    def create_account_click(self):
        """Клик Создать аккаунт"""
        self.click(AuthLocators.CREATE_ACCOUNT_BTN)

    def go_to_regisration(self):
        """Переход к окну регистрации пользователя"""
        self.auth_form_open()
        self.no_account_click()
        self.is_visibility(AuthLocators.REGICTER_HEADER)

    def registration_new_user_with_valid_data(self):
        """Общий метод регистрации пользователя с валидными данными, заполнения данных пользователя и отправка данных"""
        self.go_to_regisration()
        self.email_send()
        password = self.password_send()
        self.reapit_password_send(password)
        self.create_account_click()

    def wait_input_errors(self):
        """Метод ожидания видимости ошибок полей ввода - красная обводка"""
        self.is_visibility((By. XPATH, AuthLocators.EMAIL_INPUT[1] + AuthLocators.INPUT_ERROR[1]))
        self.is_visibility((By. XPATH, AuthLocators.PASSWORD_INPUT[1] + AuthLocators.INPUT_ERROR[1]))
        self.is_visibility((By. XPATH, AuthLocators.REAPIT_PASSWORD_INPUT[1] + AuthLocators.INPUT_ERROR[1]))

    def get_mail_error_text(self):
        """Получение текста ошибки поля ввода - Почта"""
        return self.get_text(AuthLocators.MAIL_ERROR)

    def is_login_button_displayed(self):
        """Проверяет, отображается ли кнопка Вход и регистрация"""
        try:
            self.is_visibility(AuthLocators.LOGIN_AND_REG_BTN)
            return True
        except:
            return False

    def is_to_post_an_ad_need_login_form(self):
        """Проверяет, отображается ли форма Чтобы разместить объявление, авторизуйтесь"""
        try:
            self.is_visibility(AuthLocators.NEED_LOGIN_HEADER)
            return True
        except:
            return False

    def get_need_login_form_text(self):
        """Получение текста формы неавторизованного пользователя при попытке разместить объявление"""
        return self.get_text(AuthLocators.NEED_LOGIN_HEADER)
