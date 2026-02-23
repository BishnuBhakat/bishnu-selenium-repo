import time
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
# from selenium.webdriver.chrome.options import Options
# from selenium.webdriver.chrome.service import Service
#from webdriver_manager.chrome import ChromeDriverManager

service = Service()
# to configure the chrome and open in max window
options = Options()
options.add_argument("--start-maximized")
# driver = webdriver.Chrome(service=service,options=options)
driver = webdriver.Firefox(service=service,options=options)
driver.get("https://www.wikipedia.com")
print(driver.title)
input("Press enter to close the browser")
driver.quit()
time.sleep(15)