import os

from dotenv import load_dotenv

load_dotenv()


URL_PROD = "https://www.automationexercise.com"

SLOW_MO = int(os.getenv("SLOW_MO", "500"))