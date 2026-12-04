# -*- coding: utf-8 -*-
"""
Created on Fri Dec  4 00:09:23 2026

@author: aryan
"""


# ============================================================
# INDIAN E-COMMERCE TRANSACTION ANALYSIS
# DATA CLEANING
# ============================================================

import numpy as np
import pandas as pd
import os

# ------------------------------------------------------------
# 1. SET FILE PATHS
# ------------------------------------------------------------

os.chdir(r'D:\Ecommerce_EDA_Capstone')

input_file = r'data\raw\ecommerce-transactions-raw.csv'
output_file = r'data\processed\ecommerce-transactions-cleaned.csv'

# Create output folder if it does not exist
os.makedirs(r'data\processed', exist_ok=True)
os.makedirs(r'reports', exist_ok=True)


# ------------------------------------------------------------
# 2. LOAD DATA
# ------------------------------------------------------------

df = pd.read_csv(input_file, low_memory=False)

print("Original Dataset")
print(df.shape)
df.info()

# Store original 30 column names before adding anything
original_columns = df.columns.tolist()

print("Number of original columns:", len(original_columns))


# ------------------------------------------------------------
# 3. INITIAL DATA QUALITY REPORT
# ------------------------------------------------------------

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:")
print(df.duplicated().sum())

print("\nStatistical summary:")
print(df.describe())

print("\nUnique product categories:")
print(df['product_category'].unique())

# Save initial missing-value report
initial_null_report = df.isnull().sum()

initial_null_report.to_csv(
    r'reports\initial_null_report.csv'
)


# ------------------------------------------------------------
# 4. REMOVE EXACT DUPLICATE ROWS
# ------------------------------------------------------------

print("\nExact duplicate rows:", df.duplicated().sum())

df = df.drop_duplicates()

print("Shape after removing exact duplicates:", df.shape)


# ------------------------------------------------------------
# 5. INSPECT DUPLICATE TRANSACTION IDs
# ------------------------------------------------------------

# Find all records having repeated transaction IDs
duplicate_ids = df[
    df['transaction_id'].duplicated(keep=False)
]

print("\nRows with repeated transaction IDs:")
print(duplicate_ids.shape)

# Save them separately for investigation
duplicate_ids.to_csv(
    r'reports\duplicate_transaction_ids.csv',
    index=False
)

# Do not delete these records automatically.
# They may represent multiple records linked to one transaction.


# ------------------------------------------------------------
# 6. REMOVE EXTRA SPACES FROM TEXT COLUMNS
# ------------------------------------------------------------

text_columns = df.select_dtypes(include='object').columns

for col in text_columns:
    df[col] = df[col].str.strip()


# ------------------------------------------------------------
# 7. STANDARDIZE CATEGORICAL COLUMNS
# ------------------------------------------------------------

category_columns = [
    'product_category',
    'sub_category',
    'payment_mode',
    'order_status',
    'customer_segment',
    'device_type',
    'browser_type',
    'return_reason'
]

for col in category_columns:
    df[col] = df[col].str.upper()

# Standardize common category spelling variations
df['product_category'] = df['product_category'].replace({
    'ELECTRONIC': 'ELECTRONICS',
    'ELECTRONICS ': 'ELECTRONICS',
    'CLOTH': 'CLOTHING',
    'APPAREL': 'CLOTHING'
})

# Standardize common payment mode variations
df['payment_mode'] = df['payment_mode'].replace({
    'CASH ON DELIVERY': 'COD',
    'CASH-ON-DELIVERY': 'COD',
    'CREDIT CARD': 'CREDIT_CARD',
    'DEBIT CARD': 'DEBIT_CARD',
    'NET BANKING': 'NET_BANKING'
})


# ------------------------------------------------------------
# 8. HANDLE MISSING VALUES
# ------------------------------------------------------------

print("\nMissing values before handling:")
print(df.isnull().sum())

# Payment mode:
# Keep missing payment information as UNKNOWN
df['payment_mode'] = df['payment_mode'].fillna('UNKNOWN')

# Product category:
# Do not guess the category
df['product_category'] = df['product_category'].fillna('UNKNOWN')

# Sub-category:
df['sub_category'] = df['sub_category'].fillna('UNKNOWN')

# Return reason:
# Missing reason may mean the transaction was not returned.
# Do not fill it with an invented reason.

# Ratings:
# Keep missing ratings as NaN.
# Missing ratings should not be replaced with artificial ratings.

