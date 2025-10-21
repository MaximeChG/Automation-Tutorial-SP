#imports
import time

import pytest
from selenium.webdriver.common.by import By

from page_objects.logged_in_succesfully import LoggedInSuccessfullyPage
from page_objects.page_login import LoginPage


class TestPositiveScenarios:
    @pytest.mark.login
    @pytest.mark.positive
    def test_positive_login(self, driver):
        #create instance of login page
        login_page = LoginPage(driver)

        #open login page
        login_page.open()
        # Execute successful login
        login_page.execute_login("student", "Password123")

        time.sleep(2)
        #create the instance of logged in successfully page
        success = LoggedInSuccessfullyPage(driver)

        #validations
        assert success.current_url == success.expected_url, "URL's do not match"
        assert success.header == "Logged In Successfully", "h1 does not match"
        assert success.logout_btn_displayed, "Logout is not displayed"

