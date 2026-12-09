# Problem 3: Exploring and Preparing Bike-Share Data (20 points)
*AIO / A06-DataPreparationQuestions / SampleQuestions*

A city bike-share service is preparing trip records for a demand-forecasting model. Explore and clean the raw data.

## Data files

Two files: `trips.csv` and `stations.csv`. Each row in `trips.csv` is a trip.

| Column | Meaning |
|---|---|
| `trip_id` | Trip identifier; repeated identifiers are duplicate copies |
| `station` | Start station name; inconsistently formatted |
| `rider_type` | member or casual; may be missing or inconsistently formatted |
| `minutes` | Trip length in minutes; may be missing or nonnumeric |
| `fee` | Amount charged in dollars; may be missing |

`stations.csv` contains `station` and `zone`. Names are unique, nonmissing, already standardized (e.g. Oak St). Some trip stations are absent from that table.

## Starter code

Run the notebook's **Get the data** cell first, then:

```python
import numpy as np
import pandas as pd
trips = pd.read_csv("trips.csv", dtype=str, keep_default_na=False)
stations = pd.read_csv("stations.csv", dtype=str, keep_default_na=False)
```

All values are read as text; missing values are the empty string `""`. **Do not hardcode answers.** Compute all answers and the output table from supplied data using the notebook. Use Python's `round(value, 4)` convention; do not round intermediate calculations.

## Part A: Explore the raw data

Answer about `trips.csv` as loaded above.

1. How many rows are in `trips.csv`? (Whole number.)
2. How many distinct station names remain after stripping surrounding whitespace and applying `str.title()`? (Whole number.)
3. How many duplicate copies are present? For a trip ID appearing $k$ times, count $k - 1$ copies. (Whole number.)
4. How many rows have a `minutes` value that is neither empty after stripping whitespace nor convertible to a number by `pd.to_numeric(..., errors="coerce")`? (Whole number.)
5. What percentage of rows have a `fee` that is empty after stripping surrounding whitespace? (0–100; up to four decimal places.)
6. How many rows have a station absent from `stations.csv`, after stripping the trip's station whitespace and applying `str.title()`? (Whole number.)

## Part B: Clean and transform the data

Perform the steps **in order**. Later statistics must use rows remaining at that step.

1. **Standardize text.** Strip surrounding whitespace from `station` and `rider_type`. Apply `str.title()` to station. Convert `rider_type` to lowercase; replace empty with `unknown`. Leave `trip_id` unchanged.
2. **Convert numbers.** Convert `minutes` and `fee` using `pd.to_numeric(..., errors="coerce")`.
3. **Remove duplicates.** Keep the first occurrence of each `trip_id` in file order. Repeated trip IDs have identical original field values.
4. **Remove invalid records.** Remove a row if `minutes` is missing, $\le 0$, or $> 180$, or if its `fee` is present and negative. Keep rows with missing fees for next step.
5. **Fill fees.** For each `rider_type` (including `unknown`), calculate the median of its remaining nonmissing fees. Use that median to fill missing fees for its `rider_type`. Compute medians **before** filling any fees, without rounding. Set `fee_imputed` to 1 for filled rows, 0 otherwise.
6. **Add zones.** Join `stations` by `station`, retaining all remaining trips. Fill unmatched zones with `Unzoned`.
7. **Create columns.** `fee_per_minute = fee / minutes`. Set `length_band` to `Short` for $\le 10$ minutes, `Medium` for $> 10$ and $\le 30$, and `Long` for $> 30$.
8. **Save cleaned table.** Keep these columns in exactly this order and sort ascending by `trip_id`, treating IDs as strings:

```text
trip_id,station,zone,rider_type,minutes,fee,
fee_imputed,fee_per_minute,length_band
```

Save as `problem3_cleaned_trips.csv` in UTF-8, one header row, no DataFrame index. Export `minutes` and `fee_imputed` as integers, decimal columns with six digits after decimal point. Example:

```python
cleaned["minutes"] = cleaned["minutes"].astype(int)
cleaned.to_csv(
    "problem3_cleaned_trips.csv",
    index=False, float_format="%.6f"
)
```

## Practice files

Open [Starter code.ipynb](./01-bike-share-data/Starter%20code.ipynb) in Colab, then check your zip with [Self-check.ipynb](./01-bike-share-data/Self-check.ipynb) in a fresh session. The data ([trips.csv](./01-bike-share-data/trips.csv), [stations.csv](./01-bike-share-data/stations.csv)) is made up for practice, so its answers differ from the real problem's.
