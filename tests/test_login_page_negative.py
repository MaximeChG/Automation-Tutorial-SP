import time
import pytest
from page_objects.page_login import LoginPage


class TestNegativeScenarios:

    @pytest.mark.login
    @pytest.mark.negative
    @pytest.mark.parametrize("username, password, expected_error_message",
                             [("students", "Password123", "Your username is invalid!"),
                              ("student", "Password124", "Your password is invalid!")])
    def test_negative_login(self, driver, username, password, expected_error_message):
        #open page
        login_page = LoginPage(driver)
        login_page.open()

        login_page.execute_login(username, password)
        time.sleep(2)

        # Verify error message is displayed
        assert login_page.get_error_msg == expected_error_message, "Error message is incorrect"




