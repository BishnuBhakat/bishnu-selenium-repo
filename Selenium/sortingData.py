import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from webdriver_manager.chrome import ChromeDriverManager

service = Service(ChromeDriverManager().install())
# to configure the chrome and open in max window
options = Options()
options.add_argument("--start-maximized")
driver = webdriver.Chrome(service=service,options=options)
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")
driver.implicitly_wait(6)
browser_list=[]
sorted_list=[]
driver.find_element(By.XPATH,"//span[text()='Veg/fruit name']").click()
b_sorted=driver.find_elements(By.XPATH,"//tr/td[1]")
for i in b_sorted:
    browser_list.append(i.text)
demo=browser_list.copy()
browser_list.sort()
assert demo == browser_list
time.sleep(5)
