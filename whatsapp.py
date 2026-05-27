from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Open Chrome automatically
driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

# Open WhatsApp
driver.get("https://web.whatsapp.com")

# Wait for QR scan
input("Scan QR Code and press Enter...")

time.sleep(10)

# Open contact
PP = driver.find_element(By.XPATH, "//span[@title='Prince Patel']")
PP.click()

time.sleep(3)

# Message box
message_box = driver.find_element(
    By.XPATH,
    '//div[@contenteditable="true"][@data-tab="10"]'
)

# Send message
message_box.send_keys("Hello from Selenium!")
message_box.send_keys(Keys.RETURN)

print("Message Sent Successfully")

input("Press Enter to close browser...")