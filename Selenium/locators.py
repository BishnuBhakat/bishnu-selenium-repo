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
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.find_element(By.NAME,"name").send_keys("bishnu")
driver.find_element(By.NAME,"email").send_keys("example@gmail.com")
driver.find_element(By.ID,"exampleInputPassword1").send_keys("123456")
driver.find_element(By.ID,"exampleCheck1").click()
dropdown=driver.find_element(By.ID,"exampleFormControlSelect1")
select=Select(dropdown)
select.select_by_visible_text("Female")
driver.find_element(By.ID,"inlineRadio1").click()
driver.find_element(By.NAME,"bday").send_keys("16-05-2004")
driver.find_element(By.XPATH,"//input[@type='submit']").click()
message=driver.find_element(By.CLASS_NAME,"alert-success").text
print(message)
assert "Success"  in message
driver.find_element(By.XPATH,"(//input[@type='text'])[3]").send_keys("hello")
driver.find_element(By.XPATH,"(//input[@type='text'])[3]").clear()
time.sleep(1)
input("Press enter to close the browser")
driver.quit()