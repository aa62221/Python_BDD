from selenium.webdriver.common.by import By


class AccountPage:
    def __init__(self, driver):
        self.driver = driver

    edit_account= "Edit your account information"
    error_message= "//div[contains(@class,'alert-danger')]"

    def verify_edit_account_option_in_accounts_page(self):
        try:
            edit_account = self.driver.find_element(By.LINK_TEXT,self.edit_account )
            assert edit_account.is_displayed()
            print("User is successfully logged in and redirected to the dashboard")

        except Exception as e:
            msg = self.driver.find_element(By.XPATH,self.error_message )
            print(e)
            assert "No match for E-Mail Address and/or Password." in msg.text
            print("Login failed: No match for E-Mail Address and/or Password.")