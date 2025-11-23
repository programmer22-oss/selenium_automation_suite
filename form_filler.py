from selenium.webdriver.common.by import By
from utils import get_driver
import time

driver = get_driver()
driver.get("https://www.w3schools.com/html/html_forms.asp")

driver.find_element(By.ID, "fname").send_keys("Prathamesh")
driver.find_element(By.ID, "lname").send_keys("Patil")

driver.find_element(By.XPATH, "//button").click()

print("Form filled successfully!")
time.sleep(2)
driver.quit()
