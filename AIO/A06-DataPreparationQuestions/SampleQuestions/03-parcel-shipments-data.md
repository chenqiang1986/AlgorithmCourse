# Problem 3: Exploring and Preparing Parcel Shipment Data (20 points)
*AIO / A06-DataPreparationQuestions / SampleQuestions*
A courier company is preparing parcel shipment records for a delivery-performance report. Explore and clean the raw data. This problem focuses on **string operations**, **datetime operations** and **type conversions** between text, numbers and datetimes.

## Data files

Two files: `shipments.csv` and `regions.csv`. Each row in `shipments.csv` is a parcel.

| Column | Meaning |
|---|---|
| `tracking_no` | Tracking number such as `TRK-2024-00123`; inconsistently formatted (e.g. ` trk_2024_00123 `). After standardizing, repeated numbers are duplicate copies |
| `customer` | Customer name written as `Last, First`; inconsistent spacing and letter case |
| `shipped_at` | Time the parcel was shipped, in `YYYY-MM-DD HH:MM` form; may be missing, in another form, or not a real time |
| `delivered_at` | Time the parcel was delivered, same form; may be missing (still in transit), in another form, or earlier than `shipped_at` |
| `weight` | Weight with a unit, `kg` or `g` (e.g. `2.5 kg`, `800G`); may be missing, nonnumeric, zero or negative |
| `postal_code` | Canadian postal code such as `K1A 0B1`; may be lowercase, missing the space, use `-` instead of a space, or be missing |
| `service` | `express`, `standard` or `economy`; inconsistent letter case |

`regions.csv` contains `letter` and `province`. The first letter of a postal code gives the province (e.g. `K` → `ON`). Letters are unique, nonmissing and uppercase. Some postal codes start with a letter or digit absent from that table.

Each service promises delivery within a number of days of shipping:

| `service` | Promised days |
|---|---|
| `EXPRESS` | 1 |
| `STANDARD` | 3 |
| `ECONOMY` | 5 |

## Starter code

Run the notebook's **Get the data** cell first, then:

```python
import numpy as np
import pandas as pd
shipments = pd.read_csv("shipments.csv", dtype=str, keep_default_na=False)
regions = pd.read_csv("regions.csv", dtype=str, keep_default_na=False)
```

All values are read as text; missing values are the empty string `""`. **Do not hardcode answers.** Compute all answers and the output table from supplied data using the notebook. Use Python's `round(value, 4)` convention; do not round intermediate calculations. In this problem, "convert a time" always means strip surrounding whitespace, then `pd.to_datetime(..., format="%Y-%m-%d %H:%M", errors="coerce")`.

## Part A: Explore the raw data

Answer about `shipments.csv` as loaded above.

1. How many rows are in `shipments.csv`? (Whole number.)
2. How many distinct tracking numbers remain after stripping surrounding whitespace, applying `str.upper()` and replacing every `_` with `-`? (Whole number.)
3. How many rows have a `shipped_at` that becomes missing when converted? Count empty values too. (Whole number.)
4. How many rows have a `weight` in grams, meaning that after stripping surrounding whitespace and applying `str.lower()` it ends with `g` but not with `kg`? (Whole number.)
5. What is the latest `delivered_at` among the values that convert? Give it as a **string** in `YYYY-MM-DD HH:MM` form, e.g. `"2024-03-05 14:30"`.
6. What is the median number of hours from `shipped_at` to `delivered_at`, over rows where both convert? Keep negative durations. (Up to four decimal places.)

## Part B: Clean and transform the data

Perform the steps **in order**. Later statistics must use rows remaining at that step.

1. **Standardize text.** Strip surrounding whitespace from every column.
   - `tracking_no`: apply `str.upper()`, then replace every `_` with `-`.
   - `customer`: split on `,`, strip each part, and create `customer_name` as `First Last` with `str.title()` (e.g. `" sMITH ,  JOHN"` → `John Smith`).
   - `service`: apply `str.upper()`.
   - `postal_code`: apply `str.upper()`, remove every space and `-`, then put one space after the third character (e.g. `k1a-0b1` → `K1A 0B1`).
