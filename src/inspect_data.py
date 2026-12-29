
import pandas as pd

# Dataset file location
file_path = r"D:\Learning\DA\Data_Engineering_Bootcamp\Project_01_Payment_ETL\data\raw\transactions.csv"

# Read the CSV file
df = pd.read_csv(file_path)

# Display first 5 records
print("\nFirst 5 Transactions:")
print(df.head())

# Display total rows and columns
print("\nDataset Shape:")
print(df.shape)

# Display column names
print("\nColumn Names:")
print(df.columns.tolist())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Check data types
print("\nData Types:")
print(df.dtypes)


# Transaction type distribution
print("\nTransaction Type Distribution:")
print(df["type"].value_counts())


# Negative amount count
print("\nNegative Transactions:")
print((df["amount"] < 0).sum())

# Zero amount count
print("\nZero Amount Transactions:")
print((df["amount"] == 0).sum())

# Fraud transaction count
print("\nFraud Transactions:")

print(df["isFraud"].sum())

# Flagged fraud count
print("\nFlagged Fraud Transactions:")
print(df["isFlaggedFraud"].sum())



# --------------------------------
# TRANSACTION BALANCE VALIDATION
# --------------------------------

# Select TRANSFER and CASH_OUT transactions
debit_transactions = df[
    df["type"].isin(["TRANSFER", "CASH_OUT"])
]

# Calculate expected sender balance
expected_balance = (
    debit_transactions["oldbalanceOrg"]
    - debit_transactions["amount"]
)

# Compare expected and actual balance
balance_difference = (
    debit_transactions["newbalanceOrig"]
    - expected_balance
)

# Count records where balances do not match
mismatch_count = (balance_difference.abs() > 0.01).sum()

print("\nSender Balance Validation:")
print("Total TRANSFER and CASH_OUT records:", len(debit_transactions))
print("Balance mismatches:", mismatch_count)

# Display first 10 records for investigation
print("\nSample Balance Records:")

print(
    debit_transactions[
        ["type", "amount", "oldbalanceOrg", "newbalanceOrig"]
    ].head(10)
)

# RULE 1: Validate transaction amount

negative_amounts = df[df["amount"] < 0]
print("\nNegative Amount Validation:")
print("Invalid records:", len(negative_amounts))

# RULE 2: Validate transaction types

valid_types = [
    "CASH_OUT",
    "PAYMENT",
    "CASH_IN",
    "TRANSFER",
    "DEBIT"
]

invalid_types = df[~df["type"].isin(valid_types)]

print("\nInvalid Transaction Types:")
print("Invalid records:", len(invalid_types))

# RULE 3: Validate fraud flags
invalid_fraud_flags = df[
    ~df["isFraud"].isin([0, 1])
]
invalid_flagged_fraud = df[
    ~df["isFlaggedFraud"].isin([0, 1])
]
print("\nFraud Flag Validation:")
print("Invalid isFraud values:", len(invalid_fraud_flags))
print("Invalid isFlaggedFraud values:", len(invalid_flagged_fraud))


# -----------------------------------------
# PRACTICAL 8: BALANCE MISMATCH INVESTIGATION
# -----------------------------------------

# Step 1: Select relevant transaction types

investigation_df = df[
    df["type"].isin(["TRANSFER", "CASH_OUT"])
].copy()


# Step 2: Calculate expected sender balance

investigation_df["expected_balance"] = (
    investigation_df["oldbalanceOrg"]
    - investigation_df["amount"]
)


# Step 3: Calculate balance difference

investigation_df["balance_difference"] = (
    investigation_df["newbalanceOrig"]
    - investigation_df["expected_balance"]
)


# Step 4: Identify mismatched records

investigation_df["is_mismatch"] = (
    investigation_df["balance_difference"].abs() > 0.01
)


# Step 5: Transaction type-wise summary

print("\nMismatch Summary by Transaction Type:")

summary = investigation_df.groupby("type").agg(
    total_records=("type", "count"),
    mismatch_records=("is_mismatch", "sum")
)

summary["mismatch_percentage"] = (
    summary["mismatch_records"]
    / summary["total_records"]
) * 100

print(summary)


# Step 6: Display sample mismatched records

print("\nSample Mismatched Transactions:")

mismatched_records = investigation_df[
    investigation_df["is_mismatch"]
]

print(
    mismatched_records[
        [
            "type",
            "amount",
            "oldbalanceOrg",
            "newbalanceOrig",
            "expected_balance",
            "balance_difference",
            "isFraud"
        ]
    ].head(10)
)

# -----------------------------------------
# PRACTICAL 9: INSUFFICIENT BALANCE ANALYSIS
# -----------------------------------------

# Select TRANSFER and CASH_OUT transactions

insufficient_df = df[
    df["type"].isin(["TRANSFER", "CASH_OUT"])
].copy()


# Identify transactions where amount is greater
# than sender's old balance

insufficient_df["insufficient_balance"] = (
    insufficient_df["amount"]
    > insufficient_df["oldbalanceOrg"]
)


