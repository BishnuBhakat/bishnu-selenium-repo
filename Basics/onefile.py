import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC, wait
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager

service = Service(ChromeDriverManager().install())
# to configure the chrome and open in max window
options = Options()
options.add_argument("--start-maximized")
options.add_argument("--incognito")
driver = webdriver.Chrome(service=service,options=options)
wait=WebDriverWait(driver,20)
driver.get("https://www.makemytrip.com/")
time.sleep(3)
driver.find_element(By.CLASS_NAME,"commonModal__close").click()
time.sleep(5)
driver.find_element(By.XPATH,"//img[@alt='minimize']").click()
time.sleep(5)
driver.find_element(By.CLASS_NAME,"fsw ").click()
time.sleep(5)
driver.find_element(By.XPATH,"//span[text()='Buses']").click()
time.sleep(5)
driver.find_element(By.ID,"travelDate").click()
#  Target date
target_month = "April 2026"
target_day = "18"
#  Loop until correct month appears
while True:
    month_text = wait.until(EC.presence_of_element_located(
        (By.XPATH, "//div[@class='DayPicker-Caption']/div")
    )).text

    if target_month in month_text:
        break
    else:
        # Click next month arrow
        driver.find_element(By.XPATH, "//span[@aria-label='Next Month']").click()
        time.sleep(0.5)
# 5️⃣ Click the specific date using aria-label
driver.find_element(By.XPATH, "//div[@aria-label='Sat Apr 18 2026']").click()
driver.find_element(By.ID,"fromCity").click()
time.sleep(5)
driver.find_element(By.XPATH,"//input[@placeholder='From']").send_keys("Kol")
sources=driver.find_elements(By.XPATH,"//ul[@class='react-autosuggest__suggestions-list']/li")
for source in sources:
    if  "Kolkata" in source.text:
        source.click()
        break
driver.find_element(By.ID,"toCity").click()
time.sleep(5)
driver.find_element(By.XPATH,"//input[@placeholder='To']").send_keys("mu")
destinations=driver.find_elements(By.XPATH,"//ul[@class='react-autosuggest__suggestions-list']/li")
for destination in destinations:
    if "Mumbai" in destination.text:
        destination.click()
        break
driver.find_element(By.XPATH,"//button[@data-cy='submit']").click()
print("Search Clicked")
time.sleep(100)

