import os
import json
from typing import List
import requests
from bs4 import BeautifulSoup
from Crypto.Hash import SHA256

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36'
}
URL = "https://unjobs.org/duty_stations/cameroon"

# Initialize job_posts db
JOB_POSTS_DB = "jobs.json"

def scrape_cameroon_jobs():
    """
    Scrapes job postings from UNjobs.org for Cameroon.
    
    Args:
        None
    
    Returns:
        None
        
    Example:
        
        await scrape_cameroon_jobs()
    
    """
    try:
        # Load existing job posts from db
        existing_job_posts: List[dict] = read_jobs_from_db()
        print(f"Loaded {len(existing_job_posts)} existing job posts.")
        
        response = requests.get(URL, headers=HEADERS)

        soup = BeautifulSoup(response.text, 'html.parser')

        # Find all divs with job class
        jobs = soup.find_all('div', class_='job')

        print(f"Found {len(jobs)} job postings.")

        # Create a list to store job details
        job_details = []

        # Extract details from each job listing
        for job in jobs:
            # Try to find the job title
            title = job.find('a', class_='jtitle')
            title_text = title.text.strip() if title else "Not found"

            # Check if the job title_text is None so we can skip to the next job
            if title_text == "Not found":
                continue
            
            # Get job URL
            job_url = title['href']

            # Try to find the organization
            org = job.find('br').next_sibling.strip() if job.find('br') else "Not found"
            
            # Try to find the closing date
            date = job.find('time', class_='upd timeago')
            date_text = date['datetime'] if date and 'datetime' in date.attrs else "Not found"

            # Get job content
            job_content = get_job_content(job_url)

            # Create job content digest
            job_digest = create_diget(job_content)

            # Skip if job is already in db
            if any(job['content_digest'] == job_digest for job in existing_job_posts):
                print(f"✓ Job {title_text} is already in db.")
                continue

            # Add job to job details
            job_details.append({
                'title': title_text,
                'url': job_url,
                'organization': org,
                'closing_date': date_text,
                'content': job_content,
                'content_digest': job_digest
            })

        # Check if job_details is empty
        if len(job_details) > 0:
            save_jobs_to_db(job_details)
            print(f"Data saved to {JOB_POSTS_DB}")
        else:
            print(f"No new jobs found")
    except Exception as e:
        print(e)

# Get full job content from job url
def get_job_content(job_url):
    """
    Gets full job content from job url.
    """
    try:
        response = requests.get(job_url, headers=HEADERS)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        job_content = soup.find('div', class_="row")
        return job_content.text
    except Exception as e:
        print(e)

# Create a diget of the job content for deduplication
def create_diget(job_content):
    """
    Creates a diget of the job content for deduplication.
    """
    try:
        hash = SHA256.new(job_content.encode('utf-8'))
        return hash.hexdigest()
    except Exception as e:
        print(e)

# Read jobs from db
def read_jobs_from_db():
    """
    Reads jobs from db.
    """
    try:
        if not os.path.exists(JOB_POSTS_DB):
            save_jobs_to_db([])
            return []
        with open(JOB_POSTS_DB, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(e)

# Save jobs to db
def save_jobs_to_db(data: List[dict]):
    """
    Save jobs to db.
    """
    try:
        print(f"Writing {len(data)} jobs to {JOB_POSTS_DB}...")
        with open(JOB_POSTS_DB, 'w', encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        print(f"✓ Data saved to {JOB_POSTS_DB}")
    except Exception as e:
        print(e)

# Call the function to scrape the jobs
scrape_cameroon_jobs()

# if __name__ == "__main__":
#     scrape_cameroon_jobs()