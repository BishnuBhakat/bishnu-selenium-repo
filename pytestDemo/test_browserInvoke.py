
def test_browser_invoke(browser_invoke):
    driver=browser_invoke
    driver.get("https://www.google.com")
    print(driver.title)
    input("Press enter to close the browser")
    driver.quit()