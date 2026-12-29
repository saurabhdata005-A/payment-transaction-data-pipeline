# Payment Transaction Data Pipeline

An end-to-end ETL learning project that extracts, validates, and loads simulated payment transaction data using Python, Pandas, and PostgreSQL.

## Project Overview

This project demonstrates a basic batch ETL pipeline using the PaySim synthetic financial transaction dataset.

The pipeline processes approximately 6.36 million transaction records and loads validated data into PostgreSQL for SQL-based analysis.

## Technology Stack

- Python
- Pandas
- PostgreSQL
- psycopg2
- SQL
- Git and GitHub

## Project Architecture

1. **Extract:** Read transaction data from a CSV file using Pandas.
2. **Transform:** Validate missing values, duplicate records, negative amounts, transaction types, and fraud flags.
3. **Save:** Export the validated dataset to a processed CSV file.
4. **Load:** Bulk-load records into PostgreSQL using the COPY command.
5. **Analyze:** Perform SQL-based transaction and fraud analysis.

## Dataset

- Source: PaySim synthetic financial transaction dataset.
- Records: 6,362,620
- Columns: 11
- Missing values found: 0
- Duplicate records found: 0

The dataset contains simulated transactions and does not represent actual customer or payment records.

## Data Validation

The pipeline currently checks:

- Missing values
- Duplicate records
- Negative transaction amounts
- Invalid transaction types
- Invalid `isFraud` values
- Invalid `isFlaggedFraud` values

The pipeline stops if any of these configured validation checks fail.

## PostgreSQL

Database: `payment_analytics`

Table: `transactions`

Loaded records: 6,362,620

Bulk loading is performed using PostgreSQL's COPY command through psycopg2.

The current pipeline also checks whether the destination table already contains records and stops to prevent accidental duplicate loading.

## SQL Analysis

The following analysis topics were practised:

- Transaction volume and amount by transaction type
- Fraud transaction counts and percentages
- Fraud amount analysis
- Daily and simulated monthly trends
- Customer-level transaction analysis
- Window functions and ranking
- Running totals
- Business KPI calculations

## Repository Structure

```text
payment-transaction-data-pipeline/
├── .gitignore
├── README.md
├── data/
│   ├── raw/
│   └── processed/
└── src/
    ├── etl_pipeline.py
    └── inspect_data.py
```

Dataset files are excluded from Git because of their large size.

## How to Run

### 1. Install dependencies

```bash
python -m pip install pandas psycopg2-binary
```

### 2. Configure PostgreSQL

Create a PostgreSQL database named:

```sql
CREATE DATABASE payment_analytics;
```

Create the `transactions` table using the schema required by the ETL pipeline.

### 3. Configure the database password

On Windows CMD:

```cmd
setx PAYMENT_DB_PASSWORD "YOUR_POSTGRES_PASSWORD"
```

Open a new terminal after setting the environment variable.

### 4. Configure the dataset path

Place the PaySim CSV file in `data/raw/transactions.csv` and update the project path in the Python script if required.

### 5. Run the pipeline

```bash
python src/etl_pipeline.py
```

**Note:** The current pipeline prevents loading into a non-empty destination table. Use a fresh, empty target table for an initial load. Do not clear an existing database without a backup.

## Current Limitations and Future Improvements

- Incremental data loading
- Staging-table implementation
- Idempotent loading and upsert strategy
- Automated pipeline scheduling
- Structured logging and monitoring
- Expanded data quality checks
- Automated testing

## Project Status

Core batch ETL implementation and SQL analysis completed as a learning project.

This repository is part of a hands-on Data Engineering portfolio.