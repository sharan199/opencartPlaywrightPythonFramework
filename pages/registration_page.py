from playwright.sync_api import Page


class RegistrationPage:

    def __init__(self, page:Page):
        self.page = page

        self.txt_first_name = self.page.locator('input[name="firstname"]')
        self.txt_last_name = self.page.locator('input[name="lastname"]')
        self.txt_email = self.page.locator('input[name="email"]')
        self.txt_telephone = self.page.locator('input[name="telephone"]')
        self.txt_password = self.page.locator('input[name="password"]')
        self.txt_confirm_password = self.page.locator('input[name="confirm"]')
        self.policy_chk = self.page.locator('input[type="checkbox"]')
        self.btn_continue = self.page.locator('input[value="Continue"]')
        self.confirm_msg = self.page.locator('h1:has-text("Your Account Has Been Created!")')

    def set_first_name(self,firstname:str):
        try:
            self.txt_first_name.fill(firstname)
        except Exception as e:
            print(f"Exception while entering the first name: {e}")
            raise

    def set_last_name(self,lastname: str):
        try:
            self.txt_last_name.fill(lastname)
        except Exception as e:
            print(f"Exception while entering the Last Name: {e}")
            raise

    def set_email(self,email: str):
        try:
            self.txt_email.fill(email)
        except Exception as e:
            print(f"Exception while entering the Email: {e}")
            raise

    def set_telephone(self,telephone: str):
        try:
            self.txt_telephone.fill(telephone)
        except Exception as e:
            print(f"Exception while entering the Telephone: {e}")
            raise

    def set_password(self,password: str):
        try:
            self.txt_password.fill(password)
        except Exception as e:
            print(f"Exception while entering the Password: {e}")
            raise

    def set_confirm_password(self,confirm_password: str):
        try:
            self.txt_confirm_password.fill(confirm_password)
        except Exception as e:
            print(f"Exception while entering the Confirm Password: {e}")
            raise

    def check_on_privacy_policy(self):
        try:
            self.policy_chk.check()
        except Exception as e:
            print(f"Exception while checking the privacy policy: {e}")
            raise

    def click_continue_btn(self):
        try:
            self.btn_continue.click()
        except Exception as e:
            print(f"Exception while clicking the continue: {e}")
            raise

    def get_confirmation_msg(self):
        return self.confirm_msg



