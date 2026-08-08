from playwright.sync_api import Page

class HomePage:
    """Page Object Model class for the 'Home' page"""

    def __init__(self, page:Page):
        """
        Constructor to initialize the Playwright page object
        and define all necessary locators
        """
        self.page = page

        # ======== Locators =========
        # Using Playwright's 'locator' method to identify UI elements

        self.link_my_account = self.page.locator('span:has-text("My Account")')
        self.link_register = self.page.locator('a:has-text("Register")')
        self.link_login = self.page.locator('a:has-text("Login")')
        self.txt_search_box = self.page.locator('input[placeholder="Search"]')
        self.btn_search = self.page.locator('#search button[type="button"]')

    # ============ Action Method =============
    # Each method represents the user interaction on the page

    def get_home_page_title(self):
        # Return the title of the Home Page
        title = self.page.title()
        return title

    def click_my_account(self):
        # Click on My Account link
        try:
            self.link_my_account.click()
        except Exception as e:
            print(f"Exception while clicking my account: {e}")
            raise

    def click_register(self):
        try:
            self.link_register.click()
        except Exception as e:
            print(f"Exception while clicking register: {e}")
            raise

    def click_login(self):
        try:
            self.link_login.click()
        except Exception as e:
            print(f"Exception while clicking Login: {e}")
            raise

    def enter_product_name(self, product_name: str):
        try:
            self.txt_search_box.fill(product_name)
        except Exception as e:
            print(f"Exception while entering the name into search box: {e}")
            raise

    def click_search_btn(self):
        try:
            self.btn_search.click()
        except Exception as e:
            print(f"Exception while clicking search button: {e}")
            raise




