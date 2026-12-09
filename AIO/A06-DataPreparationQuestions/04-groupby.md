# Lesson 4: Groupby
*AIO / A06-DataPreparationQuestions*

`groupby` summarizes rows by category: total fee per station, average minutes per rider type, and so on.

## 1. The mental model: split, project, aggregate

![Groupby diagram in four stages, each labeled with its piece of the code df.groupby("station")["fee"].sum(). Original table, labeled df: five rows with columns station, minutes, fee: Oak 10 2.0, Elm 25 5.0, Oak 7 1.5, Elm 40 8.0, Pine 12 0.0, each colored by station. Step 1, Split into groups, labeled .groupby("station"): colored arrows move each row into its group, still with all columns: Oak holds rows (10, 2.0) and (7, 1.5), Elm holds (25, 5.0) and (40, 8.0), Pine holds (12, 0.0). Step 2, Project one column, labeled ["fee"]: each group keeps only station and fee, and a note says minutes is dropped. Step 3, Aggregate, labeled .sum(): each group shrinks to one value: 2.0 + 1.5 = 3.5, 5.0 + 8.0 = 13.0, and 0.0. Result: a table with one row per group: Oak 3.5, Elm 13.0, Pine 0.0. Step 4, Broadcast back (optional), labeled .transform("sum"), in a dashed box: dashed arrows copy each group's sum back to every original row of that group, giving the original five-row table plus a new fee_total column: 3.5, 13.0, 3.5, 13.0, 0.0. Two code lines at the bottom: df.groupby("station")["fee"].sum() stops at Result with one row per group (aggregate); df.groupby("station")["fee"].transform("sum") continues to step 4 with one value per original row (transform).](./images/groupby-split-apply-combine.svg)

1. **Split** rows into groups by key: `.groupby("station")`.
2. **Project** the column(s) you want to summarize: `["fee"]`.
3. **Aggregate** each group to one value: `.sum()`. The results combine into one row per group.
4. *(Optional)* **Broadcast back** each group's value to every row of that group: swap `.sum()` for `.transform("sum")`. The result lines up with the original `df`, so it can be added as a new column. See Section 2.1.

The examples use the cleaned `t` from [Lesson 3](./03-row-selection.md), Section 3.

## 2. Core templates

### 2.1 Aggregate vs transform

Both run the same split and project steps. They differ only in the last step (see the diagram in Section 1):

- **Aggregate** shrinks each group to one value. The result has **one row per group**.
- **Transform** computes the same group value, then broadcasts it back to every row of that group. The result has **one value per original row**, with the same index as `df`, so you can assign it as a new column.

```python
# aggregate: one row per group
df.groupby("k")["v"].sum()                              # Series, indexed by k
df.groupby(["k1", "k2"])["v"].mean()                    # multi-key -> MultiIndex
df.groupby("k", as_index=False)["v"].sum()              # keep k as a column
df.groupby("k").size()                                  # rows per group

# transform: one value per original row
df.groupby("k")["v"].transform("sum")                   # group total on every row
df["v"] - df.groupby("k")["v"].transform("mean")        # center within group
df["v"] / df.groupby("k")["v"].transform("sum")         # share of group total
df["v"].fillna(df.groupby("k")["v"].transform("mean"))  # fill NaN with group mean
```

### 2.2 Named aggregation: different functions on different columns

**Question:** what if we want different aggregations on different columns in one group operation? For example, per station: the number of trips, the total `fee`, and the mean `minutes`.

Projecting with `["fee"]` keeps only one column, so it cannot do this. Instead, skip the projection and pass each output column as `new_column_name=("column_name_for_aggregation", "aggregation_func")`. The same form works for both `agg` and `transform`.

All examples below use this table:

```python
import pandas as pd

df = pd.DataFrame({
    "station": ["Oak", "Elm", "Oak", "Elm", "Pine"],
    "minutes": [10, 25, 7, 40, 12],
    "fee": [2.0, 5.0, 1.5, 8.0, 0.0],
})
```

**With `agg`: one row per group.**

```python
out = df.groupby("station", as_index=False).agg(
    trips=("fee", "size"),
    total_fee=("fee", "sum"),
    mean_minutes=("minutes", "mean"),
)
print(out)
```

```text
  station  trips  total_fee  mean_minutes
0     Elm      2       13.0          32.5
1     Oak      2        3.5           8.5
2    Pine      1        0.0          12.0
```

**With `transform`: one value per original row.** The result has only the new columns, so join it back onto `df`:

```python
extra = df.groupby("station").transform(
    trips=("fee", "size"),
    total_fee=("fee", "sum"),
    mean_minutes=("minutes", "mean"),
)
out = df.join(extra)
print(out)
```

```text
  station  minutes  fee  trips  total_fee  mean_minutes
0     Oak       10  2.0      2        3.5           8.5
1     Elm       25  5.0      2       13.0          32.5
2     Oak        7  1.5      2        3.5           8.5
3     Elm       40  8.0      2       13.0          32.5
4    Pine       12  0.0      1        0.0          12.0
```

Named `transform` needs **pandas 3.1 or newer**. On pandas 2.x it fails with `TypeError: ... missing 1 required positional argument: 'func'`. This version gives the same table on any pandas: call `transform` once per column inside `assign`:

```python
g = df.groupby("station")
out = df.assign(
    trips=g["fee"].transform("size"),
    total_fee=g["fee"].transform("sum"),
    mean_minutes=g["minutes"].transform("mean"),
)
print(out)
```

Rules for `new_column_name=("column_name_for_aggregation", "aggregation_func")`:

- `new_column_name` (for example `total_fee`) becomes the output column name.
- `column_name_for_aggregation` is the input column to read (for example `"fee"`), and `aggregation_func` is the function to apply to it (for example `"sum"`).
- The same input column can appear more than once (`fee` is used twice here).
- `aggregation_func` may be a string (`"sum"`, `"mean"`, `"nunique"`, `"first"`) or a callable, such as `lambda s: s.max() - s.min()`.

### 2.3 Filter and pick rows

These return rows of the original `df`, not one row per group.

```python
df.groupby("k").filter(lambda g: len(g) > 1)     # keep whole groups
df.groupby("k").head(1)                          # first row of each group
```

## 3. Reading Example

```python
d = t.drop_duplicates(subset="trip_id")

by_station = d.groupby("station", as_index=False).agg(
    trips=("trip_id", "size"),
    total_fee=("fee", "sum"),
    mean_minutes=("minutes", "mean"),
)

# share of each trip's fee within its station: transform keeps row alignment
d = d.assign(station_total=d.groupby("station")["fee"].transform("sum"))
d["fee_share"] = d["fee"] / d["station_total"]

# station with the largest total fee
best = by_station.sort_values("total_fee", ascending=False).iloc[0]
```

Details worth knowing:

- `agg` returns **one row per group**; `transform` returns **one value per original row**. Use `transform` when you need a group statistic next to each row (centering, shares, filling missing values by group).
- `size()` counts rows including `NaN`; `count()` counts non-missing values per column.
- Group keys that are `NaN` are dropped by default. Pass `dropna=False` to keep them.
- Output is sorted by key by default. Pass `sort=False` to keep first-appearance order.
- Fill missing values with the group mean: `df["v"] = df["v"].fillna(df.groupby("k")["v"].transform("mean"))`.
- Best row per group: sort, then `groupby("k").head(1)` or `drop_duplicates("k")`.

## Practice Data

Both class practices use only this data. Run this block first.

```python
import numpy as np
import pandas as pd

# trips with station names cleaned and duplicates removed
d = pd.DataFrame({
    "trip_id": [1, 2, 3, 4, 5],
    "station": ["Oak St", "Elm Ave", "Oak St", "Pine Rd", "Elm Ave"],
    "rider": ["member", "casual", None, "Member", "casual"],
    "minutes": [10, 25, 7, np.nan, 40],
    "fee": [2.0, 5.0, 1.5, 0.0, 8.0],
})
```

## Class Practice 1: Aggregation

### Problem

On `d` from the practice data, compute the number of trips and the total fee per rider type (lower-cased), ignoring rows with missing `rider`. Which rider type has the larger total fee, and what is it?

<details>
<summary>Solution</summary>

```python
r = d.dropna(subset=["rider"]).copy()
r["rider"] = r["rider"].str.lower()
g = r.groupby("rider").agg(trips=("trip_id", "size"), total=("fee", "sum"))
print(g)
```

After `str.lower()`, `"Member"` and `"member"` merge into one group. Members: trips 1 and 4, fees $2.0 + 0.0 = 2.0$. Casual: trips 2 and 5, fees $5.0 + 8.0 = 13.0$. (Trip 3 has missing rider and is excluded by `dropna`.)

The answer is **casual, total fee $13.0$**.

</details>

## Class Practice 2: Transform

### Problem

Add `minutes_centered` = `minutes` minus the mean minutes of its station (on `d`). Which row has the largest value?

<details>
<summary>Solution</summary>

```python
d["minutes_centered"] = d["minutes"] - d.groupby("station")["minutes"].transform("mean")
print(d.loc[d["minutes_centered"].idxmax()])
```

Alternative without `idxmax`: sort from largest to smallest and take the first row. `NaN` values go to the end, so the Pine Rd row does not get in the way.

```python
print(d.sort_values("minutes_centered", ascending=False).head(1))
```

Oak St: minutes $10, 7$, mean $8.5$, centered $+1.5, -1.5$. Elm Ave: $25, 40$, mean $32.5$, centered $-7.5, +7.5$. Pine Rd: `NaN`. The largest is $+7.5$, the Elm Ave trip with 40 minutes (trip 5).

The answer is **trip 5**.

</details>

## Common Mistakes

### 4.1 Using `agg` when you need `transform`

`groupby("k")["v"].mean()` has one row per group, so it will not align with the original rows. Use `transform("mean")`.

### 4.2 Forgetting duplicates before aggregating

Duplicate rows inflate sums and counts. Deduplicate first.

### 4.3 `size` vs `count`

`size()` counts rows; `count()` skips `NaN`. For "how many trips" use `size`.

## Key Takeaways

- Groupby is split (`groupby`), project (`["col"]`), aggregate (`.sum()`, `.agg`, ...).
- `agg` collapses groups; `transform` keeps the original shape.
- Use named aggregation for readable output; `as_index=False` keeps keys as a column.
- Mind `NaN` in values (skipped) and in keys (dropped).

Next: [Lesson 5](./05-merge.md) joins tables on shared keys.
