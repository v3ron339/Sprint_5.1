from locators import *
from data import *
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestProfileNavigation:

    def test_open_profile_from_main(self, driver):
        driver.find_element(*BUTTON_PROFILE).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LOGIN_SUBMIT))
        assert "/login" in driver.current_url