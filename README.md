@"
# Python cache
__pycache__/
*.pyc
*.pyo
*.pyd

# Virtual environment
venv/
env/

# Logs
logs/
*.log

# Output files
*.csv
*.json

# Coverage files
.coverage
htmlcov/

# VS Code settings
.vscode/

# OS files
.DS_Store
Thumbs.db
"@ > .gitignore

@"
# Customer Order Analytics & Loyalty Classification Engine

## 📌 Project Overview

This project processes customer and order data to generate insights and classify customers into loyalty segments.

Built using Python with modular design, logging, and unit testing.

---

## 🎯 Features

- Load customer and order datasets
- Validate and filter order data
- Aggregate customer metrics
- Loyalty classification (Platinum, Gold, Silver, Bronze)
- Customer activity status detection
- Generate reports (CSV & JSON)
- Logging for system events and errors
- Unit testing with coverage

---

## 📂 Project Structure

project/
│── data/
│   ├── customers.csv
│   ├── orders.csv
│
│── src/
│   ├── loader.py
│   ├── order_processor.py
│   ├── loyalty_engine.py
│   ├── reporter.py
│   └── main.py
│
│── tests/
│   ├── test_order_processor.py
│   ├── test_loyalty_engine.py
│
│── logs/
│   └── analytics.log
│
│── customer_loyalty_report.csv
│── analytics_summary.json
│── README.md
│── .gitignore

-----

## ⚙️ Processing Rules

### Order Filtering

- Only orders from May 2024
- Ignore invalid dates
- Ignore negative amounts
- Only DELIVERED orders considered

---

### Aggregation

For each customer:

- total_orders
- total_spent
- average_order_value

---

### Loyalty Classification

| Condition | Segment |
|----------|--------|
| >= 10000 | PLATINUM |
| >= 5000  | GOLD |
| >= 1000  | SILVER |
| < 1000   | BRONZE |

---

### Customer Activity

- ACTIVE + orders → ACTIVE_CUSTOMER
- ACTIVE + 0 orders → INACTIVE_CUSTOMER
- INACTIVE → INACTIVE_CUSTOMER

---

## 📊 Output Files

### customer_loyalty_report.csv

### analytics_summary.json

---

## 🚀 How to Run

python src/main.py

---

## 🧪 Run Tests

python -m unittest discover tests -v

---

## 📊 Coverage

pip install coverage  
python -m coverage run -m unittest discover tests  
python -m coverage report

---
