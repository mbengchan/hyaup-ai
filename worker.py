import time

from main import scrape_cameroon_jobs
from fastapi import
#worker loop

def worker():

    print("worker started.")


while True:

    print("worker is checking for new jobs...")

    worker()

#get new jobs
    jobs = scrape_cameroon_jobs()
     print(f"found{len(jobs)}jobs.")
time.sleep(60)

#extract field needed for embedding
for job in jobs:
    title=job.get("title",'a' ,class_=jtitle)
    org=job.get("org",'br')
    content=job.get("content", job_url)
    
    job_text =(f"{title}{organisation}{content}")

    print(job_text)