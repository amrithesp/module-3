
import pandas as pd

# ============================================================
# 1. LOAD THE MESSY DATASET
# ============================================================

df = pd.read_csv("bank-messy.csv")

print("=" * 60)
print("MESSY DATASET CLEANING AND DECISION ANALYSIS")
print("=" * 60)

print("\nOriginal dataset shape:", df.shape)


# ============================================================
# 2. MISSING VALUE PROFILE
# ============================================================

print("\n" + "=" * 60)
print("MISSING VALUE PROFILE")
print("=" * 60)

missing_count = df.isnull().sum()
missing_percent = (missing_count / len(df)) * 100

missing_profile = pd.DataFrame({
    "Missing Count": missing_count,
    "Missing Percentage": missing_percent.round(2)
})

missing_profile = missing_profile[
    missing_profile["Missing Count"] > 0
].sort_values(
    by="Missing Percentage",
    ascending=False
)

print(missing_profile)


# ============================================================
# 3. INVESTIGATE MISSINGNESS PATTERN
# ============================================================

print("\n" + "=" * 60)
print("JOB MISSINGNESS BY MARITAL STATUS")
print("=" * 60)

df["job_missing"] = df["job"].isnull()

job_missing_by_marital = (
    df.groupby("marital")["job_missing"]
    .agg(["sum", "count", "mean"])
)

job_missing_by_marital["missing_percentage"] = (
    job_missing_by_marital["mean"] * 100
).round(2)

print(job_missing_by_marital)

print("\nMISSINGNESS INTERPRETATION:")
print(
    "Job missingness differs across marital groups. "
    "This supports a MAR explanation because missingness "
    "is associated with the observed marital variable."
)


# ============================================================
# 4. MISSING VALUE HANDLING
# ============================================================

print("\n" + "=" * 60)
print("MISSING VALUE HANDLING")
print("=" * 60)

df_clean = df.copy()

# Preserve original missingness information
df_clean["age_was_missing"] = (
    df_clean["age"].isnull().astype(int)
)

df_clean["job_was_missing"] = (
    df_clean["job"].isnull().astype(int)
)

df_clean["education_was_missing"] = (
    df_clean["education"].isnull().astype(int)
)

df_clean["balance_was_missing"] = (
    df_clean["balance"].isnull().astype(int)
)

# Strategy 1: Categorical imputation
df_clean["job"] = df_clean["job"].fillna("Unknown")

# Strategy 2: Median imputation for age
age_median = df_clean["age"].median()

df_clean["age"] = df_clean["age"].fillna(age_median)

print("Age median used:", age_median)

print("\nMissing values BEFORE handling:")
print(df[["age", "job", "education", "balance"]].isnull().sum())

print("\nMissing values AFTER initial handling:")
print(df_clean[["age", "job"]].isnull().sum())

print("\nMissingness flags:")
print(
    df_clean[
        [
            "age_was_missing",
            "job_was_missing",
            "education_was_missing",
            "balance_was_missing"
        ]
    ].sum()
)

print("\nUpdated dataset shape:", df_clean.shape)


# ============================================================
# 5. DUPLICATE ANALYSIS
# ============================================================

print("\n" + "=" * 60)
print("DUPLICATE ANALYSIS")
print("=" * 60)

# Exact duplicate rows
exact_duplicates = df_clean.duplicated()

print("Exact duplicate rows:", exact_duplicates.sum())

print("\nSample exact duplicates:")
print(df_clean[exact_duplicates].head())

# Duplicate customer IDs
duplicate_ids = df_clean[
    df_clean["customer_id"].duplicated(keep=False)
].sort_values("customer_id")

print("\nRows with repeated customer IDs:", len(duplicate_ids))

print(
    "Number of repeated customer IDs:",
    duplicate_ids["customer_id"].nunique()
)

print("\nSample repeated customer IDs:")

print(
    duplicate_ids[
        ["customer_id", "age", "job", "marital", "balance"]
    ].head(15)
)

print("\nDuplicate ID counts:")
print(df_clean["customer_id"].value_counts().head(10))


# ============================================================
# 6. EXACT DUPLICATE REMOVAL
# ============================================================

print("\n" + "=" * 60)
print("EXACT DUPLICATE REMOVAL")
print("=" * 60)

rows_before = len(df_clean)

