import pytest
from utilities.configurationLoader import config
from pageObjects.loginPage import LoginPage
from utilities.driverManager import get_driver


class TestLogin:
    @pytest.fixture(autouse=True)
    def setup(self, request):
        # Get browser type from pytest marker
        marker = request.node.get_closest_marker("browser")
        browser_name = marker.args[0] if marker else "chrome"

        # Initialize driver and pages
        self.driver = get_driver(browser_name.lower())
        self.login_page = LoginPage(self.driver)

        # Load base URL from config
        self.base_url = config.get_base_url()

        yield
        self.driver.quit()

    @pytest.mark.browser("chrome")
    @pytest.mark.browser("firefox")
    #@pytest.mark.browser("edge")
    def test_valid_login(self):
        """Test successful login with standard user across all browsers"""
        user = config.get_user("standard")


        self.login_page.load_page(self.base_url)
        self.login_page._wait_for_page_to_load()
        self.login_page.login(userCredentials=user)

        #self.load_page(self.base_url)
        #self.loginPage.login(user["username"], user["password"])

        assert "inventory" in self.driver.current_url
        assert self.login_page.is_logged_in()
