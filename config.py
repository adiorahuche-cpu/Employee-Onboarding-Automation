from pathlib import Path
import os

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")


class Config:

    COMPANY_NAME = os.getenv("COMPANY_NAME")

    HR_EMAIL = os.getenv("HR_EMAIL")

    GOOGLE_SHEET_ID = os.getenv("GOOGLE_SHEET_ID")

    FORM_RESPONSES_SHEET = os.getenv("FORM_RESPONSES_SHEET")

    EMPLOYEE_SHEET = os.getenv("EMPLOYEE_SHEET")

    RESPONSES_SHEET = os.getenv("RESPONSES_SHEET")

    LOGS_SHEET = os.getenv("LOGS_SHEET")

    SETTINGS_SHEET = os.getenv("SETTINGS_SHEET")

    PARENT_FOLDER_ID = os.getenv("PARENT_FOLDER_ID")