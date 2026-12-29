
import os
import pandas as pd
import psycopg2

from src.data_validation import validate_data


# ============================================================
# PROJECT 1: PAYMENT TRANSACTION DATA PIPELINE
# ETL: EXTRACT -> TRANSFORM -> LOAD
# ============================================================


# STEP 1: FILE PATHS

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


# STEP 2: DATABASE CONFIGURATION

db_config = {
    "host": "localhost",
    "database": "payment_analytics",
    "user": "postgres",
    "port": 5432
}

db_password = os.getenv("PAYMENT_DB_PASSWORD")


# ============================================================
# MAIN ETL PIPELINE
# ============================================================

def run_etl_pipeline():

    connection = None
    cursor = None

    try:

        # ----------------------------------------------------
        # STEP 1: EXTRACT
        # ----------------------------------------------------

        print("\nSTEP 1: EXTRACT - READING RAW DATA")

        if not os.path.exists(raw_file_path):
            raise FileNotFoundError(
                f"Raw CSV file not found: {raw_file_path}"
            )

        df = pd.read_csv(raw_file_path)

        print("\nData extracted successfully!")
        print(f"Total records: {len(df)}")
        print(f"Total columns: {len(df.columns)}")


        # ----------------------------------------------------
        # STEP 2: TRANSFORM - DATA VALIDATION
        # ----------------------------------------------------

        print("\nSTEP 2: TRANSFORM - DATA VALIDATION")

        validation_results = validate_data(df)

        print("\nData Quality Validation Results:")

        print(
            f"Total Rows: {validation_results['row_count']}"
        )

        print(
            f"Total Columns: {validation_results['column_count']}"
        )

        for check, count in validation_results.items():

            if check not in ("row_count", "column_count"):

                print(f"{check}: {count}")

        print("\nAll data quality checks passed successfully!")


        # ----------------------------------------------------
        # STEP 3: SAVE PROCESSED DATA
        # ----------------------------------------------------

        print("\nSTEP 3: SAVE PROCESSED DATA")

        os.makedirs(
            os.path.dirname(processed_file_path),
            exist_ok=True
        )

        df.to_csv(
            processed_file_path,
            index=False
        )

        print("\nProcessed CSV saved successfully!")
        print(f"File location: {processed_file_path}")


        # ----------------------------------------------------
        # STEP 4: DATABASE PASSWORD CHECK
        # ----------------------------------------------------

        print("\nSTEP 4: CONNECT TO POSTGRESQL")

        if not db_password:
            raise ValueError(
                "PAYMENT_DB_PASSWORD environment variable is missing."
            )

        connection = psycopg2.connect(
            host=db_config["host"],
            database=db_config["database"],
            user=db_config["user"],
            password=db_password,
            port=db_config["port"]
        )

        cursor = connection.cursor()

        print("PostgreSQL connection successful!")


        # ----------------------------------------------------
        # STEP 5: DUPLICATE LOAD PROTECTION
        # ----------------------------------------------------

        print("\nSTEP 5: CHECK EXISTING DATABASE RECORDS")

        cursor.execute(
            "SELECT COUNT(*) FROM transactions"
        )

        existing_records = cursor.fetchone()[0]

        print(f"Existing database records: {existing_records}")

        if existing_records > 0:

            raise RuntimeError(
                "Target table already contains data. "
                "Loading stopped to prevent duplicate records."
            )


        # ----------------------------------------------------
        # STEP 6: LOAD DATA INTO POSTGRESQL
        # ----------------------------------------------------

        print("\nSTEP 6: LOAD DATA INTO POSTGRESQL")

        with open(
            processed_file_path,
            "r",
            encoding="utf-8",
            newline=""
        ) as file:

            cursor.copy_expert(
                """
                COPY transactions
                FROM STDIN
                WITH (FORMAT CSV, HEADER TRUE)
                """,
                file
            )

        connection.commit()

        print("\nData loaded successfully into PostgreSQL!")


        # ----------------------------------------------------
        # STEP 7: VERIFY LOADED RECORDS
        # ----------------------------------------------------

        print("\nSTEP 7: VERIFY DATABASE RECORDS")

        cursor.execute(
            "SELECT COUNT(*) FROM transactions"
        )

        loaded_records = cursor.fetchone()[0]

        print(f"Total database records: {loaded_records}")

        if loaded_records != len(df):

            raise RuntimeError(
                "Record count mismatch after loading!"
            )

        print("\nETL PIPELINE COMPLETED SUCCESSFULLY!")


    except Exception as error:

        print("\nETL PIPELINE FAILED!")
        print(f"Error: {error}")

        if connection is not None:
            connection.rollback()

    finally:

        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()

        print("\nDatabase connection closed.")


# ============================================================
# EXECUTE PIPELINE
# ============================================================

if __name__ == "__main__":
    run_etl_pipeline()
