from selenium.webdriver.common.by import By
from .BasePage import *




class LoginPage(BasePage):
    usernameField = (By.XPATH, "//input[@placeholder='Username']")
    passwordField = (By.XPATH, "//input[@placeholder='Password']")
    loginButton = (By.ID, "login-button")


    def __init__(self, driver):
        super().__init__(driver)
    def load_page(self, url):
        self.driver.get(url)
        self._wait_for_page_to_load()

    def _wait_for_page_to_load(self):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.usernameField)
        )
    def login(self, username=None, password=None, userCredentials=None):

        if userCredentials is not None:
            username = userCredentials["username"]
            password = userCredentials["password"]

        if not username or not password:
            raise ValueError("Must provide both username and password")

        element = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.usernameField))
        element.clear()
        element.send_keys(username)
        element = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.passwordField))
        element.clear()
        element.send_keys(password)
        element = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.loginButton))
        element.click()

    def is_logged_in(self):
        return "inventory" in self.driver.current_url

    def is_error_displayed(self):
        return self.is_visible(self.ERROR_MSG)