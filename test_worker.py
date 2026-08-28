#implement a backgrond task that will pull data from the backend API endpoint
#this can be implemented in two ways 
#1. using celery in combination with redis or google pub\sub or RabbitMQ
#2. using scheduled tasks with APschceduler

#import logging module
import logging
logger = logging.getLogger(__name__)
#import config file to handle env varibles
from config.config import Settings


#initialize the settings
settings =Settings()

#inplementation of the background task using apscheduler

#1. define the backgound task(can be sync or async)
async def my_scheduled_task():
    logger.error("Scheduled task is running...")


