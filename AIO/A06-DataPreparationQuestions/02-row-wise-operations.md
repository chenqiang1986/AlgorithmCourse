# Lesson 2: Row-wise Operations
*AIO / A06-DataPreparationQuestions*

A row-wise operation computes a new value for every row from that row's own values. In pandas, prefer vectorized operations over Python loops.

## 1. The mental model

A column (`Series`) is a labeled array. An operation on a whole column is applied to every row at once, with no loop.

```text
   minutes  fee            minutes * 2
0     10    2.0      ->        20
1     25    5.0                50
2    NaN    NaN               NaN      (missing stays missing)
```

The examples use `trips` and `stations` from [Lesson 1](./01-column-operations.md), Section 2.

Three ways to do row-wise work, from best to worst:

1. **Vectorized** operators and methods: `df["a"] + df["b"]`, `df["s"].str.lower()`. Fastest and clearest.
2. **`map` / `replace` / `np.where`**: lookup or conditional on one column.
3. **`apply`**: arbitrary Python function. Use only when 1 and 2 cannot express it.

## 2. Core templates

### Arithmetic operation

```python
df["a"] + df["b"]                 # between columns
df["a"] * 2                       # column with scalar
df["fee"] / df["minutes"]         # NaN in either -> NaN
```

### Boolean operation

```python
df["a"] >= 20                     # comparison -> True/False per row
df["a"].between(7, 9)             # inclusive range check
(df["a"] > 1) & (df["b"] < 2)     # combine with &, |, ~
df["a"].isna()                    # missing-value mask
```

### String operations

```python
df["s"].str.strip()               # remove leading/trailing spaces
df["s"].str.title()               # "oak st" -> "Oak St"
df["s"].str.lower()               # lowercase
df["s"].str.contains("oak", case=False)   # boolean per row
```

### Datetime operation

```python
df["t"] = pd.to_datetime(df["t"]) # parse text to datetime
df["t"].dt.hour                   # extract a part (also .dt.day, .dt.dayofweek)
df["end"] - df["start"]           # difference -> Timedelta
```

### Branch

```python
df["c"].map({"member": 1, "casual": 0})          # dict lookup, unmapped -> NaN
np.where(cond, value_if_true, value_if_false)    # two branches
np.select([cond1, cond2], [v1, v2], default=v3)  # many branches, first match wins
```

### Customized apply

```python
df["s"].apply(func)               # func receives one value
df.apply(func, axis=1)            # axis=1: func receives one row
```

## 3. Reading Example

```python
t = trips.copy()
t["station"] = t["station"].str.strip().str.title()    # " oak st" -> "Oak St"
t["rider"] = t["rider"].str.lower()                     # None stays missing
t["rate"] = t["fee"] / t["minutes"]                     # NaN minutes -> NaN rate
t["start"] = pd.to_datetime(t["start"])
t["hour"] = t["start"].dt.hour
t["peak"] = np.where(t["hour"].between(7, 9) | t["hour"].between(17, 19), "peak", "off")
t["is_member"] = t["rider"].map({"member": 1, "casual": 0})   # unmapped (None) -> NaN
```

Details worth knowing:

- Chain `.str` methods: `.str.strip().str.title()`. `.str` skips missing values and returns NaN for them.
- Arithmetic with `NaN` gives `NaN`; it does not raise. Division by zero gives `inf`, not an error.
- `map` with a dict returns `NaN` for keys not in the dict. `replace` leaves them unchanged.
- `between(a, b)` is inclusive on both ends by default.
- Combine boolean columns with `&`, `|`, `~` (not `and`, `or`, `not`) and put each comparison in parentheses.
- `df.apply(f, axis=1)` is a Python loop in disguise. Rewrite as vectorized code when you can.

### Missing values

```python
t["minutes"].isna()                     # boolean mask
t["minutes"].fillna(t["minutes"].median())   # fill with a statistic
t["rider"].fillna("unknown")
```

`fillna` returns a new Series; assign it back.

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

## Class Practice 1: Clean and derive

### Problem

Using `trips` from the practice data, build a column `minutes_filled` (missing minutes replaced by the column median) and a column `long_trip` that is `True` when `minutes_filled >= 20`. How many rows are long trips?

<details>
<summary>Solution</summary>

```python
t = trips.copy()
t["minutes_filled"] = t["minutes"].fillna(t["minutes"].median())
t["long_trip"] = t["minutes_filled"] >= 20
print(t["long_trip"].sum())
```

The non-missing minutes are $10, 25, 7, 40, 40$, so the median is $25$, which fills row 4. Long trips: $25, 25, 40, 40$ (rows 2, 4, 5, 6). Summing a boolean column counts `True`.

The answer is **4**.

</details>

## Class Practice 2: Conditional column

### Problem

Starting from `trips`, add `fee_class`: `"free"` if `fee == 0`, `"cheap"` if `fee < 5`, otherwise `"pricey"`. Use a vectorized method, not `apply`.

<details>
<summary>Solution</summary>

```python
t = trips.copy()
t["fee_class"] = np.select(
    [t["fee"] == 0, t["fee"] < 5],
    ["free", "cheap"],
    default="pricey",
)
print(t["fee_class"].tolist())
```

`np.select` checks conditions in order and takes the first match, so `fee < 5` only applies to nonzero fees. Result: `cheap, pricey, cheap, free, pricey, pricey`.

</details>

## Common Mistakes

### 2.1 Using `and` / `or` on Series

`(a > 1) and (b < 2)` raises `ValueError`. Use `(a > 1) & (b < 2)`.

### 2.2 Forgetting to assign back

`df["s"].str.strip()` does not change `df`. Write `df["s"] = df["s"].str.strip()`.

### 2.3 Mutating a slice

Changing a filtered frame may trigger `SettingWithCopyWarning`. Call `.copy()` after filtering when you intend to modify it.

## Key Takeaways

- Operate on whole columns; avoid Python loops over rows.
- `.str` and `.dt` give vectorized string and datetime methods.
- `NaN` propagates through arithmetic; handle it explicitly with `isna` / `fillna`.
- `np.where` for two branches, `np.select` for many.

Next: [Lesson 3](./03-row-selection.md) covers choosing which rows to keep.
