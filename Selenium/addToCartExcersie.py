import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager

service = Service(ChromeDriverManager().install())
# to configure the chrome and open in max window
options = Options()
options.add_argument("--start-maximized")
driver = webdriver.Chrome(service=service,options=options)
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
driver.implicitly_wait(6)
driver.find_element(By.XPATH,"//input[@type='search']").send_keys("ber")
time.sleep(2)
products=driver.find_elements(By.XPATH,"//div[@class='products']/div")
count=len(products)
print(count)
assert  count>0
for result in products:
    result.find_element(By.XPATH,"div/button").click()

driver.find_element(By.XPATH,"//img[@alt='Cart']").click()
driver.find_element(By.XPATH,"//button[text()='PROCEED TO CHECKOUT']").click()
total=driver.find_elements(By.XPATH,"//tbody/tr/td[5]")
summ=0
for i in total:
    summ =summ + int(i.text)
print(summ)
total_amount=int(driver.find_element(By.CSS_SELECTOR,".totAmt").text)
assert summ== total_amount
driver.find_element(By.CSS_SELECTOR,".promoCode").send_keys("rahulshettyacademy")
driver.find_element(By.CSS_SELECTOR,".promoBtn").click()
#explicit wait for promo button code verification
wait=WebDriverWait(driver,8)
wait.until(expected_conditions.presence_of_all_elements_located((By.CSS_SELECTOR,".promoInfo")))
print(driver.find_element(By.CSS_SELECTOR,".promoInfo").text)
driver.find_element(By.XPATH,"//button[text()='Place Order']").click()
dropdown=driver.find_element(By.TAG_NAME,"select")
select=Select(dropdown)
select.select_by_visible_text("India")
driver.find_element(By.CSS_SELECTOR,".chkAgree").click()
# time.sleep(10)


