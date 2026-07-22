from drive.folder_manager import FolderManager
from models.employee import Employee


def main():

    employee = Employee(
        timestamp="",
        full_name="John Doe",
        email="john@example.com",
        gender="Male",
        designation_role="Software Engineer",
        location="Lagos",
    )

    folder = FolderManager().create_employee_folder(employee)

    print("\nFolder created successfully!\n")
    print(folder)


if __name__ == "__main__":
    main()