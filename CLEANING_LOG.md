# Data Cleaning Log – Messy Dataset Cleaning & Decision Analysis

## 1. Project Overview

This project demonstrates data cleaning and preprocessing using Python and Pandas. The original Bank Marketing dataset was deliberately modified to introduce missing values, duplicate records, inconsistent categorical values, incorrect data types, invalid dates, and outliers.

**Input files:**
- `bank-full.csv` – Original dataset.
- `bank-messy.csv` – Deliberately modified dataset.

**Output file:**
- `bank-cleaned.csv` – Cleaned dataset.

**Dataset dimensions:**
- Messy dataset: 45,311 rows and 19 columns.
- After exact duplicate removal: 45,212 rows.
- Final cleaned dataset: 45,212 rows and 28 columns.

---

## 2. Missing Value Analysis

### What was found?

| Column | Missing values | Missing percentage |
|---|---:|---:|
| job | 9,923 | 21.9% |
| age | 5,437 | 12.0% |
| education | 4,532 | 10.0% |
| balance | 2,265 | 5.0% |

### Missingness investigation

The `job` column had the highest missingness.

Missingness was compared against the observed `marital` column:

| Marital status | Missing job values | Percentage |
|---|---:|---:|
| Divorced | 536 | 10.27% |
| Married | 8,123 | 29.79% |
| Single | 1,264 | 9.86% |

The missingness pattern is consistent with Missing At Random (MAR), because the probability of a missing job value depends on the observed marital status. The dataset generator deliberately introduced this relationship.

### Actions taken

- Created binary missingness indicators: `age_was_missing`, `job_was_missing`, `education_was_missing`, and `balance_was_missing`.
- Replaced missing `job` values with `Unknown`.
- Replaced missing `education` values with `Unknown`.
- Imputed missing `age` values using the median (39.0).
- Imputed missing `balance` values using the median (448.0), after outlier treatment.

### Why these methods?

Median imputation is less affected by extreme numeric values than mean imputation. `Unknown` preserves records without inventing categorical information. Missingness flags retain information about which values were originally absent.

---

## 3. Duplicate Analysis

### What was found?

- Original messy dataset: 45,311 rows.
- Exact duplicate rows identified: 99.
- Rows remaining after exact duplicate removal: 45,212.
- Before exact deduplication, 300 rows belonged to repeated customer IDs across 150 distinct IDs.
- After exact deduplication, 102 rows belonged to 51 distinct repeated customer IDs.

### Action taken

Exact duplicate rows were removed using Pandas duplicate detection.

Repeated `customer_id` values were investigated separately. Records sharing a customer ID but containing different information were retained.

### Why?

An exact duplicate represents a repeated copy of the same record. However, a repeated business key does not automatically mean a duplicate. Removing records based only on `customer_id` could discard legitimate transactions or observations.

---

## 4. Data Type Conversion

### Numeric values stored as text

The `balance` column contained strings such as `$1,234`.

**Action:**
- Removed currency symbols and commas.
- Converted the column to Pandas nullable integer type (`Int64`).
- Used numeric conversion with error handling.
- Conversion failures: 0.

The 2,260 missing balance values remaining after exact duplicate removal were original missing values, not parsing failures.

### Date conversion

The synthetic `contact_date` column contained valid and invalid date strings.

**Action:**
- Preserved original values in `contact_date_raw`.
- Converted using `pd.to_datetime()` with `errors='coerce'`.
- Used the expected date format.
- Invalid date values converted to `NaT`.

**Results:**
- Date conversion failures: 50.
- Examples of invalid values: `not-a-date`, `31/02/2022`.

These dates were synthetically generated for this assignment. They should not be interpreted as verified dates from the original Bank Marketing dataset.

---

## 5. Categorical Data Normalization

### What was found?

Some categorical values contained inconsistent capitalization and extra whitespace.

### Action taken

Applied string normalization using:
- Conversion to string dtype.
- Removal of leading and trailing whitespace.
- Conversion to lowercase.

### Before and after distinct counts

| Column | Before | After |
|---|---:|---:|
| job | 16 | 12 |
| marital | 3 | 3 |
| education | 4 | 4 |
| default | 2 | 2 |
| housing | 2 | 2 |
| loan | 2 | 2 |
| contact | 3 | 3 |
| month | 12 | 12 |
| poutcome | 4 | 4 |
| y | 2 | 2 |

