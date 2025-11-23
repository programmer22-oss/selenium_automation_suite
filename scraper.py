from selenium.webdriver.common.by import By
from utils import get_driver
import pandas as pd
import time

driver = get_driver()
driver.get("https://quotes.toscrape.com")

quotes = driver.find_elements(By.CLASS_NAME, "text")
authors = driver.find_elements(By.CLASS_NAME, "author")

data = []

for q, a in zip(quotes, authors):
    data.append({
        "quote": q.text,
        "author": a.text
    })

df = pd.DataFrame(data)
df.to_csv("output/scraped_data.csv", index=False)

print("Scraping completed successfully!")
driver.quit()
