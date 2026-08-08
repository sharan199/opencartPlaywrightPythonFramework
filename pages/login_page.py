from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page:Page):
        self.page = page

        self.txt_email_addr = self.page.locator('#input-email')
        self.txt_password = self.page.locator('#input-password')
        self.btn_login = self.page.locator('input[value="Login"]')
        self.txt_error_msg = self.page.locator('.alert-dismissible')

    def set_email(self, email: str):
        try:
            self.txt_email_addr.fill(email)
        except Exception as e:
            print(f"Exception while entering the Email address: {e}")
            raise

    def set_password(self, password: str):
        try:
            self.txt_password.fill(password)
        except Exception as e:
            print(f"Exception while entering the Password: {e}")
            raise

    def click_login_btn(self):
        try:
            self.btn_login.click()
        except Exception as e:
            print(f"Exception while clicking the Login button: {e}")
            raise

    def login(self, email: str, password: str):
        """
        Perform the complete login operation:
        1. Enter email
        2. Enter password
        3. Click the Login button
        """
        self.set_email(email)
        self.set_password(password)
        self.click_login_btn()

    def get_error_msg(self):
        try:
            return self.txt_error_msg
        except Exception as e:
            print(f"Exception while getting the error message: {e}")
            raise



