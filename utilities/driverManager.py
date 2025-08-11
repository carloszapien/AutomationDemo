from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from utilities.configurationLoader import config


def get_driver(browser_name="chrome"):
    """Initializes WebDriver with configured options"""
    browser_config = config.get_browser_config(browser_name)

    if browser_name == "chrome":
        driver = webdriver.Chrome(
            options=browser_config["options"],
            service=webdriver.chrome.service.Service(ChromeDriverManager().install())
        )
    elif browser_name == "firefox":
        driver = webdriver.Firefox(
            options=browser_config["options"],
            service=webdriver.firefox.service.Service(GeckoDriverManager().install())
        )
    '''
    elif browser_name == "edge":
        driver = webdriver.Edge(
            options=browser_config["options"],
            service=webdriver.edge.service.Service(EdgeChromiumDriverManager().install())
        )'''

    driver.implicitly_wait(browser_config["timeout"])
    return driver