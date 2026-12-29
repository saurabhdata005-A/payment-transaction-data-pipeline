"""Automated tests for Project 1 data-quality rules."""

import pandas as pd
import pytest

from src.data_validation import validate_data


def test_valid_dataframe_passes(valid_transactions_df):
    result = validate_data(valid_transactions_df)

    assert result["row_count"] == 3
    assert result["column_count"] == 11
    assert result["missing_values"] == 0
    assert result["duplicate_records"] == 0
    assert result["negative_amounts"] == 0
    assert result["invalid_transaction_types"] == 0
    assert result["invalid_isFraud_flags"] == 0
    assert result["invalid_isFlaggedFraud_flags"] == 0


def test_missing_required_column_fails(valid_transactions_df):
    df = valid_transactions_df.drop(columns=["isFraud"])

    with pytest.raises(ValueError, match="Missing required columns"):
        validate_data(df)


def test_missing_values_fail(valid_transactions_df):
    df = valid_transactions_df.copy()
    df.loc[0, "amount"] = float("nan")

    with pytest.raises(ValueError, match="missing_values"):
        validate_data(df)


def test_duplicate_records_fail(valid_transactions_df):
    df = pd.concat(
        [valid_transactions_df, valid_transactions_df.iloc[[0]]],
        ignore_index=True,
    )

    with pytest.raises(ValueError, match="duplicate_records"):
        validate_data(df)


def test_negative_amount_fails(valid_transactions_df):
    df = valid_transactions_df.copy()
    df.loc[0, "amount"] = -10.0

    with pytest.raises(ValueError, match="negative_amounts"):
        validate_data(df)


def test_invalid_transaction_type_fails(valid_transactions_df):
    df = valid_transactions_df.copy()
    df.loc[0, "type"] = "UNKNOWN"

    with pytest.raises(ValueError, match="invalid_transaction_types"):
        validate_data(df)


def test_invalid_is_fraud_flag_fails(valid_transactions_df):
    df = valid_transactions_df.copy()
    df.loc[0, "isFraud"] = 2

    with pytest.raises(ValueError, match="invalid_isFraud_flags"):
        validate_data(df)


def test_invalid_is_flagged_fraud_flag_fails(valid_transactions_df):
    df = valid_transactions_df.copy()
    df.loc[0, "isFlaggedFraud"] = -1

    with pytest.raises(ValueError, match="invalid_isFlaggedFraud_flags"):
        validate_data(df)
