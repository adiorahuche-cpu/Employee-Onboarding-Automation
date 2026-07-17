from config import Config
from sheets.sheets_service import SheetsService


def main():
    print("\nConnecting to Google Sheets...\n")

    service = SheetsService()

    rows = service.get_all_values(Config.FORM_RESPONSES_SHEET)

    print(f"Connected successfully!")
    print(f"Found {len(rows)} rows.\n")

    print("First five rows:\n")

    for row in rows[:5]:
        print(row)


if __name__ == "__main__":
    main()