2. **Convert types.**
   - Convert `shipped_at` and `delivered_at` to datetimes.
   - Create `weight_kg`: apply `str.lower()` to `weight` and remove every space. If the text ends with `g` but not `kg`, it is in grams. Remove `kg`, then `g`, convert with `pd.to_numeric(..., errors="coerce")`, and divide gram values by 1000.
3. **Remove duplicates.** Keep the first occurrence of each standardized `tracking_no` in file order.
4. **Remove invalid records.** Remove a row if `shipped_at` or `delivered_at` is missing, if `delivered_at` is earlier than `shipped_at`, or if `weight_kg` is missing or $\le 0$.
5. **Add province.** Create `letter` as the first character of `postal_code`. Join `regions` by `letter`, keeping **only** rows whose letter appears in `regions.csv`.
6. **Create columns.**
   - `ship_weekday`: the full English day name of `shipped_at`, e.g. `Monday`.
   - `ship_month`: `shipped_at` as text in `YYYY-MM` form, e.g. `2024-03`.
   - `transit_hours`: hours from `shipped_at` to `delivered_at`, as a decimal number (e.g. 1 day 2 h 30 min is `26.5`).
   - `on_time`: 1 if `delivered_at` is no later than `shipped_at` plus the service's promised days, 0 otherwise.
   - `label`: `<province>-<shipped date as YYYYMMDD>-<sequence>`, where the sequence is the last five characters of `tracking_no` converted to an integer, so leading zeros disappear. For example, `TRK-2024-00123` shipped `2024-03-05 09:00` in Ontario gives `ON-20240305-123`.
7. **Save cleaned table.** Sort ascending by `shipped_at`, then by `tracking_no` as strings. Keep these columns in exactly this order:

```text
tracking_no,customer_name,province,service,shipped_at,delivered_at,
ship_weekday,ship_month,weight_kg,transit_hours,on_time,label
```

Save as `problem3_cleaned_shipments.csv` in UTF-8, one header row, no DataFrame index. Write `shipped_at` and `delivered_at` as `YYYY-MM-DD HH:MM`, export `on_time` as an integer, and write decimal columns with six digits after the decimal point. Example:

```python
cleaned["shipped_at"] = cleaned["shipped_at"].dt.strftime("%Y-%m-%d %H:%M")
cleaned["delivered_at"] = cleaned["delivered_at"].dt.strftime("%Y-%m-%d %H:%M")
cleaned.to_csv(
    "problem3_cleaned_shipments.csv",
    index=False, float_format="%.6f"
)
```

<details>
<summary>Hints: pandas operations you will need</summary>

- Part A: `str.strip`, `str.upper`, `str.replace("_", "-", regex=False)`, `nunique`, `pd.to_datetime(..., format=..., errors="coerce")`, `isna`, `str.endswith`, `max().strftime(...)`, `dt.total_seconds() / 3600`, `median`
- Step 1: `str.split(",")` gives a list per row; `.str[0]` and `.str[1]` pick the parts. Join text columns with `+`. For postal codes, `s.str[:3] + " " + s.str[3:]`
- Step 2: build a True/False `is_grams` column first, then `num.where(~is_grams, num / 1000)`
- Step 3: `drop_duplicates(subset="tracking_no", keep="first")`
- Step 4: datetime columns compare with `>=` like numbers
- Step 5: `.str[0]`, then `merge(..., on="letter", how="inner")`
- Step 6: `.dt.day_name()`, `.dt.strftime("%Y-%m")`, subtracting datetimes gives a timedelta; `pd.to_timedelta(days, unit="D")` turns numbers into one; `.str[-5:].astype(int)` then `.astype(str)` drops leading zeros; `.dt.strftime("%Y%m%d")`
- Step 7: `sort_values(["shipped_at", "tracking_no"])`, then select the column list

</details>

## Practice files

Open [Starter code.ipynb](./03-parcel-shipments-data/Starter%20code.ipynb) in Colab, then check your zip with [Self-check.ipynb](./03-parcel-shipments-data/Self-check.ipynb) in a fresh session. The data ([shipments.csv](./03-parcel-shipments-data/shipments.csv), [regions.csv](./03-parcel-shipments-data/regions.csv)) is made up for practice.
