from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
from dotenv import load_dotenv
import os
import time

load_dotenv()
EMAIL = os.getenv("EMAIL")
PASSWORD = os.getenv("PASSWORD")

CATEGORIES = ["python", "data-science", "mysql", "linux"]

def setup_driver():
    options = Options()
    options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    return driver

def login(driver):
    driver.get("https://labex.io/login")
    time.sleep(15)
    driver.find_element(By.ID, "input-email").send_keys(EMAIL)
    driver.find_element(By.ID, "input-password").send_keys(PASSWORD)
    driver.find_element(By.XPATH, "//button[@type='submit']").click()
    time.sleep(15)

def scrape_category(driver, category):
    filename = f"{category}_projects.txt"

    if os.path.exists(filename):
        print(f"{category} already scraped, loading from file...")
        with open(filename, "r") as f:
            titles = [line.split(". ", 1)[1].strip() for line in f.readlines()]
        return titles

    driver.get(f"https://labex.io/projects/category/{category}")
    time.sleep(20)

    WebDriverWait(driver, 30).until(
        EC.presence_of_element_located((By.TAG_NAME, "h3"))
    )

    all_titles = []
    page = 1

    while True:
        soup = BeautifulSoup(driver.page_source, "html.parser")
        titles = [t.text.strip() for t in soup.find_all("h3")]

        # stop if we see titles we already have (means we looped back)
        if all(title in all_titles for title in titles):
            print(f"{category} — Last page detected, stopping")
            break

        all_titles.extend(titles)
        print(f"{category} — Page {page} done — {len(titles)} titles found")

        try:
            next_button = driver.find_element(By.XPATH, "//span[@aria-label='Next']")
            next_button.click()
            time.sleep(3)
            page += 1
        except:
            print(f"{category} — No more pages")
            break

    with open(filename, "w") as f:
        for i, title in enumerate(all_titles, 1):
            f.write(f"{i}. {title}\n")

    print(f"Saved {len(all_titles)} titles to {filename}")
    return all_titles

# --- MAIN ---
driver = setup_driver()
login(driver)

all_categories = {}
master_seen = set()
master_list = []

for category in CATEGORIES:
    titles = scrape_category(driver, category)
    all_categories[category] = titles

    for title in titles:
        if title not in master_seen:
            master_seen.add(title)
            master_list.append(title)

# save master list
with open("all_projects.txt", "w") as f:
    for category in CATEGORIES:
        f.write(f"\n{'='*40}\n")
        f.write(f"{category.upper()} PROJECTS\n")
        f.write(f"{'='*40}\n")
        for i, title in enumerate(all_categories[category], 1):
            # note if this title appears in other categories
            other = [c for c in CATEGORIES if c != category and title in all_categories[c]]
            if other:
                f.write(f"{i}. {title} (also in: {', '.join(other)})\n")
            else:
                f.write(f"{i}. {title}\n")

    # master unique list at the bottom
    f.write(f"\n{'='*40}\n")
    f.write(f"MASTER LIST ({len(master_list)} unique projects)\n")
    f.write(f"{'='*40}\n")
    for i, title in enumerate(master_list, 1):
        f.write(f"{i}. {title}\n")

print(f"all_projects.txt saved")

driver.quit()