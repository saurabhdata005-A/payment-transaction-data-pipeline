"""Shared pytest fixtures for Project 1 tests."""

import pandas as pd
import pytest


@pytest.fixture
def valid_transactions_df():
    """Small valid sample with all 11 required columns."""
    return pd.DataFrame(
        {
            "step": [1, 2, 3],
            "type": ["PAYMENT", "CASH_OUT", "TRANSFER"],
            "amount": [100.0, 250.0, 500.0],
            "nameOrig": ["C100", "C101", "C102"],
            "oldbalanceOrg": [500.0, 1000.0, 800.0],
            "newbalanceOrig": [400.0, 750.0, 300.0],
            "nameDest": ["M100", "C201", "C202"],
            "oldbalanceDest": [0.0, 200.0, 100.0],
            "newbalanceDest": [100.0, 450.0, 600.0],
            "isFraud": [0, 0, 1],
            "isFlaggedFraud": [0, 0, 1],
        }
    )
