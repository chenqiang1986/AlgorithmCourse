# Lesson 4: Groupby
*AIO / A06-DataPreparationQuestions*

`groupby` summarizes rows by category: total fee per station, average minutes per rider type, and so on.

## 1. The mental model: split, apply, combine

```text
 station  fee            split            apply sum        combine
 Oak      2.0      Oak:  [2.0, 1.5]  ->     3.5        station  fee
 Elm      5.0  ->  Elm:  [5.0, 8.0]  ->    13.0   ->   Oak     3.5
 Oak      1.5      Pine: [0.0]       ->     0.0        Elm    13.0
 Elm      8.0                                           Pine    0.0
 Pine     0.0
```

1. **Split** rows into groups by key.
2. **Apply** a function to each group.
3. **Combine** results into one table.

The examples use the cleaned `t` from [Lesson 3](./03-row-selection.md), Section 3.

## 2. Core templates

```python
df.groupby("k")["v"].sum()                       # Series, indexed by k
df.groupby(["k1", "k2"])["v"].mean()             # multi-key -> MultiIndex
df.groupby("k", as_index=False)["v"].sum()       # keep k as a column
df.groupby("k").agg(total=("v", "sum"),          # named aggregation
                    avg=("v", "mean"),
                    n=("v", "size"))
df.groupby("k")["v"].transform("mean")           # same length as df
df.groupby("k").filter(lambda g: len(g) > 1)     # keep whole groups
df.groupby("k").size()                           # rows per group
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
- Named aggregation `name=("column", "func")` gives clean column names. The function may be a string (`"sum"`, `"mean"`, `"nunique"`, `"first"`) or a callable.
- Fill missing values with the group mean: `df["v"] = df["v"].fillna(df.groupby("k")["v"].transform("mean"))`.
- Best row per group: sort, then `groupby("k").head(1)` or `drop_duplicates("k")`.

## Class Practice 1: Aggregation

### Problem

On the deduplicated `d`, compute the number of trips and the total fee per rider type (lower-cased), ignoring rows with missing `rider`. Which rider type has the larger total fee, and what is it?

<details>
<summary>Solution</summary>

```python
d = t.drop_duplicates(subset="trip_id")
g = (d.dropna(subset=["rider"])
       .groupby("rider")
       .agg(trips=("trip_id", "size"), total=("fee", "sum")))
```

After lowercasing, `"Member"` and `"member"` merge. Members: trips 1 and 4, fees $2.0 + 0.0 = 2.0$. Casual: trips 2 and 5, fees $5.0 + 8.0 = 13.0$. (Trip 3 has missing rider and is excluded by `dropna`.)

The answer is **casual, total fee $13.0$**.

</details>

## Class Practice 2: Transform

### Problem

Add `minutes_centered` = `minutes` minus the mean minutes of its station (on `d`). Which row has the largest value?

<details>
<summary>Solution</summary>

```python
d = d.assign(minutes_centered=d["minutes"] - d.groupby("station")["minutes"].transform("mean"))
print(d.loc[d["minutes_centered"].idxmax()])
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

- Groupby is split, apply, combine.
- `agg` collapses groups; `transform` keeps the original shape.
- Use named aggregation for readable output; `as_index=False` keeps keys as a column.
- Mind `NaN` in values (skipped) and in keys (dropped).

Next: [Lesson 5](./05-merge.md) joins tables on shared keys.
