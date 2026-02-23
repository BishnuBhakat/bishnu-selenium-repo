import time

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

service = Service(ChromeDriverManager().install())
# to configure the chrome and open in max window
options = Options()
options.add_argument("--start-maximized")
driver = webdriver.Chrome(service=service,options=options)
# driver.get("https://rahulshettyacademy.com/dropdownsPractise/")
# driver.find_element(By.ID,"autosuggest").send_keys("in")
# countries=driver.find_elements(By.CSS_SELECTOR,"li[class='ui-menu-item'] a")
# print(len(countries))
# for i in countries:
#     if i.text == "India":
#         i.click()
#         break


# driver.get("https://vinothqaacademy.com/drop-down/")
# driver.find_element(By.ID,"select2-simpleDropdown-container").click()
# time.sleep(2)
# driver.find_element(By.XPATH,"//input[@type='search']").send_keys("o")
# countries=driver.find_elements(By.XPATH,"//li[@class='select2-results__option select2-results__option--selectable']")
# print(len(countries))
# for country in countries:
#     if country.text == "London":
#         country.click()
#         break
# time.sleep(5)


driver.get("https://www.jotform.com/form/232851259741056")
driver.find_element(By.XPATH,"//span[@aria-labelledby='select2-6st2-container']").click()
#driver.find_element(By.CSS_SELECTOR,"span.select2-selection--single[role='combobox']").click()
time.sleep(2)


time.sleep(2)
