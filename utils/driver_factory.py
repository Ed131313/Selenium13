from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from utils.config_reader import get_browser


class DriverFactory:
    @staticmethod
    def get_driver():
        browser = get_browser()

        if browser == "chrome":
            options = Options()
            options.add_argument("--start-maximized")
            driver = webdriver.Chrome(options=options)
        else:
            raise ValueError(f"Browser '{browser}' is not supported")

        return driver