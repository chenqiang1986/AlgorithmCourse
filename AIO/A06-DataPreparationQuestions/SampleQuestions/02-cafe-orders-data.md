# Problem 3: Exploring and Preparing Café Order Data (20 points)
*AIO / A06-DataPreparationQuestions / SampleQuestions*

A regional café chain is preparing online order records for a sales report. Explore and clean the raw data.

## Data files

Two files: `orders.csv` and `products.csv`. Each row in `orders.csv` is an order line.

| Column | Meaning |
|---|---|
| `order_id` | Order identifier; inconsistently formatted (e.g. `o2814`, ` O2814 `). After standardizing, repeated identifiers are duplicate copies |
| `order_date` | Date in `YYYY-MM-DD` form; may be missing, in another form, or not a real date |
| `product_code` | Product code such as `P-03`; inconsistently formatted; may be missing or unknown |
| `quantity` | Number of units; may be missing, nonnumeric, fractional, zero or negative |
| `price` | Price paid per unit; may start with `$`, or be missing or nonnumeric |
| `city` | Store city; may be missing or inconsistently formatted |
| `discount_code` | Discount code applied; may be missing or inconsistently formatted |

`products.csv` contains `product_code`, `product_name`, `category` and `list_price`. Codes are unique, nonmissing and already standardized (e.g. `P-03`). Some order product codes are absent from that table.

Discount codes give these rates. Any other code, including `NONE`, has rate 0:

| `discount_code` | Rate |
|---|---|
| `SAVE10` | 0.10 |
| `SAVE20` | 0.20 |
| `HALF` | 0.50 |

## Starter code

Run the notebook's **Get the data** cell first, then:

```python
import numpy as np
import pandas as pd
orders = pd.read_csv("orders.csv", dtype=str, keep_default_na=False)
products = pd.read_csv("products.csv", dtype=str, keep_default_na=False)
```

All values are read as text; missing values are the empty string `""`. **Do not hardcode answers.** Compute all answers and the output table from supplied data using the notebook. Use Python's `round(value, 4)` convention; do not round intermediate calculations.

## Part A: Explore the raw data

Answer about `orders.csv` as loaded above.

1. How many rows are in `orders.csv`? (Whole number.)
2. How many distinct order IDs remain after stripping surrounding whitespace and applying `str.upper()`? (Whole number.)
3. How many rows have an `order_date` that becomes missing when you strip surrounding whitespace and convert with `pd.to_datetime(..., format="%Y-%m-%d", errors="coerce")`? Count empty dates too. (Whole number.)
4. How many rows have a `price` that starts with `$` after stripping surrounding whitespace? (Whole number.)
5. What percentage of rows have a product code absent from `products.csv`, after stripping surrounding whitespace and applying `str.upper()`? Count empty codes as absent. (0–100; up to four decimal places.)
6. What is the mean `quantity` over the values that `pd.to_numeric(..., errors="coerce")` can convert? (Up to four decimal places.)

## Part B: Clean and transform the data

Perform the steps **in order**. Later statistics must use rows remaining at that step.

1. **Standardize text.** Strip surrounding whitespace from every text column. Apply `str.upper()` to `order_id`, `product_code` and `discount_code`; replace an empty discount code with `NONE`. Apply `str.title()` to `city`; replace an empty city with `Unknown`.
2. **Convert types.** Convert `order_date` with `pd.to_datetime(..., format="%Y-%m-%d", errors="coerce")`. Remove `$` from `price`, then convert `price` and `quantity` with `pd.to_numeric(..., errors="coerce")`.
3. **Remove duplicates.** Keep the first occurrence of each standardized `order_id` in file order.
4. **Remove invalid records.** Remove a row if `order_date` is missing, or if `quantity` is missing, $\le 0$, or not a whole number (for example `2.5`).
5. **Add product details.** Join `products` by `product_code`, keeping **only** orders whose code appears in `products.csv`. Convert `list_price` to a number.
6. **Fill prices.** Fill a missing `price` with that row's `list_price`. Set `price_filled` to 1 for filled rows, 0 otherwise.
7. **Create columns.**
   - `discount_rate`: the rate for the row's `discount_code` from the table above.
   - `total = quantity * price * (1 - discount_rate)`.
   - `weekday`: the full English day name of `order_date`, e.g. `Monday`.
   - `city_orders`: the number of remaining rows with the same `city` (the row itself included).
8. **Save cleaned table.** Sort ascending by `order_date`, then by `order_id` as strings. Keep these columns in exactly this order:

```text
order_id,order_date,weekday,city,product_code,category,quantity,
price,price_filled,discount_rate,total,city_orders
```

Save as `problem3_cleaned_orders.csv` in UTF-8, one header row, no DataFrame index. Write `order_date` as `YYYY-MM-DD`, export `quantity`, `price_filled` and `city_orders` as integers, and write decimal columns with six digits after the decimal point. Example:

```python
cleaned["order_date"] = cleaned["order_date"].dt.strftime("%Y-%m-%d")
cleaned["quantity"] = cleaned["quantity"].astype(int)
cleaned.to_csv(
    "problem3_cleaned_orders.csv",
    index=False, float_format="%.6f"
)
```

<details>
<summary>Hints: pandas operations you will need</summary>

- Part A: `str.strip`, `str.upper`, `nunique`, `pd.to_datetime(..., errors="coerce")`, `isna`, `str.startswith`, `isin`, `mean`
- Step 1: chain `.str.strip().str.upper()`, then `.replace("", "NONE")`
- Step 2: `.str.replace("$", "", regex=False)` before `pd.to_numeric`
- Step 3: `drop_duplicates(subset="order_id", keep="first")`
- Step 4: whole numbers satisfy `quantity % 1 == 0`
- Step 5: `merge(..., how="inner")`
- Step 6: `isna().astype(int)` **before** `fillna(other_column)`
- Step 7: `map(rates_dict).fillna(0)`, `.dt.day_name()`, `groupby("city")["order_id"].transform("size")`
- Step 8: `sort_values(["order_date", "order_id"])`, then select the column list

</details>

## Practice files

Open [Starter code.ipynb](./02-cafe-orders-data/Starter%20code.ipynb) in Colab, then check your zip with [Self-check.ipynb](./02-cafe-orders-data/Self-check.ipynb) in a fresh session. The data ([orders.csv](./02-cafe-orders-data/orders.csv), [products.csv](./02-cafe-orders-data/products.csv)) is made up for practice, so its answers differ from the real problem's.
