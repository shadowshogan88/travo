# Ticket Parser

Simple Django app to extract key fields from airline ticket text blocks.

## Features
- Paste ticket text in a textarea
- Extracts TKT, NAME, ISSUED, CARRIER, IATA, EQUIV BDT, TOTAL BDT, ROUTE
- Displays extracted data in editable input fields

## Run locally
```bash
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.
