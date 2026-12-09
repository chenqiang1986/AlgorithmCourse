# Lesson 3: Row Selection
*AIO / A06-DataPreparationQuestions*

Row selection keeps a subset of rows, by condition, by label, by position, or by rank.

## 1. The mental model

A condition on a column produces a **boolean mask**, one `True` / `False` per row. Indexing with the mask keeps the `True` rows.

```text
 fee      fee > 4      df[fee > 4]
 2.0      False
 5.0      True    ->   row with 5.0
 1.5      False
 8.0      True    ->   row with 8.0
```

## 2. Core templates

Each segment lists the **core** forms first. The **advanced shortcuts** after them do nothing new: each comment shows the core form it equals, so you only need to memorize the core.

### Row selection

#### a. By position: `iloc`

```python
df.iloc[0]                               # first row
df.iloc[0:3]                             # rows 0, 1, 2 (end excluded)
df.iloc[[0, 2, 4]]                       # specific positions
df.iloc[-1]                              # last row
```

Advanced shortcuts:

```python
df.head(3)                               # = df.iloc[0:3]
df.tail(3)                               # = df.iloc[-3:]
```

#### b. By mask: `[]`

```python
mask = df["a"] > 3                       # one True/False per row

df[mask]                                 # keep the True rows
df[(df["a"] > 3) & (df["b"] == "x")]     # and
df[(df["a"] > 3) | (df["b"] == "x")]     # or
df[~mask]                                # not
df[df["a"].isna()]                       # rows missing "a"
df[mask][["a", "b"]]                     # then keep some columns
```

Advanced shortcuts:

```python
df[df["s"].isin(["x", "y"])]             # = df[(df["s"] == "x") | (df["s"] == "y")]
df[df["a"].between(1, 5)]                # = df[(df["a"] >= 1) & (df["a"] <= 5)]
df.loc[mask, ["a", "b"]]                 # ≈ df[mask][["a", "b"]]
```

`df.loc[mask, ["a", "b"]]` is not completely identical to `df[mask][["a", "b"]]`. Reading gives the same result, but to **change** data you must use `loc`:

```python
df.loc[mask, "a"] = 0                    # changes df
df[mask]["a"] = 0                        # changes a temporary copy; df is unchanged (pandas warns)
```

#### c. By query (advanced)

```python
df.query("a > 3 and b == 'x'")           # = df[(df["a"] > 3) & (df["b"] == "x")]
limit = 3
df.query("a > @limit")                   # = df[df["a"] > limit]; @ refers to a Python variable
```

### Row operations

#### a. Sort

```python
df.sort_values("a")                                  # ascending
df.sort_values("a", ascending=False)                 # descending
df.sort_values(["a", "b"], ascending=[True, False])  # tie-break by b
```

Advanced shortcuts:

```python
df.nlargest(3, "a")                      # = df.sort_values("a", ascending=False).iloc[0:3]
df.nsmallest(3, "a")                     # = df.sort_values("a").iloc[0:3]
```

#### b. Fill missing values

```python
df["a"] = df["a"].fillna(0)                   # fill with a constant
df["a"] = df["a"].fillna(df["a"].median())    # fill with a statistic
```

Advanced shortcuts:

```python
df.fillna({"a": 0, "s": "unknown"})      # = fillna on "a" and on "s", one at a time
df.dropna(subset=["a"])                  # = df[~df["a"].isna()]
```

#### c. Drop duplicates

```python
df.drop_duplicates()                              # whole-row duplicates
df.drop_duplicates(subset=["id"], keep="first")   # by key column(s)
```

Advanced shortcuts:

```python
df.duplicated(subset=["id"]).sum()       # = len(df) - len(df.drop_duplicates(subset=["id"]))
```

## 3. Reading Example

```python
t = trips.copy()
t["station"] = t["station"].str.strip().str.title()

oak = t[t["station"] == "Oak St"]                          # 2 rows
paid_long = t[(t["fee"] > 0) & (t["minutes"] >= 20)]       # rows 2, 5, 6
known = t.dropna(subset=["rider", "minutes"])              # drop rows missing either
unique = t.drop_duplicates(subset="trip_id", keep="first") # trip 5 once
top2 = t.nlargest(2, "fee")
latest = t.sort_values("start").tail(1)
```

Details worth knowing:

- `loc` is **label-based and inclusive**: `df.loc[0:2]` returns 3 rows if the index is `0, 1, 2, ...`. `iloc` is **position-based and exclusive** like Python slices: `df.iloc[0:2]` returns 2 rows.
- After filtering, the index keeps the original labels. Use `reset_index(drop=True)` for a fresh `0..n-1` index.
- Comparisons with `NaN` are `False`, so `df["a"] > 3` silently drops missing rows. Test missingness separately with `isna()`.
- `drop_duplicates` with no `subset` compares whole rows; with `subset` it compares only those columns. `keep=False` drops every copy of a duplicated key.
- `duplicated(subset=...).sum()` counts the extra copies.
- `sort_values` is stable only with `kind="stable"`; sort then `drop_duplicates` to keep the best row per key.

## Practice Data

Both class practices use only this data. Run this block first.

```python
import pandas as pd

# trips with station names already cleaned
t = pd.DataFrame({
    "trip_id": [1, 2, 3, 4, 5, 5],
    "station": ["Oak St", "Elm Ave", "Oak St", "Pine Rd", "Elm Ave", "Elm Ave"],
    "fee": [2.0, 5.0, 1.5, 0.0, 8.0, 8.0],
})
```

## Class Practice 1: Combined condition

### Problem

Using `t` from the practice data, how many rows are from `"Elm Ave"` **or** have `fee >= 5`, counting each row once?

<details>
<summary>Solution</summary>

```python
mask = (t["station"] == "Elm Ave") | (t["fee"] >= 5)
print(mask.sum())
```

Elm Ave rows: 2, 5, 6. Rows with fee $\ge 5$: 2, 5, 6. They coincide, so the union is 3 rows. Using one combined mask counts each row once.

The answer is **3**.

</details>

## Class Practice 2: Deduplicate

### Problem

Remove duplicate trips by `trip_id` and report how many duplicate copies were removed, then the total `fee` of the remaining rows.

<details>
<summary>Solution</summary>

```python
removed = t.duplicated(subset="trip_id").sum()
d = t.drop_duplicates(subset="trip_id")
print(removed, d["fee"].sum())
```

`trip_id` 5 appears twice, so $1$ copy is removed. Remaining fees: $2.0 + 5.0 + 1.5 + 0.0 + 8.0 = 16.5$.

The answer is **1 copy removed, total fee $16.5$**.

</details>

## Common Mistakes

### 3.1 Missing parentheses

`df[df.a > 1 & df.b < 2]` parses `1 & df.b` first. Wrap each comparison: `(df.a > 1) & (df.b < 2)`.

### 3.2 Expecting NaN rows from a comparison

`df[df["a"] != 3]` keeps `NaN` rows (since `NaN != 3` is `True`) but `df[df["a"] == 3]` drops them. Be deliberate about missing values.

### 3.3 `loc` vs `iloc` slice ends

`loc[a:b]` includes `b`; `iloc[a:b]` excludes `b`.

## Key Takeaways

- Build a boolean mask, combine with `&`, `|`, `~`, then index.
- `loc` by label/mask, `iloc` by position.
- `drop_duplicates(subset=...)` and `duplicated` handle repeated keys.
- Filtering keeps old index labels; reset when needed.

Next: [Lesson 4](./04-groupby.md) summarizes rows by group.
