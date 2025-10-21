import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.expected_conditions import presence_of_element_located, visibility_of_element_located, \
    element_to_be_clickable
from selenium.webdriver.support.wait import WebDriverWait


class TestExceptions:
    @pytest.mark.exceptions
    def test_exceptions_add_button(self, driver):
        # Open page
        driver.get("https://practicetestautomation.com/practice-test-exceptions/")
        driver.maximize_window()

        # Click Add button
        add_btn_locator = driver.find_element(By.ID, "add_btn")
        add_btn_locator.click()

        wait = WebDriverWait(driver, 10)
        row2_input_element = wait.until(presence_of_element_located((By.XPATH, "//div[@id='row2']/input")))
        # Verify Row 2 input field is displayed
        assert row2_input_element.is_displayed()

    @pytest.mark.exceptions
    def test_exceptions_Element_Not_Interactable(self, driver):

        text_to_input = "Sushi"
        wait = WebDriverWait(driver, 10)
        # Open page
        driver.get("https://practicetestautomation.com/practice-test-exceptions/")
        driver.maximize_window()

        # Click Add button
        add_btn_locator = driver.find_element(By.ID, "add_btn")
        add_btn_locator.click()

        # Wait for the second row to load
        row2_input_element = wait.until(presence_of_element_located((By.XPATH, "//div[@id='row2']/input")))

        # Type text into the second input field
        row2_input_element.send_keys(text_to_input)

        # Push Save button using locator By.name(“Save”)
        driver.find_element(By.XPATH, "//div[@id='row2']/button[@id='save_btn']").click()

        # Verify text saved
        confirmation_element = wait.until(visibility_of_element_located((By.ID, "confirmation")))
        confirmation_message = confirmation_element.text
        assert confirmation_message == "Row 2 was saved"


    @pytest.mark.exceptions
    @pytest.mark.debug
    def test_invalid_state_exceptions(self, driver):
        wait = WebDriverWait(driver, 10)
        # Open page
        driver.get("https://practicetestautomation.com/practice-test-exceptions/")
        driver.maximize_window()

        # Clear input field
        driver.find_element(By.ID, "edit_btn").click()
        row1_input_element = driver.find_element(By.XPATH, "//div[@id='row1']/input")
        wait.until(element_to_be_clickable(row1_input_element))
        row1_input_element.clear()

        # Type text into the input field
        row1_input_element.send_keys("Sushi")

        # Verify text changed
        driver.find_element(By.ID, "save_btn").click()
        confirmation_element = wait.until(visibility_of_element_located((By.ID, "confirmation")))
        confirmation_message = confirmation_element.text
        assert confirmation_message == "Row 1 was saved"






