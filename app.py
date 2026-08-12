import requests
from bs4 import BeautifulSoup

URL = "https://www.cameroonjobs.net/jobpagination.php?page=1"

response = requests.get(URL)

fufu = BeautifulSoup(response.text, 'html.parser')

job_container = fufu.find_all("div", class_="attachment-block")

scraped_jobs = []

for job in job_container:
    # Initialize an empty job_post
    job_post = {}

    # Get job title
    title_tag = job.find("h4", class_="attachment-heading").a

    job_post["title"] = title_tag.text.strip()

    # Salary range
    job_post["salary"] = job.find("span", class_="attachment-heading").text.strip().split("Salary Range : ")[-1]

    # Get location
    location_tag = job.find("span", class_="fa fa-gear text-grey").text.strip().split("|")
    job_post['city'] = location_tag[0].strip()
    job_post['region'] = location_tag[1].strip()

    # Get job description
    description_tag = job.find("p").text.strip().split("|")
    job_post["type"] = description_tag[0].strip()
    job_post["category"] = description_tag[2].strip()
    job_post["position"] = description_tag[4].strip()
    job_post["deadline"] = description_tag[6].strip()
    job_post["posted_on"] = description_tag[7].strip()
    scraped_jobs.append(job_post)

print(scraped_jobs)

# print(f"Found: {len(job_container)} jobs")