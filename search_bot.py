from selenium.webdriver.common.by import By
from utils import get_driver
import time

driver = get_driver()
driver.get("https://google.com")

search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("Python jobs near me")
search_box.submit()

time.sleep(3)
driver.save_screenshot("output/google_search.png")

print("Search completed and screenshot saved.")
driver.quit()
