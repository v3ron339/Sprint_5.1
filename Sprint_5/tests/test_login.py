from locators import *
from data import *
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestLogin:

    def test_login_from_main(self, driver):
        driver.find_element(*BUTTON_LOGIN).click()
        driver.find_element(*LOGIN_EMAIL).send_keys(VALID_EMAIL)
        driver.find_element(*LOGIN_PASSWORD).send_keys(VALID_PASSWORD)
        driver.find_element(*LOGIN_SUBMIT).click()

        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(BUTTON_PROFILE))
        assert "account" in driver.current_url or driver.find_element(*BUTTON_PROFILE).is_displayed()