df_dedup = df_clean.drop_duplicates(
    keep="first"
).copy()

rows_after = len(df_dedup)

removed_rows = rows_before - rows_after

print("Rows before removal:", rows_before)
print("Rows after removal:", rows_after)
print("Exact duplicate rows removed:", removed_rows)

print(
    "Remaining exact duplicates:",
    df_dedup.duplicated().sum()
)

# Recheck repeated customer IDs
repeated_ids = df_dedup[
    df_dedup["customer_id"].duplicated(keep=False)
]

print("\nRows with repeated customer IDs:", len(repeated_ids))

print(
    "Distinct repeated customer IDs:",
    repeated_ids["customer_id"].nunique()
)

print("\nRepeated customer IDs are preserved for investigation.")


# ============================================================
# 7. DATA TYPE CONVERSION
# ============================================================

print("\n" + "=" * 60)
print("DATA TYPE CONVERSION")
print("=" * 60)

df_typed = df_dedup.copy()


# ------------------------------------------------------------
# 7.1 Convert balance to numeric
# ------------------------------------------------------------

balance_raw = df_typed["balance"].copy()

balance_text = (
    df_typed["balance"]
    .astype("string")
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)

df_typed["balance"] = pd.to_numeric(
    balance_text,
    errors="coerce"
).astype("Int64")

balance_failures = (
    balance_raw.notna() & df_typed["balance"].isna()
)

print("\nBALANCE CONVERSION")

print("Original dtype:", balance_raw.dtype)
print("New dtype:", df_typed["balance"].dtype)

print("Conversion failures:", balance_failures.sum())

print("\nInvalid balance values:")
print(balance_raw[balance_failures].head(10))


# ------------------------------------------------------------
# 7.2 Convert contact_date to datetime
# ------------------------------------------------------------

date_raw = df_typed["contact_date"].copy()

df_typed["contact_date"] = pd.to_datetime(
    date_raw,
    format="%Y-%m-%d",
    errors="coerce"
)

# Preserve original date text for auditing
df_typed["contact_date_raw"] = date_raw

date_failures = (
    date_raw.notna() & df_typed["contact_date"].isna()
)

print("\nCONTACT DATE CONVERSION")

print("Original dtype:", date_raw.dtype)
print("New dtype:", df_typed["contact_date"].dtype)

print("Conversion failures:", date_failures.sum())

print("\nInvalid date values:")
print(date_raw[date_failures].head(15))

print("\nMissing values after conversion:")
print(
    df_typed[
        ["balance", "contact_date"]
    ].isnull().sum()
)


# ============================================================
# 8. CATEGORICAL NORMALIZATION
# ============================================================

print("\n" + "=" * 60)
print("CATEGORICAL NORMALIZATION")
print("=" * 60)

categorical_columns = [
    "job",
    "marital",
    "education",
    "default",
    "housing",
    "loan",
    "contact",
    "month",
    "poutcome",
    "y"
]

before_counts = df_typed[
    categorical_columns
].nunique(dropna=True)

# Remove unwanted spaces and standardize letter case
for col in categorical_columns:

    df_typed[col] = (
        df_typed[col]
        .astype("string")
        .str.strip()
        .str.lower()
    )

after_counts = df_typed[
    categorical_columns
].nunique(dropna=True)

comparison = pd.DataFrame({
    "Before": before_counts,
    "After": after_counts,
    "Categories Reduced": before_counts - after_counts
})

print("\nDistinct category counts:")
print(comparison)

print("\nNormalized job categories:")
print(sorted(df_typed["job"].dropna().unique()))

print("\nRemaining missing categorical values:")
print(df_typed[categorical_columns].isnull().sum())


# ============================================================
# 9. OUTLIER DETECTION: IQR AND Z-SCORE
# ============================================================

print("\n" + "=" * 60)
print("OUTLIER DETECTION: IQR AND Z-SCORE")
print("=" * 60)

numeric_columns = ["age", "balance"]

outlier_results = {}

