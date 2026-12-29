"""Reusable data-quality validation for Project 1."""

import pandas as pd

REQUIRED_COLUMNS = [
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
    "isFlaggedFraud",
]

ALLOWED_TRANSACTION_TYPES = {
    "CASH_IN",
    "CASH_OUT",
    "DEBIT",
    "PAYMENT",
    "TRANSFER",
}


def validate_data(df: pd.DataFrame) -> dict:
    """
    Validate the same seven data-quality rules used in the ETL pipeline.

    Raises:
        ValueError: if required columns or any configured quality rule fails.

    Returns:
        Dictionary containing the number of rows and validation counts.
    """
    missing_columns = [
        column for column in REQUIRED_COLUMNS if column not in df.columns
    ]
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    checks = {
        "missing_values": int(df.isnull().sum().sum()),
        "duplicate_records": int(df.duplicated().sum()),
        "negative_amounts": int((df["amount"] < 0).sum()),
        "invalid_transaction_types": int(
            (~df["type"].isin(ALLOWED_TRANSACTION_TYPES)).sum()
        ),
        "invalid_isFraud_flags": int((~df["isFraud"].isin([0, 1])).sum()),
        "invalid_isFlaggedFraud_flags": int(
            (~df["isFlaggedFraud"].isin([0, 1])).sum()
        ),
    }

    failed_checks = {
        name: count for name, count in checks.items() if count > 0
    }
    if failed_checks:
        raise ValueError(f"Data quality validation failed: {failed_checks}")

    return {
        "row_count": int(len(df)),
        "column_count": int(len(df.columns)),
        **checks,
    }
