from selenium.common import NoSuchElementException
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.expected_conditions import visibility_of_element_located, element_to_be_clickable
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:
    def __init__(self, driver):
        self._driver = driver

    def _open_url(self, url):
        self._driver.get(url)

    def _find(self, locator) -> WebElement:
       return self._driver.find_element(*locator)

    def _type(self, locator, text, time = 10):
        self._wait_until_element_is_visible(locator, time)
        self._find(locator).send_keys(text)

    def _click(self, locator, time = 10):
        self._wait_until_element_is_visible(locator, time)
        self._find(locator).click()

    def _clear_input(self, locator, time = 10):
        self._wait_until_element_is_visible(locator, time)
        self._find(locator).clear()

    def _is_displayed(self, locator) -> bool:
        try:
            return self._find(locator).is_displayed()
        except NoSuchElementException:
            return False

    def _get_text(self, locator, time = 10) -> str:
        self._wait_until_element_is_visible(locator, time)
        return self._find(locator).text

    def _wait_until_element_is_visible(self, locator, time = 10):
        wait = WebDriverWait(self._driver, time)
        wait.until(visibility_of_element_located(locator))

    def _wait_until_element_is_clickable(self, locator, time=10):
        wait = WebDriverWait(self._driver, time)
        wait.until(element_to_be_clickable(locator))


    @property
    def current_url(self) -> str:
        return self._driver.current_url