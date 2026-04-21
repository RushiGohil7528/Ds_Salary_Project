from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import time
import pandas as pd


def get_jobs(keyword, num_jobs, verbose, slp_time=5):

    options = webdriver.ChromeOptions()
    # options.add_argument("--headless")  # uncomment if you want no browser

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    driver.set_window_size(1120, 1000)

    url = f"https://www.glassdoor.com/Job/jobs.htm?sc.keyword={keyword}"
    driver.get(url)

    jobs = []

    while len(jobs) < num_jobs:
        time.sleep(slp_time)

        job_buttons = driver.find_elements(By.CLASS_NAME, "jobCard")

        for job_button in job_buttons:

            if len(jobs) >= num_jobs:
                break

            try:
                job_button.click()
                time.sleep(2)

                job_title = driver.find_element(By.CSS_SELECTOR, "h2").text

                try:
                    company = driver.find_element(By.CSS_SELECTOR, ".EmployerProfile_compactEmployerName__9MGcV").text
                except:
                    company = "N/A"

                try:
                    location = driver.find_element(By.CSS_SELECTOR, ".JobDetails_location__mSg5h").text
                except:
                    location = "N/A"

                try:
                    description = driver.find_element(By.CSS_SELECTOR, ".JobDetails_jobDescription__uW_fK").text
                except:
                    description = "N/A"

                if verbose:
                    print(f"{job_title} | {company} | {location}")

                jobs.append({
                    "Job Title": job_title,
                    "Company": company,
                    "Location": location,
                    "Description": description
                })

            except Exception as e:
                continue

        # Try next page
        try:
            next_btn = driver.find_element(By.XPATH, "//button[@aria-label='Next']")
            next_btn.click()
        except:
            print("No more pages")
            break

    driver.quit()
    return pd.DataFrame(jobs)