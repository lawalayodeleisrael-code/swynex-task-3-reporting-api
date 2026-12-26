# SWYNEX Task 3 - Expose Reporting API

## Overview
Built a Reporting API that exposes summary by customer from practice-data.csv.
Part of SWYNEX Python Developer Internship - Curriculum V2.

## What it does
- GET / - Health check, shows API is running
- GET /summary?customer=<name> - Returns summary for that customer:
  total_invoices, total_amount, paid_invoices, unpaid_invoices, paid_amount, unpaid_amount

## Error Handling
- 400 - Missing customer parameter: /summary without customer
- 404 - Customer not found: /summary?customer=UnknownName

## How to Run
pip install -r requirements.txt
python app.py
Then open: http://127.0.0.1:5000/summary?customer=Acme Ltd

## Workflow
Original CSV -> Flask API (app.py) -> JSON Response

## Tech
Python, Flask, CSV
