import gspread

from auth.auth import authenticate
from config import Config


class SheetsService:
    """Handles all Google Sheets operations."""

    def __init__(self):
        credentials = authenticate()
        self.client = gspread.authorize(credentials)
        self.spreadsheet = self.client.open_by_key(Config.GOOGLE_SHEET_ID)

    def get_worksheet(self, sheet_name):
        """Return a worksheet by name."""
        return self.spreadsheet.worksheet(sheet_name)

    def get_all_records(self, sheet_name):
        """Return all rows as dictionaries."""
        worksheet = self.get_worksheet(sheet_name)
        return worksheet.get_all_records()

    def get_all_values(self, sheet_name):
        """Return every cell in the worksheet."""
        worksheet = self.get_worksheet(sheet_name)
        return worksheet.get_all_values()