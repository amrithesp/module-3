
import pandas as pd
import numpy as np

# ==========================================
# MESSY DATASET GENERATOR
# ==========================================

RANDOM_SEED = 42
rng = np.random.default_rng(RANDOM_SEED)

# Load original dataset
df = pd.read_csv("bank-full.csv", sep=";")

print("=" * 55)
print("ORIGINAL DATASET")
print("=" * 55)
print("Shape:", df.shape)

# 1. Add synthetic customer ID
df.insert(
    0,
    "customer_id",
    [f"CUST{i:05d}" for i in range(1, len(df) + 1)]
)

# 2. Introduce missing values
# Job missingness is deliberately made dependent on marital status.
married = df.index[df["marital"] == "married"].to_numpy()
other = df.index[df["marital"] != "married"].to_numpy()

job_missing = np.concatenate([
    rng.choice(married, size=int(len(married) * 0.30), replace=False),
    rng.choice(other, size=int(len(other) * 0.10), replace=False)
])

df.loc[job_missing, "job"] = np.nan

# Other missingness is randomly introduced.
for column, fraction in {
    "age": 0.12,
    "education": 0.10,
    "balance": 0.05
}.items():
    indices = rng.choice(
        df.index.to_numpy(),
        size=int(len(df) * fraction),
        replace=False
    )
    df.loc[indices, column] = np.nan

# 3. Introduce exact duplicate rows
duplicates = df.sample(n=100, random_state=10)
df = pd.concat([df, duplicates], ignore_index=True)

# 4. Introduce business-key duplicates
# Reuse 50 existing IDs on different records.
source_ids = df.loc[100:149, "customer_id"].to_numpy()
target_indices = df.index[500:550]

df.loc[target_indices, "customer_id"] = source_ids

# 5. Introduce inconsistent categorical casing
job_indices = df.sample(n=300, random_state=11).index

df.loc[job_indices[:100], "job"] = "MANAGEMENT"
df.loc[job_indices[100:200], "job"] = "management "
df.loc[job_indices[200:], "job"] = " Technician "

# 6. Convert balance into currency-formatted text
df["balance"] = df["balance"].apply(
    lambda value: (
        f"${int(value):,}" if pd.notna(value) else value
    )
)

# 7. Create a derived contact date
months = {
    "jan": "01", "feb": "02", "mar": "03",
    "apr": "04", "may": "05", "jun": "06",
    "jul": "07", "aug": "08", "sep": "09",
    "oct": "10", "nov": "11", "dec": "12"
}

df["contact_date"] = (
    "2022-" +
    df["month"].map(months) +
    "-" +
    df["day"].astype(str).str.zfill(2)
)

# 8. Introduce deliberately invalid date strings
bad_date_indices = rng.choice(
    df.index.to_numpy(),
    size=50,
    replace=False
)

df.loc[bad_date_indices[:25], "contact_date"] = "31/02/2022"
df.loc[bad_date_indices[25:], "contact_date"] = "not-a-date"

# 9. Introduce extreme age outliers
age_outlier_indices = rng.choice(
    df.index.to_numpy(),
    size=10,
    replace=False
)

df.loc[age_outlier_indices[:5], "age"] = 150
df.loc[age_outlier_indices[5:], "age"] = 999

# 10. Introduce extreme balance outliers
balance_outlier_indices = rng.choice(
    df.index.to_numpy(),
    size=10,
    replace=False
)

df.loc[balance_outlier_indices, "balance"] = "$99,999,999"

# Save corrupted dataset
df.to_csv("bank-messy.csv", index=False)

print("\n" + "=" * 55)
print("MESSY DATASET CREATED")
print("=" * 55)

print("Final shape:", df.shape)
print("\nMissing values:")
print(df.isnull().sum())

print("\nExact duplicate rows:", df.duplicated().sum())
print(
    "Duplicate customer IDs:",
    df["customer_id"].duplicated().sum()
)

print("\nFiles saved:")
print("- bank-messy.csv")

print("\nOriginal bank-full.csv was not modified.")
