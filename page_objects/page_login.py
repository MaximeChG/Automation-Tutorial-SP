from selenium.webdriver.common.by import By
from page_objects.base_page import BasePage


class LoginPage(BasePage):
    __url = "https://practicetestautomation.com/practice-test-login/"
    __username_field = (By.ID, "username")
    __password_field = (By.NAME, "password")
    __submit_field = (By.XPATH, "//button[@class='btn']")
    __error_field = (By.XPATH, "//div[@class='error']")

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        super()._open_url(self.__url)

    def execute_login(self, username: str, password: str):
        # Type username student into Username field
        super()._type(self.__username_field, username)

        # Type password Password123 into Password field
        super()._type(self.__password_field, password)

        # Push Submit button
        super()._click(self.__submit_field)

    @property
    def get_error_msg(self) -> str:
        return super()._get_text(self.__error_field, 3)
