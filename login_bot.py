from selenium.webdriver.common.by import By
from utils import get_driver
import time

driver = get_driver()
driver.get("https://example.com/login")

# Enter username
driver.find_element(By.ID, "username").send_keys("your_username")

# Enter password
driver.find_element(By.ID, "password").send_keys("your_password")

# Click login
driver.find_element(By.ID, "login-btn").click()

time.sleep(3)
print("Login completed!")
driver.quit()
