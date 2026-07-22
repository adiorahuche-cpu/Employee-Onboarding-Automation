from config import Config
from drive.drive_service import DriveService


class FolderManager:

    def __init__(self):
        self.drive = DriveService().get_service()

    def create_employee_folder(self, employee):

        folder_name = (
            f"{employee.full_name} - "
            f"{employee.designation_role} - "
            f"{employee.location}"
        )

        metadata = {
            "name": folder_name,
            "mimeType": "application/vnd.google-apps.folder",
            "parents": [Config.PARENT_FOLDER_ID],
        }

        folder = (
            self.drive.files()
            .create(body=metadata, fields="id,name")
            .execute()
        )

        return folder