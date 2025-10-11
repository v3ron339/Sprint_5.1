import pytest
from Sprint_5.locators import *
from Sprint_5.data import *
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestRegistration:

    def test_successful_registration(self, driver):
        driver.find_element(*BUTTON_LOGIN).click()
        driver.find_element(*REG_SUBMIT).click()

        driver.find_element(*REG_NAME).send_keys(VALID_NAME)
        driver.find_element(*REG_EMAIL).send_keys(VALID_EMAIL)
        driver.find_element(*REG_PASSWORD).send_keys(VALID_PASSWORD)
        driver.find_element(*REG_SUBMIT).click()

        # Проверяем, что перешли на страницу входа
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LOGIN_SUBMIT))
        assert driver.current_url.endswith("/login")

    def test_registration_with_short_password(self, driver):
        driver.find_element(*BUTTON_LOGIN).click()
        driver.find_element(*REG_SUBMIT).click()

        driver.find_element(*REG_NAME).send_keys(VALID_NAME)
        driver.find_element(*REG_EMAIL).send_keys(VALID_EMAIL)
        driver.find_element(*REG_PASSWORD).send_keys(INVALID_PASSWORD)
        driver.find_element(*REG_SUBMIT).click()

        error_text = driver.find_element(*ERROR_SHORT_PASSWORD).text
        assert "Некорректный пароль" in error_text