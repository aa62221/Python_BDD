from selenium.webdriver.common.by import By


class LoginPage:
    def __init__(self, driver):
        self.driver = driver

    email="//input[@id='input-email']"
    password="//input[@id='input-password']"
    login_button="//input[@type='submit']"

    def enter_email(self,email):
        self.driver.find_element(By.XPATH,self.email).send_keys(email)

    def enter_password(self,password):
        self.driver.find_element(By.XPATH,self.password).send_keys(password)

    def  click_login(self):
        self.driver.find_element(By.XPATH,self.login_button).click()


