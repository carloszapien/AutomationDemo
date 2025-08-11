import json
import os
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions

class ConfigLoader:
    def __init__(self, config_file="testData/appSettings.json"):
        self.config = self._load_config(config_file)

    def _load_config(self, file_path):
        with open(file_path, 'r') as file:
            return json.load(file)

    def get_base_url(self):
        return self.config["environments"]["base_url"]

    def get_user(self, user_type="standard"):
        return self.config["users"][user_type]

    def get_browser_config(self, browser_name="chrome"):

        browser_config = self.config["browsers"][browser_name]

        if browser_name == "chrome":
            options = ChromeOptions()
            for arg in browser_config["options"]:
                options.add_argument(arg)
            if browser_config["headless"]:
                options.add_argument("--headless=new")

        elif browser_name == "firefox":
            options = FirefoxOptions()
            for arg in browser_config["options"]:
                options.add_argument(arg)
            options.headless = browser_config["headless"]

        elif browser_name == "edge":
            options = EdgeOptions()
            for arg in browser_config["options"]:
                options.add_argument(arg)
            if browser_config["headless"]:
                options.add_argument("--headless=new")

        return {
            "options": options,
            "timeout": browser_config["timeout"]
        }


config = ConfigLoader()