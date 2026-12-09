# Lesson 1: Column Operations
*AIO / A06-DataPreparationQuestions*

Column operations change the shape or schema of a table: which columns exist, what they are called, and what type they hold.

## 1. The mental model

Two objects, two words:

| pandas      | think of it as |
|-------------|----------------|
| `Series`    | a **column**   |
| `DataFrame` | a **table**    |

```text
 df                         df["A"]       df[["A", "B"]]     df[["A"]]
 ┌───┬───┬───┐              ┌───┐         ┌───┬───┐          ┌───┐
 │ A │ B │ C │              │   │         │ A │ B │          │ A │
 ├───┼───┼───┤              │ 1 │         ├───┼───┤          ├───┤
 │ 1 │ x │ … │              │ 2 │         │ 1 │ x │          │ 1 │
 │ 2 │ y │ … │              └───┘         │ 2 │ y │          │ 2 │
 └───┴───┴───┘              column        └───┴───┘          └───┘
                                          table              table (1 column)
```

- `df["A"]` → we get **the column** named `A` (a Series).
- `df[["A", "B"]]` → we get **a sub-table** of `df` that keeps columns `A` and `B` (a DataFrame).
- `df[["A"]]` → we still get **a table**, but the result has only one column, `A`.

The rule: the inside of `[...]` decides. A single name gives a column; a list of names gives a table, even when the list has one item.

## 2. Setup used in all notes

```python
import numpy as np
import pandas as pd

trips = pd.DataFrame({
    "trip_id":   [1, 2, 3, 4, 5, 5],
    "station":   [" oak st", "Elm Ave", "OAK ST", "Pine Rd", "elm ave", "elm ave"],
    "rider":     ["member", "casual", None, "Member", "casual", "casual"],
    "minutes":   [10, 25, 7, np.nan, 40, 40],
    "fee":       [2.0, 5.0, 1.5, 0.0, 8.0, 8.0],
    "start":     ["2024-03-01 08:15", "2024-03-01 17:40", "2024-03-02 09:05",
                  "2024-03-02 12:00", "2024-03-03 18:30", "2024-03-03 18:30"],
})
stations = pd.DataFrame({"station": ["Oak St", "Elm Ave", "Maple Ln"],
                         "zone": ["North", "South", "East"]})
```

## 3. Core templates

### 3.1 Projection (pick columns)

```python
df["a"]                          # the column a -> Series
df[["a", "b"]]                   # sub-table with a, b -> DataFrame
df[["a"]]                        # sub-table with only a -> DataFrame
df.select_dtypes("number")       # sub-table of numeric columns
df.filter(like="fee")            # sub-table of columns whose name contains "fee"
```

### 3.2 Modification (add, drop, rename)

```python
# add
df["new"] = expr                       # add / overwrite in place
df.assign(new=lambda d: d["a"] * 2)    # add, returns a new table
df.insert(1, "new", values)            # add at a position

# drop
df.drop(columns=["a"])                 # returns a new table

# rename
df.rename(columns={"old": "new"})      # returns a new table
```

### 3.3 Type conversion

```python
df["a"].astype("int64")                    # strict: fails on bad values / NaN
df["a"].astype("Int64")                    # nullable int, keeps missing values
pd.to_numeric(df["a"], errors="coerce")    # bad values -> NaN
pd.to_datetime(df["a"], errors="coerce")   # text -> timestamps
```

### 3.4 Metadata read

```python
df.columns.tolist()              # column names
df.dtypes                        # type of each column
df.shape                         # (rows, columns)
df.info()                        # names, non-null counts, dtypes
```

## 4. Reading Example

```python
t = trips.copy()

# projection and reorder
small = t[["trip_id", "fee", "minutes"]]

# add columns
t["fee_per_min"] = t["fee"] / t["minutes"]
t = t.assign(is_free=lambda d: d["fee"] == 0,
             fee_cents=lambda d: (d["fee"] * 100).astype(int))

# rename and drop
t = t.rename(columns={"rider": "rider_type"}).drop(columns=["start"])

# type conversion from messy text
raw = pd.Series(["10", " 25", "abc", ""])
nums = pd.to_numeric(raw.str.strip(), errors="coerce")   # [10, 25, NaN, NaN]
```

Details worth knowing:

- `assign` is chainable and does not modify the original. A lambda lets later columns refer to columns created earlier in the same call.
- `astype(int)` fails on `NaN`. Fill first, or use the nullable `"Int64"` dtype.
- `to_numeric(errors="coerce")` turns anything unparsable into `NaN`. Count them with `.isna().sum()` to see how many were bad.
- `drop` and `rename` return new frames. Assign the result or pass nothing special; avoid `inplace=True`.

## Practice Data

Both class practices use only this data. Run this block first.

```python
import numpy as np
import pandas as pd

trips = pd.DataFrame({
    "trip_id": [1, 2, 3, 4, 5, 5],
    "station": [" oak st", "Elm Ave", "OAK ST", "Pine Rd", "elm ave", "elm ave"],
    "rider": ["member", "casual", None, "Member", "casual", "casual"],
    "minutes": [10, 25, 7, np.nan, 40, 40],
    "fee": [2.0, 5.0, 1.5, 0.0, 8.0, 8.0],
})
```

## Class Practice 1: Projection

### Problem

From `trips`, produce a frame with only `trip_id` and `fee`, then add `fee_with_tax` equal to `fee * 1.1`, rounded to 2 decimals. What is the sum of `fee_with_tax`?

<details>
<summary>Solution</summary>

```python
out = trips[["trip_id", "fee"]].assign(fee_with_tax=lambda d: (d["fee"] * 1.1).round(2))
print(out["fee_with_tax"].sum())
```

Fees are $2.0, 5.0, 1.5, 0.0, 8.0, 8.0$ with tax $2.2, 5.5, 1.65, 0, 8.8, 8.8$. Sum $= 26.95$.

The answer is **26.95**.

</details>

## Class Practice 2: Cleaning types

### Problem

`s = pd.Series(["3", "x", " 7 ", "", "2.5"])`. Convert to numbers so bad entries become `NaN`, then report how many are bad and the mean of the valid ones.

<details>
<summary>Solution</summary>

```python
s = pd.Series(["3", "x", " 7 ", "", "2.5"])
v = pd.to_numeric(s.str.strip(), errors="coerce")
print(v.isna().sum(), v.mean())
```

Valid values: $3, 7, 2.5$; bad: `"x"` and `""`. `mean` skips `NaN`: $(3 + 7 + 2.5)/3 \approx 4.1667$.

The answer is **2 bad, mean $\approx 4.1667$**.

</details>

## Common Mistakes

### 1.1 Single vs double brackets

`df["a", "b"]` raises `KeyError`. Use `df[["a", "b"]]`.

### 1.2 Chained assignment

`df[df["a"] > 0]["b"] = 1` modifies a temporary copy. Use `df.loc[df["a"] > 0, "b"] = 1`.

## Key Takeaways

- Series = column, DataFrame = table. `df["A"]` gives a column; `df[["A"]]` and `df[["A", "B"]]` give tables.
- `assign` adds columns in a chain; `drop` / `rename` return new frames.
- Clean text to numbers with `str.strip` then `to_numeric(errors="coerce")`.

Next: [Lesson 2](./02-row-wise-operations.md) covers computing new values for every row.
