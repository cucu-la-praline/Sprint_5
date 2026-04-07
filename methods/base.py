from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.chrome import webdriver
from selenium.webdriver.support.wait import WebDriverWait


class Base:

    def __init__(self, driver):
        self.driver: webdriver = driver
        self.wait = WebDriverWait(driver, 15)

    def find_element(self, locator):
        return self.driver.find_element(*locator)

    def click(self, locator):
        self.find_element(locator).click()

    def send_keys(self, locator, text):
        self.find_element(locator).send_keys(text)

    def is_visibility(self, locator):
        WebDriverWait(self.driver, 5).until(
            expected_conditions.visibility_of_element_located(locator))

    def is_not_visibility(self, locator):
        try:
            element = self.find_element(locator)
            return not element.is_displayed()
        except:
            return True

    def get_text(self, locator):
        element = self.find_element(locator)
        return element.text

    def get_attribute(self, locator, value):
        element = self.find_element(locator)
        return element.get_attribute(value)
