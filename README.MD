Onboarding-Automation/
│
├── .venv/
├── main.py
├── config.py
├── requirements.txt
├── .env
├── README.md
│
├── auth/
├── drive/
├── sheets/
├── email/
├── validation/
├── utils/
├── logs/
└── credentials/

| Package                  | Purpose               |
| ------------------------ | --------------------- |
| google-api-python-client | Google APIs           |
| google-auth              | Authentication        |
| google-auth-oauthlib     | Google sign-in        |
| google-auth-httplib2     | API transport         |
| gspread                  | Google Sheets         |
| gspread-dataframe        | Sheets ↔ pandas       |
| python-dotenv            | Environment variables |
| pandas                   | Data handling         |
| openpyxl                 | Excel support         |
| requests                 | HTTP requests         |

| Sheet                | Purpose                                                                   |
| -------------------- | ------------------------------------------------------------------------- |
| **Form Responses 1** | Raw Google Form submissions (never edited manually)                       |
| **Employee**         | Master employee onboarding dashboard                                      |
| **Responses**        | Processed data for the application (optional, depending on your workflow) |
| **logs**             | Application logs and audit trail                                          |
| **settings**         | Configuration (folder IDs, HR email, company name, etc.)                  |