for col in numeric_columns:

    print("\n" + "-" * 50)
    print("COLUMN:", col.upper())
    print("-" * 50)

    # Convert to float for calculations
    series = pd.to_numeric(
        df_typed[col],
        errors="coerce"
    ).astype("float64")

    # ------------------------------
    # IQR METHOD
    # ------------------------------

    q1 = series.quantile(0.25)
    q3 = series.quantile(0.75)

    iqr = q3 - q1

    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr

    iqr_mask = (
        (series < lower_bound) |
        (series > upper_bound)
    ).fillna(False)

    print("\nIQR STATISTICS")

    print("Q1:", q1)
    print("Q3:", q3)
    print("IQR:", iqr)

    print("Lower boundary:", lower_bound)
    print("Upper boundary:", upper_bound)

    print("IQR outlier count:", iqr_mask.sum())

    # ------------------------------
    # Z-SCORE METHOD
    # ------------------------------

    mean_value = series.mean()
    std_value = series.std()

    if pd.notna(std_value) and std_value != 0:

        z_scores = (
            (series - mean_value) / std_value
        )

    else:

        z_scores = pd.Series(
            0.0,
            index=series.index
        )

    z_mask = (
        z_scores.abs() > 3
    ).fillna(False)

    print("\nZ-SCORE STATISTICS")

    print("Mean:", round(mean_value, 2))
    print("Standard deviation:", round(std_value, 2))

    print("Z-score outlier count:", z_mask.sum())

    # ------------------------------
    # COMPARE BOTH METHODS
    # ------------------------------

    both = iqr_mask & z_mask

    iqr_only = iqr_mask & ~z_mask

    z_only = z_mask & ~iqr_mask

    print("\nMETHOD COMPARISON")

    print("Detected by both methods:", both.sum())
    print("Detected only by IQR:", iqr_only.sum())
    print("Detected only by Z-score:", z_only.sum())

    print("\nSAMPLE IQR OUTLIERS")

    print(
        df_typed.loc[
            iqr_mask,
            ["customer_id", col]
        ].head(15)
    )

    print("\nTOP 10 ABSOLUTE Z-SCORES")

    z_score_sample = pd.DataFrame({
        "customer_id": df_typed["customer_id"],
        col: df_typed[col],
        "z_score": z_scores
    })

    print(
        z_score_sample
        .loc[z_mask]
        .assign(
            absolute_z=lambda x: x["z_score"].abs()
        )
        .sort_values(
            "absolute_z",
            ascending=False
        )
        .head(10)
        .drop(columns="absolute_z")
    )

    outlier_results[col] = {
        "iqr": iqr_mask,
        "zscore": z_mask,
        "both": both
    }


# ============================================================
# 10. OUTLIER TREATMENT
# ============================================================

print("\n" + "=" * 60)
print("OUTLIER TREATMENT")
print("=" * 60)

# Preserve values before outlier treatment
df_typed["age_before_outlier_treatment"] = (
    df_typed["age"].copy()
)

df_typed["balance_before_outlier_treatment"] = (
    df_typed["balance"].copy()
)


# ------------------------------------------------------------
# 10.1 Treat invalid ages
# ------------------------------------------------------------

# Age above 120 is treated as invalid.
invalid_age_mask = df_typed["age"] > 120

df_typed["age_outlier_flag"] = (
    invalid_age_mask.astype(int)
)

print("\nInvalid age values found:", invalid_age_mask.sum())

print("\nInvalid age records:")
print(
    df_typed.loc[
        invalid_age_mask,
        ["customer_id", "age"]
    ].head(15)
)

# Replace invalid ages with missing values
df_typed.loc[
    invalid_age_mask,
    "age"
] = float("nan")

# Impute invalid ages using the median of valid ages
valid_age_median = df_typed["age"].median()

df_typed["age"] = df_typed["age"].fillna(
    valid_age_median
)

print("Age median used:", valid_age_median)


# ------------------------------------------------------------
# 10.2 Treat artificial extreme balances
# ------------------------------------------------------------

extreme_balance_mask = (
    df_typed["balance"] >= 10_000_000
)

df_typed["balance_outlier_flag"] = (
    extreme_balance_mask.fillna(False).astype(int)
)

print("\nExtreme balance values found:", extreme_balance_mask.sum())

print("\nExtreme balance records:")
print(
    df_typed.loc[
        extreme_balance_mask,
        ["customer_id", "balance"]
    ].head(15)
)

# Replace artificial extreme values with missing values
df_typed.loc[
    extreme_balance_mask,
    "balance"
] = pd.NA

# Impute remaining missing and extreme balances with median
balance_median = df_typed["balance"].median()

