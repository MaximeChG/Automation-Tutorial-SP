from selenium.webdriver.common.by import By

from page_objects.base_page import BasePage


class ExceptionPage(BasePage):
    __url = "https://practicetestautomation.com/practice-test-exceptions/"
    __add_btn = (By.ID, "add_btn")
    __edit_btn = (By.ID, "edit_btn")
    __save1_btn = (By.XPATH, "//div[@id='row1']/button[@id='save_btn']")
    __save2_btn = (By.XPATH, "//div[@id='row2']/button[@id='save_btn']")

    __row1_input = (By.XPATH, "//div[@id='row1']/input")
    __row2_input = (By.XPATH, "//div[@id='row2']/input")

    __confirmation_element = (By.ID, "confirmation")


    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        super()._open_url(self.__url)

    def add_row_2(self):
        super()._click(self.__add_btn)
        super()._wait_until_element_is_visible(self.__row2_input)

    def is_row2_displayed(self):
        return super()._is_displayed(self.__row2_input)

    def add_second_row(self, text_to_add):
        super()._type(self.__row2_input, text_to_add)
        super()._click(self.__save2_btn)
        super()._wait_until_element_is_visible(self.__confirmation_element)


    def modify_row1(self, text_to_modify):
        super()._click(self.__edit_btn)
        super()._wait_until_element_is_clickable(self.__row1_input)
        super()._clear_input(self.__row1_input)
        super()._type(self.__row1_input, text_to_modify)
        super()._click(self.__save1_btn)
        super()._wait_until_element_is_visible(self.__row1_input)

    def get_confirmation_text(self):
        return super()._get_text(self.__confirmation_element)