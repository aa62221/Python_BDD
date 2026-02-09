from selenium.webdriver.common.by import By


class HomePage:
    def __init__(self, driver):
        self.driver = driver

    my_Account= "//span[text()='My Account']"
    login="//a[text()='Login']"

    def click_On_My_Account(self):
        self.driver.find_element(By.XPATH, self.my_Account).click()

    def click_On_Login(self):
        self.driver.find_element(By.XPATH, self.login).click()
