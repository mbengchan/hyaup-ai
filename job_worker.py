from contextlib import asynccontextmanager
import logging
from fastapi import FastAPI
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from test_worker import my_scheduled_task
from main import scrape_cameroon_jobs
from main import read_jobs_from_db
import json
from openai import OpenAI



#configure logging to see our application startings
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

#manage the scheduler lifetime using the fast api event loop
@asynccontextmanager
async def lifespan(app: FastAPI):

    #initialize the scheduler on fastAPI event loop
    scheduler = AsyncIOScheduler()

    #add a recurring job (e.g., every 10 seconds)
    scheduler.add_job(my_scheduled_task, 'interval', seconds=10, id='my_first_job')

    #start the scheduler
    scheduler.start()
    logging.info("APScheduler started successfully.")

    yield #the fastAPI application runs while suspended here

    #shutdown the scheduler when the application is shutting down
    scheduler.shutdown()
    logging.info("APScheduler shutdown successfully.")

#initialize the FastAPI application
app = FastAPI(lifespan=lifespan)

#extract jobs needed for embedding
jobs = read_jobs_from_db()

print(f"Found {len(jobs)} jobs.")


# --- STEP 2: EXTRACT DATA FIELDS ---
for job in jobs:
    title = job.get('title')
    org = job.get('organization')
    closing_date = job.get('closing_date')
    content = job.get('content', '')
    url = job.get('url')
    job_id = job.get('content_digest') 
    
    # 2. Combine the extracted fields into one clean string text block
    text_to_embed = f"Job Title: {title}. Company: {org}. Description: {content}."



# Initialize the GenAI client (Make sure your API key is in your environment variables)
worker = OpenAI() 



        # TRIGGER VECTOR GENERATION FOR NEW JOBS ---
        if "embedding" in job:
            continue  # Skip if this job already has a vector
            



