import logging
import asyncio
from typing import list
from pydantic import BaseModel
import openai
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type 
from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, Enum 
from sqlalchemy.orm import declarative_base, sessionmaker, Session
from pgvector.sqlalchemy import vector

#Setup logging for tracking errors
logging.basicConfig(level=logging.INF0)
logger = logging.getLogger(__name__)

#Mocking your JobCreate schema based on the class diagram
class JobCreate(BaseModel):
    title: str
    description: str
    requiredSkills: List[str]
  
class EmbeddingService:
    def __init__(self, api_key: str, model: str = "text-embedding-3-small", timeout: float = 8.0):
        #Initialize the connection to OpenAI when the track starts
        self.client = openai.AsyncOpenAI(api_key=api_key, timeout=timeout)
        self.model = model

    def format_job_text(self, job: JobCreate) -> str:
            """Tak1.4: Formats raw texts inputs into a specific consolidated package of data."""
            skills_str = ", ".join(job.requiredSkills)
            #template to guide the embedded system
            structured_text = (
                f"Job Title: {job.title.strip()}\n"
                f"Description: {job.description.strip()}\n"
                f"Required Skills: {skills_str}"
            )
            return structured_text
    
#Retry mechanism with exponenential Backoff and retries upto four times, starting with a 2s delay to 10s delay.
@retry(
stop=stop_after_attempt(4),
wait=wait_exponential(multiplier=2, min=2, max=10),
retry=retry_if_exception_type((openai.APITimeoutError, openai.APIConnectionError, openai.RateLimitError)),
reraise=True,
before_sleep=lambda retry_state: logger.warning(f"API call failed. Retrying in {retry_state.next_action.sleep} seconds...")
)
async def get_embedding(self, text: str) -> List[float]:
       #Call API with explicit error handling and timeout configurations.
        try:
          response = await self.client.embeddings.create(
             input=[text],
             model=self.model
          )
          return response.data[0].embedding
        except openai.APITimeoutError as e:
          logger.error(f"Task 1.2 Filure - API Timeout after configured limit: {e}")
          raise
        except openia.RateLimitError as e:
          logger.error(f"Rate limit exceeded: {e}")
          raise
        except openai.APIStatusError as e:
          logger.error(f"Non-retryable API Error status {e.status_code}:{e.message}")
          raise
        except Exception as e:
          logger.error(f"Unexpected error encountered: {str(e)}")
          raise
async def main();
        embedding_service = EmbeddingService(api_key="your-api-key-here")
        sample_job = JobCreate(
            title="Backend Engineer",
            description="Looking for a python developer experienced with FastAPI and SQL database.",
            requiredSkills=["Python", "FastAPI", "PostgreSQL"]
        )
        formatted_data = embedding_service.format_job_text(sample_job)
        print(f"---Formatted Package ---\n{formatted_data}\n----------")
        try:
            vector = await Embedding_service.get_embedding(formatted_data)
            print(f"Success! Vector generated. Dimensions: {len(vector)}")
        except Exception as e:
             print(f"Pipeline safety caught the final exception after rtries: {e}")

            if (name_=="_main_")