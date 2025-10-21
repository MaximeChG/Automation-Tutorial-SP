import pytest
from selenium import webdriver


@pytest.fixture(params=["chrome"])
def driver(request):
    browser = request.param
    print(f"creating {browser} driver")
    if browser == "chrome":
        my_driver = webdriver.Chrome()
    # elif browser == "firefox":
    #     my_driver = webdriver.Firefox()
    # elif browser == "edge":
    #     my_driver = webdriver.Edge()
    else:
        raise Exception("browser must be 'chrome' or 'firefox' or 'edge'")
    yield my_driver
    print("closing driver")
    my_driver.quit()

def pytest_addoption(parser):
    parser.addoption(
        "--browser", action="store", default="chrome", help="Browser to execute test", choices=["chrome", "firefox", "edge"]
    )