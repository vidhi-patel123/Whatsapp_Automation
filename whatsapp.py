from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import time

driver = webdriver.Chrome()
service = Service(r"E:\Whatsapp Automation\chromedriver.exe")
service = webdriver.Chrome(service=service)

driver.get("https://web.whatsapp.com/")

input("Please scan the QR code and press any key to continue..")

time.sleep(5)

PP = driver.find_element(By.CSS_SELECTOR, "span[title='Prince Patel']")
PP.click()

testinput = driver.find_element(By.XPATH, "/html/body/div[1]/div/div/div/div/div[3]/div/div[4]/div/footer/div[1]/div/span/div/div/div/div[3]/div[1]/p")
testinput.send_keys("Hello, this is a test message from Selenium!")
testinput.send_keys(Keys.RETURN)