# Count insufficient balance records

insufficient_count = (
    insufficient_df["insufficient_balance"].sum()
)

print("\nInsufficient Balance Analysis:")
print("Total insufficient balance records:", insufficient_count)

# Identify zero balance mismatches

zero_balance_mismatches = insufficient_df[
    (insufficient_df["newbalanceOrig"] == 0)
    & (
        insufficient_df["amount"]
        > insufficient_df["oldbalanceOrg"]
    )
]

print("\nZero Balance Mismatches:")
print("Total records:", len(zero_balance_mismatches))

# Fraud analysis of insufficient balance records

print("\nFraud Analysis:")

print(
    "Fraud-labelled records:",
    insufficient_df["isFraud"].sum()
)

print(
    "Non-fraud-labelled records:",
    (insufficient_df["isFraud"] == 0).sum()
)

# Fraud analysis only for insufficient balance records

insufficient_only = insufficient_df[
    insufficient_df["insufficient_balance"]
]

print("\nFraud Analysis of Insufficient Balance Records:")

print(
    "Fraud-labelled records:",
    insufficient_only["isFraud"].sum()
)

print(
    "Non-fraud-labelled records:",
    (insufficient_only["isFraud"] == 0).sum()
)

# -----------------------------------------
# PRACTICAL 10: FRAUD PATTERN ANALYSIS
# STEP 1: FRAUD BY TRANSACTION TYPE
# -----------------------------------------

fraud_summary = df.groupby("type").agg(
    total_transactions=("isFraud", "count"),
    fraud_transactions=("isFraud", "sum")
)

fraud_summary["fraud_percentage"] = (
    fraud_summary["fraud_transactions"]
    / fraud_summary["total_transactions"]
) * 100

print("\nFraud Analysis by Transaction Type:")
print(fraud_summary)

# -----------------------------------------
# PRACTICAL 10: STEP 2
# FRAUD TRANSACTION AMOUNT ANALYSIS
# -----------------------------------------

fraud_df = df[df["isFraud"] == 1]

print("\nFraud Transaction Amount Analysis:")

print(
    "Total Fraud Amount:",
    fraud_df["amount"].sum()
)

print(
    "Average Fraud Amount:",
    fraud_df["amount"].mean()
)

print(
    "Maximum Fraud Amount:",
    fraud_df["amount"].max()
)

print(
    "Minimum Fraud Amount:",
    fraud_df["amount"].min()
)

print("Total Fraud Amount:", fraud_df["amount"].sum())
print("Average Fraud Amount:", fraud_df["amount"].mean())

# -----------------------------------------
# PRACTICAL 10: STEP 3
# FRAUD VS NON-FRAUD COMPARISON
# -----------------------------------------

fraud_df = df[df["isFraud"] == 1]

non_fraud_df = df[df["isFraud"] == 0]


print("\nFraud vs Non-Fraud Amount Comparison:")


print("\nFraud Transactions:")

print("Total Amount:", fraud_df["amount"].sum())
print("Average Amount:", fraud_df["amount"].mean())
print("Maximum Amount:", fraud_df["amount"].max())


print("\nNon-Fraud Transactions:")

print("Total Amount:", non_fraud_df["amount"].sum())
print("Average Amount:", non_fraud_df["amount"].mean())
print("Maximum Amount:", non_fraud_df["amount"].max())

# -----------------------------------------
# PRACTICAL 10: STEP 4
# FRAUD AMOUNT BY TRANSACTION TYPE
# -----------------------------------------

fraud_df = df[df["isFraud"] == 1]

fraud_type_summary = fraud_df.groupby("type").agg(
    fraud_count=("isFraud", "count"),
    total_fraud_amount=("amount", "sum"),
    average_fraud_amount=("amount", "mean"),
    maximum_fraud_amount=("amount", "max")
)

print("\nFraud Amount Analysis by Transaction Type:")
print(fraud_type_summary)

# -----------------------------------------
# PRACTICAL 10: STEP 5
# FRAUD AMOUNT RANGE ANALYSIS
# -----------------------------------------

fraud_df = df[df["isFraud"] == 1].copy()

amount_bins = [
    -1,
    100000,
    500000,
    1000000,
    float("inf")
]

amount_labels = [
    "0 - 1 Lakh",
    "1 - 5 Lakh",
    "5 - 10 Lakh",
    "Above 10 Lakh"
]

fraud_df["amount_range"] = pd.cut(
    fraud_df["amount"],
    bins=amount_bins,
    labels=amount_labels
)

amount_summary = fraud_df["amount_range"].value_counts(
    sort=False
)

print("\nFraud Amount Range Analysis:")
print(amount_summary)

# -----------------------------------------
# PRACTICAL 10: STEP 6
# TIME-BASED FRAUD ANALYSIS
# -----------------------------------------

fraud_df = df[df["isFraud"] == 1]

