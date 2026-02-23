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
options = Options()
options.add_argument("--start-maximized")
options.add_argument("--incognito")
driver = webdriver.Chrome(service=service,options=options)
driver.implicitly_wait(5)
# wait=WebDriverWait(driver,20)
driver.get("https://www.ixigo.com/")
wait=WebDriverWait(driver,10)
##FOR POPUP
# driver.find_element(By.ID,"intentPreview").click()
# time.sleep(3)
#REDIRECTING TO TRAINS MODULE
driver.find_element(By.CSS_SELECTOR,"div.mainContainer>div>div:nth-child(2) a[href='/trains']").click()
#SELECTING ORIGIN LOCATION
origin_element= driver.find_element(By.CSS_SELECTOR,"div.mainContainer>div>div:nth-child(2) div[data-testid='search-form-origin']")
origin_element.click()
time.sleep(3)
origin_element.find_element(By.CSS_SELECTOR,"input[placeholder='Enter Origin']").send_keys("del")
time.sleep(2)
origins=driver.find_elements(By.CSS_SELECTOR,"div[role='listitem']")
for origin in origins:
    if "New Delhi" in origin.text:
        origin.click()
        break
time.sleep(2)
#SELECTING DESTINATION LOCATION
destination_element=driver.find_element(By.CSS_SELECTOR,"div.mainContainer>div>div:nth-child(2) div[data-testid='search-form-destination']")
destination_element.click()
time.sleep(2)
destination_element.find_element(By.CSS_SELECTOR,"input[placeholder='Enter Destination']").send_keys("kol")
time.sleep(2)
destinations=driver.find_elements(By.CSS_SELECTOR,"div[role='listitem']")
for destination in destinations:
    if "Kolkata" in destination.text:
        destination.click()
        break
time.sleep(3)
#CLICKING THE SWAP ICON
swap_element=driver.find_element(By.CSS_SELECTOR,"div.mainContainer>div>div:nth-child(2) div[data-testid='swapIcon']")
swap_element.click()
time.sleep(2)
#CLICKING TATKAL DATE OPTIONS - DAY AFTER TOMORROW
tatkal_element1=driver.find_element(By.CSS_SELECTOR,"div.mainContainer>div>div:nth-child(2) div[data-testid='day-after-tomorrow']")
tatkal_element1.click()
time.sleep(2)
#CLICKING TATKAL DATE OPTIONS - TOMORROW
tatkal_element2=driver.find_element(By.CSS_SELECTOR,"div.mainContainer>div>div:nth-child(2) div[data-testid='tomorrow']")
tatkal_element2.click()
time.sleep(2)
calendar_element=driver.find_element(By.CSS_SELECTOR,"div.mainContainer>div>div:nth-child(2) div[data-testid='search-form-calendar']")
calendar_element.click()
time.sleep(2)
#CLICKING THE SEARCH BUTTON
search_element=driver.find_element(By.CSS_SELECTOR,"div.mainContainer>div>div:nth-child(2) button[data-testid='book-train-tickets']")
search_element.click()
time.sleep(6)
#SELECTING DATE IN THE RESULT PAGE
date_list=driver.find_elements(By.XPATH,"//div[@aria-label='Available dates']/button")
for date in date_list:
    if "Sat, 28" in date.text:
        date.click()
        break
time.sleep(2)
#RESULT PAGE FILTER TATKAL , BEST_AVAILABLE , AC_ONLY
tatkal = driver.find_elements(By.XPATH, "//p[text()='Tatkal Only']")
best_available = driver.find_elements(By.XPATH, "//p[text()='Best Available']")
ac_only = driver.find_elements(By.XPATH, "//p[text()='AC Only']")

if len(tatkal) > 0:
    wait.until(EC.element_to_be_clickable((By.XPATH, "//p[text()='Tatkal Only']"))).click()
    print("Tatkal Only clicked")

else:
    if len(best_available) > 0:
        wait.until(EC.element_to_be_clickable((By.XPATH, "//p[text()='Best Available']"))).click()
        print("Best Available clicked")

    if len(ac_only) > 0:
        wait.until(EC.element_to_be_clickable((By.XPATH, "//p[text()='AC Only']"))).click()
        print("AC Only clicked")
time.sleep(2)
target_element = (By.ID, "train-card-list")

# Wait until element exists
element = wait.until(EC.presence_of_element_located(target_element))

# Scroll into view when opening the result page of trains (centered)
driver.execute_script("""
arguments[0].scrollIntoView({
    behavior: 'smooth',
    block: 'center'
});
""", element)

print("Scrolled to element successfully")
time.sleep(2)
#SELECTING TRAINS , COACH , QUOTA , DATE OF BOOKING
result_trains=driver.find_elements(By.CSS_SELECTOR,"#train-card-list>div")
for result in result_trains:
    if "Poorva" in result.text:
        print(result.text)
        coaches=driver.find_elements(By.CSS_SELECTOR,"#tg-available-row>div")
        driver.execute_script("""
        arguments[0].scrollIntoView({
            behavior: 'smooth',
            block: 'start'
        });
        """, element)
        for coach in coaches:
            if "3A" in coach.text :
                print(coach.text)
                coach.click()
                categories=driver.find_elements(By.CSS_SELECTOR,"button[role='tab']")
                for category in categories:
                    if "General" in category.text:
                        category.click()
                        date_booked=driver.find_elements(By.CSS_SELECTOR,"div[role='tabpanel']>div")
                        for date in date_booked:
                            if "28 Feb" in date.text:
                                print(date.text)

                                # date.find_element(By.TAG_NAME,"button").click()
                                break
                break
        break
#REDIRECTING FROM TRAIN RESULT PAGE WITHOUT BOOKING
train_redirect=driver.find_element(By.CSS_SELECTOR, "div.mainContainer>div a[href='/trains']")
train_redirect.click()
#SELECTING PNR STATUS
extra_view=driver.find_elements(By.CSS_SELECTOR,"div[data-testid='submenu-container']>div>div>div")
for extra in extra_view:
    if "PNR" in extra.text:
        extra.click()
        pnr_number=driver.find_element(By.CSS_SELECTOR,"input[type='tel']")
        pnr_number.click()
        pnr_number.send_keys("1234567890")
        pnr_search=driver.find_element(By.XPATH,"//button[text()='Check PNR Status']")
        pnr_search.click()
        time.sleep(5)
        invalid=driver.find_element(By.XPATH,"//p[text()='PNR No. is not valid']").text
        assert "not valid" in invalid
        print("Success")
        break
driver.find_element(By.CSS_SELECTOR,"div.mainContainer>div a[href='/trains']").click()
time.sleep(6)
#SELECTING RUNNING LIVE STATUS
extra_view1=driver.find_elements(By.CSS_SELECTOR,"div[data-testid='submenu-container']>div>div>div")
for extra1 in extra_view1:
    if "Running" in extra1.text:
        extra1.click()
        time.sleep(3)
        train_number=driver.find_element(By.XPATH,"//input[@type='search']")
        train_number.click()
        time.sleep(2)
        train_number.send_keys("12301")
        time.sleep(15)
        suggestion=driver.find_element(By.CSS_SELECTOR,"div.seoAutocompleterDesktop_suggestionsBox__puLgh")
        suggestion.click()
        train_status=driver.find_element(By.XPATH,"//button[text()='Check Live Status']")
        train_status.click()
        time.sleep(6)
        break
time.sleep(5)



