from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time
import pandas as pd

CHROMEDRIVER_PATH = "C:\\Users\\91932\\Downloads\\chromedriver-win64\\chromedriver-win64\\chromedriver.exe"

options = Options()
options.add_argument("--start-maximized")
options.add_argument("--disable-blink-features=AutomationControlled")

driver = webdriver.Chrome(service=Service(CHROMEDRIVER_PATH), options=options)

search_query = "laptop"
driver.get(f"https://www.amazon.in/s?k={search_query}")
time.sleep(5)  # let page load

# Scroll multiple times to load more products
for _ in range(3):
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(3)

product_blocks = driver.find_elements(By.XPATH, '//div[@data-component-type="s-search-result"]')

# Debug: Log how many products were found
print(f"Found {len(product_blocks)} product blocks.")

products = []

for product in product_blocks:
    try:
        # Look for Sponsored label anywhere in the product block
        if "Sponsored" in product.text:
            title_elem = product.find_element(By.XPATH, './/span[@class="a-size-medium a-color-base a-text-normal"]')
            price_elem = product.find_element(By.XPATH, './/span[@class="a-price-whole"]')

            title = title_elem.text
            price = price_elem.text if price_elem else "N/A"

            products.append({
                "title": title,
                "price": price,
                "sponsored": True
            })
    except Exception as e:
        # Skip any item that throws
        continue

driver.quit()

df = pd.DataFrame(products)
print(df.head())

# Save to CSV
df.to_csv("sponsored_products.csv", index=False)
