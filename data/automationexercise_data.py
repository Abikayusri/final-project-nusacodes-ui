import os

from dotenv import load_dotenv

load_dotenv()

VALID_NAME = os.environ["AE_NAME"]
VALID_EMAIL = os.environ["AE_EMAIL"]
VALID_PASSWORD = os.environ["AE_PASSWORD"]
UNREGISTERED_EMAIL = "unregistered_final_project@mailinator.com"
WRONG_PASSWORD = "PasswordSalah123!"

LOGIN_DATA = {
    "valid_user": {
        "name": VALID_NAME,
        "email": VALID_EMAIL,
        "password": VALID_PASSWORD,
    },
    "valid_email_invalid_password": {
        "email": VALID_EMAIL,
        "password": WRONG_PASSWORD,
    },
    "unregistered_email": {
        "email": UNREGISTERED_EMAIL,
        "password": VALID_PASSWORD,
    },
    "invalid_email_invalid_password": {
        "email": UNREGISTERED_EMAIL,
        "password": WRONG_PASSWORD,
    },
    "empty_fields": {
        "email": "",
        "password": "",
    },
}

SEARCH_DATA = {
    "existing_product": "Blue Top",
    "unknown_product": "xyzqwe123",
}
