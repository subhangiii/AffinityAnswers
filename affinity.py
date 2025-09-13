from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import csv

# URL for OLX search results
URL = "https://www.olx.in/items/q-car-cover"

def scrape_olx(url):
    # Setup Chrome WebDriver
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")   # run in background
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.get(url)
    time.sleep(5)  # wait for JS to load

    results = []

    # Find listing cards
    items = driver.find_elements(By.CSS_SELECTOR, "li._214d0a8")

    for item in items:
        try:
            title = item.find_element(By.CSS_SELECTOR, "._2tW1I").text
        except:
            title = "N/A"
        try:
            price = item.find_element(By.CSS_SELECTOR, "._89yzn").text
        except:
            price = "N/A"
        try:
            location = item.find_element(By.CSS_SELECTOR, "._2Vp0i").text
        except:
            location = "N/A"
        try:
            link = item.find_element(By.TAG_NAME, "a").get_attribute("href")
        except:
            link = "N/A"

        results.append([title, price, location, link])

    driver.quit()
    return results

if __name__ == "__main__":
    data = scrape_olx(URL)

    # Save results to CSV
    with open("olx_car_cover.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Title", "Price", "Location", "Link"])
        writer.writerows(data)

    print(f"Scraped {len(data)} results. Saved to olx_car_cover.csv")
