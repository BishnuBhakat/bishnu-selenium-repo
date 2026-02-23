from selenium.webdriver.common.by import By


class ShopPage:
    def __init__(self,driver):
        self.driver=driver
        self.product_cards=(By.XPATH,"//div[@class='card h-100']")
        self.go_to_cart_button=(By.XPATH,"//a[@class='nav-link btn btn-primary']")
    def add_product(self,product_Name):
        products=self.driver.find_elements(*self.product_cards)
        for product in products:
            product_name=product.find_element(By.XPATH,".//h4/a").text
            if product_name==product_Name:
                product.find_element(By.XPATH,".//div/button").click()
                break
    def go_to_cart(self):
        self.driver.find_element(*self.go_to_cart_button).click()