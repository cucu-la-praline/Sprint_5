import pytest
from selenium import webdriver


@pytest.fixture
def driver(request):
    driver = webdriver.Chrome()
    base_url = request.config.getoption("--base-url", default="https://qa-desk.stand.praktikum-services.ru/")
    driver.get(base_url)

    yield driver
    driver.quit()
