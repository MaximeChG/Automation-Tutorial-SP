import pytest

from page_objects.exceptions_page import ExceptionPage


class TestExceptions:
    @pytest.mark.exceptions
    def test_exceptions_add_button(self, driver):
        exception_test = ExceptionPage(driver)
        exception_test.open()

        exception_test.add_row_2()

        assert exception_test.is_row2_displayed(), "Row 2 is not displayed"

    @pytest.mark.exceptions

    def test_exceptions_Element_Not_Interactable(self, driver):
        exception_test = ExceptionPage(driver)
        text_to_input = "Sushi"

        exception_test.open()
        exception_test.add_row_2()

        exception_test.add_second_row(text_to_input)

        assert exception_test.get_confirmation_text() == "Row 2 was saved", "Incorrect confirmation text"


    @pytest.mark.exceptions
    @pytest.mark.debug
    def test_invalid_state_exceptions(self, driver):
        exception_test = ExceptionPage(driver)
        text_to_input = "Sushi"

        exception_test.open()
        exception_test.modify_row1(text_to_input)

        assert exception_test.get_confirmation_text() == "Row 1 was saved", "Incorrect confirmation text"






