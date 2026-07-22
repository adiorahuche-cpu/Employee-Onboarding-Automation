from googleapiclient.discovery import build

from auth.auth import authenticate


class DriveService:
    """Provides authenticated access to Google Drive."""

    def __init__(self):
        credentials = authenticate()
        self.service = build("drive", "v3", credentials=credentials)

    def get_service(self):
        return self.service