df_typed["balance"] = df_typed["balance"].fillna(
    balance_median
)

print("Balance median used:", balance_median)


# ------------------------------------------------------------
# 10.3 Handle missing education
# ------------------------------------------------------------

education_missing_before = (
    df_typed["education"].isnull().sum()
)

df_typed["education"] = (
    df_typed["education"].fillna("unknown")
)

print(
    "\nMissing education values handled:",
    education_missing_before
)


# ------------------------------------------------------------
# 10.4 Outlier treatment summary
# ------------------------------------------------------------

print("\nOUTLIER TREATMENT SUMMARY")

print(
    "Invalid ages treated:",
    df_typed["age_outlier_flag"].sum()
)

print(
    "Extreme balances treated:",
    df_typed["balance_outlier_flag"].sum()
)

print("\nFinal age range:")

print(
    df_typed["age"].min(),
    "to",
    df_typed["age"].max()
)

print("\nFinal balance range:")

print(
    df_typed["balance"].min(),
    "to",
    df_typed["balance"].max()
)


# ============================================================
# 11. PIVOT TABLE ANALYSIS
# ============================================================

print("\n" + "=" * 60)
print("PIVOT TABLE ANALYSIS")
print("=" * 60)

# Average bank balance by marital status and housing loan status

pivot_result = pd.pivot_table(
    df_typed,
    values="balance",
    index="marital",
    columns="housing",
    aggfunc="mean",
    fill_value=0
)

print("\nAverage balance by marital status and housing:")

print(pivot_result)


# Another aggregation: customer count by job and marital status

pivot_count = pd.pivot_table(
    df_typed,
    values="customer_id",
    index="job",
    columns="marital",
    aggfunc="count",
    fill_value=0
)

print("\nCustomer count by job and marital status:")

print(pivot_count)


# ============================================================
# 12. MELT: WIDE DATA TO LONG FORMAT
# ============================================================

print("\n" + "=" * 60)
print("MELT ANALYSIS")
print("=" * 60)

# Convert the pivot table into a normal DataFrame
pivot_reset = pivot_result.reset_index()

# Convert wide format into long format
melt_result = pd.melt(
    pivot_reset,
    id_vars=["marital"],
    var_name="housing",
    value_name="average_balance"
)

print("\nMelted pivot table:")

print(melt_result.head(15))

print("\nMelted dataset shape:", melt_result.shape)


# ============================================================
# 13. FINAL DATASET CLEANUP
# ============================================================

print("\n" + "=" * 60)
print("FINAL DATASET CLEANUP")
print("=" * 60)

# Remove helper column used only for missingness investigation
if "job_missing" in df_typed.columns:

    df_typed = df_typed.drop(
        columns=["job_missing"]
    )

print("Final dataset shape:", df_typed.shape)

print("\nRemaining missing values:")

print(
    df_typed.isnull().sum()[
        df_typed.isnull().sum() > 0
    ]
)

print("\nFinal data types:")

print(df_typed.dtypes)


# ============================================================
# 14. SAVE CLEANED DATASET
# ============================================================

print("\n" + "=" * 60)
print("SAVING CLEANED DATASET")
print("=" * 60)

df_typed.to_csv(
    "bank-cleaned.csv",
    index=False
)

print("Cleaned dataset saved successfully: bank-cleaned.csv")


# ============================================================
# 15. FINAL VALIDATION
# ============================================================

print("\n" + "=" * 60)
print("FINAL VALIDATION")
print("=" * 60)

print("Original rows:", len(df))

print("Rows after duplicate removal:", len(df_dedup))

print("Final cleaned rows:", len(df_typed))

print(
    "Exact duplicates remaining:",
    df_typed.duplicated().sum()
)

print(
    "Missing age values:",
    df_typed["age"].isnull().sum()
)

print(
    "Missing job values:",
    df_typed["job"].isnull().sum()
)

print(
    "Missing education values:",
    df_typed["education"].isnull().sum()
)

print(
    "Missing balance values:",
    df_typed["balance"].isnull().sum()
)

print(
    "Missing contact dates:",
    df_typed["contact_date"].isnull().sum()
)

print("\nFirst five cleaned records:")

print(df_typed.head())

print("\n" + "=" * 60)
print("DATA CLEANING COMPLETED SUCCESSFULLY")
print("=" * 60)
