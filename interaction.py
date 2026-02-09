
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach",True)
url = "https://en.wikipedia.org/wiki/Main_Page"
driver = webdriver.Chrome(options=chrome_options)
driver.get(url)
driver.maximize_window()

active_editors = driver.find_element(by=By.CSS_SELECTOR , value='#articlecount ul li a')
print(active_editors.text)

search = driver.find_element(by=By.NAME , value='search')
search.send_keys("Viking Thighs")
search.send_keys(Keys.RETURN)

