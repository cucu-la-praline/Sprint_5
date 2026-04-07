from selenium.webdriver.common.by import By


class ProfileLocators:

    MY_PROFILE_HEADER = (By.XPATH, "//h1[text()='Мой профиль']")
    MY_AD_HEADER = (By.XPATH, "//h1[text()='Мои объявления']")
    AD_CARD = (By.XPATH, "//div[@class='card']")

    @staticmethod
    def ad_name(text):
        return By.XPATH, f"//h2[text()='{text}']"
