from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach",True)
url = "https://www.amazon.com"
driver = webdriver.Chrome(options=chrome_options)
driver.get(url)
wait = WebDriverWait(driver, 10)
continue_button = wait.until(
    EC.element_to_be_clickable(
        # (By.XPATH, "//button[normalize-space()='Continue shopping']")
        (By.XPATH, '/html/body/div/div[1]/div[3]/div/div/form/div/div/span/span/button')

    )
)
