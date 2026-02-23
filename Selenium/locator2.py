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
driver.get("https://rahulshettyacademy.com/client/")
driver.find_element(By.PARTIAL_LINK_TEXT,"Register").click()
driver.find_element(By.ID,"firstName").send_keys("Bishnu")
driver.find_element(By.CSS_SELECTOR,".form-control.ng-untouched.ng-pristine.ng-valid").send_keys("Bhakat")
driver.find_element(By.ID,"userEmail").send_keys("e06556690@gmail.com")
driver.find_element(By.ID,"userMobile").send_keys("9876543210")
dropdown=driver.find_element(By.TAG_NAME,"select")
select=Select(dropdown)
select.select_by_visible_text("Doctor")
driver.find_element(By.XPATH,"//input[@type='radio' and @value='Male']").click()
driver.find_element(By.ID,"userPassword").send_keys("12345678@Bb")
driver.find_element(By.ID,"confirmPassword").send_keys("12345678@Bb")
driver.find_element(By.XPATH,"//input[@type='checkbox']").click()
driver.find_element(By.ID,"login").click()
time.sleep(18)