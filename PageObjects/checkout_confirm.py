from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class CheckoutConfirmPage:
    def __init__(self,driver):
        self.driver=driver
        self.checkout1=(By.CSS_SELECTOR,".btn.btn-success")
        self.input_country=(By.XPATH,"//input[@id='country']")
        self.country_name=(By.LINK_TEXT,"India")
        self.terms_box=(By.CSS_SELECTOR,".checkbox.checkbox-primary")
        self.purchase_button=(By.CSS_SELECTOR,".btn.btn-success.btn-lg")

    def checkout_button(self):
        self.driver.find_element(*self.checkout1).click()

    def confirmation(self,country_input):
        self.driver.find_element(*self.input_country).send_keys(country_input)#in
        wait=WebDriverWait(self.driver,10)
        wait.until(expected_conditions.presence_of_element_located(self.country_name))
        self.driver.find_element(*self.country_name).click()
        self.driver.find_element(*self.terms_box).click()
        self.driver.find_element(*self.purchase_button).click()