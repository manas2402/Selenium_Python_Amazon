from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver. Chrome()
query = "laptop"
for i in range(1, 20):
    driver.get(f"http://www.amazon.in/s?k={query}&page={i}&crid=234WC15ZUST3N&sprefix=lap%2Caps%2C432&ref=nb_sb_noss_2")
    driver.window.maximize()
    elems = driver.find_elements(By.CLASS_NAME, "puis-card-container")
    print(f"{len(elems)} items found")
    for elem in elems:
        print(elem.text)
    # print(elem.get_attribute("outerHTML"))
    # print(elem.text)

    time.sleep(2)
driver.close()