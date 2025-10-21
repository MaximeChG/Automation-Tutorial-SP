from selenium.webdriver.common.by import By

from page_objects.base_page import BasePage


class LoggedInSuccessfullyPage(BasePage):
    _url = "https://practicetestautomation.com/logged-in-successfully/"
    __header_locator = (By.TAG_NAME, "h1")
    __logout_btn_locator = (By.LINK_TEXT, "Log out")

    def __init__(self, driver):
        super().__init__(driver)

    @property
    def expected_url(self) -> str:
        return self._url

    @property
    def header(self) -> str:
       return super()._get_text(self.__header_locator)

    @property
    def logout_btn_displayed(self) -> bool:
        return super()._is_displayed(self.__logout_btn_locator)