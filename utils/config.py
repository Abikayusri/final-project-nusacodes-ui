import os

from dotenv import load_dotenv

load_dotenv()


URL_PROD = "https://www.automationexercise.com"
URL_DEV = "https://www.dev-automationexercise.com"
URL_STAGING = "https://www.staging-automationexercise.com"

SLOW_MO = int(os.getenv("SLOW_MO", "500"))