print("\nMissing values after handling:")
print(df.isnull().sum())


# ------------------------------------------------------------
# 9. CONVERT DATE COLUMNS
# ------------------------------------------------------------

date_columns = [
    'transaction_date',
    'delivery_date',
    'return_date'
]

for col in date_columns:
    df[col] = pd.to_datetime(
        df[col],
        format='mixed',
        dayfirst=True,
        errors='coerce'
    )


# ------------------------------------------------------------
# 10. CONVERT NUMERICAL COLUMNS
# ------------------------------------------------------------

numeric_columns = [
    'product_price',
    'discount_percent',
    'final_price',
    'quantity',
    'delivery_days',
    'seller_rating',
    'customer_rating',
    'gst_amount',
    'shipping_cost',
    'refund_amount',
    'session_duration_min'
]

for col in numeric_columns:
    df[col] = pd.to_numeric(
        df[col],
        errors='coerce'
    )


# ------------------------------------------------------------
# 11. STANDARDIZE BOOLEAN COLUMNS
# ------------------------------------------------------------

boolean_columns = [
    'return_flag',
    'has_reviews',
    'loyalty_member'
]

for col in boolean_columns:

    df[col] = (
        df[col]
        .astype(str)
        .str.lower()
        .str.strip()
    )

    df[col] = df[col].replace({
        'yes': 1,
        'y': 1,
        'true': 1,
        '1': 1,
        '1.0': 1,

        'no': 0,
        'n': 0,
        'false': 0,
        '0': 0,
        '0.0': 0,

        'nan': np.nan,
        'none': np.nan,
        '': np.nan
    })

    df[col] = pd.to_numeric(
        df[col],
        errors='coerce'
    )


# ------------------------------------------------------------
# 12. CLEAN PRODUCT PRICE
# ------------------------------------------------------------

# Product price should not be zero or negative
df.loc[
    df['product_price'] <= 0,
    'product_price'
] = np.nan

# Do not automatically delete expensive products.
# Inspect products above Rs. 2,00,000 separately.

high_price_products = df[
    df['product_price'] > 200000
]

print("\nProducts above Rs. 2,00,000:")
print(high_price_products.shape)

high_price_products.to_csv(
    r'reports\high_price_products.csv',
    index=False
)


# ------------------------------------------------------------
# 13. CLEAN DISCOUNT PERCENTAGE
# ------------------------------------------------------------

# Valid discount must be between 0 and 100

df.loc[
    (df['discount_percent'] < 0) |
    (df['discount_percent'] > 100),
    'discount_percent'
] = np.nan


# ------------------------------------------------------------
# 14. CHECK FINAL PRICE
# ------------------------------------------------------------

# Expected final price assuming discount is applied
# to the product price.

expected_price = (
    df['product_price'] *
    (1 - df['discount_percent'] / 100)
)

# Find mismatches
price_mismatch = (
    df['final_price'].notnull() &
    expected_price.notnull() &
    (
        abs(df['final_price'] - expected_price) > 1
    )
)

print("\nFinal price mismatches:")
print(price_mismatch.sum())

# Save mismatches for investigation
df[price_mismatch].to_csv(
    r'reports\final_price_mismatches.csv',
    index=False
)

# Do not overwrite final_price automatically.
# Confirm the dataset's price definition first.


# ------------------------------------------------------------
# 15. CLEAN QUANTITY
# ------------------------------------------------------------

# Quantity must be positive
df.loc[
    df['quantity'] <= 0,
    'quantity'
] = np.nan


# ------------------------------------------------------------
# 16. CLEAN DELIVERY DATES
# ------------------------------------------------------------

# Delivery date cannot be before transaction date

invalid_delivery = (
    df['delivery_date'].notnull() &
    df['transaction_date'].notnull() &
    (df['delivery_date'] < df['transaction_date'])
)

print("\nInvalid delivery dates:")
print(invalid_delivery.sum())

# Replace invalid delivery dates with missing values
df.loc[
    invalid_delivery,
    'delivery_date'
] = pd.NaT


# ------------------------------------------------------------
# 17. RECALCULATE DELIVERY DAYS
# ------------------------------------------------------------

# Calculate actual delivery duration using dates

calculated_delivery_days = (
    df['delivery_date'] -
    df['transaction_date']
).dt.days

# Replace delivery_days where both dates are available
valid_delivery = (
    df['transaction_date'].notnull() &
    df['delivery_date'].notnull()
)

