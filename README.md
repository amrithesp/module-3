# Messy Dataset Cleaning & Decision Analysis

## Project Overview

This project demonstrates a complete data cleaning and preprocessing workflow using **Python, Pandas, and NumPy**.

A deliberately messy version of the Bank Marketing dataset was created to simulate real-world data quality problems. The project identifies, investigates, and handles missing values, duplicate records, inconsistent categorical values, incorrect data types, invalid dates, and outliers.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib (if used for visualizations)

## Project Structure

```text
Messy Dataset Cleaning & Decision Analysis/
│
├── bank-full.csv
├── bank-messy.csv
├── bank-cleaned.csv
├── make_messy_data.py
├── cleaning.py
├── CLEANING_LOG.md
└── README.md
```

## Dataset Information

| Dataset | Rows | Description |
|---|---:|---|
| bank-full.csv | 45,211 | Original Bank Marketing dataset |
| bank-messy.csv | 45,311 | Dataset with deliberately introduced data quality issues |
| bank-cleaned.csv | 45,212 | Final cleaned dataset |

The messy dataset includes:
- Missing values
- Exact duplicate records
- Repeated customer IDs
- Inconsistent categorical formatting
- Numeric values stored as text
- Invalid date values
- Artificially injected outliers

## Cleaning Operations

### 1. Missing Value Analysis
- Calculated missing-value counts and percentages.
- Investigated missingness patterns.
- Evaluated MCAR, MAR, and MNAR concepts.
- Applied median imputation and `Unknown` category imputation.
- Created binary missingness indicators.

### 2. Duplicate Detection
- Identified and removed exact duplicate rows.
- Investigated repeated customer IDs.
- Preserved records with repeated IDs when other values differed.

### 3. Data Type Conversion
- Converted text-based balance values into numeric values.
- Converted date strings into datetime values.
- Used `errors='coerce'` to handle invalid dates.
- Preserved original date strings for auditing.

### 4. Categorical Normalization
- Removed leading and trailing whitespace.
- Standardized categorical values to lowercase.
- Compared distinct category counts before and after normalization.

### 5. Outlier Detection
- Applied the IQR method.
- Applied the Z-score method.
- Compared the results of both methods.
- Investigated extreme values and documented treatment decisions.

### 6. Data Analysis
- Used `groupby()` and aggregation.
- Created pivot tables using `pivot_table()`.
- Reshaped data using `melt()`.

## Final Results

| Validation | Result |
|---|---:|
| Initial messy records | 45,311 |
| Exact duplicate rows removed | 99 |
| Final records | 45,212 |
| Exact duplicates remaining | 0 |
| Missing age values | 0 |
| Missing job values | 0 |
| Missing education values | 0 |
| Missing balance values | 0 |
| Invalid contact dates | 50 |

The final cleaned dataset contains **45,212 rows and 28 columns**.

## How to Run the Project

### Requirements

Install the required libraries:

```powershell
py -m pip install pandas numpy matplotlib
```

### Step 1: Generate the messy dataset

```powershell
py make_messy_data.py
```

### Step 2: Run the cleaning process

```powershell
py cleaning.py
```

The script generates `bank-cleaned.csv` and displays cleaning and validation results.

## Documentation

See [CLEANING_LOG.md](CLEANING_LOG.md) for detailed explanations of:
- Missingness analysis and imputation decisions
- Duplicate analysis
- Data type conversions
- Categorical normalization
- Outlier detection and treatment
- Pivot and melt operations
- Final validation
- Decision analysis

## Key Learning Outcomes

- Practical data cleaning with Pandas.
- Handling missing and inconsistent data.
- Understanding different missingness mechanisms.
- Detecting duplicates and outliers.
- Converting data types safely.
- Performing exploratory data analysis.
- Documenting data quality decisions.

## Author

**Amrithes P S**

BTech – Artificial Intelligence and Data Science
