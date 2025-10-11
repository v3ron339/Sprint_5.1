import pytest
from locators import *
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestConstructor:

    @pytest.mark.parametrize("tab_locator,expected_text", [
        (TAB_BUNS, "Булки"),
        (TAB_SAUCES, "Соусы"),
        (TAB_FILLINGS, "Начинки")
    ])
    def test_constructor_tabs(self, driver, tab_locator, expected_text):
        driver.find_element(*tab_locator).click()
        active_tab = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(ACTIVE_TAB)
        ).text
        assert expected_text in active_tab