fraud_time_summary = fraud_df.groupby("step").agg(
    fraud_transactions=("isFraud", "count"),
    total_fraud_amount=("amount", "sum")
)

print("\nFraud Analysis by Time Step:")

print(
    fraud_time_summary.sort_values(
        by="fraud_transactions",
        ascending=False
    ).head(10)
)

# -----------------------------------------
# PRACTICAL 10: STEP 7
# HOURLY FRAUD RATE ANALYSIS
# -----------------------------------------

hourly_summary = df.groupby("step").agg(
    total_transactions=("isFraud", "count"),
    fraud_transactions=("isFraud", "sum")
)

hourly_summary["fraud_percentage"] = (
    hourly_summary["fraud_transactions"]
    / hourly_summary["total_transactions"]
) * 100

print("\nHourly Fraud Rate Analysis:")

print(
    hourly_summary.sort_values(
        by="fraud_percentage",
        ascending=False
    ).head(10)
)

# Filter time steps with at least 1000 transactions

reliable_hourly_summary = hourly_summary[
    hourly_summary["total_transactions"] >= 1000
]

print("\nHourly Fraud Rate (Minimum 1000 Transactions):")

print(
    reliable_hourly_summary.sort_values(
        by="fraud_percentage",
        ascending=False
    ).head(10)
)

# -----------------------------------------
# PRACTICAL 10: STEP 8
# DAILY FRAUD TREND ANALYSIS
# -----------------------------------------

daily_df = df.copy()

# Convert hourly steps into simulated days

daily_df["day"] = (
    (daily_df["step"] - 1) // 24
) + 1


# Group transactions by day

daily_summary = daily_df.groupby("day").agg(
    total_transactions=("isFraud", "count"),
    fraud_transactions=("isFraud", "sum"),
    total_transaction_amount=("amount", "sum")
)


# Calculate daily fraud percentage

daily_summary["fraud_percentage"] = (
    daily_summary["fraud_transactions"]
    / daily_summary["total_transactions"]
) * 100


print("\nDaily Fraud Trend Analysis:")
print(daily_summary)

# -----------------------------------------
# PRACTICAL 10: STEP 9
# DAILY FRAUD BY TRANSACTION TYPE
# -----------------------------------------

daily_type_df = df.copy()

# Convert hourly steps into simulated days

daily_type_df["day"] = (
    (daily_type_df["step"] - 1) // 24
) + 1

# Select fraud-labelled transactions

daily_fraud_df = daily_type_df[
    daily_type_df["isFraud"] == 1
]

# Group fraud records by day and transaction type

daily_type_summary = daily_fraud_df.groupby(
    ["day", "type"]
).agg(
    fraud_transactions=("isFraud", "count"),
    total_fraud_amount=("amount", "sum")
)

print("\nDaily Fraud by Transaction Type:")
print(daily_type_summary)

# -----------------------------------------
# PRACTICAL 10: STEP 10
# FINAL FRAUD PATTERN SUMMARY
# -----------------------------------------

# 1. Overall fraud summary

total_transactions = len(df)

total_fraud = df["isFraud"].sum()

total_non_fraud = (df["isFraud"] == 0).sum()

overall_fraud_percentage = (
    total_fraud / total_transactions
) * 100


print("\n========== FINAL FRAUD SUMMARY ==========")

print("Total Transactions:", total_transactions)
print("Total Fraud-labelled:", total_fraud)
print("Total Non-fraud-labelled:", total_non_fraud)

print("Overall Fraud Percentage:", overall_fraud_percentage)


# 2. Transaction type analysis

fraud_by_type = df.groupby("type").agg(
    total_transactions=("isFraud", "count"),
    fraud_transactions=("isFraud", "sum"),
    total_fraud_amount=("amount", lambda x: x[df.loc[x.index, "isFraud"] == 1].sum())
)

fraud_by_type["fraud_percentage"] = (
    fraud_by_type["fraud_transactions"]
    / fraud_by_type["total_transactions"]
) * 100


print("\n========== FRAUD BY TRANSACTION TYPE ==========")

print(fraud_by_type)


# 3. Fraud amount analysis

fraud_df = df[df["isFraud"] == 1]

print("\n========== FRAUD AMOUNT SUMMARY ==========")

print("Total Fraud Amount:", fraud_df["amount"].sum())
print("Average Fraud Amount:", fraud_df["amount"].mean())
print("Maximum Fraud Amount:", fraud_df["amount"].max())
print("Minimum Fraud Amount:", fraud_df["amount"].min())


# 4. Highest fraud count transaction type

highest_fraud_type = (
    fraud_by_type["fraud_transactions"].idxmax()
)

print("\nTransaction Type with Highest Fraud Count:",
      highest_fraud_type)


# 5. Highest fraud percentage transaction type

highest_fraud_rate_type = (
    fraud_by_type["fraud_percentage"].idxmax()
)

print("Transaction Type with Highest Fraud Percentage:",
      highest_fraud_rate_type)


print("\n========== ANALYSIS COMPLETED ==========")