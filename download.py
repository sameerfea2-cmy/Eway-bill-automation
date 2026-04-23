import pandas as pd
import os
import time
import base64
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

# Excel file read karo
file_path = "Bills Manufacturing.xlsx"
df = pd.read_excel(file_path)

# PDF save folder banao
download_folder = os.path.abspath("Downloaded_PDFs")
os.makedirs(download_folder, exist_ok=True)

# Chrome setup
chrome_options = Options()
chrome_options.add_argument("--headless=new")
chrome_options.add_argument("--disable-gpu")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)

# Har invoice ke liye loop
for index, row in df.iterrows():

    file_name = str(row["Invoice Number"]).replace("/", "-")
    url = row["Transfer URL"]

    print("Processing:", file_name)

    driver.get(url)
    time.sleep(4)

    pdf = driver.execute_cdp_cmd("Page.printToPDF", {"printBackground": True})

    pdf_path = os.path.join(download_folder, file_name + ".pdf")

    with open(pdf_path, "wb") as f:
        f.write(base64.b64decode(pdf['data']))

    print("Saved:", file_name)

driver.quit()

print("All invoices downloaded successfully")