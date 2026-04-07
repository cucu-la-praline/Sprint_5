from selenium.webdriver.common.by import By


class MainLocators:

    """Шапка профиля"""
    PROFILE_NAME = (By.XPATH, "//h3[@class='profileText name']")
    SEARCH_BAR = (By.XPATH, "//input[@placeholder='Я хочу купить...']")

    """Кнопки"""
    AVATAR_BTN = (By.XPATH, "//button[@class='circleSmall']")
    LOGOUT_BTN = (By.XPATH, "//button[text()='Выйти']")
    DROPDOWN_BTN = (By.XPATH, "//button[contains(@class, 'dropDownMenu')]")
    NEW_RADIO_BTN = (By.XPATH, "//label[text()='Новый']/parent::div/div")
    OLD_RADIO_BTN = (By.XPATH, "//label[text()='Б/У']/parent::div/div")
    PUBLISH_BTN = (By.XPATH, "//button[text()='Опубликовать']")

    """Поля ввода"""
    NAME_INPUT = (By.XPATH, "//input[@name='name']")
    DESCRIPTION_INPUT = (By.XPATH, "//textarea[@name='description']")
    PRICE_INPUT = (By.XPATH, "//input[@name='price']")
    CATEGORY_SELECT = (By.XPATH, "//input[@name='category']/parent::div")
    CITY_SELECT = (By.XPATH, "//input[@name='city']/parent::div")

    """Выпадающий список"""
    DROPDOWN_MENU = (By.XPATH, "//div[contains(@class, 'dropDownMenu_drop')]")
    DROPDOWN_LST = (By.XPATH, "//div[contains(@class, 'dropDownMenu_options')]")

    @staticmethod
    def field_btn(text):
        return By.XPATH, f"//span[text()='{text}']/parent::button"