The `job` column had four fewer distinct values after normalization because inconsistent formatting variants were combined.

---

## 6. Outlier Detection and Treatment

Two methods were used to identify potential outliers:

1. Interquartile Range (IQR).
2. Z-score.

### Age analysis

- Q1: 33
- Q3: 47
- IQR: 14
- Lower bound: 12
- Upper bound: 68
- IQR outliers: 529
- Z-score outliers: 47
- Detected by both methods: 47
- IQR-only outliers: 482

The clearly invalid ages were 150 and 999, with 10 affected records.

**Action:** The 10 invalid age values were replaced using the median age of 39.0. Other IQR-only high ages were retained because they could represent plausible customers.

### Balance analysis

- Q1: 71
- Q3: 1,425
- IQR: 1,354
- Lower bound: -1,960
- Upper bound: 3,456
- IQR outliers: 4,493
- Z-score outliers: 10
- Detected by both methods: 10
- IQR-only outliers: 4,483

The 10 extreme balances were synthetic values of 99,999,999.

**Action:** These extreme values were treated as missing and replaced using the median balance of 448.0.

### Comparison and reasoning

The IQR method identified many more potential outliers than the Z-score method. This is because IQR uses quartiles and is less influenced by extreme values, while the Z-score depends on the mean and standard deviation.

The balance column contained extremely large injected values that distorted its mean and standard deviation. Therefore, using both methods helped distinguish clearly invalid values from unusual but potentially legitimate observations.

The project also retained audit columns:
- `age_before_outlier_treatment`
- `balance_before_outlier_treatment`
- `age_outlier_flag`
- `balance_outlier_flag`

---

## 7. Pivot Table and Melt Operations

A pivot table was created to calculate average balance by marital status and housing loan status.

The analysis showed differences in average balance across these groups.

A customer count aggregation by job and marital status was also performed.

The pivot table was subsequently transformed using `melt()` into a long-format dataset.

**Melted dataset dimensions:** 6 rows and 3 columns.

These operations demonstrate how cleaned data can be reshaped and summarized for analysis.

---

## 8. Final Validation

| Validation | Result |
|---|---:|
| Original messy rows | 45,311 |
| Rows after duplicate removal | 45,212 |
| Final cleaned rows | 45,212 |
| Exact duplicates remaining | 0 |
| Missing age values | 0 |
| Missing job values | 0 |
| Missing education values | 0 |
| Missing balance values | 0 |
| Missing contact dates | 50 |

The 50 missing contact dates are invalid date strings converted to `NaT`. Their original text is preserved in `contact_date_raw`.

The `balance_before_outlier_treatment` audit column also retains the original missing values, even though the final `balance` column has no missing values.

---

## 9. Decision Analysis: What Would You Do With a Column That Is 40% Missing?

If a column contains 40% missing values, I would not immediately delete it or fill all missing values with the mean. I would first understand the importance of the column and investigate why the values are missing.

My first step would be to calculate the missing-value count and percentage and visualize the missingness pattern. I would then investigate whether the data is Missing Completely At Random (MCAR), Missing At Random (MAR), or Missing Not At Random (MNAR).

If the column is not important for the analysis and has a large amount of missing data, dropping it could be reasonable. However, if it contains valuable business information, I would consider retaining it.

For numerical columns, possible approaches include median imputation, group-based imputation, or more advanced methods such as KNN imputation. For categorical columns, I could use the mode or create an `Unknown` category.

I would also create a binary missingness indicator so that the original missingness information is not lost.

Finally, I would compare the results of different strategies and evaluate their effect on the analysis or model. The decision should depend on the data distribution, business requirements, and the reason for missingness rather than the missing percentage alone.

---

## 10. Conclusion

This project demonstrates a complete data cleaning workflow using Pandas, including missing-value analysis, duplicate detection, type conversion, categorical normalization, outlier detection, outlier treatment, aggregation, and data reshaping.

The final cleaned dataset contains 45,212 records and 28 columns. Important cleaning decisions were documented, and audit columns were retained to improve traceability and transparency.
