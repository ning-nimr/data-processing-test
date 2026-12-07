# Data Processing Module

A Python module for processing customer data, sales analytics, and reporting.

## Features

- Load customer data from SQLite database
- Fetch orders by customer ID
- Calculate total customer spending
- Generate spending reports
- Process sales data from CSV files
- Validate email addresses
- Export reports to CSV

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```python
from data_processing.processor import load_customers, generate_report

customers = load_customers("app.db")
report = generate_report(customers, "app.db")
export_report_to_csv(report, "report.csv")
```

## Requirements

- Python 3.8+
