from config import Config


def main():

    print()

    print("Employee Onboarding Automation")

    print("-" * 40)

    print("Company :", Config.COMPANY_NAME)

    print("Spreadsheet :", Config.GOOGLE_SHEET_ID)

    print("Employee Sheet :", Config.EMPLOYEE_SHEET)

    print()


if __name__ == "__main__":
    main()