import pytest
from selenium import webdriver
from Sprint_5.data import BASE_URL

@pytest.fixture
def driver():
    """
    Фикстура для запуска браузера перед каждым тестом
    и его корректного закрытия после.
    """
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(BASE_URL)
    yield driver
    driver.quit()
