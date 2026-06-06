# Largest Banks ETL Pipeline

## Project Overview

This project demonstrates an ETL (Extract, Transform, Load) pipeline built with Python.

The pipeline extracts data about the world's largest banks from a Wikipedia archive page, transforms the market capitalization values into multiple currencies, and loads the processed data into both CSV and SQLite database formats.

## Technologies Used

* Python
* Pandas
* NumPy
* Requests
* BeautifulSoup
* SQLite3

## ETL Process

### Extract

* Scrapes bank names and market capitalization values from a Wikipedia archived page.

### Transform

* Reads exchange rates from a CSV file.
* Converts market capitalization from USD to:

  * GBP
  * EUR
  * INR

### Load

* Saves processed data into:

  * CSV file
  * SQLite database

### Logging

* Logs every ETL stage into a text log file.

## Example SQL Queries

```sql
SELECT * FROM Largest_banks;

SELECT AVG(MC_GBP_Billion)
FROM Largest_banks;

SELECT Name
FROM Largest_banks
LIMIT 5;
```

## How to Run

```bash
pip install -r requirements.txt
python etl_project.py
```

## Project Structure

```text
Largest-Banks-ETL/
│
├── etl_project.py
├── exchange_rate.csv
├── Largest_banks_data.csv
├── Banks.db
├── code_log.txt
├── requirements.txt
└── README.md
```

## Author

Ahmed
