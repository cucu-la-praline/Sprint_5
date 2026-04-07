from selenium.webdriver.common.by import By


class AuthLocators:

    """Заголовки"""
    LOGIN_HEADER = (By.XPATH, "//h1[text()='Войти']")
    REGICTER_HEADER = (By.XPATH, "//h1[text()='Зарегистрироваться']")
    NEED_LOGIN_HEADER = (By.XPATH, "//h1[text() = 'Чтобы разместить объявление, авторизуйтесь']")

    """Поля ввода"""
    EMAIL_INPUT = (By.XPATH, "//input[@name='email']")
    PASSWORD_INPUT = (By.XPATH, "//input[@name='password']")
    REAPIT_PASSWORD_INPUT = (By.XPATH, "//input[@name='submitPassword']")

    """Кнопки"""
    LOGIN_AND_REG_BTN = (By.XPATH, "//button[text() = 'Вход и регистрация']")
    NO_ACCOUNT_BTN = (By.XPATH, "//button[text() = 'Нет аккаунта']")
    CREATE_ACCOUNT_BTN = (By.XPATH, "//button[text() = 'Создать аккаунт']")
    PLACE_AN_AD = (By.XPATH, "//button[text()='Разместить объявление']")
    LOGIN_BTN = (By.XPATH, "//button[text() = 'Войти']")

    """Ошибки"""
    MAIL_ERROR = (By.XPATH, "//input[@name='email']/parent::div/parent::div/parent::div//span")
    INPUT_ERROR = (By.XPATH, "/parent::div[contains(@class, 'inputError')]")
