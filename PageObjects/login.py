from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

from PageObjects.shop import ShopPage


class LoginPage:
    def __init__(self,driver):
        self.driver=driver
        self.username=(By.ID,"username")
        self.password=(By.ID,"password")
        self.radio=(By.XPATH,"//input[@value='admin']")
        self.dropdown=(By.TAG_NAME,"select")
        self.terms=(By.CSS_SELECTOR,".text-white.termsText")
        self.signIn=(By.ID,"signInBtn")




    def login(self,username,password):
        self.driver.find_element(*self.username).send_keys(username)
        self.driver.find_element(*self.password).send_keys(password)
        self.driver.find_element(*self.radio).click()
        self.driver.find_element(*self.dropdown).click()
        option = self.driver.find_element(*self.dropdown)
        select = Select(option)
        select.select_by_visible_text("Consultant")
        self.driver.find_element(*self.terms).click()
        self.driver.find_element(*self.signIn).click()
        shop_page=ShopPage(self.driver)
        return shop_page

