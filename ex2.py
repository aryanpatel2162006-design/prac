from selenium import webdriver
from selenium.webdriver.common.by import By
import requests
import time
import random
from selenium.webdriver.edge.service import Service

universities = {
    "Anand Agricultural University": "https://www.iitr.ac.in/",

}

serv_obj = Service(r"D:\sem_7\edgedriver_win64\msedgedriver.exe")

# Launch Edge Browser
driver = webdriver.Edge(service=serv_obj)
driver.maximize_window()

for university, url in universities.items():

    print("\n================================")
    print(university)
    print("================================")
    total_images = 0

    # 1. Home page loading time
    start = time.time()

    
    driver.get(url)
    load_time = time.time() - start

    print("Home Page Load Time:",
              round(load_time, 2), "seconds")
    images = driver.find_elements(
            By.TAG_NAME, "img"
        )
    image_count = len(images)
    total_images += image_count
    print("Total Images:", total_images)

   
    

    # 2. Find links
    links = driver.find_elements(By.TAG_NAME, "a")

    broken_links = 0

    # Check only first 20 links -> MUCH FASTER
    for link in links:

        href = link.get_attribute("href")

        if not href or not href.startswith("http"):
            continue

        try:
            response = requests.head(
                href,
                timeout=2,
                allow_redirects=True
            )

            if response.status_code >= 400:
                broken_links += 1

        except:
            broken_links += 1

    print("Total Links:", len(links))
    print("Broken Links Checked:", min(20, len(links)))
    print("Total Broken Links:", broken_links)

    # 3. Select internal pages
    page_links = []

    for link in links:

        href = link.get_attribute("href")

        if href and href.startswith(url):
            page_links.append(href)

    page_links = list(set(page_links))

    # Select only 3 random pages instead of 5
    selected_pages = random.sample(
        page_links,
        min(3, len(page_links))
    )

    # 4. Test pages
    total_time = 0

    for page in selected_pages:

        try:

            start = time.time()
            driver.get(page)
            page_time = time.time() - start

            

            

            total_time += page_time

            print("\nPage:", page)
            print("Load Time:", round(page_time, 2), "seconds")
            print("Image Tags:", image_count)

        except:
            print("Error:", page)

    # 5. Average loading time
    if selected_pages:
        average_time = total_time / len(selected_pages)

        print("\nAverage Load Time:",
              round(average_time, 2), "seconds")


driver.quit()