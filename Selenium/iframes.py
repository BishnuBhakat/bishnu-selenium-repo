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
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.implicitly_wait(10)
#switching in iframes
driver.switch_to.frame("courses-iframe")
wait=WebDriverWait(driver,10)
wait.until(expected_conditions.presence_of_element_located((By.LINK_TEXT,"Courses")))
driver.find_element(By.LINK_TEXT,"Courses").click()

#opening a new window
# driver.find_element(By.LINK_TEXT,"Open Tab").click()
# windows_open=driver.window_handles
# driver.switch_to.window(windows_open[1])
# driver.find_element(By.LINK_TEXT,"Access all our Courses").click()
# driver.close()
# driver.switch_to.window(windows_open[0])


time.sleep(5)
