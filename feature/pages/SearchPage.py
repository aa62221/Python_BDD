from selenium.webdriver.common.by import By


class SearchPage:

    def __init__(self, driver):
        self.driver = driver

    header="//a[text()='Qafox.com']"
    serachbox="//input[@placeholder='Search']"
    searchbtn="//div[@id='search']//button"
    searchresult="//div[@class='product-thumb']/div[2]//a"
    errormsg="//p[contains(text (),'There is no product that matches the search criteria')]"


    def verify_header(self):
        header= self.driver.find_element(By.XPATH, self.header).text
        return header

    def search_product(self, product):
        search_input = self.driver.find_element(By.XPATH, self.serachbox)
        search_input.clear()
        search_input.send_keys(product)

    def click_search(self):
        self.driver.find_element(By.XPATH, self.searchbtn).click()

    def validate_search_result(self):
        product = self.driver.find_element(By.XPATH, self.searchresult)
        return product

    def validate_no_product_msg(self):
        msg = self.driver.find_element(By.XPATH,self.errormsg)
        return msg.text