df.loc[
    valid_delivery,
    'delivery_days'
] = calculated_delivery_days[valid_delivery]


# ------------------------------------------------------------
# 18. CLEAN RATINGS
# ------------------------------------------------------------

# Ratings should be between 1 and 5

df.loc[
    (df['seller_rating'] < 1) |
    (df['seller_rating'] > 5),
    'seller_rating'
] = np.nan

df.loc[
    (df['customer_rating'] < 1) |
    (df['customer_rating'] > 5),
    'customer_rating'
] = np.nan


# ------------------------------------------------------------
# 19. CLEAN SHIPPING COST, GST AND REFUND
# ------------------------------------------------------------

# Negative values are invalid for these amounts

df.loc[
    df['shipping_cost'] < 0,
    'shipping_cost'
] = np.nan

df.loc[
    df['gst_amount'] < 0,
    'gst_amount'
] = np.nan

df.loc[
    df['refund_amount'] < 0,
    'refund_amount'
] = np.nan

# Zero GST is retained for investigation.
# It should not automatically be treated as invalid.


# ------------------------------------------------------------
# 20. CLEAN SESSION DURATION
# ------------------------------------------------------------

# Negative session duration is invalid

df.loc[
    df['session_duration_min'] < 0,
    'session_duration_min'
] = np.nan

# Sessions above 600 minutes are suspicious.
# Save them for investigation instead of deleting them.

long_sessions = df[
    df['session_duration_min'] > 600
]

print("\nSessions longer than 600 minutes:")
print(long_sessions.shape)

long_sessions.to_csv(
    r'reports\long_sessions.csv',
    index=False
)


# ------------------------------------------------------------
# 21. CHECK RETURN INFORMATION
# ------------------------------------------------------------

# Return flag should be 0 or 1

df.loc[
    ~df['return_flag'].isin([0, 1]),
    'return_flag'
] = np.nan

# Find records where return reason exists but return flag is 0
return_reason_mismatch = df[
    (df['return_flag'] == 0) &
    (df['return_reason'].notnull())
]

print("\nReturn reason mismatches:")
print(return_reason_mismatch.shape)

return_reason_mismatch.to_csv(
    r'reports\return_reason_mismatches.csv',
    index=False
)

# Do not automatically change return_flag.
# These records need business validation.


# ------------------------------------------------------------
# 22. CHECK MISSING VALUES AGAIN
# ------------------------------------------------------------

print("\nMissing values after cleaning:")
print(df.isnull().sum())

final_null_report = df.isnull().sum()

final_null_report.to_csv(
    r'reports\final_null_report.csv'
)


# ------------------------------------------------------------
# 23. OUTLIER INSPECTION
# ------------------------------------------------------------

print("\nNumerical summary after cleaning:")
print(df.describe())

# Delivery duration above 30 days
long_deliveries = df[
    df['delivery_days'] > 30
]

print("\nDeliveries above 30 days:")
print(long_deliveries.shape)

# Zero GST
zero_gst = df[
    df['gst_amount'] == 0
]

print("\nTransactions with zero GST:")
print(zero_gst.shape)

# These records are retained.
# Outliers should be investigated, not automatically deleted.


# ------------------------------------------------------------
# 24. FINAL DATASET: KEEP ONLY ORIGINAL 30 COLUMNS
# ------------------------------------------------------------

# This ensures that the final cleaned dataset
# contains exactly the original columns.

df_cleaned = df[original_columns].copy()

print("\nFinal cleaned dataset:")
print(df_cleaned.shape)

print("\nFinal columns:")
print(df_cleaned.columns.tolist())

print("\nNumber of columns:", len(df_cleaned.columns))


# ------------------------------------------------------------
# 25. SAVE CLEANED DATASET
# ------------------------------------------------------------

df_cleaned.to_csv(
    output_file,
    index=False
)

print("\nCleaned dataset successfully saved!")


# ------------------------------------------------------------
# 26. FINAL VALIDATION
# ------------------------------------------------------------

print("\nFinal dataset information:")
df_cleaned.info()

print("\nFinal missing values:")
print(df_cleaned.isnull().sum())

print("\nExact duplicate rows:")
print(df_cleaned.duplicated().sum())

print("\nFinal statistical summary:")
print(df_cleaned.describe())

print("\nOriginal shape:", (len(pd.read_csv(input_file)), len(original_columns)))
print("Cleaned shape:", df_cleaned.shape)
