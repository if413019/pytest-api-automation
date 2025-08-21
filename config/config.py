import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    BASE_URL = os.getenv('BASE_URL', 'https://jsonplaceholder.typicode.com')
    API_TIMEOUT = int(os.getenv('API_TIMEOUT', 30))
    RETRY_COUNT = int(os.getenv('RETRY_COUNT', 3))
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')

config = Config()