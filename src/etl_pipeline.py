
import os
import pandas as pd
import psycopg2

# ==========================================
# PROJECT 1: PAYMENT TRANSACTION DATA PIPELINE
# ==========================================

print("=" * 55)
print("PAYMENT TRANSACTION ETL PIPELINE")
print("=" * 55)


# ------------------------------------------
# FILE PATHS
# ------------------------------------------

project_path = (
    r"D:\Learning\DA\Data_Engineering_Bootcamp"
    r"\Project_01_Payment_ETL"
)

raw_file_path = os.path.join(
    project_path,
    "data",
    "raw",
    "transactions.csv"
)

processed_file_path = os.path.join(
    project_path,
    "data",
    "processed",
    "transactions_processed.csv"
)


# ------------------------------------------
# STEP 1: EXTRACT
# ------------------------------------------

print("\nSTEP 1: EXTRACT")

if not os.path.exists(raw_file_path):
    raise FileNotFoundError(
        f"Raw CSV file not found: {raw_file_path}"
    )

df = pd.read_csv(raw_file_path)

print("Data extraction successful!")
print("Total records:", len(df))
print("Total columns:", len(df.columns))
print("Column names:", df.columns.tolist())


# ------------------------------------------
# STEP 2: TRANSFORM - VALIDATION
# ------------------------------------------

print("\nSTEP 2: TRANSFORM - DATA VALIDATION")

required_columns = [
    "step",
    "type",
    "amount",
    "nameOrig",
    "oldbalanceOrg",
    "newbalanceOrig",
    "nameDest",
    "oldbalanceDest",
    "newbalanceDest",
    "isFraud",
    "isFlaggedFraud"
]

missing_columns = [
    column
    for column in required_columns
    if column not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Missing required columns: {missing_columns}"
    )

# 1. Missing values
missing_values = int(df[required_columns].isnull().sum().sum())

# 2. Duplicate records
duplicate_records = int(df.duplicated().sum())

# 3. Negative transaction amounts
negative_amounts = int((df["amount"] < 0).sum())

# 4. Invalid transaction types
valid_types = [
    "CASH_IN",
    "CASH_OUT",
    "DEBIT",
    "PAYMENT",
    "TRANSFER"
]

invalid_types = int(
    (~df["type"].isin(valid_types)).sum()
)

# 5. Invalid fraud flags
invalid_fraud_flags = int(
    (~df["isFraud"].isin([0, 1])).sum()
)

invalid_flagged_fraud = int(
    (~df["isFlaggedFraud"].isin([0, 1])).sum()
)

# Display validation results
validation_results = {
    "Missing Values": missing_values,
    "Duplicate Records": duplicate_records,
    "Negative Amounts": negative_amounts,
    "Invalid Transaction Types": invalid_types,
    "Invalid isFraud Values": invalid_fraud_flags,
    "Invalid isFlaggedFraud Values": invalid_flagged_fraud
}

for check, result in validation_results.items():
    print(f"{check}: {result}")

# Stop pipeline if any validation fails
failed_checks = {
    check: result
    for check, result in validation_results.items()
    if result > 0
}

if failed_checks:
    raise ValueError(
        f"Data validation failed: {failed_checks}"
    )

print("\nAll configured validation checks passed!")


# ------------------------------------------
# STEP 3: SAVE PROCESSED DATA
# ------------------------------------------

print("\nSTEP 3: SAVE PROCESSED DATA")

os.makedirs(
    os.path.dirname(processed_file_path),
    exist_ok=True
)

df.to_csv(
    processed_file_path,
    index=False
)

print("Processed data saved successfully!")
print("Processed file:", processed_file_path)


# ------------------------------------------
# STEP 4: POSTGRESQL CONNECTION
# ------------------------------------------

print("\nSTEP 4: POSTGRESQL CONNECTION")

db_password = os.getenv("PAYMENT_DB_PASSWORD")

if not db_password:
    raise EnvironmentError(
        "PAYMENT_DB_PASSWORD environment variable not found."
    )

connection = None
cursor = None

try:

    connection = psycopg2.connect(
        host="localhost",
        database="payment_analytics",
        user="postgres",
        password=db_password,
        port="5432",
        connect_timeout=10
    )

    cursor = connection.cursor()

    print("PostgreSQL connection successful!")


    # --------------------------------------
    # STEP 5: CHECK BEFORE LOADING
    # --------------------------------------

    print("\nSTEP 5: CHECK EXISTING DATA")

    cursor.execute(
        "SELECT COUNT(*) FROM transactions"
    )

    existing_records = cursor.fetchone()[0]

    print("Existing records:", existing_records)

    # Prevent accidental duplicate loading
    if existing_records > 0:
        raise RuntimeError(
            "Target table already contains data. "
            "Loading stopped to prevent duplicate records."
        )


    # --------------------------------------
    # STEP 6: LOAD DATA
    # --------------------------------------

    print("\nSTEP 6: LOAD DATA")

    with open(
        processed_file_path,
        "r",
        encoding="utf-8"
    ) as file:

        next(file)  # Skip CSV header

        cursor.copy_expert(
            """
            COPY transactions
            FROM STDIN
            WITH (FORMAT CSV)
            """,
            file
        )

    connection.commit()

    print("Data loaded successfully!")

    # Verify loaded record count
    cursor.execute(
        "SELECT COUNT(*) FROM transactions"
    )

    loaded_records = cursor.fetchone()[0]

    print("Records loaded:", loaded_records)

    if loaded_records != len(df):
        raise RuntimeError(
            "Record count mismatch after loading!"
        )

    print("\nETL PIPELINE COMPLETED SUCCESSFULLY!")


except Exception as error:

    if connection:
        connection.rollback()

    print("\nETL PIPELINE FAILED!")
    print("Error:", error)


finally:

    if cursor:
        cursor.close()

    if connection:
        connection.close()

    print("\nDatabase connection closed.")

print("=" * 55)
print("ETL EXECUTION FINISHED")
print("=" * 55)
